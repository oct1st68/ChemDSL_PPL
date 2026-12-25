import os

import pytest

from chemdsl.interpreter import run

TEST_TXT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "test.txt")


def _cases():
    with open(TEST_TXT, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                expect, cmd = line.split(None, 1)
                yield pytest.param(expect == "ok", cmd, id=cmd)


@pytest.mark.parametrize("ok, cmd", list(_cases()))
def test_test_txt_end_to_end(ok, cmd):
    res = run(cmd)
    assert res["ok"] is ok, res.get("error")
    if not ok:
        assert res["error"]["kind"] != "internal", res["error"]


@pytest.mark.parametrize("ok, cmd", list(_cases()))
def test_test_txt_debug_mode(ok, cmd):
    res = run(cmd, debug=True)
    assert res["ok"] is ok, res.get("debug", {}).get("traceback") or res.get("error")
    if ok:
        assert {"tokens", "parse_tree", "ast"} <= res["debug"].keys()
        assert res["debug"]["tokens"][-1]["type"] == "EOF"


def test_balance_result():
    res = run("balance C3H8 + O2 -> CO2 + H2O")
    assert res["result"]["equation"] == "C3H8 + 5 O2 -> 3 CO2 + 4 H2O"


def test_molar_mass_result():
    res = run("molar_mass H2O")
    assert res["result"]["molar_mass"] == pytest.approx(18.015, abs=0.01)

@pytest.mark.parametrize("cmd, name", [
    ("molar_mass H2O", "Water"),
    ("analyze C4H10", "Butane / Isobutane"),
    ("molar_mass NaH", None),
])
def test_compound_name(cmd, name):
    assert run(cmd)["result"]["name"] == name


def test_isomerization_balances():
    res = run("balance NH4OCN -> CO(NH2)2")
    assert res["ok"], res.get("error")
    assert res["result"]["equation"] == "NH4OCN -> CO(NH2)2"


def test_identical_species_on_both_sides_is_rejected():
    res = run("balance Fe + O2 + H2O -> Fe2O3 + H2O")
    assert "unchanged on both sides" in res["error"]["message"]


def test_isomers_on_one_side_name_both():
    msg = run("balance C2H5OH + CH3OCH3 + O2 -> CO2 + H2O")["error"]["message"]
    assert "C2H5OH and CH3OCH3" in msg


@pytest.mark.parametrize("cmd, column", [
    ("balance H2 O2 -> H2O", 12),
    ("molar_mass H 2O", 14),
    ("molar_mass Ca (OH)2", 15),
])
def test_space_inside_formula_is_rejected(cmd, column):
    err = run(cmd)["error"]
    assert (err["kind"], err["column"]) == ("syntax", column), err


@pytest.mark.parametrize("cmd", [
    "molar_mass " + "(" * 2000 + "H" + ")" * 2000,
    "molar_mass H" + "9" * 400,
    "molar_mass H" + "9" * 5000,
    "balance " + "9" * 5000 + " H2 + O2 -> H2O",
])
def test_oversized_input_is_a_chem_error(cmd):
    res = run(cmd)
    assert res["ok"] is False and res["error"]["kind"] == "syntax", res["error"]


def test_square_brackets_count_like_round_ones():
    square = run("analyze K4[Fe(CN)6]")["result"]
    assert square["total_atoms"] == run("analyze K4(Fe(CN)6)")["result"]["total_atoms"] == 17
    assert square["formula"] == "K4[Fe(CN)6]"


def test_square_brackets_balance():
    res = run("balance K4[Fe(CN)6] + FeCl3 -> Fe4[Fe(CN)6]3 + KCl")
    assert res["result"]["equation"] == "3 K4[Fe(CN)6] + 4 FeCl3 -> Fe4[Fe(CN)6]3 + 12 KCl"


def test_square_brackets_count_toward_nesting_limit():
    res = run("molar_mass " + "[" * 21 + "H" + "]" * 21)
    assert res["error"]["message"] == "Brackets are nested too deeply."


def test_subscript_after_square_brackets_multiplies_the_group():
    elements = run("analyze [Co(NH3)6]2(SO4)3")["result"]["elements"]
    assert {e["element"]: e["count"] for e in elements} == {"Co": 2, "N": 12, "H": 36, "S": 3, "O": 12}


@pytest.mark.parametrize("cmd, column", [
    ("molar_mass K4(Fe[CN]6)", 17),
    ("molar_mass [Fe[CN]6]", 15),
])
def test_square_brackets_must_be_outermost(cmd, column):
    err = run(cmd)["error"]
    assert (err["kind"], err["column"]) == ("syntax", column), err
