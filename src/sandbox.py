from __future__ import annotations

import ast
import json
import math
import re
import subprocess
import sys
import time
from typing import Any, Mapping

from src.schemas import SandboxOutcome

_ALLOWED_MODULES = {"math", "fractions", "decimal"}
_ALLOWED_BUILTINS = {
    "abs",
    "bool",
    "dict",
    "enumerate",
    "float",
    "int",
    "len",
    "list",
    "max",
    "min",
    "pow",
    "print",
    "range",
    "round",
    "set",
    "sorted",
    "str",
    "sum",
    "tuple",
    "zip",
    "bin",
    "hex",
    "oct",
    "format",
    "divmod",
}
_ALLOWED_MATH_ATTRS = {
    name for name in dir(math) if not name.startswith("_") and name != "factorial"
} | {"factorial"}
_ALLOWED_FRACTIONS_ATTRS = {"Fraction"}
_ALLOWED_DECIMAL_ATTRS = {"Decimal"}

_ALLOWED_AST_NODES = (
    ast.Module,
    ast.Assign,
    ast.AugAssign,
    ast.AnnAssign,
    ast.Expr,
    ast.If,
    ast.IfExp,
    ast.For,
    ast.Break,
    ast.Continue,
    ast.Pass,
    ast.FunctionDef,
    ast.Return,
    ast.arguments,
    ast.arg,
    ast.BoolOp,
    ast.BinOp,
    ast.UnaryOp,
    ast.Compare,
    ast.Call,
    ast.Attribute,
    ast.Subscript,
    ast.Slice,
    ast.Name,
    ast.Constant,
    ast.List,
    ast.Tuple,
    ast.Set,
    ast.Dict,
    ast.ListComp,
    ast.SetComp,
    ast.DictComp,
    ast.GeneratorExp,
    ast.comprehension,
    ast.JoinedStr,
    ast.FormattedValue,
    ast.Load,
    ast.Store,
    ast.And,
    ast.Or,
    ast.Add,
    ast.Sub,
    ast.Mult,
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
    ast.LShift,
    ast.RShift,
    ast.BitOr,
    ast.BitXor,
    ast.BitAnd,
    ast.UAdd,
    ast.USub,
    ast.Not,
    ast.Invert,
    ast.Eq,
    ast.NotEq,
    ast.Lt,
    ast.LtE,
    ast.Gt,
    ast.GtE,
    ast.In,
    ast.NotIn,
    ast.Is,
    ast.IsNot,
)

# Isolated Python runner executed inside a short-lived subprocess with `-I`.
_RUNNER_SCRIPT = r"""
import ast, contextlib, decimal, fractions, io, json, math, sys

def _safe_pow(a, b):
    if isinstance(b, (int, float)) and abs(b) > 1000:
        raise ValueError("Exponent too large (max |b| <= 1000).")
    if isinstance(a, (int, float)) and abs(a) > 1e15 and isinstance(b, (int, float)) and b > 10:
        raise ValueError("Base too large for exponentiation.")
    return pow(a, b)

def _safe_range(*args):
    r = range(*args)
    if len(r) > 20000:
        raise ValueError("range() exceeds 20,000 elements limit.")
    return r

def _safe_factorial(n):
    if not isinstance(n, int) or n < 0 or n > 200:
        raise ValueError("factorial() restricted to 0 <= n <= 200.")
    return math.factorial(n)

class _SafeMath:
    pass

_m = _SafeMath()
for _name in dir(math):
    if not _name.startswith("_"):
        setattr(_m, _name, _safe_factorial if _name == "factorial" else getattr(math, _name))

class _PowRewriter(ast.NodeTransformer):
    def visit_BinOp(self, node):
        self.generic_visit(node)
        if isinstance(node.op, ast.Pow):
            return ast.Call(func=ast.Name(id="pow", ctx=ast.Load()), args=[node.left, node.right], keywords=[])
        return node

code = sys.stdin.read()
tree = _PowRewriter().visit(ast.parse(code, mode="exec"))
ast.fix_missing_locations(tree)

safe_builtins = {
    "abs": abs, "bool": bool, "dict": dict, "enumerate": enumerate,
    "float": float, "int": int, "len": len, "list": list, "max": max,
    "min": min, "pow": _safe_pow, "print": print, "range": _safe_range,
    "round": round, "set": set, "sorted": sorted, "str": str, "sum": sum,
    "tuple": tuple, "zip": zip, "bin": bin, "hex": hex, "oct": oct,
    "format": format, "divmod": divmod,
}
env = {
    "__builtins__": safe_builtins,
    "math": _m,
    "Fraction": fractions.Fraction,
    "Decimal": decimal.Decimal,
    "fractions": type("_F", (), {"Fraction": fractions.Fraction})(),
    "decimal": type("_D", (), {"Decimal": decimal.Decimal})(),
    "pi": math.pi,
    "e": math.e,
    "sqrt": math.sqrt,
    "log10": math.log10,
    "log2": math.log2,
    "log": math.log,
    "floor": math.floor,
    "ceil": math.ceil,
}
buf = io.StringIO()
try:
    with contextlib.redirect_stdout(buf):
        exec(compile(tree, "<sandbox>", "exec"), env, env)
    exported = {}
    for k, v in env.items():
        if k.startswith("_") or k in {"math", "fractions", "decimal", "Fraction", "Decimal", "sqrt", "log10", "log2", "log", "floor", "ceil"}:
            continue
        if isinstance(v, (int, float, bool, str)):
            exported[k] = v
        elif isinstance(v, (fractions.Fraction, decimal.Decimal)):
            exported[k] = float(v)
    val = None
    unit = exported.get("unit") if isinstance(exported.get("unit"), str) else None
    for candidate_key in ("result", "answer", "ans", "value", "output"):
        if candidate_key in exported and isinstance(exported[candidate_key], (int, float)) and not isinstance(exported[candidate_key], bool):
            val = float(exported[candidate_key])
            break
    if val is None:
        numeric_keys = [k for k, v in exported.items() if k not in {"pi", "e"} and isinstance(v, (int, float)) and not isinstance(v, bool)]
        if numeric_keys:
            val = float(exported[numeric_keys[-1]])
    print(json.dumps({"ok": True, "value": val, "unit": unit, "stdout": buf.getvalue()[:2000], "variables": exported}))
except Exception as exc:
    print(json.dumps({"ok": False, "error": f"{type(exc).__name__}: {exc}", "stdout": buf.getvalue()[:2000]}))
"""


