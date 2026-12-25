from __future__ import annotations

import re
from typing import Any

from antlr4 import InputStream, Token

from chemdsl import parsing  # sets sys.path for antlr modules
from chemdsl.ast_generation import AstBuilder
from chemdsl.balancer import balance_equation, trace
from chemdsl.errors import ChemBalanceError, ChemError
from chemdsl.formatter import format_result
from chemdsl.interpreter import run
from chemdsl.names import lookup_names
from chemdsl.periodic_table import PERIODIC_TABLE

_SUBSCRIPTS = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
_COMMAND = re.compile(r"^(balance|check|molar[ _]?mass|analy[sz]e|help)(?![a-z])\s*(.*)$", re.I | re.S)
_ARROW = re.compile(r"->|→|⟶|⇌|=>|=")


def _space_equation(text: str) -> str:
    """Spaces inside a formula stay, so they still get reported."""
    text = _ARROW.sub("->", text)
    text = re.sub(r"\s*(\+|->)\s*", r" \1 ", text).strip()
    return re.sub(r"(^|\+ |-> )(\d+)\s*", r"\1\2 ", text)


def clean(text: str) -> tuple[str, str, str]:
    """Returns (line to run, command, argument)."""
    body = re.sub(r"[↑↓]|\((?:s|l|g|aq)\)", "", text.translate(_SUBSCRIPTS)).strip()
    match = _COMMAND.match(body)
    if match:
        word = match[1].lower()
        cmd = "molar_mass" if word.startswith("molar") else "analyze" if word.startswith("analy") else word
        arg = match[2].strip()
        if cmd == "help":
            arg = arg.lower()
        elif cmd in ("balance", "check"):
            arg = _space_equation(arg)
    elif _ARROW.search(body):
        arg = _space_equation(body)
        cmd = "check" if re.search(r"(^|\+ |-> )\d", arg) else "balance"
    elif re.fullmatch(r"[(\[A-Z][A-Za-z0-9()\[\]\s]*", body) and not re.search(r"[a-z]{2}", body):
        cmd, arg = "analyze", body
    else:
        return text.strip(), "", text.strip()
    return f"{cmd} {arg}".strip(), cmd, arg


def _tokens(line: str) -> tuple[list[dict[str, str]], bool]:
    """Tokens so far, and whether lexing reached the end."""
    lexer = parsing.ChemLexer(InputStream(line))
    lexer.removeErrorListeners()
    lexer.addErrorListener(parsing.ChemErrorListener())
    tokens: list[dict[str, str]] = []
    try:
        while True:
            tok = lexer.nextToken()
            if tok.type == Token.EOF:
                return tokens + [{"type": "EOF", "text": "<EOF>"}], True
            tokens.append({"type": lexer.symbolicNames[tok.type], "text": tok.text})
    except ChemError:
        return tokens, False


def _tree(node: Any, parser: Any) -> dict[str, Any]:
    if node.getChildCount() == 0:
        tok = node.getSymbol()
        kind = "EOF" if tok.type == Token.EOF else parser.symbolicNames[tok.type]
        return {"text": tok.text, "type": kind}
    return {"text": parser.ruleNames[node.getRuleIndex()],
            "kids": [_tree(child, parser) for child in node.getChildren()]}


def _species(molecule: Any, coef: int = 1) -> dict[str, Any]:
    counts = molecule.elements
    return {"formula": molecule.formula, "coef": coef, "counts": counts,
            "name": " / ".join(lookup_names(counts))}


def _solve_steps(equation: Any) -> dict[str, Any]:
    steps = trace(equation)
    try:
        solved = balance_equation(equation)
    except ChemBalanceError as exc:
        steps["error"] = f"{exc.message}. {exc.hint}"
        # rejected before a matrix is built
        steps["guard"] = bool(re.search(r"twice|same atoms|only on the|unchanged", exc.message))
    else:
        steps["vector"] = [str(x) for x in solved.nullspace]
        steps["coefs"] = list(solved.coefficients)
    return steps


def view(text: str) -> dict[str, Any]:
    line, cmd, arg = clean(text)
    res = run(line, debug=True)
    debug = res.pop("debug", {})
    out: dict[str, Any] = {"raw": text.strip(), "line": line, "cmd": cmd, "arg": arg, **res,
                           "ast": debug.get("ast"), "species": [], "reactants": 0,
                           "elements": {}, "tree": None, "trace": None,
                           "printed": format_result(res, pretty=False)}
    out["tokens"], lexed = _tokens(line) if line else ([], False)
    if not lexed:
        return out

    try:
        parser, _, tree = parsing.parse_input(line)
        out["tree"] = _tree(tree, parser)
        stmt = AstBuilder().visit(tree)
    except (ChemError, RecursionError, ValueError):
        return out  # res has the error

    equation = getattr(stmt, "equation", None)
    if equation:
        out["species"] = [_species(t.molecule, t.coef) for t in (*equation.reactants, *equation.products)]
        out["reactants"] = len(equation.reactants)
        out["trace"] = _solve_steps(equation)
    elif hasattr(stmt, "molecule"):
        out["species"] = [_species(stmt.molecule)]

    for species in out["species"]:
        for symbol in species["counts"]:
            _, name, mass = PERIODIC_TABLE[symbol]
            out["elements"][symbol] = {"name": name, "mass": mass}
    return out
