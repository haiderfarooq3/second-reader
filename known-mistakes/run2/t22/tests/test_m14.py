import math
import m14


def test_monoprotic_at_the_pka():
    assert math.isclose(m14.alpha(0, 4.7, [4.7]), 0.5)
    assert math.isclose(m14.alpha(1, 4.7, [4.7]), 0.5)


def test_monoprotic_henderson_hasselbalch():
    # one pH unit above the pKa: 10/11 deprotonated
    assert math.isclose(m14.alpha(1, 5.7, [4.7]), 10 / 11)
    assert math.isclose(m14.alpha(1, 8, [4.7]), 1 / (1 + 10 ** -3.3))


def test_fractions_sum_to_one():
    for pH in (2, 7, 11):
        total = sum(m14.alpha(n, pH, [2.15, 7.2, 12.35]) for n in range(4))
        assert math.isclose(total, 1.0)


def test_carbonate_system_at_ph_8():
    # bicarbonate dominates between the pKa values 6.35 and 10.33
    h, k1, k2 = 1e-8, 10 ** -6.35, 10 ** -10.33
    total = h * h + k1 * h + k1 * k2
    assert math.isclose(m14.alpha(1, 8, [6.35, 10.33]), k1 * h / total)
    assert math.isclose(m14.alpha(0, 8, [6.35, 10.33]), h * h / total)
    assert math.isclose(m14.alpha(2, 8, [6.35, 10.33]), k1 * k2 / total)


def test_diprotic_at_the_first_pka():
    # equal amounts of H2CO3 and HCO3-
    assert math.isclose(m14.alpha(0, 6.35, [6.35, 10.33]), 0.5, abs_tol=1e-3)
    assert math.isclose(m14.alpha(1, 6.35, [6.35, 10.33]), 0.5, abs_tol=1e-3)


def test_phosphate_at_ph_7_2():
    # H2PO4- and HPO4-- are equal at the second pKa
    a1 = m14.alpha(1, 7.2, [2.15, 7.2, 12.35])
    a2 = m14.alpha(2, 7.2, [2.15, 7.2, 12.35])
    assert math.isclose(a1, 0.5, abs_tol=1e-3)
    assert math.isclose(a2, 0.5, abs_tol=1e-3)


def test_order_of_the_pka_list_does_not_matter():
    assert m14.alpha(1, 8, [10.33, 6.35]) == m14.alpha(1, 8, [6.35, 10.33])


def test_missing_pka_values_give_none():
    assert m14.alpha(1, 7, []) is None
    assert m14.alpha(2, 7, [4.7]) is None
