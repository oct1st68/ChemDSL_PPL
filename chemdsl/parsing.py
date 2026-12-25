from __future__ import annotations

import os
import re
import sys
from typing import Any

from antlr4 import CommonTokenStream, InputStream, Token
from antlr4.error.ErrorListener import ErrorListener

# Generated ANTLR modules import each other by bare name.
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
    "LBRACK": "'['",
    "RBRACK": "']'",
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
    stream.fill()
    tokens: list[dict[str, Any]] = []
    for tok in stream.tokens:
        if tok.channel != Token.DEFAULT_CHANNEL:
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


# Keeps recursion and float arithmetic in range.
MAX_NUMBER_DIGITS = 6
MAX_BRACKET_DEPTH = 20


def _limit_error(text: str, offset: int, length: int, message: str, hint: str) -> ChemSyntaxError:
    line = text.count("\n", 0, offset) + 1
    column = offset - text.rfind("\n", 0, offset)
    return ChemSyntaxError(message=message, line=line, column=column, length=length, hint=hint)


def _check_limits(text: str) -> None:
    number = re.search(rf"[0-9]{{{MAX_NUMBER_DIGITS + 1},}}", text)
    if number:
        raise _limit_error(text, number.start(), len(number.group()), "Number is too large.",
                           f"Use at most {MAX_NUMBER_DIGITS} digits.")
    depth = 0
    for offset, char in enumerate(text):
        depth += {"(": 1, "[": 1, ")": -1, "]": -1}.get(char, 0)
        if depth > MAX_BRACKET_DEPTH:
            raise _limit_error(text, offset, 1, "Brackets are nested too deeply.",
                               f"Use at most {MAX_BRACKET_DEPTH} levels.")


def parse_input(text: str) -> tuple[ChemParser, CommonTokenStream, ChemParser.ProgramContext]:
    if not text or not text.strip():
        raise ChemSyntaxError(
            message="Empty input.",
            line=1,
            column=1,
            length=1,
            hint="Enter a command such as 'balance H2 + O2 -> H2O' or 'help'.",
        )

    _check_limits(text)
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
