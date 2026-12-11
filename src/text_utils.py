from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path
from typing import Any, Mapping

from src.schemas import QuestionFormat, QuestionInput

_TECH_TOKEN_RE = re.compile(r"[A-Za-z0-9]+(?:[-/][A-Za-z0-9]+)+")
_WORD_RE = re.compile(r"[a-z0-9_]+")
_OPTION_LINE_RE = re.compile(r"^\s*(?:\(?([A-Ha-h])\)|([A-Ha-h])[.):])\s+(.+)$")
_INLINE_OPTION_RE = re.compile(r"(?:^|\s)([A-Ha-h])[.)]\s+")

_NEGATION_PATTERNS = (
    "khong dung",
    "khong phai",
    "khong thuoc",
    "khong su dung",
    "khong ho tro",
    "khong co",
    "sai ve",
    "ngoai tru",
    "tru truong hop",
    "phat bieu sai",
    "cau sai",
)

_MULTI_PATTERNS = (
    "nhung dap an",
    "nhieu dap an",
    "cac dap an dung",
    "chon tat ca",
    "nhung phat bieu nao",
    "cac phat bieu nao",
    "nhung dac diem nao",
    "chon cac phuong an",
    "select all",
)

_CALC_PATTERNS = (
    "bao nhieu",
    "tinh thoi gian",
    "tinh toc do",
    "tinh hieu suat",
    "tinh chieu dai",
    "tinh so bit",
    "tinh so tram",
    "tinh chu ky",
    "tinh suy hao",
    "khoang lang",
    "bps",
    "kbps",
    "mbps",
    "baud",
    "khung ky tu",
    "bit stuffing",
    "nhoi bit",
    "slot time",
    "hieu suat truyen",
    "suy hao",
    "shannon",
    "nyquist",
    "doi sang",
    "he thap luc phan",
    "0x",
)

_VISUAL_PATTERNS = (
    "hinh ve",
    "hinh anh",
    "so do",
    "bieu do",
    "dang song",
    "bang so sanh",
    "bang thong so",
    "cau truc khung",
    "thu tu truong",
    "ky hieu",
    "mac noi",
    "dau noi",
    "chan cam",
    "pinout",
)
_FIGURE_NUM_RE = re.compile(r"\b(?:hinh|bang)\s+\d+(?:\.\d+)*\b")


def load_glossary(path: str | Path | None) -> dict[str, Any]:
    if not path:
        return {"ocr_replacements": {}, "aliases": {}}
    target = Path(path)
    if not target.is_file():
        return {"ocr_replacements": {}, "aliases": {}}
    return json.loads(target.read_text(encoding="utf-8"))


def fold_vietnamese(text: str) -> str:
    replaced = text.replace("đ", "d").replace("Đ", "D")
    decomposed = unicodedata.normalize("NFD", replaced)
    stripped = "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")
    return unicodedata.normalize("NFC", stripped)


def normalize_technical_text(text: str, glossary: Mapping[str, Any] | None = None) -> str:
    result = text.replace("\u00a0", " ").replace("–", "-").replace("—", "-")
    if glossary:
        replacements = glossary.get("ocr_replacements", {})
        for wrong, canonical in replacements.items():
            if wrong in result:
                result = result.replace(wrong, canonical)
    return re.sub(r"[ \t]+", " ", result).strip()


def tokenize_for_fts(text: str) -> str:
    """Convert text into FTS5-safe tokens preserving hyphen/slash codes (e.g. 10BASE-T -> 10base_t)."""
    folded = fold_vietnamese(text).lower()
    preserved: list[str] = []

    def _replace_tech(match: re.Match[str]) -> str:
        raw = match.group(0)
        compound = re.sub(r"[-/]", "_", raw)
        preserved.append(compound)
        return f" {compound} " + raw.replace("-", " ").replace("/", " ") + " "

    transformed = _TECH_TOKEN_RE.sub(_replace_tech, folded)
    tokens = _WORD_RE.findall(transformed)
    return " ".join(tokens)


def build_fts_query(text: str, max_terms: int = 24) -> str:
    """Build an FTS5 OR-query that never fails on hyphens, quotes, or operators."""
    raw_tokens = tokenize_for_fts(text).split()
    seen: set[str] = set()
    kept: list[str] = []
    # Prioritize technical compound tokens and longer terms.
    prioritized = sorted(
        raw_tokens,
        key=lambda tok: (
            "_" not in tok,
            not any(ch.isdigit() for ch in tok),
            -len(tok),
        ),
    )
    for tok in prioritized:
        if len(tok) < 2 or tok in seen or tok in {"and", "or", "not", "near"}:
            continue
        seen.add(tok)
        kept.append(f'"{tok}"')
        if len(kept) >= max_terms:
            break
    return " OR ".join(kept)


