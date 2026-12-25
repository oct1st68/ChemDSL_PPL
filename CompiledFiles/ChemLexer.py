# Generated from Chem.g4 by ANTLR 4.9.2
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO



def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\2\20")
        buf.write("d\b\1\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7")
        buf.write("\4\b\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\4\r\t\r\4\16")
        buf.write("\t\16\4\17\t\17\3\2\3\2\3\2\3\2\3\2\3\2\3\2\3\2\3\3\3")
        buf.write("\3\3\3\3\3\3\3\3\3\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4")
        buf.write("\3\4\3\4\3\5\3\5\3\5\3\5\3\5\3\5\3\5\3\5\3\6\3\6\3\6\3")
        buf.write("\6\3\6\3\7\3\7\3\7\5\7I\n\7\3\b\3\b\3\t\3\t\3\n\3\n\3")
        buf.write("\13\3\13\3\f\3\f\3\r\3\r\5\rW\n\r\3\16\6\16Z\n\16\r\16")
        buf.write("\16\16[\3\17\6\17_\n\17\r\17\16\17`\3\17\3\17\2\2\20\3")
        buf.write("\3\5\4\7\5\t\6\13\7\r\b\17\t\21\n\23\13\25\f\27\r\31\16")
        buf.write("\33\17\35\20\3\2\6\3\2C\\\3\2c|\3\2\62;\5\2\13\f\17\17")
        buf.write("\"\"\2g\2\3\3\2\2\2\2\5\3\2\2\2\2\7\3\2\2\2\2\t\3\2\2")
        buf.write("\2\2\13\3\2\2\2\2\r\3\2\2\2\2\17\3\2\2\2\2\21\3\2\2\2")
        buf.write("\2\23\3\2\2\2\2\25\3\2\2\2\2\27\3\2\2\2\2\31\3\2\2\2\2")
        buf.write("\33\3\2\2\2\2\35\3\2\2\2\3\37\3\2\2\2\5\'\3\2\2\2\7-\3")
        buf.write("\2\2\2\t8\3\2\2\2\13@\3\2\2\2\rH\3\2\2\2\17J\3\2\2\2\21")
        buf.write("L\3\2\2\2\23N\3\2\2\2\25P\3\2\2\2\27R\3\2\2\2\31T\3\2")
        buf.write("\2\2\33Y\3\2\2\2\35^\3\2\2\2\37 \7d\2\2 !\7c\2\2!\"\7")
        buf.write("n\2\2\"#\7c\2\2#$\7p\2\2$%\7e\2\2%&\7g\2\2&\4\3\2\2\2")
        buf.write("\'(\7e\2\2()\7j\2\2)*\7g\2\2*+\7e\2\2+,\7m\2\2,\6\3\2")
        buf.write("\2\2-.\7o\2\2./\7q\2\2/\60\7n\2\2\60\61\7c\2\2\61\62\7")
        buf.write("t\2\2\62\63\7a\2\2\63\64\7o\2\2\64\65\7c\2\2\65\66\7u")
        buf.write("\2\2\66\67\7u\2\2\67\b\3\2\2\289\7c\2\29:\7p\2\2:;\7c")
        buf.write("\2\2;<\7n\2\2<=\7{\2\2=>\7|\2\2>?\7g\2\2?\n\3\2\2\2@A")
        buf.write("\7j\2\2AB\7g\2\2BC\7n\2\2CD\7r\2\2D\f\3\2\2\2EF\7/\2\2")
        buf.write("FI\7@\2\2GI\7?\2\2HE\3\2\2\2HG\3\2\2\2I\16\3\2\2\2JK\7")
        buf.write("-\2\2K\20\3\2\2\2LM\7*\2\2M\22\3\2\2\2NO\7+\2\2O\24\3")
        buf.write("\2\2\2PQ\7]\2\2Q\26\3\2\2\2RS\7_\2\2S\30\3\2\2\2TV\t\2")
        buf.write("\2\2UW\t\3\2\2VU\3\2\2\2VW\3\2\2\2W\32\3\2\2\2XZ\t\4\2")
        buf.write("\2YX\3\2\2\2Z[\3\2\2\2[Y\3\2\2\2[\\\3\2\2\2\\\34\3\2\2")
        buf.write("\2]_\t\5\2\2^]\3\2\2\2_`\3\2\2\2`^\3\2\2\2`a\3\2\2\2a")
        buf.write("b\3\2\2\2bc\b\17\2\2c\36\3\2\2\2\7\2HV[`\3\b\2\2")
        return buf.getvalue()


class ChemLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    BALANCE = 1
    CHECK = 2
    MOLARMASS = 3
    ANALYZE = 4
    HELP = 5
    ARROW = 6
    PLUS = 7
    LPAREN = 8
    RPAREN = 9
    LBRACK = 10
    RBRACK = 11
    ELEMENT = 12
    NUMBER = 13
    WS = 14

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'balance'", "'check'", "'molar_mass'", "'analyze'", "'help'", 
            "'+'", "'('", "')'", "'['", "']'" ]

    symbolicNames = [ "<INVALID>",
            "BALANCE", "CHECK", "MOLARMASS", "ANALYZE", "HELP", "ARROW", 
            "PLUS", "LPAREN", "RPAREN", "LBRACK", "RBRACK", "ELEMENT", "NUMBER", 
            "WS" ]

    ruleNames = [ "BALANCE", "CHECK", "MOLARMASS", "ANALYZE", "HELP", "ARROW", 
                  "PLUS", "LPAREN", "RPAREN", "LBRACK", "RBRACK", "ELEMENT", 
                  "NUMBER", "WS" ]

    grammarFileName = "Chem.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


