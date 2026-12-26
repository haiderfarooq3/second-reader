"""Tests for m14. Expected values from the acid/base equilibria."""
import math

import m14


def test_half_dissociated_at_pka():
    assert math.isclose(m14.alpha(0, 4.7, [4.7]), 0.5)
    assert math.isclose(m14.alpha(1, 4.7, [4.7]), 0.5)


def test_monoprotic_one_unit_above_pka():
    # Henderson-Hasselbalch: ratio 10 to 1
    assert math.isclose(m14.alpha(1, 5.7, [4.7]), 10 / 11)
    assert math.isclose(m14.alpha(0, 5.7, [4.7]), 1 / 11)


def test_docstring_example():
    assert math.isclose(m14.alpha(1, 8, [4.7]), 1 / (1 + 10 ** -3.3))


def test_diprotic_forms():
    # carbonate, pKa 6.35 and 10.33, pH 8.35: relative to HCO3-, H2CO3 = 10^-2, CO3 = 10^-1.98
    total = 10 ** -2 + 1 + 10 ** -1.98
    assert math.isclose(m14.alpha(0, 8.35, [6.35, 10.33]), 10 ** -2 / total)
    assert math.isclose(m14.alpha(1, 8.35, [6.35, 10.33]), 1 / total)
    assert math.isclose(m14.alpha(2, 8.35, [6.35, 10.33]), 10 ** -1.98 / total)


def test_triprotic_forms_sum_to_one():
    total = sum(m14.alpha(n, 7.0, [2.15, 7.2, 12.35]) for n in range(4))
    assert math.isclose(total, 1.0)


def test_neighbouring_forms_follow_henderson_hasselbalch():
    pka = [2.15, 7.2, 12.35]
    for n in range(3):
        ratio = m14.alpha(n + 1, 6.5, pka) / m14.alpha(n, 6.5, pka)
        assert math.isclose(ratio, 10 ** (6.5 - pka[n]), rel_tol=1e-9)


def test_order_of_pka_values_does_not_matter():
    assert math.isclose(m14.alpha(1, 8.0, [10.33, 6.35]), m14.alpha(1, 8.0, [6.35, 10.33]))


def test_missing_pka_values_return_none():
    assert m14.alpha(0, 7.0, []) is None
    assert m14.alpha(2, 7.0, [4.7]) is None
