from __future__ import annotations

import traceback
from typing import Any

from .ast_generation import AstBuilder
from .ast_nodes import to_plain
from .errors import ChemError, ChemSyntaxError
from .ops import op_for
from .parsing import parse_input, token_list


def _error_dict(kind: str, message: str, hint: str | None = None) -> dict[str, Any]:
    return {"kind": kind, "message": message, "line": None, "column": None, "length": None, "hint": hint}


def run(text: str, debug: bool = False) -> dict[str, Any]:
    out: dict[str, Any] = {"ok": False, "input": text}
    dbg: dict[str, Any] = {}

    try:
        if text is None or not str(text).strip():
            raise ChemSyntaxError("Empty input", line=1, column=1, length=0,
                                  hint="Type a command, for example: help")
        text = str(text)
        parser, stream, tree   = parse_input(text)
        if debug:
            dbg["tokens"] = token_list(parser, stream)
            dbg["parse_tree"] = tree.toStringTree(recog=parser)
        stmt = AstBuilder().visit(tree)
        if debug:
            dbg["ast"] = to_plain(stmt)
        result = op_for(stmt).action().to_dict()
        out["ok"] = True
        out["warnings"] = result.pop("warnings", [])
        out["result"] = result

    except ChemError as exc:
        out["error"] = exc.to_dict()
    except Exception as exc: 
        out["error"] = _error_dict("internal", f"Internal error: {type(exc).__name__}: {exc}",
                                   hint="This is a bug in ChemDSL, not in your input. Run with debug=True for details.")
        if debug:
            dbg["traceback"] = traceback.format_exc()

    if debug:
        out["debug"] = dbg
    return out
