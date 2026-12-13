class ChemError(Exception):
    kind = "error"

    def __init__(self, message, line=None, column=None, length=None, hint=None):
        super().__init__(message)
        self.message = message
        self.line = line
        self.column = column
        self.length = length
        self.hint = hint

    def to_dict(self):
        return {"kind": self.kind, "message": self.message, "line": self.line,
                "column": self.column, "length": self.length, "hint": self.hint}


class ChemSyntaxError(ChemError):
    kind = "syntax"


class ChemSemanticError(ChemError):
    kind = "semantic"


class ChemBalanceError(ChemError):
    kind = "balance"