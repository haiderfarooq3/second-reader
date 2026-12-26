"""Tests for m14: acid/base distribution coefficients.

Two tests with different pKa values fail while the module sorts the pKa values from high
to low. Protons are lost in the order of rising pKa, so the lowest must come first.
"""
import math

import m14


def test_monoprotic_at_pka():
    assert math.isclose(m14.alpha(0, 4.7, [4.7]), 0.5)
    assert math.isclose(m14.alpha(1, 4.7, [4.7]), 0.5)


def test_monoprotic_one_unit_above_pka():
    assert math.isclose(m14.alpha(1, 5.7, [4.7]), 10 / 11)
    assert math.isclose(m14.alpha(0, 5.7, [4.7]), 1 / 11)


def test_carbonate_at_first_pka():
    # half H2CO3, half HCO3-, almost no CO3--
    result = [m14.alpha(n, 6.35, [6.35, 10.33]) for n in range(3)]
    rest = 10 ** (6.35 - 10.33)
    expected = [1 / (2 + rest), 1 / (2 + rest), rest / (2 + rest)]
    assert all(math.isclose(r, e, rel_tol=1e-9) for r, e in zip(result, expected)), result


def test_bicarbonate_dominates_between_pkas():
    # 1 / (h/K1 + 1 + K2/h) at pH 8.3
    expected = 1 / (10 ** (6.35 - 8.3) + 1 + 10 ** (8.3 - 10.33))
    result = m14.alpha(1, 8.3, [6.35, 10.33])
    assert math.isclose(result, expected, rel_tol=1e-9), result


def test_equal_pkas():
    # two equal pKa at pH = pKa: three equal terms
    for n in range(3):
        assert math.isclose(m14.alpha(n, 7.0, [7.0, 7.0]), 1 / 3)


def test_fractions_sum_to_one():
    total = sum(m14.alpha(n, 7.4, [2.15, 7.2, 12.35]) for n in range(4))
    assert math.isclose(total, 1.0)


def test_order_of_pka_list_does_not_matter():
    assert m14.alpha(1, 7.0, [10.33, 6.35]) == m14.alpha(1, 7.0, [6.35, 10.33])


def test_missing_pkas_give_none():
    assert m14.alpha(1, 7.0, []) is None
    assert m14.alpha(2, 7.0, [4.7]) is None
