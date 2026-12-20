from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass(eq=False)
class ChemError(Exception):
    """Base exception for all ChemDSL lexical, syntax, semantic and balance errors."""
    message: str
    line: Optional[int] = None      # 1-based; None = no position (e.g. balance errors)
    column: Optional[int] = None    # 1-based
    length: Optional[int] = None
    hint: Optional[str] = None
    kind: str = "error"

    def __post_init__(self) -> None:
        super().__init__(self.message)

    def to_dict(self) -> dict[str, Any]:
        return {
            "kind": self.kind,
            "message": self.message,
            "line": self.line,
            "column": self.column,
            "length": self.length,
            "hint": self.hint,
        }


@dataclass(eq=False)
class ChemSyntaxError(ChemError):
    """Raised when input violates lexical or grammatical rules."""
    kind: str = "syntax"


@dataclass(eq=False)
class ChemSemanticError(ChemError):
    """Raised when a syntactically valid AST violates static domain rules."""
    kind: str = "semantic"


@dataclass(eq=False)
class ChemBalanceError(ChemError):
    """Raised when a chemical equation cannot be uniquely balanced."""
    kind: str = "balance"
