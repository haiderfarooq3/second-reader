"""Tests for m13. dG37 values are the published ones in m13.md (RNA strand 5' to 3')."""
import math

import m13


def test_initiation():
    dh, ds = m13.R_DNA_NN1["init"]
    assert math.isclose(dh, 1.9)
    assert math.isclose(dh - 0.31015 * ds, 3.1, abs_tol=0.06)


def test_table_reproduces_published_free_energies():
    published = {
        "AA/TT": 1.0, "AC/TG": 2.1, "AG/TC": 1.8, "AT/TA": 0.9,
        "CA/GT": 0.9, "CC/GG": 2.1, "CG/GC": 1.7, "CT/GA": 0.9,
        "GA/CT": 1.3, "GC/CG": 2.7, "GG/CC": 2.9, "GT/CA": 1.1,
        "TA/AT": 0.6, "TC/AG": 1.5, "TG/AC": 1.6, "TT/AA": 0.2}
    wrong = []
    for pair, minus_dg in published.items():
        dh, ds = m13.R_DNA_NN1[pair]
        if not math.isclose(-(dh - 0.31015 * ds), minus_dg, abs_tol=0.06):
            wrong.append(pair)
    assert not wrong, "dG37 differs for " + ", ".join(wrong)


def test_published_example_duplex_through_tm():
    # rAGGUC: dG37 = -4.2 kcal/mol. With ln k = dG37/(R*310.15 K) the Tm is 37 degC.
    k = math.exp(-4200 / (1.987 * 310.15))
    conc = 2 * k * 1e9  # equal strands: k = conc/2
    assert math.isclose(m13.Tm_NN("AGGUC", dnac1=conc, dnac2=conc), 37.0, abs_tol=1.0)


def test_tm_equation_with_own_table():
    # dH = -100 kcal/mol, dS = -270 cal/(mol K) in total, k = 12.5 nM
    table = {"init": (0.0, 0.0), "GC/CG": (-60.0, -160.0), "CG/GC": (-40.0, -110.0)}
    expected = -100000 / (-270 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("GCG", nn_table=table), expected, rel_tol=1e-9)


def test_different_strand_concentrations():
    # k = CA - CB/2 = 225 nM
    table = {"init": (0.0, 0.0), "GC/CG": (-60.0, -160.0), "CG/GC": (-40.0, -110.0)}
    expected = -100000 / (-270 + 1.987 * math.log(225e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("GCG", nn_table=table, dnac1=250, dnac2=50), expected, rel_tol=1e-9)


def test_built_in_table_self_complementary_steps():
    # rGCGC: 2 x GC (-8.0, -17.1), 1 x CG (-16.3, -47.1), init (1.9, -3.9)
    expected = -30400 / (-85.2 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("GCGC"), expected, rel_tol=1e-9)


def test_u_and_t_and_lower_case_are_the_same():
    a = m13.Tm_NN("AUGGCUAACGUU")
    assert a == m13.Tm_NN("ATGGCTAACGTT")
    assert a == m13.Tm_NN("auggcuaacguu")


def test_purine_rich_rna_is_more_stable():
    # published dG37: rGG/dCC 2.9 against rCC/dGG 2.1 kcal/mol
    assert m13.Tm_NN("GGGGGGGGGG") > m13.Tm_NN("CCCCCCCCCC")
