import json

import pytest

from chemdsl.errors import (
    ChemBalanceError,
    ChemError,
    ChemSemanticError,
    ChemSyntaxError,
)

ALL = [ChemError, ChemSyntaxError, ChemSemanticError, ChemBalanceError]
SUBCLASSES = [ChemSyntaxError, ChemSemanticError, ChemBalanceError]
KINDS = {
    ChemError: "error",
    ChemSyntaxError: "syntax",
    ChemSemanticError: "semantic",
    ChemBalanceError: "balance",
}
KEYS = {"kind", "message", "line", "column", "length", "hint"}


# --- class hierarchy -------------------------------------------------------

@pytest.mark.parametrize("cls", ALL)
def test_is_an_exception(cls):
    assert issubclass(cls, Exception)


@pytest.mark.parametrize("cls", SUBCLASSES)
def test_subclass_of_chem_error(cls):
    assert issubclass(cls, ChemError)


@pytest.mark.parametrize("cls", SUBCLASSES)
def test_base_catches_every_subclass(cls):
    with pytest.raises(ChemError):
        raise cls("boom")


def test_subclasses_do_not_catch_each_other():
    with pytest.raises(ChemBalanceError):
        try:
            raise ChemBalanceError("no solution")
        except ChemSyntaxError:  # must NOT catch a balance error
            pytest.fail("ChemSyntaxError caught a ChemBalanceError")


# --- construction ----------------------------------------------------------

@pytest.mark.parametrize("cls", ALL)
def test_kind(cls):
    assert cls("x").kind == KINDS[cls]


@pytest.mark.parametrize("cls", ALL)
def test_message_only_defaults_to_no_position(cls):
    e = cls("only a message")
    assert e.message == "only a message"
    assert e.line is None and e.column is None and e.length is None and e.hint is None


@pytest.mark.parametrize("cls", ALL)
def test_all_fields_by_keyword(cls):
    e = cls("bad token", line=2, column=9, length=3, hint="try help")
    assert (e.line, e.column, e.length, e.hint) == (2, 9, 3, "try help")


@pytest.mark.parametrize("cls", ALL)
def test_column_keyword_is_spelled_column(cls):
    # regression: the field was once misspelled 'collumn'
    assert cls("x", column=5).column == 5


@pytest.mark.parametrize("cls", ALL)
def test_message_hint_style_used_by_balancer(cls):
    e = cls("No solution", hint="Check the formulas")
    assert e.message == "No solution" and e.hint == "Check the formulas"


@pytest.mark.parametrize("cls", ALL)
def test_str_and_args_are_the_message(cls):
    e = cls("readable text", column=4)
    assert str(e) == "readable text"
    assert e.args == ("readable text",)


# --- to_dict ---------------------------------------------------------------

@pytest.mark.parametrize("cls", ALL)
def test_to_dict_has_exact_keys(cls):
    assert set(cls("x").to_dict()) == KEYS


@pytest.mark.parametrize("cls", ALL)
def test_to_dict_values(cls):
    d = cls("bad", line=1, column=9, length=2, hint="h").to_dict()
    assert d == {"kind": KINDS[cls], "message": "bad", "line": 1,
                 "column": 9, "length": 2, "hint": "h"}


@pytest.mark.parametrize("cls", ALL)
def test_to_dict_is_json_serialisable(cls):
    json.dumps(cls("x", line=1, column=1, length=1, hint="h").to_dict())
    json.dumps(cls("x").to_dict())  # None values too


# --- behaves like a normal exception -----------------------------------------

@pytest.mark.parametrize("cls", ALL)
def test_hashable(cls):
    hash(cls("x"))
    {cls("x")}  # can go in a set


def test_two_errors_with_same_message_are_different_objects():
    assert ChemSyntaxError("x") != ChemSyntaxError("x")