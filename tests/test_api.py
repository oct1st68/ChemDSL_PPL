import pytest

from webapp.app import create_app
from webapp.view import clean


def post(text):
    return create_app().test_client().post("/api/run", json={"text": text})


@pytest.mark.parametrize("text, line", [
    ("Fe(s)+O₂(g)→Fe2O3", "balance Fe + O2 -> Fe2O3"),
    ("2H2 + O2 = 2H2O", "check 2 H2 + O2 -> 2 H2O"),
    ("H2SO4", "analyze H2SO4"),
    ("Molar Mass Ca(OH)2", "molar_mass Ca(OH)2"),
    ("HELP Balance", "help balance"),
    ("balance H2 O2->H2O", "balance H2 O2 -> H2O"),
    ("[Cu(NH3)4]SO4", "analyze [Cu(NH3)4]SO4"),
])
def test_clean(text, line):
    assert clean(text)[0] == line


def test_run_balance():
    data = post("balance Fe + O2 -> Fe2O3").get_json()
    assert data["ok"] and data["result"]["equation"] == "4 Fe + 3 O2 -> 2 Fe2O3"
    assert [s["formula"] for s in data["species"]] == ["Fe", "O2", "Fe2O3"]
    assert data["trace"]["pivots"] == [0, 1] and data["tree"]["text"] == "program"
    assert data["tokens"][-1]["type"] == "EOF"


@pytest.mark.parametrize("text, kind", [
    ("balance H2 -> O2", "balance"),
    ("balance H2 O2 -> H2O", "syntax"),
    ("molar_mass Xx", "semantic"),
    ("molar_mass h2o", "syntax"),
    ("foo", "syntax"),
    ("", "syntax"),
])
def test_run_errors(text, kind):
    res = post(text)
    assert res.status_code == 200
    assert res.get_json()["error"]["kind"] == kind


def test_bad_request():
    client = create_app().test_client()
    assert client.post("/api/run", data="nope").status_code == 400
    assert post("H" * 501).status_code == 400


def test_pages():
    client = create_app().test_client()
    assert client.get("/api/examples").get_json()["help"] == "help"
    page = client.get("/")
    assert page.status_code == 200 and b"Balance any reaction." in page.data
