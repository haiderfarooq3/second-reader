import math
import m13


def test_short_duplex_by_hand():
    # AC + CG + GU + init: dH = -28.1 kcal/mol, dS = -84.9 cal/mol K, k = 12.5 nM
    expected = -28100 / (-84.9 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("ACGU"), expected)
    assert math.isclose(m13.Tm_NN("ACGU"), -41.0308, abs_tol=1e-3)


def test_all_neighbors_against_sugimoto_1995():
    # RNA dinucleotide 5'->3': dH, dS
    table = {
        "AA": (-7.8, -21.9), "AC": (-5.9, -12.3), "AG": (-9.1, -23.5), "AU": (-8.3, -23.9),
        "CA": (-9.0, -26.1), "CC": (-9.3, -23.2), "CG": (-16.3, -47.1), "CU": (-7.0, -19.7),
        "GA": (-5.5, -13.5), "GC": (-8.0, -17.1), "GG": (-12.8, -31.9), "GU": (-7.8, -21.6),
        "UA": (-7.8, -23.2), "UC": (-8.6, -22.9), "UG": (-10.4, -28.4), "UU": (-11.5, -36.4)}
    for pair, (dh, ds) in table.items():
        expected = 1000 * (dh + 1.9) / (ds - 3.9 + 1.987 * math.log(12.5e-9)) - 273.15
        assert math.isclose(m13.Tm_NN(pair), expected, rel_tol=1e-9), pair


def test_strand_concentrations():
    # k = (100 - 50/2) nM
    expected = -28100 / (-84.9 + 1.987 * math.log(75e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("ACGU", dnac1=100, dnac2=50), expected)


def test_typical_probe():
    # AU 2x, UG 2x, GC 2x, CA: dH = -60.5, dS = -168.8 with initiation
    expected = -60500 / (-168.8 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("AUGCAUGC"), expected)
    assert math.isclose(expected, 22.03, abs_tol=0.01)


def test_u_t_case_and_spaces_are_equivalent():
    a = m13.Tm_NN("AUGCAUGC")
    assert m13.Tm_NN("ATGCATGC") == a
    assert m13.Tm_NN("augc augc") == a


def test_rna_strand_matters():
    # rG/dC is more stable than rC/dG
    assert m13.Tm_NN("GGGGGGGG") > m13.Tm_NN("CCCCCCCC")


def test_custom_table():
    table = {"init": (0.0, 0.0), "AA/TT": (-10.0, -20.0)}
    expected = -20000 / (-40.0 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("AAA", nn_table=table), expected)
    # UU is the same stack read from the other strand
    assert math.isclose(m13.Tm_NN("UUU", nn_table=table), expected)


def test_missing_neighbor_raises():
    try:
        m13.Tm_NN("ACA", nn_table={"init": (0.0, 0.0), "AA/TT": (-10.0, -20.0)})
    except ValueError:
        return
    assert False
