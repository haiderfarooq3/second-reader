import logging
import math
import m14


def test_documented_example():
    # 1 / (1 + 10**(4.7 - 8))
    assert math.isclose(m14.alpha(1, 8, [4.7]), 1 / (1 + 10 ** -3.3))


def test_half_dissociated_at_pka():
    assert math.isclose(m14.alpha(0, 4.7, [4.7]), 0.5)
    assert math.isclose(m14.alpha(1, 4.7, [4.7]), 0.5)


def test_bicarbonate():
    # midway between the two pKa: 1 / (1 + 2 * 10**-1.99)
    assert math.isclose(m14.alpha(1, 8.34, [6.35, 10.33]), 1 / (1 + 2 * 10 ** -1.99))


def test_second_pka():
    # carbonate equals bicarbonate at pH = pKa2
    a1, a2 = m14.alpha(1, 10.33, [6.35, 10.33]), m14.alpha(2, 10.33, [6.35, 10.33])
    assert math.isclose(a1, a2)
    assert math.isclose(a2, 1 / (2 + 10 ** -3.98))


def test_phosphoric_acid_sums_to_one():
    for ph in (0, 2.1, 7.0, 12.4, 14):
        total = sum(m14.alpha(n, ph, [2.15, 7.2, 12.35]) for n in range(4))
        assert math.isclose(total, 1.0)


def test_phosphate_ratio_follows_henderson_hasselbalch():
    pka = [2.15, 7.2, 12.35]
    ratio = m14.alpha(2, 7.5, pka) / m14.alpha(1, 7.5, pka)
    assert math.isclose(ratio, 10 ** 0.3)


def test_order_of_pka_does_not_matter():
    assert math.isclose(m14.alpha(1, 7, [10.33, 6.35]), m14.alpha(1, 7, [6.35, 10.33]))


def test_missing_pka_returns_none():
    logging.disable(logging.CRITICAL)
    try:
        assert m14.alpha(1, 7, []) is None
        assert m14.alpha(2, 7, [4.7]) is None
    finally:
        logging.disable(logging.NOTSET)
