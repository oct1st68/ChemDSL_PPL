from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional, Union



@dataclass(frozen=True)
class Term:
    """Represents a stoichiometric coefficient paired with a Molecule"""

    coef: int
    molecule: Molecule


@dataclass(frozen=True)
class Molecule:
    """Represents a chemical species with its raw formula and sorted (element, count) pairs"""

    formula: str
    counts: tuple[tuple[str, int], ...]

    @property
    def elements(self) -> dict[str, int]:
        return dict(self.counts)


@dataclass(frozen=True)
class Equation:
    """Represents a chemical reaction with reactant and product terms"""

    reactants: tuple[Term, ...]
    products: tuple[Term, ...]


@dataclass(frozen=True)
class BalanceStmt:
    equation: Equation


@dataclass(frozen=True)
class CheckStmt:
    equation: Equation


@dataclass(frozen=True)
class MolarMassStmt:
    molecule: Molecule


@dataclass(frozen=True)
class AnalyzeStmt:
    molecule: Molecule


@dataclass(frozen=True)
class HelpStmt:
    topic: Optional[str] = None


StatementNode = Union[BalanceStmt, CheckStmt, MolarMassStmt, AnalyzeStmt, HelpStmt]
ASTNode = Union[Molecule, Term, Equation, StatementNode]


def to_plain(node: Any) -> Any:
    """Recursively convert an AST dataclass tree into JSON-serializable plain dicts/lists"""
    if isinstance(node, Molecule):
        return {
            "node": "Molecule",
            "formula": node.formula,
            "counts": dict(node.counts),
        }
    if isinstance(node, Term):
        return {
            "node": "Term",
            "coef": node.coef,
            "molecule": to_plain(node.molecule),
        }
    if isinstance(node, Equation):
        return {
            "node": "Equation",
            "reactants": [to_plain(t) for t in node.reactants],
            "products": [to_plain(t) for t in node.products],
        }
    if isinstance(node, BalanceStmt):
        return {
            "node": "BalanceStmt",
            "equation": to_plain(node.equation),
        }
    if isinstance(node, CheckStmt):
        return {
            "node": "CheckStmt",
            "equation": to_plain(node.equation),
        }
    if isinstance(node, MolarMassStmt):
        return {
            "node": "MolarMassStmt",
            "molecule": to_plain(node.molecule),
        }
    if isinstance(node, AnalyzeStmt):
        return {
            "node": "AnalyzeStmt",
            "molecule": to_plain(node.molecule),
        }
    if isinstance(node, HelpStmt):
        return {
            "node": "HelpStmt",
            "topic": node.topic,
        }
    if isinstance(node, (list, tuple)):
        return [to_plain(item) for item in node]
    return node