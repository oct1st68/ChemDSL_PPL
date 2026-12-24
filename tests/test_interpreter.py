"""End-to-end: text -> parser -> AST -> Op -> result dict."""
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