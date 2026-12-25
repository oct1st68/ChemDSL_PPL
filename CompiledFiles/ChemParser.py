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
        buf.write("Y\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7\4\b")
        buf.write("\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\4\r\t\r\3\2\3\2")
        buf.write("\3\2\3\3\3\3\3\3\3\3\3\3\5\3#\n\3\3\4\3\4\3\4\3\5\3\5")
        buf.write("\3\5\3\6\3\6\3\6\3\7\3\7\3\7\3\b\3\b\5\b\63\n\b\3\t\3")
        buf.write("\t\3\t\3\t\3\n\3\n\3\n\7\n<\n\n\f\n\16\n?\13\n\3\13\5")
        buf.write("\13B\n\13\3\13\3\13\3\f\6\fG\n\f\r\f\16\fH\3\r\3\r\3\r")
        buf.write("\3\r\3\r\3\r\3\r\3\r\3\r\5\rT\n\r\3\r\5\rW\n\r\3\r\2\2")
        buf.write("\16\2\4\6\b\n\f\16\20\22\24\26\30\2\3\3\2\3\7\2W\2\32")
        buf.write("\3\2\2\2\4\"\3\2\2\2\6$\3\2\2\2\b\'\3\2\2\2\n*\3\2\2\2")
        buf.write("\f-\3\2\2\2\16\60\3\2\2\2\20\64\3\2\2\2\228\3\2\2\2\24")
        buf.write("A\3\2\2\2\26F\3\2\2\2\30S\3\2\2\2\32\33\5\4\3\2\33\34")
        buf.write("\7\2\2\3\34\3\3\2\2\2\35#\5\6\4\2\36#\5\b\5\2\37#\5\n")
        buf.write("\6\2 #\5\f\7\2!#\5\16\b\2\"\35\3\2\2\2\"\36\3\2\2\2\"")
        buf.write("\37\3\2\2\2\" \3\2\2\2\"!\3\2\2\2#\5\3\2\2\2$%\7\3\2\2")
        buf.write("%&\5\20\t\2&\7\3\2\2\2\'(\7\4\2\2()\5\20\t\2)\t\3\2\2")
        buf.write("\2*+\7\5\2\2+,\5\26\f\2,\13\3\2\2\2-.\7\6\2\2./\5\26\f")
        buf.write("\2/\r\3\2\2\2\60\62\7\7\2\2\61\63\t\2\2\2\62\61\3\2\2")
        buf.write("\2\62\63\3\2\2\2\63\17\3\2\2\2\64\65\5\22\n\2\65\66\7")
        buf.write("\b\2\2\66\67\5\22\n\2\67\21\3\2\2\28=\5\24\13\29:\7\t")
        buf.write("\2\2:<\5\24\13\2;9\3\2\2\2<?\3\2\2\2=;\3\2\2\2=>\3\2\2")
        buf.write("\2>\23\3\2\2\2?=\3\2\2\2@B\7\17\2\2A@\3\2\2\2AB\3\2\2")
        buf.write("\2BC\3\2\2\2CD\5\26\f\2D\25\3\2\2\2EG\5\30\r\2FE\3\2\2")
        buf.write("\2GH\3\2\2\2HF\3\2\2\2HI\3\2\2\2I\27\3\2\2\2JT\7\16\2")
        buf.write("\2KL\7\n\2\2LM\5\26\f\2MN\7\13\2\2NT\3\2\2\2OP\7\f\2\2")
        buf.write("PQ\5\26\f\2QR\7\r\2\2RT\3\2\2\2SJ\3\2\2\2SK\3\2\2\2SO")
        buf.write("\3\2\2\2TV\3\2\2\2UW\7\17\2\2VU\3\2\2\2VW\3\2\2\2W\31")
        buf.write("\3\2\2\2\t\"\62=AHSV")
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
    RULE_part = 11

    ruleNames =  [ "program", "statement", "balance", "check", "molarMass", 
                   "analyze", "helpStmt", "equation", "side", "term", "molecule", 
                   "part" ]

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
            self.state = 24
            self.statement()
            self.state = 25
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
            self.state = 32
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [ChemParser.BALANCE]:
                self.enterOuterAlt(localctx, 1)
                self.state = 27
                self.balance()
                pass
            elif token in [ChemParser.CHECK]:
                self.enterOuterAlt(localctx, 2)
                self.state = 28
                self.check()
                pass
            elif token in [ChemParser.MOLARMASS]:
                self.enterOuterAlt(localctx, 3)
                self.state = 29
                self.molarMass()
                pass
            elif token in [ChemParser.ANALYZE]:
                self.enterOuterAlt(localctx, 4)
                self.state = 30
                self.analyze()
                pass
            elif token in [ChemParser.HELP]:
                self.enterOuterAlt(localctx, 5)
                self.state = 31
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
            self.state = 34
            self.match(ChemParser.BALANCE)
            self.state = 35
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
            self.state = 37
            self.match(ChemParser.CHECK)
            self.state = 38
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
            self.state = 40
            self.match(ChemParser.MOLARMASS)
            self.state = 41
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
            self.state = 43
            self.match(ChemParser.ANALYZE)
            self.state = 44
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
            self.state = 46
            self.match(ChemParser.HELP)
            self.state = 48
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << ChemParser.BALANCE) | (1 << ChemParser.CHECK) | (1 << ChemParser.MOLARMASS) | (1 << ChemParser.ANALYZE) | (1 << ChemParser.HELP))) != 0):
                self.state = 47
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
            self.state = 50
            self.side()
            self.state = 51
            self.match(ChemParser.ARROW)
            self.state = 52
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
            self.state = 54
            self.term()
            self.state = 59
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==ChemParser.PLUS:
                self.state = 55
                self.match(ChemParser.PLUS)
                self.state = 56
                self.term()
                self.state = 61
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
            self.state = 63
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==ChemParser.NUMBER:
                self.state = 62
                self.match(ChemParser.NUMBER)


            self.state = 65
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
            self.state = 68 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 67
                self.part()
                self.state = 70 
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


    class PartContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ELEMENT(self):
            return self.getToken(ChemParser.ELEMENT, 0)

        def LPAREN(self):
            return self.getToken(ChemParser.LPAREN, 0)

        def molecule(self):
            return self.getTypedRuleContext(ChemParser.MoleculeContext,0)


        def RPAREN(self):
            return self.getToken(ChemParser.RPAREN, 0)

        def LBRACK(self):
            return self.getToken(ChemParser.LBRACK, 0)

        def RBRACK(self):
            return self.getToken(ChemParser.RBRACK, 0)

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
        self.enterRule(localctx, 22, self.RULE_part)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 81
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [ChemParser.ELEMENT]:
                self.state = 72
                self.match(ChemParser.ELEMENT)
                pass
            elif token in [ChemParser.LPAREN]:
                self.state = 73
                self.match(ChemParser.LPAREN)
                self.state = 74
                self.molecule()
                self.state = 75
                self.match(ChemParser.RPAREN)
                pass
            elif token in [ChemParser.LBRACK]:
                self.state = 77
                self.match(ChemParser.LBRACK)
                self.state = 78
                self.molecule()
                self.state = 79
                self.match(ChemParser.RBRACK)
                pass
            else:
                raise NoViableAltException(self)

            self.state = 84
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==ChemParser.NUMBER:
                self.state = 83
                self.match(ChemParser.NUMBER)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





