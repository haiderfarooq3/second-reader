"""Tests for m13 (Tm of RNA/DNA duplexes).

Tm = 1000 dH / (dS + R ln k) - 273.15, k = (dnac1 - dnac2/2) nM, R = 1.987.
seq is the RNA strand. Sugimoto et al. (1995), RNA 5'->3' (dH, dS):
rAA (-7.8, -21.9), rUU (-11.5, -36.4), rAG (-9.1, -23.5), rGA (-5.5, -13.5),
rGC (-8.0, -17.1), rCG (-16.3, -47.1), initiation (1.9, -3.9).
The tests marked FAILS fail on the present code: its table is keyed by the
DNA strand, so the RNA sequence picks up the values of its reverse complement.
"""
import math

import m13


def test_gc_repeat_by_hand():
    # GCGCGC: 3 GC + 2 CG, dH = 1.9 - 24 - 32.6, dS = -3.9 - 51.3 - 94.2
    expected = -54700 / (-149.4 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("GCGCGC"), expected, rel_tol=1e-9)


def test_poly_rA_by_hand():
    # r(A10): 9 rAA steps, dH = 1.9 - 70.2, dS = -3.9 - 197.1. FAILS.
    expected = -68300 / (-201.0 + 1.987 * math.log(12.5e-9)) - 273.15
    got = m13.Tm_NN("A" * 10)
    assert math.isclose(got, expected, rel_tol=1e-9), (got, expected)


def test_purine_rna_by_hand():
    # r(AGAGAG): 3 rAG + 2 rGA, dH = 1.9 - 27.3 - 11, dS = -3.9 - 70.5 - 27. FAILS.
    expected = -36400 / (-101.4 + 1.987 * math.log(12.5e-9)) - 273.15
    got = m13.Tm_NN("AGAGAG")
    assert math.isclose(got, expected, rel_tol=1e-9), (got, expected)


def test_rA_dT_is_more_stable_than_rU_dA():
    # rU:dA is the well known weak hybrid. FAILS (order is reversed).
    a, u = m13.Tm_NN("A" * 15), m13.Tm_NN("U" * 15)
    assert a > u, (a, u)


def test_concentrations():
    # k = 200 - 50/2 = 175 nM
    expected = -54700 / (-149.4 + 1.987 * math.log(175e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("GCGCGC", dnac1=200, dnac2=50), expected, rel_tol=1e-9)


def test_case_and_U_or_T_do_not_matter():
    a = m13.Tm_NN("GGAUCUACGAUC")
    assert math.isclose(m13.Tm_NN("ggatctacgatc"), a)
    assert math.isclose(m13.Tm_NN("GGA UCU ACG AUC"), a)


def test_longer_duplex_melts_higher():
    v = [m13.Tm_NN("GC" * n) for n in (3, 5, 8, 12)]
    assert v[0] < v[1] < v[2] < v[3]


def test_custom_table():
    # AAA with -10/-25 per step and no initiation: dH = -20, dS = -50
    table = {"init": (0, 0), "AA/TT": (-10.0, -25.0)}
    expected = -20000 / (-50 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("AAA", nn_table=table), expected, rel_tol=1e-9)
