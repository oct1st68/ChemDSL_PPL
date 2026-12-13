from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from .ast_nodes import AnalyzeStmt, BalanceStmt, CheckStmt, HelpStmt, MolarMassStmt
from .balancer import balance_equation, imbalance, side_totals
from .errors import ChemBalanceError, ChemSemanticError
from .periodic_table import atomic_mass

try:  
    from .compounds import lookup_compound
except ImportError: 
    def lookup_compound(atoms):  
        return None



# Small helpers shared by the Ops
def atoms_of(molecule: Any) -> dict[str, int]:
    """{element: count} for a Molecule whose
      .atoms is a dict or ((el, n), ...)."""
    atoms = getattr(molecule, "atoms", molecule)
    if isinstance(atoms, Mapping):
        return {str(el): int(n) for el, n in atoms.items()}
    return {str(el): int(n) for el, n in atoms}


def formula_of(molecule: Any) -> str:
    """The formula as the user typed it if the
      node kept it, else rebuilt from atoms."""
    for attr in ("text", "formula", "raw", "source"):
        value = getattr(molecule, attr, None)
        if isinstance(value, str) and value:
            return value
    return "".join(f"{el}{n if n != 1 else ''}" for el, n in atoms_of(molecule).items())


def name_of(molecule: Any) -> str | None:
    """Common name from the compound table
      (water, sulfuric acid, ...) or None."""
    try:
        return lookup_compound(atoms_of(molecule))
    except Exception:
        return None


def term_text(coef: int, molecule: Any) -> str:
    return formula_of(molecule) if coef == 1 else f"{coef} {formula_of(molecule)}"


def equation_text(reactants, products, r_coefs, p_coefs) -> str:
    left = " + ".join(term_text(k, t.molecule) for k, t in zip(r_coefs, reactants))
    right = " + ".join(term_text(k, t.molecule) for k, t in zip(p_coefs, products))
    return f"{left} -> {right}"


def molar_mass_of(molecule: Any) -> tuple[float, list[dict[str, Any]]]:
    """Total g/mol and a per-element breakdown,
      in the order the atoms appear."""
    breakdown = []
    total = 0.0
    for el, n in atoms_of(molecule).items():
        try:
            mass = atomic_mass(el)
        except (KeyError, ValueError) as exc:
            raise ChemSemanticError(f"No atomic mass for '{el}'", hint="Check the element symbol.") from exc
        subtotal = n * mass
        total += subtotal
        breakdown.append({"element": el, "count": n, "atomic_mass": mass, "subtotal": subtotal})
    return total, breakdown



class Op:
    command = ""

    def __init__(self, stmt: Any):
        self.stmt = stmt
        self.result: dict[str, Any] = {}
        self.warnings: list[str] = []

    def action(self) -> "Op":
        raise NotImplementedError

    def to_dict(self) -> dict[str, Any]:
        return {"command": self.command, **self.result, "warnings": list(self.warnings)}



# balance
class BalanceOp(Op):
    command = "balance"

    def action(self) -> "BalanceOp":
        eq = self.stmt.equation
        typed = [t for t in (*eq.reactants, *eq.products) if t.coef != 1]
        if typed:
            listed = ", ".join(term_text(t.coef, t.molecule) for t in typed)
            self.warnings.append(f"Input coefficients were ignored ({listed}); balance computes its own.")

        res = balance_equation(eq)
        self.result = {
            "equation": equation_text(eq.reactants, eq.products, res.reactant_coefs, res.product_coefs),
            "reactants": [{"formula": formula_of(t.molecule), "coef": k}
                          for t, k in zip(eq.reactants, res.reactant_coefs)],
            "products": [{"formula": formula_of(t.molecule), "coef": k}
                         for t, k in zip(eq.products, res.product_coefs)],
            "solver": res.to_dict(),   
        }
        return self