class SandboxSecurityError(ValueError):
    """Raised when generated Python code violates the AST safety whitelist."""


def strip_safe_imports(code: str) -> str:
    """Allow harmless `import math` / `from math import ...` lines by stripping them pre-check."""
    cleaned_lines: list[str] = []
    for line in code.splitlines():
        stripped = line.strip()
        if stripped in {"import math", "from math import *", "from fractions import Fraction", "from decimal import Decimal"}:
            continue
        if re.fullmatch(r"from\s+math\s+import\s+[A-Za-z0-9_,\s]+", stripped):
            continue
        cleaned_lines.append(line)
    return "\n".join(cleaned_lines)


def validate_safe_python(code: str) -> ast.Module:
    if len(code) > 8000:
        raise SandboxSecurityError("Code exceeds maximum length of 8,000 characters.")
    try:
        tree = ast.parse(code, mode="exec")
    except SyntaxError as exc:
        raise SandboxSecurityError(f"SyntaxError: {exc}") from exc

    for node in ast.walk(tree):
        if not isinstance(node, _ALLOWED_AST_NODES):
            raise SandboxSecurityError(f"Disallowed Python construct: {type(node).__name__}")
        if isinstance(node, ast.Name) and node.id.startswith("_"):
            raise SandboxSecurityError(f"Disallowed private/dunder identifier: {node.id}")
        if isinstance(node, ast.FunctionDef) and node.name.startswith("_"):
            raise SandboxSecurityError(f"Disallowed function name: {node.name}")
        if isinstance(node, ast.Attribute):
            if node.attr.startswith("_"):
                raise SandboxSecurityError(f"Disallowed attribute access: {node.attr}")
            if isinstance(node.value, ast.Name) and node.value.id in _ALLOWED_MODULES:
                allowed = (
                    _ALLOWED_MATH_ATTRS
                    if node.value.id == "math"
                    else _ALLOWED_FRACTIONS_ATTRS
                    if node.value.id == "fractions"
                    else _ALLOWED_DECIMAL_ATTRS
                )
                if node.attr not in allowed:
                    raise SandboxSecurityError(f"Disallowed module attribute: {node.value.id}.{node.attr}")
            else:
                # Allow basic read-only string/numeric methods only if explicitly harmless.
                if node.attr not in {"bit_length", "numerator", "denominator", "real", "imag", "upper", "lower", "strip", "zfill"}:
                    raise SandboxSecurityError(f"Disallowed attribute access: .{node.attr}")
        if isinstance(node, ast.Constant) and isinstance(node.value, (bytes, type(...))):
            raise SandboxSecurityError("Bytes/Ellipsis constants are disallowed.")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            name = node.func.id
            if name in {"eval", "exec", "compile", "open", "__import__", "getattr", "setattr", "delattr", "globals", "locals", "vars", "input", "breakpoint"}:
                raise SandboxSecurityError(f"Disallowed call: {name}()")
    return tree


