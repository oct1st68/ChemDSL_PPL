from __future__ import annotations

from typing import Mapping, Sequence

CanonicalCounts = tuple[tuple[str, int], ...]

# Keyed by sorted (element, count) tuples so alternate spellings (OH2) and
# structural formulas (CH3COOH vs C2H4O2) resolve cleanly.
COMPOUND_NAMES: dict[CanonicalCounts, list[str]] = {
    # Elements & diatomics
    (("H", 2),): ["Hydrogen gas"],
    (("N", 2),): ["Nitrogen gas"],
    (("O", 2),): ["Oxygen gas"],
    (("O", 3),): ["Ozone"],
    (("F", 2),): ["Fluorine gas"],
    (("Cl", 2),): ["Chlorine gas"],
    (("Br", 2),): ["Bromine"],
    (("I", 2),): ["Iodine"],
    # Common oxides & hydrides
    (("H", 2), ("O", 1)): ["Water"],
    (("H", 2), ("O", 2)): ["Hydrogen peroxide"],
    (("C", 1), ("O", 1)): ["Carbon monoxide"],
    (("C", 1), ("O", 2)): ["Carbon dioxide"],
    (("N", 1), ("O", 1)): ["Nitric oxide"],
    (("N", 1), ("O", 2)): ["Nitrogen dioxide"],
    (("N", 2), ("O", 1)): ["Nitrous oxide"],
    (("N", 2), ("O", 4)): ["Dinitrogen tetroxide"],
    (("N", 2), ("O", 5)): ["Dinitrogen pentoxide"],
    (("O", 2), ("S", 1)): ["Sulfur dioxide"],
    (("O", 3), ("S", 1)): ["Sulfur trioxide"],
    (("H", 3), ("N", 1)): ["Ammonia"],
    (("H", 2), ("S", 1)): ["Hydrogen sulfide"],
    (("C", 1), ("H", 4)): ["Methane"],
    (("C", 2), ("H", 6)): ["Ethane"],
    (("C", 2), ("H", 4)): ["Ethylene (Ethene)"],
    (("C", 2), ("H", 2)): ["Acetylene (Ethyne)"],
    (("C", 3), ("H", 8)): ["Propane"],
    (("C", 4), ("H", 10)): ["Butane", "Isobutane"],
    (("C", 6), ("H", 6)): ["Benzene"],
    # Acids
    (("Cl", 1), ("H", 1)): ["Hydrochloric acid (Hydrogen chloride)"],
    (("Br", 1), ("H", 1)): ["Hydrobromic acid"],
    (("H", 1), ("I", 1)): ["Hydroiodic acid"],
    (("F", 1), ("H", 1)): ["Hydrofluoric acid"],
    (("H", 2), ("O", 4), ("S", 1)): ["Sulfuric acid"],
    (("H", 2), ("O", 3), ("S", 1)): ["Sulfurous acid"],
    (("H", 1), ("N", 1), ("O", 3)): ["Nitric acid"],
    (("H", 1), ("N", 1), ("O", 2)): ["Nitrous acid"],
    (("H", 3), ("O", 4), ("P", 1)): ["Phosphoric acid"],
    (("C", 1), ("H", 2), ("O", 3)): ["Carbonic acid"],
    (("C", 2), ("H", 4), ("O", 2)): ["Acetic acid", "Methyl formate"],
    (("C", 1), ("H", 2), ("O", 2)): ["Formic acid"],
    # Bases & hydroxides
    (("H", 1), ("Na", 1), ("O", 1)): ["Sodium hydroxide"],
    (("H", 1), ("K", 1), ("O", 1)): ["Potassium hydroxide"],
    (("Ca", 1), ("H", 2), ("O", 2)): ["Calcium hydroxide"],
    (("H", 2), ("Mg", 1), ("O", 2)): ["Magnesium hydroxide"],
    (("Al", 1), ("H", 3), ("O", 3)): ["Aluminium hydroxide"],
    (("Fe", 1), ("H", 3), ("O", 3)): ["Iron(III) hydroxide"],
    (("Cu", 1), ("H", 2), ("O", 2)): ["Copper(II) hydroxide"],
    # Salts & minerals
    (("Cl", 1), ("Na", 1)): ["Sodium chloride"],
    (("Cl", 1), ("K", 1)): ["Potassium chloride"],
    (("Ca", 1), ("Cl", 2)): ["Calcium chloride"],
    (("Cl", 2), ("Mg", 1)): ["Magnesium chloride"],
    (("Al", 1), ("Cl", 3)): ["Aluminium chloride"],
    (("Cl", 3), ("Fe", 1)): ["Iron(III) chloride"],
    (("Cl", 2), ("Fe", 1)): ["Iron(II) chloride"],
    (("Ag", 1), ("Cl", 1)): ["Silver chloride"],
    (("C", 1), ("Ca", 1), ("O", 3)): ["Calcium carbonate"],
    (("C", 1), ("Na", 2), ("O", 3)): ["Sodium carbonate"],
    (("C", 1), ("H", 1), ("Na", 1), ("O", 3)): ["Sodium bicarbonate"],
    (("Ca", 1), ("O", 1)): ["Calcium oxide (Quicklime)"],
    (("Mg", 1), ("O", 1)): ["Magnesium oxide"],
    (("Fe", 2), ("O", 3)): ["Iron(III) oxide (Hematite)"],
    (("Fe", 3), ("O", 4)): ["Iron(II,III) oxide (Magnetite)"],
    (("Al", 2), ("O", 3)): ["Aluminium oxide"],
    (("Cu", 1), ("O", 1)): ["Copper(II) oxide"],
    (("Cu", 1), ("O", 4), ("S", 1)): ["Copper(II) sulfate"],
    (("Na", 2), ("O", 4), ("S", 1)): ["Sodium sulfate"],
    (("Ca", 1), ("O", 4), ("S", 1)): ["Calcium sulfate"],
    (("Ba", 1), ("O", 4), ("S", 1)): ["Barium sulfate"],
    (("Al", 2), ("O", 12), ("S", 3)): ["Aluminium sulfate"],
    (("K", 1), ("Mn", 1), ("O", 4)): ["Potassium permanganate"],
    (("Cr", 2), ("K", 2), ("O", 7)): ["Potassium dichromate"],
    (("Cl", 1), ("K", 1), ("O", 3)): ["Potassium chlorate"],
    (("Ag", 1), ("N", 1), ("O", 3)): ["Silver nitrate"],
    (("K", 1), ("N", 1), ("O", 3)): ["Potassium nitrate"],
    (("H", 4), ("N", 2), ("O", 3)): ["Ammonium nitrate"],
    (("H", 8), ("N", 2), ("O", 4), ("S", 1)): ["Ammonium sulfate"],
    # Organic compounds & isomers
    (("C", 1), ("H", 4), ("O", 1)): ["Methanol"],
    (("C", 2), ("H", 6), ("O", 1)): ["Ethanol", "Dimethyl ether"],
    (("C", 3), ("H", 8), ("O", 1)): ["1-Propanol", "2-Propanol (Isopropanol)", "Methoxyethane"],
    (("C", 3), ("H", 6), ("O", 1)): ["Acetone (Propanone)", "Propanal"],
    (("C", 6), ("H", 12), ("O", 6)): ["Glucose", "Fructose", "Galactose"],
    (("C", 12), ("H", 22), ("O", 11)): ["Sucrose", "Maltose", "Lactose"],
    (("C", 1), ("H", 4), ("N", 2), ("O", 1)): ["Urea"],
}


def canonical_key(
    counts: Mapping[str, int] | Sequence[tuple[str, int]],
) -> CanonicalCounts:
    """Normalize an element-count mapping or sequence into a sorted tuple key"""
    items = counts.items() if isinstance(counts, Mapping) else counts
    return tuple(sorted((el, int(cnt)) for el, cnt in items if cnt > 0))


def lookup_names(
    counts: Mapping[str, int] | Sequence[tuple[str, int]],
) -> list[str]:
    """Return known common names (including isomers) for a molecular formula"""
    key = canonical_key(counts)
    return list(COMPOUND_NAMES.get(key, []))