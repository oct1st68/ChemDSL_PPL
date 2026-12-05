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
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\2\16")
        buf.write("\\\b\1\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7")
        buf.write("\4\b\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\4\r\t\r\3\2")
        buf.write("\3\2\3\2\3\2\3\2\3\2\3\2\3\2\3\3\3\3\3\3\3\3\3\3\3\3\3")
        buf.write("\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3\4\3\5\3\5\3\5")
        buf.write("\3\5\3\5\3\5\3\5\3\5\3\6\3\6\3\6\3\6\3\6\3\7\3\7\3\7\5")
        buf.write("\7E\n\7\3\b\3\b\3\t\3\t\3\n\3\n\3\13\3\13\5\13O\n\13\3")
        buf.write("\f\6\fR\n\f\r\f\16\fS\3\r\6\rW\n\r\r\r\16\rX\3\r\3\r\2")
        buf.write("\2\16\3\3\5\4\7\5\t\6\13\7\r\b\17\t\21\n\23\13\25\f\27")
        buf.write("\r\31\16\3\2\6\3\2C\\\3\2c|\3\2\62;\5\2\13\f\17\17\"\"")
        buf.write("\2_\2\3\3\2\2\2\2\5\3\2\2\2\2\7\3\2\2\2\2\t\3\2\2\2\2")
        buf.write("\13\3\2\2\2\2\r\3\2\2\2\2\17\3\2\2\2\2\21\3\2\2\2\2\23")
        buf.write("\3\2\2\2\2\25\3\2\2\2\2\27\3\2\2\2\2\31\3\2\2\2\3\33\3")
        buf.write("\2\2\2\5#\3\2\2\2\7)\3\2\2\2\t\64\3\2\2\2\13<\3\2\2\2")
        buf.write("\rD\3\2\2\2\17F\3\2\2\2\21H\3\2\2\2\23J\3\2\2\2\25L\3")
        buf.write("\2\2\2\27Q\3\2\2\2\31V\3\2\2\2\33\34\7d\2\2\34\35\7c\2")
        buf.write("\2\35\36\7n\2\2\36\37\7c\2\2\37 \7p\2\2 !\7e\2\2!\"\7")
        buf.write("g\2\2\"\4\3\2\2\2#$\7e\2\2$%\7j\2\2%&\7g\2\2&\'\7e\2\2")
        buf.write("\'(\7m\2\2(\6\3\2\2\2)*\7o\2\2*+\7q\2\2+,\7n\2\2,-\7c")
        buf.write("\2\2-.\7t\2\2./\7a\2\2/\60\7o\2\2\60\61\7c\2\2\61\62\7")
        buf.write("u\2\2\62\63\7u\2\2\63\b\3\2\2\2\64\65\7c\2\2\65\66\7p")
        buf.write("\2\2\66\67\7c\2\2\678\7n\2\289\7{\2\29:\7|\2\2:;\7g\2")
        buf.write("\2;\n\3\2\2\2<=\7j\2\2=>\7g\2\2>?\7n\2\2?@\7r\2\2@\f\3")
        buf.write("\2\2\2AB\7/\2\2BE\7@\2\2CE\7?\2\2DA\3\2\2\2DC\3\2\2\2")
        buf.write("E\16\3\2\2\2FG\7-\2\2G\20\3\2\2\2HI\7*\2\2I\22\3\2\2\2")
        buf.write("JK\7+\2\2K\24\3\2\2\2LN\t\2\2\2MO\t\3\2\2NM\3\2\2\2NO")
        buf.write("\3\2\2\2O\26\3\2\2\2PR\t\4\2\2QP\3\2\2\2RS\3\2\2\2SQ\3")
        buf.write("\2\2\2ST\3\2\2\2T\30\3\2\2\2UW\t\5\2\2VU\3\2\2\2WX\3\2")
        buf.write("\2\2XV\3\2\2\2XY\3\2\2\2YZ\3\2\2\2Z[\b\r\2\2[\32\3\2\2")
        buf.write("\2\7\2DNSX\3\b\2\2")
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
    ELEMENT = 10
    NUMBER = 11
    WS = 12

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'balance'", "'check'", "'molar_mass'", "'analyze'", "'help'", 
            "'+'", "'('", "')'" ]

    symbolicNames = [ "<INVALID>",
            "BALANCE", "CHECK", "MOLARMASS", "ANALYZE", "HELP", "ARROW", 
            "PLUS", "LPAREN", "RPAREN", "ELEMENT", "NUMBER", "WS" ]

    ruleNames = [ "BALANCE", "CHECK", "MOLARMASS", "ANALYZE", "HELP", "ARROW", 
                  "PLUS", "LPAREN", "RPAREN", "ELEMENT", "NUMBER", "WS" ]

    grammarFileName = "Chem.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


