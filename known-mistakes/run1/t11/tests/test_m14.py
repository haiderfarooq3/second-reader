"""Tests for m14. Expected values come from the formulas in m14.md."""
import math

import m14


def test_monoprotic_acid():
    # Henderson-Hasselbalch: one unit above the pKa the ratio is 10
    assert math.isclose(m14.alpha(1, 5.7, [4.7]), 10 / 11)
    assert math.isclose(m14.alpha(0, 5.7, [4.7]), 1 / 11)


def test_neighbouring_species_cross_at_pka():
    # source example: Ka1 = 1e-5, Ka2 = 1e-8
    assert math.isclose(m14.alpha(0, 5, [5, 8]), m14.alpha(1, 5, [5, 8]))
    assert math.isclose(m14.alpha(1, 8, [5, 8]), m14.alpha(2, 8, [5, 8]))
    assert math.isclose(m14.alpha(1, 5, [5, 8]), 1 / 2.001)


def test_diprotic_acid():
    # pH 6: h^2 = 1e-12, K1 h = 1e-11, K1 K2 = 1e-13
    assert math.isclose(m14.alpha(0, 6, [5, 8]), 1 / 11.1)
    assert math.isclose(m14.alpha(1, 6, [5, 8]), 10 / 11.1)
    assert math.isclose(m14.alpha(2, 6, [5, 8]), 0.1 / 11.1)


def test_bicarbonate_in_blood_like_water():
    assert math.isclose(m14.alpha(1, 7.4, [6.35, 10.33]), 0.9171787654010815, rel_tol=1e-9)


def test_triprotic_acid():
    assert math.isclose(m14.alpha(0, 2, [2.15, 7.2, 12.35]), 0.5854971474055866, rel_tol=1e-9)
    assert math.isclose(m14.alpha(2, 7.4, [2.15, 7.2, 12.35]), 0.613131268249629, rel_tol=1e-9)
    assert math.isclose(m14.alpha(3, 13, [2.15, 7.2, 12.35]), 0.8170785973203011, rel_tol=1e-9)


def test_fractions_add_up_to_one():
    for pH in (0, 3, 7, 10, 14):
        total = sum(m14.alpha(n, pH, [2.15, 7.2, 12.35]) for n in range(4))
        assert math.isclose(total, 1.0)


def test_too_few_pka_values_give_none():
    assert m14.alpha(0, 7, []) is None
    assert m14.alpha(2, 7, [4.7]) is None
