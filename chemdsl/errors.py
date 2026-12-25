from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass(eq=False)
class ChemError(Exception):
    message: str
    line: Optional[int] = None      # 1-based; None = no position
    column: Optional[int] = None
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
    kind: str = "syntax"


@dataclass(eq=False)
class ChemSemanticError(ChemError):
    kind: str = "semantic"


@dataclass(eq=False)
class ChemBalanceError(ChemError):
    kind: str = "balance"