# Unit normalization table: unit_token -> (dimension, multiplier_to_base)
_UNIT_TABLE: dict[str, tuple[str, float]] = {
    "ns": ("time", 1e-9),
    "us": ("time", 1e-6),
    "µs": ("time", 1e-6),
    "μs": ("time", 1e-6),
    "ms": ("time", 1e-3),
    "s": ("time", 1.0),
    "sec": ("time", 1.0),
    "giay": ("time", 1.0),
    "giây": ("time", 1.0),
    "bps": ("rate", 1.0),
    "bit/s": ("rate", 1.0),
    "b/s": ("rate", 1.0),
    "baud": ("rate", 1.0),
    "kbps": ("rate", 1e3),
    "kbit/s": ("rate", 1e3),
    "kb/s": ("rate", 1e3),
    "kbaud": ("rate", 1e3),
    "mbps": ("rate", 1e6),
    "mbit/s": ("rate", 1e6),
    "mb/s": ("rate", 1e6),
    "gbps": ("rate", 1e9),
    "gbit/s": ("rate", 1e9),
    "mm": ("length", 1e-3),
    "cm": ("length", 1e-2),
    "m": ("length", 1.0),
    "met": ("length", 1.0),
    "mét": ("length", 1.0),
    "km": ("length", 1e3),
    "bit": ("data", 1.0),
    "bits": ("data", 1.0),
    "byte": ("data", 8.0),
    "bytes": ("data", 8.0),
    "octet": ("data", 8.0),
    "kb": ("data", 8.0 * 1024),
    "hz": ("freq", 1.0),
    "khz": ("freq", 1e3),
    "mhz": ("freq", 1e6),
    "ghz": ("freq", 1e9),
    "%": ("percent", 1.0),
    "db": ("db", 1.0),
    "dbm": ("dbm", 1.0),
    "v": ("volt", 1.0),
    "mv": ("volt", 1e-3),
    "ma": ("amp", 1e-3),
    "a": ("amp", 1.0),
    "ohm": ("ohm", 1.0),
    "ω": ("ohm", 1.0),
    "ωm": ("ohm", 1.0),
}

_HEX_RE = re.compile(r"\b0x([0-9a-fA-F]+)\b")
_NUM_UNIT_RE = re.compile(
    r"(?<![A-Za-z0-9_])([+-]?(?:\d{1,3}(?:[.,]\d{3})+|\d+(?:[.,]\d+)?)(?:[eE][+-]?\d+)?)\s*"
    r"(kbit/s|mbit/s|gbit/s|bit/s|kb/s|mb/s|kbps|mbps|gbps|kbaud|baud|bps|"
    r"bytes|byte|octet|bits|bit|ns|us|µs|μs|ms|sec|giây|giay|s|"
    r"khz|mhz|ghz|hz|mm|cm|km|mét|met|m|dbm|db|mv|ma|ohm|%|v|a)?",
    flags=re.IGNORECASE,
)


def _parse_number_token(token: str) -> float | None:
    cleaned = token.strip()
    if "," in cleaned and "." in cleaned:
        if cleaned.rfind(",") > cleaned.rfind("."):
            cleaned = cleaned.replace(".", "").replace(",", ".")
        else:
            cleaned = cleaned.replace(",", "")
    elif "," in cleaned:
        parts = cleaned.split(",")
        if len(parts) == 2 and len(parts[1]) != 3:
            cleaned = cleaned.replace(",", ".")
        else:
            cleaned = cleaned.replace(",", "")
    try:
        return float(cleaned)
    except ValueError:
        return None


def extract_quantity(text: str) -> tuple[float, str | None, float] | None:
    """Return (raw_value, dimension_or_None, value_in_base_unit) for the primary numeric quantity."""
    hex_match = _HEX_RE.search(text)
    if hex_match:
        val = float(int(hex_match.group(1), 16))
        return val, None, val
    for match in _NUM_UNIT_RE.finditer(text):
        num = _parse_number_token(match.group(1))
        if num is None:
            continue
        unit_tok = (match.group(2) or "").strip().lower()
        if unit_tok in _UNIT_TABLE:
            dim, mult = _UNIT_TABLE[unit_tok]
            return num, dim, num * mult
        return num, None, num
    return None


