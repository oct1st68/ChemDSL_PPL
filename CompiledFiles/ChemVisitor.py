# Generated from Chem.g4 by ANTLR 4.9.2
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .ChemParser import ChemParser
else:
    from ChemParser import ChemParser

# This class defines a complete generic visitor for a parse tree produced by ChemParser.

class ChemVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by ChemParser#program.
    def visitProgram(self, ctx:ChemParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChemParser#statement.
    def visitStatement(self, ctx:ChemParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChemParser#balance.
    def visitBalance(self, ctx:ChemParser.BalanceContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChemParser#check.
    def visitCheck(self, ctx:ChemParser.CheckContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChemParser#molarMass.
    def visitMolarMass(self, ctx:ChemParser.MolarMassContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChemParser#analyze.
    def visitAnalyze(self, ctx:ChemParser.AnalyzeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChemParser#helpStmt.
    def visitHelpStmt(self, ctx:ChemParser.HelpStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChemParser#equation.
    def visitEquation(self, ctx:ChemParser.EquationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChemParser#side.
    def visitSide(self, ctx:ChemParser.SideContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChemParser#term.
    def visitTerm(self, ctx:ChemParser.TermContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChemParser#molecule.
    def visitMolecule(self, ctx:ChemParser.MoleculeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChemParser#bracketed.
    def visitBracketed(self, ctx:ChemParser.BracketedContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChemParser#group.
    def visitGroup(self, ctx:ChemParser.GroupContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChemParser#part.
    def visitPart(self, ctx:ChemParser.PartContext):
        return self.visitChildren(ctx)



del ChemParser