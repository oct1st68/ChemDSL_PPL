from __future__ import annotations

import os
import sys

# Ensure CompiledFiles/ is importable regardless of working directory
_ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_COMPILED_DIR = os.path.join(_ROOT_DIR, "CompiledFiles")
if _COMPILED_DIR not in sys.path:
    sys.path.insert(0, _COMPILED_DIR)

from ChemParser import ChemParser  # type: ignore  # noqa: E402
from ChemVisitor import ChemVisitor  # type: ignore  # noqa: E402

from chemdsl.ast_nodes import (  # noqa: E402
    AnalyzeStmt,
    BalanceStmt,
    CheckStmt,
    Equation,
    HelpStmt,
    MolarMassStmt,
    Molecule,
    StatementNode,
    Term, 
)
from chemdsl.errors import ChemSemanticError  # noqa: E402
from chemdsl.periodic_table import is_element  # noqa: E402


class AstBuilder(ChemVisitor):
    """Transforms an ANTLR4 ChemParser parse tree into an immutable ChemDSL AST"""

    def visitProgram(self, ctx: ChemParser.ProgramContext) -> StatementNode:
        return self.visit(ctx.statement())

    def visitStatement(self, ctx: ChemParser.StatementContext) -> StatementNode:
        if ctx.balance() is not None:
            return self.visit(ctx.balance())
        if ctx.check() is not None:
            return self.visit(ctx.check())
        if ctx.molarMass() is not None:
            return self.visit(ctx.molarMass())
        if ctx.analyze() is not None:
            return self.visit(ctx.analyze())
        return self.visit(ctx.helpStmt())

    def visitBalance(self, ctx: ChemParser.BalanceContext) -> BalanceStmt:
        return BalanceStmt(equation=self.visit(ctx.equation()))

    def visitCheck(self, ctx: ChemParser.CheckContext) -> CheckStmt:
        return CheckStmt(equation=self.visit(ctx.equation()))

    def visitMolarMass(self, ctx: ChemParser.MolarMassContext) -> MolarMassStmt:
        return MolarMassStmt(molecule=self.visit(ctx.molecule()))

    def visitAnalyze(self, ctx: ChemParser.AnalyzeContext) -> AnalyzeStmt:
        return AnalyzeStmt(molecule=self.visit(ctx.molecule()))

    def visitHelpStmt(self, ctx: ChemParser.HelpStmtContext) -> HelpStmt:
        topic: str | None = None
        if ctx.BALANCE() is not None:
            topic = "balance"
        elif ctx.CHECK() is not None:
            topic = "check"
        elif ctx.MOLARMASS() is not None:
            topic = "molar_mass"
        elif ctx.ANALYZE() is not None:
            topic = "analyze"
        elif len(ctx.HELP()) > 1:
            topic = "help"
        return HelpStmt(topic=topic)

    def visitEquation(self, ctx: ChemParser.EquationContext) -> Equation:
        reactants = self.visit(ctx.side(0))
        products = self.visit(ctx.side(1))
        return Equation(reactants=reactants, products=products)

    def visitSide(self, ctx: ChemParser.SideContext) -> tuple[Term, ...]:
        return tuple(self.visit(t) for t in ctx.term())

    def visitTerm(self, ctx: ChemParser.TermContext) -> Term:
        coef = 1
        num_node = ctx.NUMBER()
        if num_node is not None:
            tok = num_node.getSymbol()
            coef = int(tok.text)
            if coef < 1:
                raise ChemSemanticError(
                    message=f"Invalid stoichiometric coefficient '{tok.text}': must be >= 1.",
                    line=tok.line,
                    column=tok.column + 1,
                    length=len(tok.text),
                    hint="Use a positive integer coefficient or omit it (defaults to 1).",
                )
        molecule = self.visit(ctx.molecule())
        return Term(coef=coef, molecule=molecule)

    def visitMolecule(self, ctx: ChemParser.MoleculeContext) -> Molecule:
        counts = self._collect_molecule_counts(ctx)
        sorted_counts = tuple(sorted(counts.items()))
        return Molecule(formula=ctx.getText(), counts=sorted_counts)

    def _collect_molecule_counts(self, ctx: ChemParser.MoleculeContext) -> dict[str, int]:
        total: dict[str, int] = {}
        for part_ctx in ctx.part():
            part_counts = self._collect_part_counts(part_ctx)
            for elem, cnt in part_counts.items():
                total[elem] = total.get(elem, 0) + cnt
        return total

    def _collect_part_counts(self, ctx: ChemParser.PartContext) -> dict[str, int]:
        multiplier = 1
        num_node = ctx.NUMBER()
        if num_node is not None:
            tok = num_node.getSymbol()
            multiplier = int(tok.text)
            if multiplier < 1:
                raise ChemSemanticError(
                    message=f"Invalid subscript '{tok.text}': must be >= 1.",
                    line=tok.line,
                    column=tok.column + 1,
                    length=len(tok.text),
                    hint="Subscripts in chemical formulas must be positive integers >= 1.",
                )

        elem_node = ctx.ELEMENT()
        if elem_node is not None:
            tok = elem_node.getSymbol()
            symbol = tok.text
            if not is_element(symbol):
                raise ChemSemanticError(
                    message=f"Unknown chemical element '{symbol}'.",
                    line=tok.line,
                    column=tok.column + 1,
                    length=len(tok.text),
                    hint=f"'{symbol}' is not a valid symbol in the 118-element periodic table.",
                )
            return {symbol: multiplier}

        # Parenthesized group: LPAREN molecule RPAREN NUMBER?
        inner_counts = self._collect_molecule_counts(ctx.molecule())
        return {elem: cnt * multiplier for elem, cnt in inner_counts.items()}


def build_ast(tree: ChemParser.ProgramContext) -> StatementNode:
    """Convenience helper to convert a ProgramContext into an AST StatementNode"""
    return AstBuilder().visit(tree)