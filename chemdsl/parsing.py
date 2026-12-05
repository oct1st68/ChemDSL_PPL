from __future__ import annotations

import os
import sys
from typing import Any

from antlr4 import CommonTokenStream, InputStream, Token
from antlr4.error.ErrorListener import ErrorListener

# Ensure CompiledFiles/ is importable regardless of working directory
_ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_COMPILED_DIR = os.path.join(_ROOT_DIR, "CompiledFiles")
if _COMPILED_DIR not in sys.path:
    sys.path.insert(0, _COMPILED_DIR)

from ChemLexer import ChemLexer  # type: ignore  # noqa: E402
from ChemParser import ChemParser  # type: ignore  # noqa: E402

from chemdsl.errors import ChemSyntaxError  # noqa: E402

_FRIENDLY_TOKEN_NAMES: dict[str, str] = {
    "EOF": "end of input",
    "BALANCE": "'balance'",
    "CHECK": "'check'",
    "MOLARMASS": "'molar_mass'",
    "ANALYZE": "'analyze'",
    "HELP": "'help'",
    "ARROW": "'->' or '='",
    "PLUS": "'+'",
    "LPAREN": "'('",
    "RPAREN": "')'",
    "ELEMENT": "element symbol (e.g. H, O, Fe)",
    "NUMBER": "positive integer",
}


def _token_display_name(parser: Any, token_type: int) -> str:
    if token_type == Token.EOF:
        return _FRIENDLY_TOKEN_NAMES["EOF"]
    symbolic = (
        parser.symbolicNames[token_type]
        if 0 <= token_type < len(parser.symbolicNames)
        else ""
    )
    if symbolic in _FRIENDLY_TOKEN_NAMES:
        return _FRIENDLY_TOKEN_NAMES[symbolic]
    literal = (
        parser.literalNames[token_type]
        if 0 <= token_type < len(parser.literalNames)
        else "<INVALID>"
    )
    if literal and literal != "<INVALID>":
        return literal
    return symbolic or "valid token"


class ChemErrorListener(ErrorListener):
    """Converts ANTLR4 lexer/parser errors into structured 1-based ChemSyntaxError"""

    def syntaxError(
        self,
        recognizer: Any,
        offendingSymbol: Any,
        line: int,
        column: int,
        msg: str,
        e: Any,
    ) -> None:
        col_1based = column + 1
        length = 1
        if (
            offendingSymbol is not None
            and getattr(offendingSymbol, "type", None) != Token.EOF
            and getattr(offendingSymbol, "text", None)
        ):
            length = len(offendingSymbol.text)

        hint = None
        if isinstance(recognizer, ChemParser) and e is not None:
            try:
                expected_intervals = recognizer.getExpectedTokens()
                expected_names: list[str] = []
                for token_type in expected_intervals:
                    name = _token_display_name(recognizer, token_type)
                    if name not in expected_names:
                        expected_names.append(name)
                if expected_names:
                    if len(expected_names) == 1:
                        hint = f"Expected {expected_names[0]}."
                    else:
                        joined = ", ".join(expected_names[:-1]) + f" or {expected_names[-1]}"
                        hint = f"Expected {joined}."
            except Exception:
                hint = None
        elif isinstance(recognizer, ChemLexer):
            hint = "Check for unsupported characters or lowercase element symbols (use 'Fe', not 'fe')."

        raise ChemSyntaxError(
            message=msg,
            line=line,
            column=col_1based,
            length=length,
            hint=hint,
        )


def token_list(parser: ChemParser, stream: CommonTokenStream) -> list[dict[str, Any]]:
    """Return all default-channel tokens with 1-based coordinates for debug output."""
    stream.fill()
    tokens: list[dict[str, Any]] = []
    for tok in stream.tokens:
        if tok.channel != Token.DEFAULT_TOKEN_CHANNEL:
            continue
        if tok.type == Token.EOF:
            symbolic = "EOF"
        elif 0 <= tok.type < len(parser.symbolicNames):
            symbolic = parser.symbolicNames[tok.type]
        else:
            symbolic = str(tok.type)
        tokens.append(
            {
                "type": symbolic,
                "text": tok.text,
                "line": tok.line,
                "column": tok.column + 1,
            }
        )
    return tokens


def parse_input(text: str) -> tuple[ChemParser, CommonTokenStream, ChemParser.ProgramContext]:
    """Lex and parse raw DSL input into a ProgramContext parse tree."""
    if not text or not text.strip():
        raise ChemSyntaxError(
            message="Empty input.",
            line=1,
            column=1,
            length=1,
            hint="Enter a command such as 'balance H2 + O2 -> H2O' or 'help'.",
        )

    err_listener = ChemErrorListener()

    lexer = ChemLexer(InputStream(text))
    lexer.removeErrorListeners()
    lexer.addErrorListener(err_listener)

    stream = CommonTokenStream(lexer)

    parser = ChemParser(stream)
    parser.removeErrorListeners()
    parser.addErrorListener(err_listener)

    tree = parser.program()
    return parser, stream, tree