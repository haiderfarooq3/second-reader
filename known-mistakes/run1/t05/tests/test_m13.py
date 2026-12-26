"""Tests for m13: melting temperature of RNA/DNA duplexes (Sugimoto 1995 parameters)."""
import math

import m13


def test_table_reproduces_published_free_energies():
    # -dG37 in kcal/mol, by RNA pair (U as T)
    published = dict(AA=1.0, AC=2.1, AG=1.8, AT=0.9, CA=0.9, CC=2.1, CG=1.7, CT=0.9,
                     GA=1.3, GC=2.7, GG=2.9, GT=1.1, TA=0.6, TC=1.5, TG=1.6, TT=0.2)
    table = {k[:2]: v for k, v in m13.R_DNA_NN1.items() if k != "init"}
    assert set(table) == set(published)
    for pair, (dh, ds) in table.items():
        assert math.isclose(-(dh - 0.31015 * ds), published[pair], abs_tol=0.06), pair
    dh, ds = m13.R_DNA_NN1["init"]
    assert dh == 1.9
    assert math.isclose(dh - 0.31015 * ds, 3.1, abs_tol=0.06)


def test_short_duplex():
    # AG + GG + GU + UC + init: dH = -36.4, dS = -103.8
    tm = -36400 / (-103.8 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("AGGUC"), tm, abs_tol=1e-6)


def test_ten_base_pairs_at_one_micromolar():
    # dH = -73.7, dS = -200.0, k = 500 nM
    assert math.isclose(m13.Tm_NN("GCAUGCUAGC", dnac1=1000, dnac2=1000), 48.92498035632963, abs_tol=1e-6)


def test_different_concentrations():
    # dH = -98.9, dS = -275.1, k = CA - CB/2 = 450 nM
    tm = -98900 / (-275.1 + 1.987 * math.log(450e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("ACGUUGCAAGCU", dnac1=500, dnac2=100), tm, abs_tol=1e-6)


def test_37_degrees_when_free_energy_matches_concentration():
    # Tm is 37 degC when ln k = dG37 / (R * 310.15); equal strands: k = c/2
    dg = -73700 + 310.15 * 200.0
    c = 2 * math.exp(dg / (1.987 * 310.15)) * 1e9
    assert math.isclose(m13.Tm_NN("GCAUGCUAGC", dnac1=c, dnac2=c), 37.0, abs_tol=1e-6)


def test_u_t_and_lower_case_are_the_same():
    a = m13.Tm_NN("GCAUGCUAGC")
    assert m13.Tm_NN("GCATGCTAGC") == a
    assert m13.Tm_NN("gcaugcuagc") == a


def test_strand_direction_matters():
    # rAAAAAAAA/dT is not rUUUUUUUU/dA
    a = -52700 / (-157.2 + 1.987 * math.log(12.5e-9)) - 273.15
    u = -78600 / (-258.7 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("AAAAAAAA"), a, abs_tol=1e-6)
    assert math.isclose(m13.Tm_NN("UUUUUUUU"), u, abs_tol=1e-6)


def test_own_table():
    table = {"init": (0.0, -10.0), "AC/TG": (-20.0, -50.0)}
    tm = -20000 / (-60.0 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("AC", nn_table=table), tm, abs_tol=1e-6)