# check
class CheckOp(Op):
    command = "check"

    def action(self) -> "CheckOp":
        eq = self.stmt.equation
        r_coefs = [t.coef for t in eq.reactants]
        p_coefs = [t.coef for t in eq.products]
        diff = imbalance(eq.reactants, eq.products, r_coefs, p_coefs)

        self.result = {
            "equation": equation_text(eq.reactants, eq.products, r_coefs, p_coefs),
            "balanced": not diff,
            "imbalance": diff,                      
            "left_totals": side_totals(eq.reactants, r_coefs),
            "right_totals": side_totals(eq.products, p_coefs),
            "suggestion": None,                    
            "lowest_terms": None,
        }

        try:
            res = balance_equation(eq)
        except ChemBalanceError as exc:
            if diff:
                self.warnings.append(f"No balanced form exists: {exc.message}")
            return self

        best = list(res.reactant_coefs) + list(res.product_coefs)
        if diff:
            self.result["suggestion"] = equation_text(eq.reactants, eq.products,
                                                      res.reactant_coefs, res.product_coefs)
        else:
            self.result["lowest_terms"] = (r_coefs + p_coefs) == best
            if not self.result["lowest_terms"]:
                self.result["suggestion"] = equation_text(eq.reactants, eq.products,
                                                          res.reactant_coefs, res.product_coefs)
                self.warnings.append("Balanced, but the coefficients can be reduced.")
        return self



# molar_mass
class MolarMassOp(Op):
    command = "molar_mass"

    def action(self) -> "MolarMassOp":
        mol = self.stmt.molecule
        total, breakdown = molar_mass_of(mol)
        self.result = {
            "formula": formula_of(mol),
            "name": name_of(mol),
            "molar_mass": total,
            "unit": "g/mol",
            "breakdown": breakdown,
        }
        return self



# analyze
class AnalyzeOp(Op):
    command = "analyze"

    def action(self) -> "AnalyzeOp":
        mol = self.stmt.molecule
        total, breakdown = molar_mass_of(mol)
        elements = [
            {"element": b["element"], "count": b["count"], "mass": b["subtotal"],
             "percent": 100.0 * b["subtotal"] / total if total else 0.0}
            for b in breakdown
        ]
        self.result = {
            "formula": formula_of(mol),
            "name": name_of(mol),
            "molar_mass": total,
            "unit": "g/mol",
            "total_atoms": sum(e["count"] for e in elements),
            "elements": elements,
        }
        return self



# help
HELP_TOPICS: dict[str, dict[str, Any]] = {
    "balance": {
        "syntax": "balance <reactants> -> <products>",
        "description": "Finds the smallest whole-number coefficients that conserve every atom. "
                       "Coefficients you type are ignored. '=' works instead of '->'.",
        "examples": ["balance H2 + O2 -> H2O", "balance Fe + O2 -> Fe2O3",
                     "balance Al2(SO4)3 + Ca(OH)2 -> Al(OH)3 + CaSO4"],
    },
    "check": {
        "syntax": "check <coef> <reactant> + ... -> <coef> <product> + ...",
        "description": "Tells you whether your coefficients conserve every atom, "
                       "which elements are off and by how much, and suggests the balanced form.",
        "examples": ["check 2H2 + O2 -> 2H2O", "check H2 + O2 -> H2O"],
    },
    "molar_mass": {
        "syntax": "molar_mass <formula>",
        "description": "Molar mass in g/mol, with brackets expanded and a per-element breakdown.",
        "examples": ["molar_mass H2O", "molar_mass Ca(OH)2", "molar_mass K4(Fe(CN)6)"],
    },
    "analyze": {
        "syntax": "analyze <formula>",
        "description": "Atom count and mass percentage of each element.",
        "examples": ["analyze H2SO4", "analyze C6H12O6"],
    },
    "help": {
        "syntax": "help [command]",
        "description": "Lists the commands, or shows the syntax and examples of one command.",
        "examples": ["help", "help balance"],
    },
}


class HelpOp(Op):
    command = "help"
    def action(self) -> "HelpOp":
        topic = getattr(self.stmt, "topic", None)
        if topic:
            self.result = {"topic": topic, **HELP_TOPICS[topic]}
        else:
            self.result = {
                "topic": None,
                "commands": [{"name": name, "syntax": info["syntax"]} for name, info in HELP_TOPICS.items()],
            }
        return self



# Dispatch
OPS: dict[type, type[Op]] = {
    BalanceStmt: BalanceOp,
    CheckStmt: CheckOp,
    MolarMassStmt: MolarMassOp,
    AnalyzeStmt: AnalyzeOp,
    HelpStmt: HelpOp,
}


def op_for(stmt: Any) -> Op:
    """Return the Op instance for a statement node."""
    try:
        return OPS[type(stmt)](stmt)
    except KeyError:
        raise TypeError(f"No Op for statement type {type(stmt).__name__}") from None