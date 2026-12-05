"""Parse each line of test.txt with the generated ChemParser and compare to expectation."""

import sys

sys.path.insert(0, "CompiledFiles")
from antlr4 import CommonTokenStream, InputStream
from antlr4.error.ErrorListener import ErrorListener
from ChemLexer import ChemLexer
from ChemParser import ChemParser


class Collect(ErrorListener):
    def __init__(self):
        self.errors = []

    def syntaxError(self, rec, sym, line, col, msg, e):
        self.errors.append(f"col {col}: {msg}")


def parse(text):
    err = Collect()
    lexer = ChemLexer(InputStream(text))
    lexer.removeErrorListeners()
    lexer.addErrorListener(err)
    parser = ChemParser(CommonTokenStream(lexer))
    parser.removeErrorListeners()
    parser.addErrorListener(err)
    tree = parser.program()
    return err.errors, tree.toStringTree(recog=parser)


path = sys.argv[1] if len(sys.argv) > 1 else "test.txt"
failed = total = 0
for n, raw in enumerate(open(path), 1):
    line = raw.strip()
    if not line or line.startswith("#"):
        continue
    expect, stmt = line.split(None, 1) if " " in line else (line, "")
    expect = expect.lower()
    errors, tree = parse(stmt)
    got = "bad" if errors else "ok"
    total += 1
    good = got == expect
    failed += not good
    print(
        f"{'PASS' if good else 'FAIL'}  L{n:<3} expect={expect:<3} got={got:<3} | {stmt}"
    )
    if not good or "-v" in sys.argv:
        print("      ", errors[0] if errors else tree)
print(f"\n{total - failed}/{total} passed")
sys.exit(1 if failed else 0)
