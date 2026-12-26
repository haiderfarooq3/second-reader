"""Tests for m14: acid-base distribution coefficients.

Expected values: alpha_n = K1...Kn [H]^(N-n) / sum of all such terms,
evaluated separately.
"""
import logging
import math

import m14


def test_monoprotic_at_pka():
    assert math.isclose(m14.alpha(0, 4.7, [4.7]), 0.5)
    assert math.isclose(m14.alpha(1, 4.7, [4.7]), 0.5)


def test_monoprotic_above_pka():
    # 1 / (1 + 10^(4.7 - 8))
    assert math.isclose(m14.alpha(1, 8, [4.7]), 0.9994990638, rel_tol=1e-9)
    assert math.isclose(m14.alpha(0, 8, [4.7]), 0.0005009361708, rel_tol=1e-9)


def test_carbonate_at_ph_8():
    got = [m14.alpha(n, 8, [6.35, 10.33]) for n in range(3)]
    for a, b in zip(got, [0.0217972776, 0.9736486256, 0.0045540968]):
        assert math.isclose(a, b, rel_tol=1e-7), got


def test_carbonate_at_second_pka():
    # at pH = pKa2 bicarbonate and carbonate are equal
    a1 = m14.alpha(1, 10.33, [6.35, 10.33])
    a2 = m14.alpha(2, 10.33, [6.35, 10.33])
    assert math.isclose(a1, a2, rel_tol=1e-9), (a1, a2)


def test_phosphate_at_second_pka():
    got = [m14.alpha(n, 7.2, [2.15, 7.2, 12.35]) for n in range(4)]
    expected = [4.456219059e-06, 0.4999960020, 0.4999960020, 3.539700619e-06]
    for a, b in zip(got, expected):
        assert math.isclose(a, b, rel_tol=1e-7), got


def test_fractions_sum_to_one():
    for pH in (2, 7, 12):
        total = sum(m14.alpha(n, pH, [2.15, 7.2, 12.35]) for n in range(4))
        assert math.isclose(total, 1.0, rel_tol=1e-12)


def test_missing_pka_values_give_none():
    logging.disable(logging.CRITICAL)
    try:
        assert m14.alpha(0, 7, []) is None
        assert m14.alpha(2, 7, [4.7]) is None
    finally:
        logging.disable(logging.NOTSET)
