from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from fractions import Fraction
from math import gcd, lcm
from typing import Any
from .errors import ChemBalanceError

Composition = dict[str, int]


@dataclass(frozen=True)
class BalanceResult:

    reactant_coefs: tuple[int, ...] 
    product_coefs: tuple[int, ...]
    elements: tuple[str, ...]
    matrix: tuple[tuple[int, ...], ...] = field(repr=False)
    nullspace: tuple[Fraction, ...] = field(repr=False)

    @property
    def coefficients(self) -> tuple[int, ...]:
        return self.reactant_coefs + self.product_coefs


    def to_dict(self) -> dict[str, Any]:
        return {
            "reactant_coefs": list(self.reactant_coefs),
            "product_coefs": list(self.product_coefs),
            "elements": list(self.elements),
            "matrix": [[str(x) for x in row] for row in self.matrix],
            "nullspace": [str(x) for x in self.nullspace],
        }


"""read the  inputs and convert to a composition dictionary"""
def _composition(species: Any) -> Composition:
    if isinstance(species, Mapping):
        return  {str(k): int(v) for k, v in species.items()}
    if hasattr(species, "molecule"):
        return _composition(species.molecule)
    if hasattr(species, "atoms"):
        return _composition(species.atoms)
    if isinstance(species, (tuple, list)):
        return {str(el): int(n) for el, n in species}
    raise TypeError(f"Cannot read atom counts from {species!r}")


def _hill_formula(comp: Composition) -> str:
    def key(el: str) -> tuple[int, str]:
        return ({"C": 0, "H": 1}.get(el, 2) if "C" in comp else 2, el)
    return "".join(f"{el}{n if n != 1 else ''}" for el, n in sorted(comp.items(), key=lambda kv: key(kv[0])))       


def _label(species: Any, comp: Composition) -> str:
    node = getattr(species, "molecule", species)
    for attr in ("text", "formula", "raw", "source"):
        value = getattr(node, attr, None)
        if isinstance(value, str) and value:
            return value
    return _hill_formula(comp)


def _key(comp: Composition) -> tuple[tuple[str, int], ...]:
    return tuple(sorted((el, n) for el, n in comp.items() if n)) 


