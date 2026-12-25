# Generated from Chem.g4 by ANTLR 4.9.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO


def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\3\20")
        buf.write("e\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7\4\b")
        buf.write("\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\4\r\t\r\4\16\t")
        buf.write("\16\4\17\t\17\3\2\3\2\3\2\3\3\3\3\3\3\3\3\3\3\5\3\'\n")
        buf.write("\3\3\4\3\4\3\4\3\5\3\5\3\5\3\6\3\6\3\6\3\7\3\7\3\7\3\b")
        buf.write("\3\b\5\b\67\n\b\3\t\3\t\3\t\3\t\3\n\3\n\3\n\7\n@\n\n\f")
        buf.write("\n\16\nC\13\n\3\13\5\13F\n\13\3\13\3\13\3\f\3\f\6\fL\n")
        buf.write("\f\r\f\16\fM\3\r\3\r\3\r\3\r\5\rT\n\r\3\16\6\16W\n\16")
        buf.write("\r\16\16\16X\3\17\3\17\3\17\3\17\3\17\5\17`\n\17\3\17")
        buf.write("\5\17c\n\17\3\17\2\2\20\2\4\6\b\n\f\16\20\22\24\26\30")
        buf.write("\32\34\2\3\3\2\3\7\2c\2\36\3\2\2\2\4&\3\2\2\2\6(\3\2\2")
        buf.write("\2\b+\3\2\2\2\n.\3\2\2\2\f\61\3\2\2\2\16\64\3\2\2\2\20")
        buf.write("8\3\2\2\2\22<\3\2\2\2\24E\3\2\2\2\26K\3\2\2\2\30O\3\2")
        buf.write("\2\2\32V\3\2\2\2\34_\3\2\2\2\36\37\5\4\3\2\37 \7\2\2\3")
        buf.write(" \3\3\2\2\2!\'\5\6\4\2\"\'\5\b\5\2#\'\5\n\6\2$\'\5\f\7")
        buf.write("\2%\'\5\16\b\2&!\3\2\2\2&\"\3\2\2\2&#\3\2\2\2&$\3\2\2")
        buf.write("\2&%\3\2\2\2\'\5\3\2\2\2()\7\3\2\2)*\5\20\t\2*\7\3\2\2")
        buf.write("\2+,\7\4\2\2,-\5\20\t\2-\t\3\2\2\2./\7\5\2\2/\60\5\26")
        buf.write("\f\2\60\13\3\2\2\2\61\62\7\6\2\2\62\63\5\26\f\2\63\r\3")
        buf.write("\2\2\2\64\66\7\7\2\2\65\67\t\2\2\2\66\65\3\2\2\2\66\67")
        buf.write("\3\2\2\2\67\17\3\2\2\289\5\22\n\29:\7\b\2\2:;\5\22\n\2")
        buf.write(";\21\3\2\2\2<A\5\24\13\2=>\7\t\2\2>@\5\24\13\2?=\3\2\2")
        buf.write("\2@C\3\2\2\2A?\3\2\2\2AB\3\2\2\2B\23\3\2\2\2CA\3\2\2\2")
        buf.write("DF\7\17\2\2ED\3\2\2\2EF\3\2\2\2FG\3\2\2\2GH\5\26\f\2H")
        buf.write("\25\3\2\2\2IL\5\34\17\2JL\5\30\r\2KI\3\2\2\2KJ\3\2\2\2")
        buf.write("LM\3\2\2\2MK\3\2\2\2MN\3\2\2\2N\27\3\2\2\2OP\7\f\2\2P")
        buf.write("Q\5\32\16\2QS\7\r\2\2RT\7\17\2\2SR\3\2\2\2ST\3\2\2\2T")
        buf.write("\31\3\2\2\2UW\5\34\17\2VU\3\2\2\2WX\3\2\2\2XV\3\2\2\2")
        buf.write("XY\3\2\2\2Y\33\3\2\2\2Z`\7\16\2\2[\\\7\n\2\2\\]\5\32\16")
        buf.write("\2]^\7\13\2\2^`\3\2\2\2_Z\3\2\2\2_[\3\2\2\2`b\3\2\2\2")
        buf.write("ac\7\17\2\2ba\3\2\2\2bc\3\2\2\2c\35\3\2\2\2\f&\66AEKM")
        buf.write("SX_b")
        return buf.getvalue()


