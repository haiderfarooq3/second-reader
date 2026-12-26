"""Tests for m14: fractions of the species of a polyprotic acid."""
import math

import m14


def test_monoprotic_acid():
    # 1 / (1 + 10^(pKa - pH))
    assert math.isclose(m14.alpha(1, 8, [4.7]), 1 / (1 + 10 ** -3.3), rel_tol=1e-9)
    assert math.isclose(m14.alpha(0, 4.7, [4.7]), 0.5, rel_tol=1e-9)


def test_diprotic_acid_between_the_pka_values():
    # f(HA-) = 1 / (x/K1 + 1 + K2/x) at pH 6.5, pKa 5 and 8
    assert math.isclose(m14.alpha(1, 6.5, [5, 8]), 1 / (1 + 2 * 10 ** -1.5), rel_tol=1e-9)


def test_diprotic_acid_all_species():
    # pH 5: terms 1, 1 and 10^-3
    for n, term in enumerate((1.0, 1.0, 1e-3)):
        assert math.isclose(m14.alpha(n, 5, [5, 8]), term / 2.001, rel_tol=1e-9), n


def test_curves_cross_at_the_pka_values():
    # example of the source: Ka1 = 10^-5, Ka2 = 10^-8
    assert math.isclose(m14.alpha(0, 5, [5, 8]), m14.alpha(1, 5, [5, 8]), rel_tol=1e-9)
    assert math.isclose(m14.alpha(1, 8, [5, 8]), m14.alpha(2, 8, [5, 8]), rel_tol=1e-9)


def test_phosphoric_acid():
    pka = [2.15, 7.2, 12.35]
    assert math.isclose(m14.alpha(1, 7.4, pka), 0.3868596768325588, rel_tol=1e-9)
    assert math.isclose(m14.alpha(2, 7.4, pka), 0.613131268249629, rel_tol=1e-9)
    assert math.isclose(m14.alpha(3, 12.35, pka), 0.4999982301418038, rel_tol=1e-9)


def test_fractions_add_up_to_one():
    pka = [2.15, 7.2, 12.35]
    for ph in (1, 4.5, 7, 10, 13):
        assert math.isclose(sum(m14.alpha(n, ph, pka) for n in range(4)), 1.0, rel_tol=1e-9)


def test_missing_pka_values_give_none():
    assert m14.alpha(0, 7, []) is None
    assert m14.alpha(2, 7, [4.7]) is None