def rref(matrix: Sequence[Sequence[Fraction | int]]) -> tuple[list[list[Fraction]], list[int]]:
    """Reduced row echelon form with exact Fractions. Returns (rows, pivot_cols)."""
    rows = [[Fraction(x) for x in row] for row in matrix]
    if not rows:
        return rows, []
    n_rows, n_cols = len(rows), len(rows[0])
    pivots: list[int] = []
    r = 0
    for c in range(n_cols):
        if r == n_rows:
            break
        pivot = next((i for i in range(r, n_rows) if rows[i][c] != 0), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        lead = rows[r][c]
        rows[r] = [x / lead for x in rows[r]]
        for i in range(n_rows):
            if i != r and rows[i][c] != 0:
                factor = rows[i][c]
                rows[i] = [a - factor * b for a, b in zip(rows[i], rows[r])]
        pivots.append(c)
        r += 1
    return rows, pivots


def _to_coprime_integers(vector: Sequence[Fraction]) -> list[int]:
    """Clear denominators, then divide by the gcd -> smallest integer vector."""
    denom = lcm(*(x.denominator for x in vector))
    ints = [int(x * denom) for x in vector]
    g = 0
    for v in ints:
        g = gcd(g, abs(v))
    return [v // g for v in ints] if g else ints


def _guard_duplicates(comps: list[Composition], labels: list[str], side: str) -> None:
    seen: dict[tuple, str] = {}
    for comp, label in zip(comps, labels):
        k = _key(comp)
        if k in seen:
            raise ChemBalanceError(
                f"{label} appears twice on the {side} side",
                hint=f"Write it once, e.g. 'balance H2 + O2 -> H2O' instead of repeating {seen[k]}.",)
        seen[k] = label


def _guard_one_sided(left: list[Composition], right: list[Composition]) -> None:
    left_elems = {el for c in left for el, n in c.items() if n}
    right_elems = {el for c in right for el, n in c.items() if n}
    only = left_elems ^ right_elems
    if only:
        parts = []
        for el in sorted(only):
            where = "left" if el in left_elems else "right"
            parts.append(f"{el} (only on the {where})")
        raise ChemBalanceError(
            "Cannot balance: " + ", ".join(parts),
            hint="Every element must appear on both sides. Check if there is a missing reactant or product.",)


def _guard_spectators(left: list[Composition], right: list[Composition],
                    left_labels: list[str], right_labels: list[str]) -> None:
    right_keys = {_key(c): lab for c, lab in zip(right, right_labels)}
    for comp, label in zip(left, left_labels):
        if _key(comp) in right_keys:
            raise ChemBalanceError(
                f"{label} appears unchanged on both sides",
                hint=f"Remove {label} from both sides; a species that does not react has no unique coefficient.",
            )


def balance(reactants: Sequence[Any], products: Sequence[Any],
            labels: Sequence[str] | None = None) -> BalanceResult:
    """Balance reactants ->products. Raises ChemBalanceError when there is nounique positive solution."""
    if not reactants or not products:
        raise ChemBalanceError(
            "An equation needs at least one reactant and one product",
            hint="Example: balance H2 + O2 -> H2O",
        )

    left =[_composition(s) for s in reactants]
    right = [_composition(s) for s in products]
    all_species = list(reactants) + list(products)
    all_comps = left + right
    if labels is None:
        labels =[_label(s, c) for s, c in zip(all_species, all_comps)]
    labels = list(labels)
    left_labels, right_labels = labels[: len(left)], labels[len(left):]

    # 1. Guards that give clearer messages than a bad nullspace would.
    _guard_duplicates(left, left_labels, "left")
    _guard_duplicates(right, right_labels,"right")
    _guard_one_sided(left, right)
    _guard_spectators(left, right, left_labels, right_labels)

    # 2. Matrix: one row per element, one column per species; products negative.
    elements = sorted({el for c in all_comps for el, n in c.items() if n})
    n_left = len(left)
    matrix = [
        [Fraction(c.get(el, 0)if j < n_left else -c.get(el, 0)) for j, c in enumerate(all_comps)]
        for el in elements
    ]

    # 3. Nullspace from the RREF.
    reduced, pivots = rref(matrix)
    n = len(all_comps)
    free = [j for j in range(n) if j not in pivots]

    if len(free) == 0:
        raise ChemBalanceError(
            "No solution: the only way to conserve every atom is with all coefficients zero",
            hint="Check the formulas; a product may be missing or written wrong.",
        )
    if len(free) > 1:
        raise ChemBalanceError(
            f"Not unique: {len(free)} independent ways to balance this equation",
            hint="It mixes independent reactions. Split it into separate equations.",
        )

    f = free[0]
    vector = [Fraction(0)] * n
    vector[f] = Fraction(1)
    for row, p in zip(reduced, pivots):
        vector[p] = -row[f]

    # 4. Every species must take part, all with the same sign.
    zeros = [labels[j] for j, v in enumerate(vector) if v == 0]
    if zeros:
        raise ChemBalanceError(
            "No valid solution: " + ", ".join(zeros) + " would need a coefficient of 0",
            hint="Remove the species that do not take part in the reaction.",
        )
    if any(v > 0 for v in vector) and any(v < 0 for v in vector):
        raise ChemBalanceError(
            "No valid solution: some coefficients would have to be negative",
            hint="A species may be on the wrong side of the arrow.",
        )
    if vector[0] < 0:
        vector = [-v for v in vector]

    coefs = _to_coprime_integers(vector)

    # 5. Sanity check: atoms really are conserved.
    assert not imbalance(left, right, coefs[:n_left], coefs[n_left:]), "balancer produced unbalanced result"

    return BalanceResult(
        reactant_coefs=tuple(coefs[:n_left]),
        product_coefs=tuple(coefs[n_left:]),
        elements=tuple(elements),
        matrix=tuple(tuple(r) for r in matrix),
        nullspace=tuple(vector),
    )


def balance_equation(equation: Any) -> BalanceResult:
    """Balance an Equation AST node (needs .reactants and .products)."""
    return balance(list(equation.reactants), list(equation.products))


# ---------------------------------------------------------------------------
# Helpers for CheckOp
# ---------------------------------------------------------------------------

def side_totals(side: Sequence[Any], coefs: Sequence[int]) -> dict[str, int]:
    """Total atoms of each element on one side, given its coefficients."""
    totals: dict[str, int] = {}
    for species, k in zip(side, coefs):
        for el, n in _composition(species).items():
            totals[el] = totals.get(el, 0) + k * n
    return totals


def imbalance(reactants: Sequence[Any], products: Sequence[Any],
            r_coefs: Sequence[int], p_coefs: Sequence[int]) -> dict[str, int]:
    """Left minus right for each element; only non-zero entries.
    An empty dict means the equation is balanced."""
    left = side_totals(reactants, r_coefs)
    right = side_totals(products, p_coefs)
    diff = {el: left.get(el, 0) - right.get(el, 0) for el in sorted(set(left) | set(right))}
    return {el: d for el, d in diff.items() if d}