class ChemParser ( Parser ):

    grammarFileName = "Chem.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'balance'", "'check'", "'molar_mass'", 
                     "'analyze'", "'help'", "<INVALID>", "'+'", "'('", "')'", 
                     "'['", "']'" ]

    symbolicNames = [ "<INVALID>", "BALANCE", "CHECK", "MOLARMASS", "ANALYZE", 
                      "HELP", "ARROW", "PLUS", "LPAREN", "RPAREN", "LBRACK", 
                      "RBRACK", "ELEMENT", "NUMBER", "WS" ]

    RULE_program = 0
    RULE_statement = 1
    RULE_balance = 2
    RULE_check = 3
    RULE_molarMass = 4
    RULE_analyze = 5
    RULE_helpStmt = 6
    RULE_equation = 7
    RULE_side = 8
    RULE_term = 9
    RULE_molecule = 10
    RULE_bracketed = 11
    RULE_group = 12
    RULE_part = 13

    ruleNames =  [ "program", "statement", "balance", "check", "molarMass", 
                   "analyze", "helpStmt", "equation", "side", "term", "molecule", 
                   "bracketed", "group", "part" ]

    EOF = Token.EOF
    BALANCE=1
    CHECK=2
    MOLARMASS=3
    ANALYZE=4
    HELP=5
    ARROW=6
    PLUS=7
    LPAREN=8
    RPAREN=9
    LBRACK=10
    RBRACK=11
    ELEMENT=12
    NUMBER=13
    WS=14

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def statement(self):
            return self.getTypedRuleContext(ChemParser.StatementContext,0)


        def EOF(self):
            return self.getToken(ChemParser.EOF, 0)

        def getRuleIndex(self):
            return ChemParser.RULE_program

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = ChemParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 28
            self.statement()
            self.state = 29
            self.match(ChemParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def balance(self):
            return self.getTypedRuleContext(ChemParser.BalanceContext,0)


        def check(self):
            return self.getTypedRuleContext(ChemParser.CheckContext,0)


        def molarMass(self):
            return self.getTypedRuleContext(ChemParser.MolarMassContext,0)


        def analyze(self):
            return self.getTypedRuleContext(ChemParser.AnalyzeContext,0)


        def helpStmt(self):
            return self.getTypedRuleContext(ChemParser.HelpStmtContext,0)


        def getRuleIndex(self):
            return ChemParser.RULE_statement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = ChemParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_statement)
        try:
            self.state = 36
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [ChemParser.BALANCE]:
                self.enterOuterAlt(localctx, 1)
                self.state = 31
                self.balance()
                pass
            elif token in [ChemParser.CHECK]:
                self.enterOuterAlt(localctx, 2)
                self.state = 32
                self.check()
                pass
            elif token in [ChemParser.MOLARMASS]:
                self.enterOuterAlt(localctx, 3)
                self.state = 33
                self.molarMass()
                pass
            elif token in [ChemParser.ANALYZE]:
                self.enterOuterAlt(localctx, 4)
                self.state = 34
                self.analyze()
                pass
            elif token in [ChemParser.HELP]:
                self.enterOuterAlt(localctx, 5)
                self.state = 35
                self.helpStmt()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BalanceContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def BALANCE(self):
            return self.getToken(ChemParser.BALANCE, 0)

        def equation(self):
            return self.getTypedRuleContext(ChemParser.EquationContext,0)


        def getRuleIndex(self):
            return ChemParser.RULE_balance

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBalance" ):
                return visitor.visitBalance(self)
            else:
                return visitor.visitChildren(self)




    def balance(self):

        localctx = ChemParser.BalanceContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_balance)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 38
            self.match(ChemParser.BALANCE)
            self.state = 39
            self.equation()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CheckContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CHECK(self):
            return self.getToken(ChemParser.CHECK, 0)

        def equation(self):
            return self.getTypedRuleContext(ChemParser.EquationContext,0)


        def getRuleIndex(self):
            return ChemParser.RULE_check

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCheck" ):
                return visitor.visitCheck(self)
            else:
                return visitor.visitChildren(self)




    def check(self):

        localctx = ChemParser.CheckContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_check)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 41
            self.match(ChemParser.CHECK)
            self.state = 42
            self.equation()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MolarMassContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MOLARMASS(self):
            return self.getToken(ChemParser.MOLARMASS, 0)

        def molecule(self):
            return self.getTypedRuleContext(ChemParser.MoleculeContext,0)


        def getRuleIndex(self):
            return ChemParser.RULE_molarMass

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMolarMass" ):
                return visitor.visitMolarMass(self)
            else:
                return visitor.visitChildren(self)




    def molarMass(self):

        localctx = ChemParser.MolarMassContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_molarMass)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 44
            self.match(ChemParser.MOLARMASS)
            self.state = 45
            self.molecule()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AnalyzeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ANALYZE(self):
            return self.getToken(ChemParser.ANALYZE, 0)

        def molecule(self):
            return self.getTypedRuleContext(ChemParser.MoleculeContext,0)


        def getRuleIndex(self):
            return ChemParser.RULE_analyze

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAnalyze" ):
                return visitor.visitAnalyze(self)
            else:
                return visitor.visitChildren(self)




    def analyze(self):

        localctx = ChemParser.AnalyzeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_analyze)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 47
            self.match(ChemParser.ANALYZE)
            self.state = 48
            self.molecule()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class HelpStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def HELP(self, i:int=None):
            if i is None:
                return self.getTokens(ChemParser.HELP)
            else:
                return self.getToken(ChemParser.HELP, i)

        def BALANCE(self):
            return self.getToken(ChemParser.BALANCE, 0)

        def CHECK(self):
            return self.getToken(ChemParser.CHECK, 0)

        def MOLARMASS(self):
            return self.getToken(ChemParser.MOLARMASS, 0)

        def ANALYZE(self):
            return self.getToken(ChemParser.ANALYZE, 0)

        def getRuleIndex(self):
            return ChemParser.RULE_helpStmt

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitHelpStmt" ):
                return visitor.visitHelpStmt(self)
            else:
                return visitor.visitChildren(self)




    def helpStmt(self):

        localctx = ChemParser.HelpStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_helpStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 50
            self.match(ChemParser.HELP)
            self.state = 52
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << ChemParser.BALANCE) | (1 << ChemParser.CHECK) | (1 << ChemParser.MOLARMASS) | (1 << ChemParser.ANALYZE) | (1 << ChemParser.HELP))) != 0):
                self.state = 51
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << ChemParser.BALANCE) | (1 << ChemParser.CHECK) | (1 << ChemParser.MOLARMASS) | (1 << ChemParser.ANALYZE) | (1 << ChemParser.HELP))) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EquationContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def side(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ChemParser.SideContext)
            else:
                return self.getTypedRuleContext(ChemParser.SideContext,i)


        def ARROW(self):
            return self.getToken(ChemParser.ARROW, 0)

        def getRuleIndex(self):
            return ChemParser.RULE_equation

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEquation" ):
                return visitor.visitEquation(self)
            else:
                return visitor.visitChildren(self)




    def equation(self):

        localctx = ChemParser.EquationContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_equation)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 54
            self.side()
            self.state = 55
            self.match(ChemParser.ARROW)
            self.state = 56
            self.side()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SideContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def term(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ChemParser.TermContext)
            else:
                return self.getTypedRuleContext(ChemParser.TermContext,i)


        def PLUS(self, i:int=None):
            if i is None:
                return self.getTokens(ChemParser.PLUS)
            else:
                return self.getToken(ChemParser.PLUS, i)

        def getRuleIndex(self):
            return ChemParser.RULE_side

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSide" ):
                return visitor.visitSide(self)
            else:
                return visitor.visitChildren(self)




    def side(self):

        localctx = ChemParser.SideContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_side)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 58
            self.term()
            self.state = 63
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==ChemParser.PLUS:
                self.state = 59
                self.match(ChemParser.PLUS)
                self.state = 60
                self.term()
                self.state = 65
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TermContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def molecule(self):
            return self.getTypedRuleContext(ChemParser.MoleculeContext,0)


        def NUMBER(self):
            return self.getToken(ChemParser.NUMBER, 0)

        def getRuleIndex(self):
            return ChemParser.RULE_term

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTerm" ):
                return visitor.visitTerm(self)
            else:
                return visitor.visitChildren(self)




    def term(self):

        localctx = ChemParser.TermContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_term)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 67
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==ChemParser.NUMBER:
                self.state = 66
                self.match(ChemParser.NUMBER)


            self.state = 69
            self.molecule()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MoleculeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def part(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ChemParser.PartContext)
            else:
                return self.getTypedRuleContext(ChemParser.PartContext,i)


        def bracketed(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ChemParser.BracketedContext)
            else:
                return self.getTypedRuleContext(ChemParser.BracketedContext,i)


        def getRuleIndex(self):
            return ChemParser.RULE_molecule

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMolecule" ):
                return visitor.visitMolecule(self)
            else:
                return visitor.visitChildren(self)




    def molecule(self):

        localctx = ChemParser.MoleculeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_molecule)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 73 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 73
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [ChemParser.LPAREN, ChemParser.ELEMENT]:
                    self.state = 71
                    self.part()
                    pass
                elif token in [ChemParser.LBRACK]:
                    self.state = 72
                    self.bracketed()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 75 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << ChemParser.LPAREN) | (1 << ChemParser.LBRACK) | (1 << ChemParser.ELEMENT))) != 0)):
                    break

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BracketedContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LBRACK(self):
            return self.getToken(ChemParser.LBRACK, 0)

        def group(self):
            return self.getTypedRuleContext(ChemParser.GroupContext,0)


        def RBRACK(self):
            return self.getToken(ChemParser.RBRACK, 0)

        def NUMBER(self):
            return self.getToken(ChemParser.NUMBER, 0)

        def getRuleIndex(self):
            return ChemParser.RULE_bracketed

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBracketed" ):
                return visitor.visitBracketed(self)
            else:
                return visitor.visitChildren(self)




    def bracketed(self):

        localctx = ChemParser.BracketedContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_bracketed)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 77
            self.match(ChemParser.LBRACK)
            self.state = 78
            self.group()
            self.state = 79
            self.match(ChemParser.RBRACK)
            self.state = 81
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==ChemParser.NUMBER:
                self.state = 80
                self.match(ChemParser.NUMBER)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class GroupContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def part(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ChemParser.PartContext)
            else:
                return self.getTypedRuleContext(ChemParser.PartContext,i)


        def getRuleIndex(self):
            return ChemParser.RULE_group

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitGroup" ):
                return visitor.visitGroup(self)
            else:
                return visitor.visitChildren(self)




    def group(self):

        localctx = ChemParser.GroupContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_group)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 84 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 83
                self.part()
                self.state = 86 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==ChemParser.LPAREN or _la==ChemParser.ELEMENT):
                    break

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PartContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ELEMENT(self):
            return self.getToken(ChemParser.ELEMENT, 0)

        def LPAREN(self):
            return self.getToken(ChemParser.LPAREN, 0)

        def group(self):
            return self.getTypedRuleContext(ChemParser.GroupContext,0)


        def RPAREN(self):
            return self.getToken(ChemParser.RPAREN, 0)

        def NUMBER(self):
            return self.getToken(ChemParser.NUMBER, 0)

        def getRuleIndex(self):
            return ChemParser.RULE_part

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPart" ):
                return visitor.visitPart(self)
            else:
                return visitor.visitChildren(self)




    def part(self):

        localctx = ChemParser.PartContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_part)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 93
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [ChemParser.ELEMENT]:
                self.state = 88
                self.match(ChemParser.ELEMENT)
                pass
            elif token in [ChemParser.LPAREN]:
                self.state = 89
                self.match(ChemParser.LPAREN)
                self.state = 90
                self.group()
                self.state = 91
                self.match(ChemParser.RPAREN)
                pass
            else:
                raise NoViableAltException(self)

            self.state = 96
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==ChemParser.NUMBER:
                self.state = 95
                self.match(ChemParser.NUMBER)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





