import math

import m14


def test_monoprotic_docstring_example():
    assert math.isclose(m14.alpha(1, 8, [4.7]), 1 / (1 + 10 ** -3.3))


def test_monoprotic_half_at_pka():
    assert math.isclose(m14.alpha(0, 4.7, [4.7]), 0.5)
    assert math.isclose(m14.alpha(1, 4.7, [4.7]), 0.5)


def test_monoprotic_acid_form():
    assert math.isclose(m14.alpha(0, 5, [4.7]), 1 / (1 + 10 ** 0.3))


def test_bicarbonate():
    # Fails with the present module, see report.md. Terms relative to HCO3-.
    want = 1 / (1 + 10 ** (6.35 - 8.3) + 10 ** (8.3 - 10.33))
    assert math.isclose(m14.alpha(1, 8.3, [6.35, 10.33]), want, rel_tol=1e-9)


def test_carbonate_equals_bicarbonate_at_second_pka():
    # Fails with the present module, see report.md.
    a1 = m14.alpha(1, 10.33, [6.35, 10.33])
    a2 = m14.alpha(2, 10.33, [6.35, 10.33])
    assert math.isclose(a1, a2, rel_tol=1e-9)
    assert math.isclose(a2, 0.5, rel_tol=1e-3)


def test_phosphate_at_second_pka():
    # Fails with the present module, see report.md. H2PO4- and HPO4(2-) are equal.
    want = 1 / (2 + 10 ** (2.15 - 7.2) + 10 ** (7.2 - 12.35))
    assert math.isclose(m14.alpha(1, 7.2, [2.15, 7.2, 12.35]), want, rel_tol=1e-9)
    assert math.isclose(m14.alpha(2, 7.2, [2.15, 7.2, 12.35]), want, rel_tol=1e-9)


def test_fractions_add_up_to_one():
    total = sum(m14.alpha(n, 7.0, [2.15, 7.2, 12.35]) for n in range(4))
    assert math.isclose(total, 1.0)


def test_missing_pka_values_return_none():
    assert m14.alpha(1, 7, []) is None
    assert m14.alpha(2, 7, [4.7]) is None
