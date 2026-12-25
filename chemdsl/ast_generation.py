from __future__ import annotations

import os
import sys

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
from chemdsl.errors import ChemSemanticError, ChemSyntaxError  # noqa: E402
from chemdsl.periodic_table import is_element  # noqa: E402


def _tokens(node):
    if node.getChildCount() == 0:
        yield node.getSymbol()
    else:
        for child in node.getChildren():
            yield from _tokens(child)


def _reject_spaces(ctx: ChemParser.MoleculeContext) -> None:
    """Spaces are skipped by the lexer, so 'H2 O2' would read as H2O2."""
    previous = None
    for tok in _tokens(ctx):
        if previous is not None and tok.start != previous.stop + 1:
            raise ChemSyntaxError(
                message=f"Unexpected space inside formula '{ctx.getText()}'.",
                line=tok.line,
                column=tok.column + 1,
                length=len(tok.text),
                hint="Write a formula without spaces, or put '+' between two species.",
            )
        previous = tok


class AstBuilder(ChemVisitor):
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
        _reject_spaces(ctx)
        counts = self._collect_molecule_counts(ctx)
        sorted_counts = tuple(sorted(counts.items()))
        return Molecule(formula=ctx.getText(), counts=sorted_counts)

    def _collect_molecule_counts(
        self, ctx: ChemParser.MoleculeContext | ChemParser.GroupContext
    ) -> dict[str, int]:
        total: dict[str, int] = {}
        for part_ctx in ctx.getChildren():
            part_counts = self._collect_part_counts(part_ctx)
            for elem, cnt in part_counts.items():
                total[elem] = total.get(elem, 0) + cnt
        return total

    def _collect_part_counts(
        self, ctx: ChemParser.PartContext | ChemParser.BracketedContext
    ) -> dict[str, int]:
        multiplier = 1
        num_node = ctx.NUMBER()
        if num_node is not None:
            tok = num_node.getSymbol()
            # --- NEW: start ---
            if len(tok.text) > 1 and tok.text.startswith("0"):
                raise ChemSemanticError(
                    message=f"Subscript '{tok.text}' starts with a zero.",
                    line=tok.line,
                    column=tok.column + 1,
                    length=len(tok.text),
                    hint="Did you type the number 0 instead of the letter O?",
                )
            # --- NEW: end ---
            multiplier = int(tok.text)
            if multiplier < 1:
                raise ChemSemanticError(
                    message=f"Invalid subscript '{tok.text}': must be >= 1.",
                    line=tok.line,
                    column=tok.column + 1,
                    length=len(tok.text),
                    hint="Subscripts in chemical formulas must be positive integers >= 1.",
                )

        elem_node = ctx.ELEMENT() if isinstance(ctx, ChemParser.PartContext) else None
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

        inner_counts = self._collect_molecule_counts(ctx.group())
        return {elem: cnt * multiplier for elem, cnt in inner_counts.items()}

def build_ast(tree: ChemParser.ProgramContext) -> StatementNode:
    return AstBuilder().visit(tree)
