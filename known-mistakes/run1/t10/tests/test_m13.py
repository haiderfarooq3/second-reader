"""Unit tests for m13. Numbers are worked out from the source (m13.md), see expected/m13.json."""
import math

import m13


R = 1.987  # cal/(mol K), from the source


def dH_and_dG37(seq):
    """dH and dG37 (kcal/mol) that the function uses, recovered from Tm at two concentrations.

    Tm = dH/(dS + R ln k) gives 1/T1 - 1/T2 = R ln(k1/k2)/dH, then dG37 = dH - 310.15 dS.
    """
    k1, k2 = 50e-9 / 4, 5000e-9 / 4      # k = CT/4, both strands 25 nM or 2500 nM
    t1 = m13.Tm_NN(seq, dnac1=25, dnac2=25) + 273.15
    t2 = m13.Tm_NN(seq, dnac1=2500, dnac2=2500) + 273.15
    dh = R * math.log(k1 / k2) / (1 / t1 - 1 / t2)      # cal/mol
    ds = dh / t1 - R * math.log(k1)
    return dh / 1000, (dh - 310.15 * ds) / 1000


def own_table():
    """A simple parameter table: every pair -8.0 and -22.0, initiation 1.9 and -3.9."""
    comp = dict(A='T', C='G', G='C', T='A')
    table = {a + b + '/' + comp[a] + comp[b]: (-8.0, -22.0) for a in 'ACGT' for b in 'ACGT'}
    table['init'] = (1.9, -3.9)
    return table


def test_dG37_pairs_A():
    # m13.md, Table line rAA: dG37 = 3.1 - 1.0 (init + pair)
    assert math.isclose(dH_and_dG37('AA')[1], 2.1, rel_tol=0, abs_tol=0.12)
    # m13.md, Table line rAC: dG37 = 3.1 - 2.1 (init + pair)
    assert math.isclose(dH_and_dG37('AC')[1], 1.0, rel_tol=0, abs_tol=0.12)
    # m13.md, Table line rAG: dG37 = 3.1 - 1.8 (init + pair)
    assert math.isclose(dH_and_dG37('AG')[1], 1.3, rel_tol=0, abs_tol=0.12)
    # m13.md, Table line rAU: dG37 = 3.1 - 0.9 (init + pair)
    assert math.isclose(dH_and_dG37('AU')[1], 2.2, rel_tol=0, abs_tol=0.12)


def test_dG37_pairs_C():
    # m13.md, Table line rCA: dG37 = 3.1 - 0.9 (init + pair)
    assert math.isclose(dH_and_dG37('CA')[1], 2.2, rel_tol=0, abs_tol=0.12)
    # m13.md, Table line rCC: dG37 = 3.1 - 2.1 (init + pair)
    assert math.isclose(dH_and_dG37('CC')[1], 1.0, rel_tol=0, abs_tol=0.12)
    # m13.md, Table line rCG: dG37 = 3.1 - 1.7 (init + pair)
    assert math.isclose(dH_and_dG37('CG')[1], 1.4000000000000001, rel_tol=0, abs_tol=0.12)
    # m13.md, Table line rCU: dG37 = 3.1 - 0.9 (init + pair)
    assert math.isclose(dH_and_dG37('CU')[1], 2.2, rel_tol=0, abs_tol=0.12)


def test_dG37_pairs_G():
    # m13.md, Table line rGA: dG37 = 3.1 - 1.3 (init + pair)
    assert math.isclose(dH_and_dG37('GA')[1], 1.8, rel_tol=0, abs_tol=0.12)
    # m13.md, Table line rGC: dG37 = 3.1 - 2.7 (init + pair)
    assert math.isclose(dH_and_dG37('GC')[1], 0.3999999999999999, rel_tol=0, abs_tol=0.12)
    # m13.md, Table line rGG: dG37 = 3.1 - 2.9 (init + pair)
    assert math.isclose(dH_and_dG37('GG')[1], 0.20000000000000018, rel_tol=0, abs_tol=0.12)
    # m13.md, Table line rGU: dG37 = 3.1 - 1.1 (init + pair)
    assert math.isclose(dH_and_dG37('GU')[1], 2.0, rel_tol=0, abs_tol=0.12)


def test_dG37_pairs_U():
    # m13.md, Table line rUA: dG37 = 3.1 - 0.6 (init + pair)
    assert math.isclose(dH_and_dG37('UA')[1], 2.5, rel_tol=0, abs_tol=0.12)
    # m13.md, Table line rUC: dG37 = 3.1 - 1.5 (init + pair)
    assert math.isclose(dH_and_dG37('UC')[1], 1.6, rel_tol=0, abs_tol=0.12)
    # m13.md, Table line rUG: dG37 = 3.1 - 1.6 (init + pair)
    assert math.isclose(dH_and_dG37('UG')[1], 1.5, rel_tol=0, abs_tol=0.12)
    # m13.md, Table line rUU: dG37 = 3.1 - 0.2 (init + pair)
    assert math.isclose(dH_and_dG37('UU')[1], 2.9, rel_tol=0, abs_tol=0.12)


def test_initiation():
    # m13.md, Helix initiation dG37 = +3.1
    assert math.isclose(2 * dH_and_dG37('AA')[1] - dH_and_dG37('AAA')[1], 3.1, rel_tol=0, abs_tol=0.07)
    # m13.md, Helix initiation dH = +1.9
    assert math.isclose(2 * dH_and_dG37('AA')[0] - dH_and_dG37('AAA')[0], 1.9, rel_tol=0, abs_tol=1e-06)


def test_tm_is_37():
    # m13.md, Equations, ln k = dG37/(R 310.15), dG37 = -4.2, k = CT/4
    assert math.isclose(m13.Tm_NN('AGGUC', dnac1=2193912.0098265195, dnac2=2193912.0098265195), 37.0, rel_tol=0, abs_tol=1.5)
    # m13.md, Equations, ln k = dG37/(R 310.15), dG37 = -20.2, k = CT/4
    assert math.isclose(m13.Tm_NN('AACAGAUCCGCUGGUUA', dnac1=1.1634548354283404e-05, dnac2=1.1634548354283404e-05), 37.0, rel_tol=0, abs_tol=1)


def test_tm_is_37_unequal():
    # m13.md, k = CA - CB/2, dG37 = -4.2
    assert math.isclose(m13.Tm_NN('AGGUC', dnac1=1371195.0061415746, dnac2=548478.0024566299), 37.0, rel_tol=0, abs_tol=1.5)


def test_own_table_default():
    # m13.md, Tm = dH/(dS + R ln k) - 273.15, k = CA - CB/2, R = 1.987
    assert math.isclose(m13.Tm_NN('ACGUUGCAAGGC', nn_table=own_table(), dnac1=25, dnac2=25), 32.1058176613073, rel_tol=0, abs_tol=1e-06)


def test_own_table_equal():
    # m13.md, Tm = dH/(dS + R ln k) - 273.15, k = CA - CB/2, R = 1.987
    assert math.isclose(m13.Tm_NN('ACGUUGCAAGGC', nn_table=own_table(), dnac1=1000, dnac2=1000), 40.25008918926585, rel_tol=0, abs_tol=1e-06)


def test_own_table_unequal():
    # m13.md, Tm = dH/(dS + R ln k) - 273.15, k = CA - CB/2, R = 1.987
    assert math.isclose(m13.Tm_NN('GGCAUCUA', nn_table=own_table(), dnac1=500, dnac2=100), 16.250679872034652, rel_tol=0, abs_tol=1e-06)
