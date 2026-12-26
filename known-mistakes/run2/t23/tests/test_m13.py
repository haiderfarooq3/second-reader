import math
import m13

# Sugimoto et al. (1995): initiation dH = 1.9 kcal/mol, dS = -3.9 cal/(mol K)


def _tm(dh, ds, k):
    return 1000 * dh / (ds + 1.987 * math.log(k)) - 273.15


def test_initiation_free_energy():
    # published dG37 of initiation is 3.1 kcal/mol
    dh, ds = m13.R_DNA_NN1["init"]
    dg = dh - 310.15 * ds / 1000
    assert math.isclose(dg, 3.1, abs_tol=0.05), dg


def test_nearest_neighbor_free_energies():
    # published dG37 (kcal/mol) by RNA dinucleotide, 5'->3'
    published = dict(AA=-1.0, AC=-2.1, AG=-1.8, AT=-0.9, CA=-0.9, CC=-2.1, CG=-1.7,
                     CT=-0.9, GA=-1.3, GC=-2.7, GG=-2.9, GT=-1.1, TA=-0.6, TC=-1.5,
                     TG=-1.6, TT=-0.2)
    got = {k[:2]: v[0] - 310.15 * v[1] / 1000 for k, v in m13.R_DNA_NN1.items() if k != "init"}
    assert set(got) == set(published)
    for k in published:
        assert math.isclose(got[k], published[k], abs_tol=0.11), (k, got[k])


def test_tm_of_a_12mer():
    # ACGUACGUACGU: 3x AC, 3x CG, 3x GU, 2x UA
    dh = 1.9 + 3 * (-5.9 - 16.3 - 7.8) + 2 * -7.8
    ds = -3.9 + 3 * (-12.3 - 47.1 - 21.6) + 2 * -23.2
    got = m13.Tm_NN("ACGUACGUACGU")
    want = _tm(dh, ds, 12.5e-9)
    assert math.isclose(got, want, abs_tol=1e-6), (got, want)


def test_tm_with_own_table_and_concentrations():
    table = {"init": (1.0, -5.0), "GC/CG": (-10.0, -25.0), "CG/GC": (-11.0, -28.0)}
    # GCGC: 2x GC, 1x CG; k = (500 - 100) nM
    got = m13.Tm_NN("GCGC", nn_table=table, dnac1=500, dnac2=200)
    assert math.isclose(got, _tm(-30.0, -83.0, 400e-9), rel_tol=1e-9)


def test_reversed_key_is_found():
    # TT/AA is read from the other strand as AA/TT
    table = {"init": (0.0, 0.0), "AA/TT": (-8.0, -22.0)}
    got = m13.Tm_NN("TTT", nn_table=table)
    assert math.isclose(got, _tm(-16.0, -44.0, 12.5e-9), rel_tol=1e-9)


def test_sequence_spelling_does_not_matter():
    a = m13.Tm_NN("ACGUUGCAAC")
    assert m13.Tm_NN("acg ttg-caac") == a


def test_rna_strand_matters():
    # rG-rich/dC-rich is more stable than rC-rich/dG-rich
    assert m13.Tm_NN("GGGAGGGAGG") > m13.Tm_NN("CCTCCCTCCC")


def test_higher_concentration_raises_tm():
    seq = "ACGUUGCAACGG"
    assert m13.Tm_NN(seq, dnac1=1000, dnac2=1000) > m13.Tm_NN(seq)