def normalize_value_unit(value: float, unit: str | None) -> tuple[str | None, float]:
    if not unit:
        return None, float(value)
    key = unit.strip().lower()
    if key in _UNIT_TABLE:
        dim, mult = _UNIT_TABLE[key]
        return dim, float(value) * mult
    return None, float(value)


def match_numeric_option(
    computed_value: float,
    computed_unit: str | None,
    options: Mapping[str, str],
    *,
    rel_tol: float = 0.025,
    abs_tol: float = 1e-3,
) -> tuple[str | None, dict[str, float]]:
    """Deterministically match a computed scalar (with optional SI unit) to MCQ options."""
    target_dim, target_base = normalize_value_unit(computed_value, computed_unit)
    distances: dict[str, float] = {}
    best_key: str | None = None
    best_rel = float("inf")

    for key, opt_text in options.items():
        qty = extract_quantity(opt_text)
        if qty is None:
            continue
        opt_raw, opt_dim, opt_base = qty
        if target_dim is not None and opt_dim == target_dim:
            diff = abs(target_base - opt_base)
            denom = max(abs(target_base), abs(opt_base), 1e-12)
            rel = diff / denom
            abs_ok = diff <= abs_tol * (target_base / computed_value if computed_value else 1.0)
        elif target_dim is None or opt_dim is None:
            diff = abs(computed_value - opt_raw)
            denom = max(abs(computed_value), abs(opt_raw), 1e-12)
            rel = diff / denom
            abs_ok = diff <= abs_tol
        else:
            # Dimension mismatch (e.g. seconds vs meters) -> ignore.
            continue

        distances[key] = round(rel, 6)
        if (rel <= rel_tol or abs_ok) and rel < best_rel:
            best_rel = rel
            best_key = key

    return best_key, distances


def run_math_sandbox(
    code: str,
    *,
    options: Mapping[str, str] | None = None,
    timeout_seconds: float = 2.0,
) -> SandboxOutcome:
    """Validate Python code against an AST whitelist and run inside an isolated subprocess."""
    start = time.perf_counter()
    cleaned = strip_safe_imports(code.strip())
    if not cleaned:
        return SandboxOutcome(ok=False, error="Empty code snippet.")
    try:
        validate_safe_python(cleaned)
    except SandboxSecurityError as exc:
        return SandboxOutcome(
            ok=False,
            error=f"SecurityError: {exc}",
            latency_ms=(time.perf_counter() - start) * 1000.0,
        )

    try:
        proc = subprocess.run(
            [sys.executable, "-I", "-c", _RUNNER_SCRIPT],
            input=cleaned,
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return SandboxOutcome(
            ok=False,
            error=f"TimeoutError: sandbox exceeded {timeout_seconds:.1f}s limit.",
            latency_ms=(time.perf_counter() - start) * 1000.0,
        )

    elapsed_ms = (time.perf_counter() - start) * 1000.0
    raw_out = proc.stdout.strip()
    if proc.returncode != 0 or not raw_out:
        return SandboxOutcome(
            ok=False,
            error=(proc.stderr.strip() or f"Sandbox exited with code {proc.returncode}"),
            latency_ms=elapsed_ms,
        )

    try:
        payload: dict[str, Any] = json.loads(raw_out.splitlines()[-1])
    except json.JSONDecodeError as exc:
        return SandboxOutcome(
            ok=False,
            error=f"Invalid sandbox JSON response: {exc}",
            stdout=raw_out[:1000],
            latency_ms=elapsed_ms,
        )

    if not payload.get("ok"):
        return SandboxOutcome(
            ok=False,
            error=str(payload.get("error", "Unknown sandbox error")),
            stdout=str(payload.get("stdout", "")),
            latency_ms=elapsed_ms,
        )

    value = payload.get("value")
    unit = payload.get("unit")
    matched_option = None
    distances: dict[str, float] = {}
    if isinstance(value, (int, float)) and options:
        matched_option, distances = match_numeric_option(float(value), unit, options)

    return SandboxOutcome(
        ok=True,
        value=float(value) if isinstance(value, (int, float)) else None,
        unit=unit if isinstance(unit, str) else None,
        stdout=str(payload.get("stdout", "")),
        variables=dict(payload.get("variables", {})),
        matched_option=matched_option,
        option_distances=distances,
        latency_ms=elapsed_ms,
    )
