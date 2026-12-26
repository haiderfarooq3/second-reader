"""Tests for m13: nearest neighbor Tm of RNA/DNA hybrids.

Sums are made by hand from the Sugimoto et al. (1995) values, with
Tm = 1000 dH / (dS + 1.987 ln k) - 273.15 and k = (dnac1 - dnac2/2) nM.
"""
import math

import m13


def tm(d_h, d_s, k):
    return 1000 * d_h / (d_s + 1.987 * math.log(k)) - 273.15


def test_short_sequence():
    # AU + UG + GC + init: dH = -8.3-10.4-8.0+1.9, dS = -23.9-28.4-17.1-3.9
    got = m13.Tm_NN("AUGC")
    assert math.isclose(got, tm(-24.8, -73.3, 12.5e-9), abs_tol=1e-6)
    assert math.isclose(got, -46.580126, abs_tol=1e-4)


def test_18mer():
    # dH = -142.4, dS = -375.3
    assert math.isclose(m13.Tm_NN("GAUCUGAGCCUGGGAGCU"), 72.93593, abs_tol=1e-4)


def test_strand_matters_for_a_hybrid():
    # rA10: 9 * (-7.8, -21.9), rU10: 9 * (-11.5, -36.4), plus init
    assert math.isclose(m13.Tm_NN("A" * 10), tm(-68.3, -201.0, 12.5e-9), abs_tol=1e-6)
    assert math.isclose(m13.Tm_NN("U" * 10), tm(-101.6, -331.5, 12.5e-9), abs_tol=1e-6)


def test_strand_concentrations():
    # k = 500 - 25 = 475 nM
    got = m13.Tm_NN("GAUCUGAGCCUGGGAGCU", dnac1=500, dnac2=50)
    assert math.isclose(got, 79.12415, abs_tol=1e-4)


def test_all_sixteen_neighbors():
    published = {
        "AA": (-7.8, -21.9), "AC": (-5.9, -12.3), "AG": (-9.1, -23.5),
        "AU": (-8.3, -23.9), "CA": (-9.0, -26.1), "CC": (-9.3, -23.2),
        "CG": (-16.3, -47.1), "CU": (-7.0, -19.7), "GA": (-5.5, -13.5),
        "GC": (-8.0, -17.1), "GG": (-12.8, -31.9), "GU": (-7.8, -21.6),
        "UA": (-7.8, -23.2), "UC": (-8.6, -22.9), "UG": (-10.4, -28.4),
        "UU": (-11.5, -36.4)}
    for pair, (d_h, d_s) in published.items():
        expected = tm(d_h + 1.9, d_s - 3.9, 12.5e-9)
        assert math.isclose(m13.Tm_NN(pair), expected, abs_tol=1e-6), pair


def test_case_t_for_u_and_spaces():
    a = m13.Tm_NN("GAUCUGAGCC")
    assert math.isclose(a, m13.Tm_NN("gatc tgagcc"), rel_tol=1e-12)


def test_own_table():
    table = {"init": (0.0, 0.0), "AC/TG": (-50.0, -100.0)}
    assert math.isclose(m13.Tm_NN("AC", nn_table=table), tm(-50.0, -100.0, 12.5e-9))
    try:
        m13.Tm_NN("AG", nn_table=table)
    except ValueError:
        return
    assert False, "no ValueError"
