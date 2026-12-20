"""Plain-text formatter for the REPL (python run.py repl).

    format_result(run(text))            -> str, with subscripts and arrows (H₂O, →)
    format_result(run(text), pretty=False) -> str, plain ASCII (H2O, ->)

It only reads the dict that interpreter.run() returns, so it never needs the
AST or the Ops.
"""
from __future__ import annotations
import json
import re
from typing import Any

_SUBSCRIPTS = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
_FORMULA_DIGITS = re.compile(r"(?<=[A-Za-z)\]])\d+")   
_ERROR_TITLES = {
    "syntax": "Syntax error",
    "semantic": "Semantic error",
    "balance": "Balance error",
    "internal": "Internal error",
}



# Text helpers
def pretty_formula(text: str, pretty: bool = True) -> str:
    if not pretty:
        return text
    return _FORMULA_DIGITS.sub(lambda m: m.group(0).translate(_SUBSCRIPTS), text)


def pretty_equation(text: str, pretty: bool = True) -> str:
    text = pretty_formula(text, pretty)
    return text.replace("->", "→") if pretty else text


def _num(value: float, places: int = 2) -> str:
    return f"{value:.{places}f}"


def _with_name(formula: str, name: str | None, pretty: bool) -> str:
    shown = pretty_formula(formula, pretty)
    return f"{shown} ({name})" if name else shown


# One formatter per command
def _fmt_balance(r: dict, pretty: bool) -> list[str]:
    return [pretty_equation(r["equation"], pretty)]


def _fmt_check(r: dict, pretty: bool) -> list[str]:
    eq = pretty_equation(r["equation"], pretty)
    if r["balanced"]:
        lines = [f"Balanced: {eq}"]
        if r.get("lowest_terms") is False and r.get("suggestion"):
            lines.append(f"Lowest terms: {pretty_equation(r['suggestion'], pretty)}")
        return lines

    lines = [f"Not balanced: {eq}"]
    left, right = r.get("left_totals", {}), r.get("right_totals", {})
    for el, d in r["imbalance"].items():
        side = "left" if d > 0 else "right"
        lines.append(f"  {el}: left {left.get(el, 0)}, right {right.get(el, 0)} "
                     f"({abs(d)} extra on the {side})")
    if r.get("suggestion"):
        lines.append(f"Balanced form: {pretty_equation(r['suggestion'], pretty)}")
    return lines


def _fmt_molar_mass(r: dict, pretty: bool) -> list[str]:
    lines = [f"{_with_name(r['formula'], r.get('name'), pretty)} = {_num(r['molar_mass'])} {r['unit']}"]
    width = max((len(b["element"]) for b in r["breakdown"]), default=2)
    times = "×" if pretty else "x"
    for b in r["breakdown"]:
        lines.append(f"  {b['element']:<{width}}  {b['count']:>3} {times} {b['atomic_mass']:>8.3f} "
                     f"= {b['subtotal']:>8.2f}")
    return lines


def _fmt_analyze(r: dict, pretty: bool) -> list[str]:
    head = (f"{_with_name(r['formula'], r.get('name'), pretty)}: "
            f"{_num(r['molar_mass'])} {r['unit']}, {r['total_atoms']} atoms")
    lines = [head, f"  {'Element':<8}{'Atoms':>6}{'Mass (g/mol)':>15}{'Mass %':>10}"]
    for e in r["elements"]:
        lines.append(f"  {e['element']:<8}{e['count']:>6}{e['mass']:>15.3f}{e['percent']:>9.2f}%")
    return lines


def _fmt_help(r: dict, pretty: bool) -> list[str]:
    if r.get("topic") is None:
        lines = ["Commands:"]
        width = max(len(c["name"]) for c in r["commands"])
        for c in r["commands"]:
            lines.append(f"  {c['name']:<{width}}  {c['syntax']}")
        lines.append("Type 'help <command>' for details and examples.")
        return lines
    lines = [f"{r['topic']}: {r['syntax']}", f"  {r['description']}", "Examples:"]
    lines += [f"  {ex}" for ex in r.get("examples", [])]
    return lines


_FORMATTERS = {
    "balance": _fmt_balance,
    "check": _fmt_check,
    "molar_mass": _fmt_molar_mass,
    "analyze": _fmt_analyze,
    "help": _fmt_help,
}


# Errors: message, location and a caret under the bad characters
def format_error(error: dict, source: str | None = None) -> str:
    title = _ERROR_TITLES.get(error.get("kind"), "Error")
    line, col, length = error.get("line"), error.get("column"), error.get("length")

    where = ""
    if line and col:
        where = f" (line {line}, column {col})" if source and "\n" in source else f" (column {col})"
    lines = [f"{title}{where}: {error.get('message', '')}"]

    if source and line and col:
        src_lines = source.splitlines() or [""]
        if 1 <= line <= len(src_lines):
            text = src_lines[line - 1]
            lines.append(f"  {text}")
            lines.append("  " + " " * (col - 1) + "^" * max(length or 1, 1))

    if error.get("hint"):
        lines.append(f"Hint: {error['hint']}")
    return "\n".join(lines)


# Debug sections (run(text, debug=True))
def _fmt_debug(dbg: dict) -> list[str]:
    lines: list[str] = []
    if "tokens" in dbg:
        lines.append("-- tokens --")
        for t in dbg["tokens"]:
            if isinstance(t, dict):
                lines.append(f"  {t.get('type', '?'):<10} {t.get('text', '')!r:<12} col {t.get('column', '?')}")
            else:
                lines.append(f"  {t}")
    if "parse_tree" in dbg:
        lines += ["-- parse tree --", f"  {dbg['parse_tree']}"]
    if "ast" in dbg:
        lines += ["-- ast --", json.dumps(dbg["ast"], indent=2, ensure_ascii=False)]
    if "traceback" in dbg:
        lines += ["-- traceback --", dbg["traceback"].rstrip()]
    return lines


# Entry point
def format_result(res: dict[str, Any], pretty: bool = True) -> str:
    if not res.get("ok"):
        text = format_error(res.get("error", {}), res.get("input"))
        lines = [text]
    else:
        r = res["result"]
        fmt = _FORMATTERS.get(r.get("command"))
        lines = fmt(r, pretty) if fmt else [json.dumps(r, indent=2, ensure_ascii=False)]
        lines += [f"Warning: {w}" for w in res.get("warnings", [])]

    if res.get("debug"):
        lines += _fmt_debug(res["debug"])
    return "\n".join(lines)