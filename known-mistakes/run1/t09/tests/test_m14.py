"""Tests for m14 (acid-base distribution coefficients)."""
import math

import m14


def test_monoprotic_half_dissociated_at_pKa():
    assert math.isclose(m14.alpha(0, 4.7, [4.7]), 0.5)
    assert math.isclose(m14.alpha(1, 4.7, [4.7]), 0.5)


def test_monoprotic_henderson_hasselbalch():
    # one pH unit above the pKa: 10/11 dissociated
    assert math.isclose(m14.alpha(1, 5.7, [4.7]), 10 / 11)
    assert math.isclose(m14.alpha(0, 5.7, [4.7]), 1 / 11)


def test_docstring_example():
    assert math.isclose(m14.alpha(1, 8, [4.7]), 1 / (1 + 10**-3.3))


def test_carbonate_at_pH_8():
    # relative to HCO3-: H2CO3 is 10^(6.35-8), CO3-- is 10^(8-10.33)
    a, c = 10**-1.65, 10**-2.33
    total = 1 + a + c
    pk = [6.35, 10.33]
    assert math.isclose(m14.alpha(0, 8, pk), a / total)
    assert math.isclose(m14.alpha(1, 8, pk), 1 / total)
    assert math.isclose(m14.alpha(2, 8, pk), c / total)


def test_phosphate_fractions_sum_to_one():
    pk = [2.15, 7.20, 12.35]
    for ph in (0, 2, 7, 10, 14):
        assert math.isclose(sum(m14.alpha(n, ph, pk) for n in range(4)), 1.0), ph


def test_neighbouring_forms_are_equal_at_their_pKa():
    pk = [2.15, 7.20, 12.35]
    for n, k in enumerate(pk):
        assert math.isclose(m14.alpha(n, k, pk), m14.alpha(n + 1, k, pk)), n


def test_order_of_pKa_values_does_not_matter():
    assert math.isclose(m14.alpha(1, 7.4, [12.35, 2.15, 7.20]), m14.alpha(1, 7.4, [2.15, 7.20, 12.35]))


def test_missing_pKa_values_return_none():
    assert m14.alpha(1, 7, []) is None
    assert m14.alpha(2, 7, [4.7]) is None
