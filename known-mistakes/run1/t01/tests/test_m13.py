import math

import m13


def test_short_sequence():
    # AG GC CT TT TG GC CA + init: dH = -61.1, dS = -172.2
    want = 1000 * -61.1 / (-172.2 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("AGCTTGCA"), want, rel_tol=1e-9)
    assert math.isclose(want, 20.0946, abs_tol=1e-3)


def test_twenty_mer():
    # sums over the published table: dH = -186.0, dS = -524.5
    assert math.isclose(m13.Tm_NN("CGTTCCAATTTGGGCATGAG"), 58.60275, abs_tol=1e-4)


def test_strand_concentrations():
    # k = (1000 - 50/2) nM
    out = m13.Tm_NN("CGTTCCAATTTGGGCATGAG", dnac1=1000, dnac2=50)
    assert math.isclose(out, 63.80547, abs_tol=1e-4)


def test_table_matches_sugimoto_1995():
    # RNA dinucleotide 5'->3' against DNA
    published = {
        "AA": (-7.8, -21.9), "AC": (-5.9, -12.3), "AG": (-9.1, -23.5), "AT": (-8.3, -23.9),
        "CA": (-9.0, -26.1), "CC": (-9.3, -23.2), "CG": (-16.3, -47.1), "CT": (-7.0, -19.7),
        "GA": (-5.5, -13.5), "GC": (-8.0, -17.1), "GG": (-12.8, -31.9), "GT": (-7.8, -21.6),
        "TA": (-7.8, -23.2), "TC": (-8.6, -22.9), "TG": (-10.4, -28.4), "TT": (-11.5, -36.4),
    }
    other = {"A": "T", "C": "G", "G": "C", "T": "A"}
    for pair, values in published.items():
        assert m13.R_DNA_NN1[pair + "/" + other[pair[0]] + other[pair[1]]] == values, pair


def test_u_and_lower_case_are_accepted():
    assert m13.Tm_NN("agcuugca") == m13.Tm_NN("AGCTTGCA")


def test_rna_strand_matters():
    # rA/dT and rU/dA stacks differ: Tm from dH, dS = (-52.7, -157.2) and (-78.6, -258.7)
    ln_k = 1.987 * math.log(12.5e-9)
    assert math.isclose(m13.Tm_NN("AAAAAAAA"), 1000 * -52.7 / (-157.2 + ln_k) - 273.15, rel_tol=1e-9)
    assert math.isclose(m13.Tm_NN("UUUUUUUU"), 1000 * -78.6 / (-258.7 + ln_k) - 273.15, rel_tol=1e-9)


def test_own_table():
    table = {"init": (0.0, 0.0), "AC/TG": (-10.0, -20.0), "CA/GT": (-10.0, -20.0)}
    want = 1000 * -20.0 / (-40.0 + 1.987 * math.log(12.5e-9)) - 273.15
    assert math.isclose(m13.Tm_NN("ACA", nn_table=table), want)