def expand_with_glossary(text: str, glossary: Mapping[str, Any] | None = None, max_extra: int = 8) -> str:
    if not glossary:
        return text
    folded = fold_vietnamese(text).lower()
    extras: list[str] = []
    seen = set(folded.split())
    for variants in glossary.get("aliases", {}).values():
        folded_variants = [fold_vietnamese(v).lower() for v in variants]
        if any(fv in folded for fv in folded_variants):
            for variant, fv in zip(variants, folded_variants):
                if fv not in folded and fv not in seen:
                    extras.append(variant)
                    seen.add(fv)
                    if len(extras) >= max_extra:
                        return f"{text} {' '.join(extras)}".strip()
    return f"{text} {' '.join(extras)}".strip() if extras else text


def extract_technical_codes(text: str) -> list[str]:
    codes = _TECH_TOKEN_RE.findall(text)
    seen: set[str] = set()
    unique: list[str] = []
    for code in codes:
        key = code.upper()
        if key not in seen:
            seen.add(key)
            unique.append(code)
    return unique


def estimate_tokens(text: str) -> int:
    """Fast heuristic token estimate suitable for Vietnamese + technical English."""
    words = len(text.split())
    return max(1, int(words * 1.4)) if words else 0


def detect_negation_heuristic(text: str) -> bool:
    folded = fold_vietnamese(text).lower()
    return any(pat in folded for pat in _NEGATION_PATTERNS)


def detect_calc_heuristic(text: str, options: Mapping[str, str]) -> bool:
    folded = fold_vietnamese(text).lower()
    has_keyword = any(pat in folded for pat in _CALC_PATTERNS)
    numeric_opts = sum(1 for val in options.values() if re.search(r"\d", val))
    has_units_in_opts = sum(
        1
        for val in options.values()
        if re.search(r"\b(ms|us|µs|s|bps|kbps|mbps|km|m|bit|byte|db|hz|khz|mhz|%|v|ma|ohm)\b|%", val, re.I)
    )
    if has_keyword and (numeric_opts >= 2 or re.search(r"\d", text)):
        return True
    if options and has_units_in_opts >= max(2, len(options) - 1) and re.search(r"\d", text):
        return True
    return False


def detect_visual_heuristic(text: str) -> bool:
    folded = fold_vietnamese(text).lower()
    return any(pat in folded for pat in _VISUAL_PATTERNS) or bool(_FIGURE_NUM_RE.search(folded))


def detect_format_heuristic(text: str, options: Mapping[str, str]) -> QuestionFormat:
    folded = fold_vietnamese(text).lower()
    if len(options) == 2:
        vals = {fold_vietnamese(v).lower().strip() for v in options.values()}
        if vals <= {"dung", "sai", "true", "false", "co", "khong"}:
            return "TRUE_FALSE"
    if any(pat in folded for pat in _MULTI_PATTERNS):
        return "MULTI"
    return "SINGLE"


def parse_mcq_text(raw_text: str, *, question_id: str = "", format_hint: QuestionFormat | None = None) -> QuestionInput:
    """Parse pasted Vietnamese MCQ (multiline or inline a)/b)/c)/d)) into QuestionInput."""
    lines = [line.strip() for line in raw_text.strip().splitlines() if line.strip()]
    question_lines: list[str] = []
    options: dict[str, str] = {}
    current_opt: str | None = None

    for line in lines:
        inline_hits = list(_INLINE_OPTION_RE.finditer(line))
        if len(inline_hits) >= 2:
            prefix = line[: inline_hits[0].start()].strip()
            if prefix and not options:
                question_lines.append(prefix)
            for idx, hit in enumerate(inline_hits):
                key = hit.group(1).upper()
                start = hit.end()
                end = inline_hits[idx + 1].start() if idx + 1 < len(inline_hits) else len(line)
                options[key] = line[start:end].strip()
                current_opt = key
            continue

        match = _OPTION_LINE_RE.match(line)
        if match:
            key = (match.group(1) or match.group(2)).upper()
            options[key] = match.group(3).strip()
            current_opt = key
        elif current_opt is not None:
            options[current_opt] = f"{options[current_opt]} {line}".strip()
        else:
            question_lines.append(line)

    question = " ".join(question_lines).strip() or raw_text.strip()
    if not options:
        folded = fold_vietnamese(question).lower()
        if "dung hay sai" in folded or "dung/sai" in folded or format_hint == "TRUE_FALSE":
            options = {"A": "Đúng", "B": "Sai"}
    return QuestionInput(
        question=question,
        options=options,
        question_id=question_id,
        format_hint=format_hint,
    )
