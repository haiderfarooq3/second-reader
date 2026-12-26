import math
import m13


def _tm(dh, ds, k):
    return 1000 * dh / (ds + 1.987 * math.log(k)) - 273.15


def test_initiation_free_energy():
    # Sugimoto et al. (1995): initiation dG37 = 3.1 kcal/mol (dH 1.9, dS -3.9)
    dh, ds = m13.R_DNA_NN1["init"]
    dg = dh - 310.15 * ds / 1000
    assert math.isclose(dg, 3.1, abs_tol=0.06), dg


def test_neighbour_free_energies():
    # Sugimoto et al. (1995), dG37 in kcal/mol for the RNA dinucleotides (U written as T)
    dg37 = dict(AA=-1.0, AC=-2.1, AG=-1.8, AT=-0.9, CA=-0.9, CC=-2.1, CG=-1.7, CT=-0.9,
                GA=-1.3, GC=-2.7, GG=-2.9, GT=-1.1, TA=-0.6, TC=-1.5, TG=-1.6, TT=-0.2)
    for key, (dh, ds) in m13.R_DNA_NN1.items():
        if key != "init":
            assert math.isclose(dh - 310.15 * ds / 1000, dg37[key[:2]], abs_tol=0.06), key


def test_tm_default_table():
    # ACGU + ACGU + ACGU: 3 AC, 3 CG, 3 GU, 2 UA
    # dH = 1.9 - 17.7 - 48.9 - 23.4 - 15.6 = -103.7
    # dS = -3.9 - 36.9 - 141.3 - 64.8 - 46.4 = -293.3
    got = m13.Tm_NN("ACGUACGUACGU")
    assert math.isclose(got, _tm(-103.7, -293.3, 12.5e-9), abs_tol=1e-6), got


def test_tm_own_table():
    table = {"init": (1.0, -2.0), "AC/TG": (-6.0, -12.0), "CG/GC": (-16.0, -47.0)}
    got = m13.Tm_NN("ACG", nn_table=table)
    assert math.isclose(got, _tm(-21.0, -61.0, 12.5e-9), abs_tol=1e-6), got


def test_strand_concentrations():
    # k = dnac1 - dnac2/2 = 75 nM
    table = {"init": (1.0, -2.0), "AC/TG": (-6.0, -12.0), "CG/GC": (-16.0, -47.0)}
    got = m13.Tm_NN("ACG", nn_table=table, dnac1=100, dnac2=50)
    assert math.isclose(got, _tm(-21.0, -61.0, 75e-9), abs_tol=1e-6), got


def test_rna_dna_and_lower_case_letters():
    a = m13.Tm_NN("GCAUUGCAGC")
    assert math.isclose(a, m13.Tm_NN("gcattgcagc"))
    assert math.isclose(a, m13.Tm_NN("GCA UUG CAG C"))


def test_strand_direction_matters():
    # poly(rA) and poly(rU) hybrids are different duplexes
    assert m13.Tm_NN("A" * 20) > m13.Tm_NN("U" * 20)


def test_missing_neighbour():
    try:
        m13.Tm_NN("AC", nn_table={"init": (0.0, 0.0)})
    except ValueError:
        return
    assert False, 'no ValueError'
