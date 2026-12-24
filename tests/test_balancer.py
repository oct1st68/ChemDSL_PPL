from dataclasses import dataclass

import pytest

from chemdsl.balancer import balance, balance_equation, imbalance, rref
from chemdsl.errors import ChemBalanceError


# Minimal stand-ins for the real AST nodes (frozen, atoms as tuple of pairs).
@dataclass(frozen=True)
class Molecule:
    counts: tuple
    text: str = ""


@dataclass(frozen=True)
class Term:
    coef: int
    molecule: Molecule


@dataclass(frozen=True)
class Equation:
    reactants: tuple
    products: tuple


def coefs(left, right):
    r = balance(left, right)
    return r.reactant_coefs, r.product_coefs


# --- happy paths -----------------------------------------------------------

def test_water():
    assert coefs([{"H": 2}, {"O": 2}], [{"H": 2, "O": 1}]) == ((2, 1), (2,))


def test_rust():
    assert coefs([{"Fe": 1}, {"O": 2}], [{"Fe": 2, "O": 3}]) == ((4, 3), (2,))


def test_combustion_propane():
    r = balance([{"C": 3, "H": 8}, {"O": 2}], [{"C": 1, "O": 2}, {"H": 2, "O": 1}])
    assert r.coefficients == (1, 5, 3, 4)


def test_parentheses_expanded():
    # Al2(SO4)3 + Ca(OH)2 -> Al(OH)3 + CaSO4
    left = [{"Al": 2, "S": 3, "O": 12}, {"Ca": 1, "O": 2, "H": 2}]
    right = [{"Al": 1, "O": 3, "H": 3}, {"Ca": 1, "S": 1, "O": 4}]
    assert coefs(left, right) == ((1, 3), (2, 3))


def test_redox_permanganate():
    # KMnO4 + HCl -> KCl + MnCl2 + Cl2 + H2O  =>  2, 16 -> 2, 2, 5, 8
    left = [{"K": 1, "Mn": 1, "O": 4}, {"H": 1, "Cl": 1}]
    right = [{"K": 1, "Cl": 1}, {"Mn": 1, "Cl": 2}, {"Cl": 2}, {"H": 2, "O": 1}]
    assert coefs(left, right) == ((2, 16), (2, 2, 5, 8))


def test_ast_nodes_and_terms():
    fe = Term(1, Molecule((("Fe", 1),), "Fe"))
    o2 = Term(1, Molecule((("O", 2),), "O2"))
    fe2o3 = Term(1, Molecule((("Fe", 2), ("O", 3)), "Fe2O3"))
    r = balance_equation(Equation((fe, o2), (fe2o3,)))
    assert r.coefficients == (4, 3, 2)
    assert r.elements == ("Fe", "O")


def test_input_coefficients_ignored():
    h2 = Term(5, Molecule((("H", 2),)))
    o2 = Term(7, Molecule((("O", 2),)))
    h2o = Term(9, Molecule((("H", 2), ("O", 1))))
    assert balance_equation(Equation((h2, o2), (h2o,))).coefficients == (2, 1, 2)


def test_to_dict_is_json_friendly():
    import json
    d = balance([{"H": 2}, {"O": 2}], [{"H": 2, "O": 1}]).to_dict()
    json.dumps(d)
    assert d["reactant_coefs"] == [2, 1]


# --- guards ----------------------------------------------------------------

def _err(left, right):
    with pytest.raises(ChemBalanceError) as e:
        balance(left, right)
    return e.value


def test_duplicate_same_side():
    e = _err([{"H": 2}, {"H": 2}], [{"H": 2, "O": 1}])
    assert "twice" in e.message and e.kind == "balance"


def test_element_only_one_side():
    e = _err([{"H": 2}], [{"O": 2}])
    assert "H (only on the left)" in e.message and "O (only on the right)" in e.message


def test_spectator_on_both_sides():
    e = _err([{"Fe": 1}, {"O": 2}, {"H": 2, "O": 1}], [{"Fe": 2, "O": 3}, {"H": 2, "O": 1}])
    assert "unchanged on both sides" in e.message


def test_multiple_independent_solutions():
    # H2O2 -> H2O + O2 + H2 : two independent reactions
    e = _err([{"H": 2, "O": 2}], [{"H": 2, "O": 1}, {"O": 2}, {"H": 2}])
    assert "Not unique" in e.message


def test_no_solution():
    # CO -> C2O3 can't conserve both C and O with positive numbers... check trivial
    e = _err([{"C": 1, "O": 1}], [{"C": 1, "O": 2}])
    assert "No solution" in e.message


def test_negative_coefficients():
    # H2 + H2O -> H2O2 : H2 would need a negative coefficient (it belongs on the right)
    e = _err([{"H": 2}, {"H": 2, "O": 1}], [{"H": 2, "O": 2}])
    assert "No valid solution" in e.message


def test_empty_side():
    e = _err([], [{"H": 2}])
    assert "at least one" in e.message


# --- helpers ---------------------------------------------------------------

def test_imbalance_for_check():
    left, right = [{"H": 2}, {"O": 2}], [{"H": 2, "O": 1}]
    assert imbalance(left, right, [2, 1], [2]) == {}
    assert imbalance(left, right, [1, 1], [1]) == {"O": 1}


def test_rref_identity():
    rows, piv = rref([[2, 4], [1, 3]])
    assert piv == [0, 1] and rows == [[1, 0], [0, 1]]