"""Tests for m13: melting temperature of RNA/DNA duplexes."""
import math

import m13


def test_four_bases_by_hand():
    # init + AU + UG + GC: dH = 1.9-8.3-10.4-8.0, dS = -3.9-23.9-28.4-17.1
    expected = -24800 / (-73.3 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("AUGC"), expected, rel_tol=1e-9)


def test_poly_u_and_poly_a_differ():
    # RNA/DNA is not symmetric: rUU/dAA is (-11.5, -36.4), rAA/dTT is (-7.8, -21.9)
    k = 1.987 * math.log(12.5e-9)
    u = 1000 * (1.9 - 9 * 11.5) / (-3.9 - 9 * 36.4 + k) - 273.15
    a = 1000 * (1.9 - 9 * 7.8) / (-3.9 - 9 * 21.9 + k) - 273.15
    assert math.isclose(m13.Tm_NN("U" * 10), u, rel_tol=1e-9)
    assert math.isclose(m13.Tm_NN("A" * 10), a, rel_tol=1e-9)


def test_strand_concentrations():
    # k = (dnac1 - dnac2/2) in mol/l
    expected = -24800 / (-73.3 + 1.987 * math.log(200e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("AUGC", dnac1=250, dnac2=100), expected, rel_tol=1e-9)
    assert m13.Tm_NN("AUGC", dnac1=250) > m13.Tm_NN("AUGC")


def test_u_t_and_lower_case_are_the_same():
    expected = m13.Tm_NN("GGCAUUCGAC")
    assert m13.Tm_NN("GGCATTCGAC") == expected
    assert m13.Tm_NN("ggcauucgac") == expected


def test_own_table():
    # AC is found as AC/TG, GT through the reversed key of the same entry
    table = {"init": (0.0, -10.0), "AC/TG": (-50.0, -100.0), "CG/GC": (-60.0, -150.0)}
    expected = -160000 / (-360 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("ACGT", nn_table=table), expected, rel_tol=1e-9)


def test_missing_table_entry_raises():
    try:
        m13.Tm_NN("AAAA", nn_table={"init": (0.0, 0.0)})
    except ValueError:
        return
    assert False


def test_gc_rich_melts_higher():
    assert m13.Tm_NN("GGCCGGCCGGCC") > m13.Tm_NN("AAUUAAUUAAUU")
