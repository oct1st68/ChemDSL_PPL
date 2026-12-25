grammar Chem;

program: statement EOF;

statement: balance | check | molarMass | analyze | helpStmt ;

balance: BALANCE equation;
check: CHECK equation;
molarMass: MOLARMASS molecule;
analyze: ANALYZE molecule;
helpStmt: HELP (BALANCE | CHECK | MOLARMASS | ANALYZE | HELP)? ;

equation: side ARROW side;
side: term (PLUS term)*;
term: NUMBER? molecule;
molecule: (part | bracketed)+;
bracketed: LBRACK group RBRACK NUMBER?;
group: part+;
part: (ELEMENT | LPAREN group RPAREN) NUMBER?;

BALANCE: 'balance';
CHECK: 'check';
MOLARMASS: 'molar_mass';
ANALYZE: 'analyze';
HELP: 'help';

ARROW: '->' | '=' ;
PLUS: '+' ;
LPAREN: '(';
RPAREN: ')';
LBRACK: '[';
RBRACK: ']';

ELEMENT: [A-Z][a-z]?;
NUMBER: [0-9]+;

WS: [ \t\r\n]+ -> skip;
