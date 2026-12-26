import math
import m14


def test_half_dissociated_at_pka():
    assert math.isclose(m14.alpha(0, 4.7, [4.7]), 0.5)
    assert math.isclose(m14.alpha(1, 4.7, [4.7]), 0.5)


def test_monoprotic_acid():
    # Henderson-Hasselbalch: 1 / (1 + 10^(pKa - pH))
    assert math.isclose(m14.alpha(1, 8, [4.7]), 1 / (1 + 10 ** -3.3))
    assert math.isclose(m14.alpha(1, 3.7, [4.7]), 1 / 11)


def test_carbonic_acid():
    # relative to HCO3- at pH 8.3: 10^(6.3-8.3) and 10^(8.3-10.3)
    pk = [6.3, 10.3]
    total = 1 + 0.01 + 0.01
    assert math.isclose(m14.alpha(0, 8.3, pk), 0.01 / total, rel_tol=1e-9)
    assert math.isclose(m14.alpha(1, 8.3, pk), 1 / total, rel_tol=1e-9)
    assert math.isclose(m14.alpha(2, 8.3, pk), 0.01 / total, rel_tol=1e-9)


def test_phosphoric_acid_ratios():
    # neighbouring forms have the ratio 10^(pH - pKa)
    pk = [2.15, 7.20, 12.35]
    a = [m14.alpha(n, 7.0, pk) for n in range(4)]
    for i in range(3):
        assert math.isclose(a[i + 1] / a[i], 10 ** (7.0 - pk[i]), rel_tol=1e-9)


def test_fractions_sum_to_one():
    pk = [2.15, 7.20, 12.35]
    for pH in (0, 5, 7.2, 14):
        assert math.isclose(sum(m14.alpha(n, pH, pk) for n in range(4)), 1.0)


def test_order_of_pka_does_not_matter():
    assert m14.alpha(1, 8.0, [10.3, 6.3]) == m14.alpha(1, 8.0, [6.3, 10.3])


def test_missing_pka_values_return_none():
    m14.logger.disabled = True
    try:
        assert m14.alpha(1, 7, []) is None
        assert m14.alpha(2, 7, [4.7]) is None
    finally:
        m14.logger.disabled = False
