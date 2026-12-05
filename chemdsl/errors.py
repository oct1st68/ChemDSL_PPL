from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Optional

@dataclass
class ChemError(Exception):
    """Base exception for all ChemDSL lexical, syntax, semantic, and runtime errors"""
    message: str;
    line: int = 1;
    collumn: int = 1;
    length: int = 1;
    hint: Optional[str] = None
    kind: str = "ChemError"

    def __post_init__(self) -> None:
        super().__init__(self.message)
    def to_dict(self) -> dict[str,Any]:
        return{
            "kind" :self.kind,
            "message": self.message,
            "line": self.line,
            "column": self.collumn,
            "length": self.length,
            "hint":  self.hint,
        } 
class ChemSyntaxError(ChemError):
    """Raised when input violates lexical or grammatical rules"""

    def __init__(
            self,
            message: str,
            line: int = 1,
            column: int = 1,
            length: int = 1,
            hint: Optional[str] = None,
    ) -> None:
        super().__init__(
            message=message,
            line=line,
            column=column,
            length=length,
            hint=hint,
            kind="ChemSyntaxError",
        )
class ChemSemanticError(ChemError):
    """Raised when a syntactically valid AST violates static domain rules."""

    def __init__(
        self,
        message: str,
        line: int = 1,
        column: int = 1,
        length: int = 1,
        hint: Optional[str] = None,
    ) -> None:
        super().__init__(
            message=message,
            line=line,
            column=column,
            length=length,
            hint=hint,
            kind="ChemSemanticError",
        )
class ChemBalanceError(ChemError):
    """Raised when a chemical equation cannot be uniquely balanced."""

    def __init__(
        self,
        message: str,
        line: int = 1,
        column: int = 1,
        length: int = 1,
        hint: Optional[str] = None,
    ) -> None:
        super().__init__(
            message=message,
            line=line,
            column=column,
            length=length,
            hint=hint,
            kind="ChemBalanceError",
        )
    