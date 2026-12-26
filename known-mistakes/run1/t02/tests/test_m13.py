"""Tests for m13. Tm = 1000 dH / (dS + R ln k) - 273.15, k = (c1 - c2/2) * 1e-9.
Sugimoto et al. (1995), steps of the RNA strand 5'->3' (kcal/mol, cal/mol K):
rAA -7.8/-21.9 and rGG -12.8/-31.9. The steps GC (-8.0/-17.1) and CG (-16.3/-47.1)
are self-complementary and read the same on either strand."""
import math

import m13


def test_self_complementary_steps():
    # GCGC: GC, CG, GC: dH = 1.9 - 8.0 - 16.3 - 8.0, dS = -3.9 - 17.1 - 47.1 - 17.1
    want = 1000 * -30.4 / (-85.2 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("GCGC"), want, abs_tol=1e-9)


def test_poly_A_rna():
    # five rAA/dTT steps
    want = 1000 * (1.9 - 5 * 7.8) / (-3.9 - 5 * 21.9 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("AAAAAA"), want, abs_tol=1e-9)


def test_poly_G_rna():
    # five rGG/dCC steps
    want = 1000 * (1.9 - 5 * 12.8) / (-3.9 - 5 * 31.9 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("GGGGGG"), want, abs_tol=1e-9)


def test_purine_rna_strand_is_more_stable():
    # purine RNA on pyrimidine DNA is more stable than pyrimidine RNA on purine DNA
    assert m13.Tm_NN("GAAGGAGAAG") > m13.Tm_NN("CUUCUCCUUC")


def test_concentrations():
    # k = (250 - 25) nM
    want = 1000 * -30.4 / (-85.2 + 1.987 * math.log(225e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("GCGC", dnac1=250, dnac2=50), want, abs_tol=1e-9)


def test_u_t_and_case_are_equivalent():
    a = m13.Tm_NN("GAUUCGCAUG")
    assert math.isclose(a, m13.Tm_NN("GATTCGCATG"))
    assert math.isclose(a, m13.Tm_NN("gau ucg cau g"))


def test_own_table_and_reverse_lookup():
    # step AC/TG is listed; step CA/GT is not, but its reverse TG/AC is
    table = {"init": (1.0, -5.0), "AC/TG": (-20.0, -50.0), "TG/AC": (-30.0, -80.0)}
    want = 1000 * -49.0 / (-135.0 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("ACA", nn_table=table), want, abs_tol=1e-9)


def test_missing_neighbor_raises():
    try:
        m13.Tm_NN("AC", nn_table={"init": (0.0, 0.0)})
    except ValueError:
        return
    assert False, "ValueError expected"
