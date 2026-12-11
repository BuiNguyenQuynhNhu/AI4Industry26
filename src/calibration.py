from __future__ import annotations

import json
import math
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Mapping, Sequence

import numpy as np

_EPS = 1e-9


@dataclass
class CalibrationParams:
    choice_temperature: float = 1.0
    binary_temperature: float = 1.0
    conformal_q_hat: float = 0.90
    conformal_alpha: float = 0.05
    multi_select_threshold: float = 0.55
    fast_path_min_prob: float = 0.92
    fast_path_min_margin: float = 0.35
    val_ece_before: float | None = None
    val_ece_after: float | None = None

    def save(self, path: str | Path) -> None:
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(asdict(self), indent=2, ensure_ascii=False), encoding="utf-8")

    @classmethod
    def load(cls, path: str | Path) -> CalibrationParams:
        target = Path(path)
        if not target.is_file():
            return cls()
        data = json.loads(target.read_text(encoding="utf-8"))
        valid = {field_name: data[field_name] for field_name in cls.__dataclass_fields__ if field_name in data}
        return cls(**valid)


def softmax_with_temperature(logits: Sequence[float], temperature: float = 1.0) -> list[float]:
    if temperature <= 0:
        raise ValueError("Temperature must be strictly positive.")
    if not logits:
        return []
    arr = np.asarray(logits, dtype=np.float64) / float(temperature)
    arr = arr - np.max(arr)
    exp = np.exp(arr)
    probs = exp / np.sum(exp)
    return [float(x) for x in probs]


def sigmoid_with_temperature(logit: float, temperature: float = 1.0) -> float:
    if temperature <= 0:
        raise ValueError("Temperature must be strictly positive.")
    scaled = float(logit) / float(temperature)
    if scaled >= 0:
        z = math.exp(-scaled)
        return 1.0 / (1.0 + z)
    z = math.exp(scaled)
    return z / (1.0 + z)


def scale_choice_probs(probs: Mapping[str, float], temperature: float = 1.0) -> dict[str, float]:
    if not probs:
        return {}
    keys = list(probs.keys())
    logits = [math.log(max(float(probs[k]), _EPS)) for k in keys]
    scaled = softmax_with_temperature(logits, temperature=temperature)
    return dict(zip(keys, scaled))


def scale_binary_prob(prob: float, temperature: float = 1.0) -> float:
    p = min(max(float(prob), _EPS), 1.0 - _EPS)
    logit = math.log(p / (1.0 - p))
    return sigmoid_with_temperature(logit, temperature=temperature)


def _golden_section_minimize(fn, low: float, high: float, iters: int = 40) -> float:
    phi = (math.sqrt(5.0) - 1.0) / 2.0
    c = high - phi * (high - low)
    d = low + phi * (high - low)
    fc, fd = fn(c), fn(d)
    for _ in range(iters):
        if fc < fd:
            high, d, fd = d, c, fc
            c = high - phi * (high - low)
            fc = fn(c)
        else:
            low, c, fc = c, d, fd
            d = low + phi * (high - low)
            fd = fn(d)
    return (low + high) / 2.0


def fit_temperature_choice(
    logits_list: Sequence[Sequence[float]],
    labels: Sequence[int],
    min_temp: float = 0.2,
    max_temp: float = 6.0,
) -> float:
    """Minimize multiclass negative log-likelihood over temperature T > 0."""
    if not logits_list or len(logits_list) != len(labels):
        raise ValueError("Require non-empty aligned logits_list and labels.")

    def nll(temp: float) -> float:
        total = 0.0
        for logits, label in zip(logits_list, labels):
            probs = softmax_with_temperature(logits, temperature=temp)
            total -= math.log(max(probs[label], _EPS))
        return total / len(labels)

    grid = np.linspace(min_temp, max_temp, 30)
    best_idx = int(np.argmin([nll(float(t)) for t in grid]))
    lo = float(grid[max(0, best_idx - 1)])
    hi = float(grid[min(len(grid) - 1, best_idx + 1)])
    return float(_golden_section_minimize(nll, lo, hi))


def fit_temperature_binary(
    logits: Sequence[float],
    labels: Sequence[int],
    min_temp: float = 0.2,
    max_temp: float = 6.0,
) -> float:
    """Minimize binary cross-entropy over temperature T > 0."""
    if not logits or len(logits) != len(labels):
        raise ValueError("Require non-empty aligned logits and labels.")

    def bce(temp: float) -> float:
        total = 0.0
        for logit, label in zip(logits, labels):
            p = min(max(sigmoid_with_temperature(logit, temperature=temp), _EPS), 1.0 - _EPS)
            y = 1.0 if label else 0.0
            total -= y * math.log(p) + (1.0 - y) * math.log(1.0 - p)
        return total / len(labels)

    grid = np.linspace(min_temp, max_temp, 30)
    best_idx = int(np.argmin([bce(float(t)) for t in grid]))
    lo = float(grid[max(0, best_idx - 1)])
    hi = float(grid[min(len(grid) - 1, best_idx + 1)])
    return float(_golden_section_minimize(bce, lo, hi))


def compute_ece(
    confidences: Sequence[float],
    correctness: Sequence[int | bool],
    n_bins: int = 10,
) -> float:
    """Compute Expected Calibration Error (lower is better; target < 0.05)."""
    if not confidences:
        return 0.0
    if len(confidences) != len(correctness):
        raise ValueError("confidences and correctness must have equal length.")
    confs = np.asarray(confidences, dtype=np.float64)
    corr = np.asarray(correctness, dtype=np.float64)
    edges = np.linspace(0.0, 1.0, n_bins + 1)
    ece = 0.0
    n = len(confs)
    for idx in range(n_bins):
        lo, hi = edges[idx], edges[idx + 1]
        if idx == n_bins - 1:
            mask = (confs >= lo) & (confs <= hi)
        else:
            mask = (confs >= lo) & (confs < hi)
        count = int(np.sum(mask))
        if count > 0:
            ece += (count / n) * abs(float(np.mean(corr[mask])) - float(np.mean(confs[mask])))
    return float(ece)


def fit_conformal_quantile(
    probs_list: Sequence[Mapping[str, float]],
    true_keys: Sequence[str],
    alpha: float = 0.05,
) -> float:
    """Split conformal quantile with finite-sample (1 - alpha) coverage guarantee."""
    if not probs_list or len(probs_list) != len(true_keys):
        raise ValueError("Require non-empty aligned probs_list and true_keys.")
    if not (0.0 < alpha < 1.0):
        raise ValueError("alpha must lie strictly between 0 and 1.")
    scores = [1.0 - float(probs.get(key, 0.0)) for probs, key in zip(probs_list, true_keys)]
    scores.sort()
    n = len(scores)
    rank = min(n, math.ceil((n + 1) * (1.0 - alpha)))
    return float(scores[rank - 1])


def predict_conformal_set(probs: Mapping[str, float], q_hat: float) -> list[str]:
    """Return candidate labels {y : 1 - P(y) <= q_hat}, ordered by descending probability."""
    if not probs:
        return []
    ordered = sorted(probs.items(), key=lambda kv: kv[1], reverse=True)
    selected = [key for key, p in ordered if (1.0 - float(p)) <= q_hat + 1e-12]
    return selected if selected else [ordered[0][0]]
