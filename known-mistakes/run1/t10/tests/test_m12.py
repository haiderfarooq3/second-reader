"""Unit tests for m12. Numbers are worked out from the source (m12.md), see expected/m12.json."""
import math

import m12


def test_reference_conditions():
    module = dict(Isco=5.09, Impo=4.55, IXO=4.8, IXXO=3.2,
                  Voco=48.3, Vmpo=39.7, Aisc=0.0004, Aimp=0.0002, Bvoco=-0.15, Mbvoc=0.01, Bvmpo=-0.17, Mbvmp=-0.02,
                  N=1.25, Cells_in_Series=72, C0=1.02, C1=-0.02, C2=0.25, C3=-7.0,
                  C4=0.97, C5=0.03, C6=1.13, C7=-0.13)
    r = m12.sapm(1000.0, 25.0, module)
    # m12.md, Equation 7, Isc
    assert math.isclose(r['i_sc'], 5.09, rel_tol=0, abs_tol=5.1e-05)
    # m12.md, Equation 2, Imp
    assert math.isclose(r['i_mp'], 4.55, rel_tol=0, abs_tol=4.6e-05)
    # m12.md, Equation 3, Voc, with 8 and bVoc(Ee)
    assert math.isclose(r['v_oc'], 48.3, rel_tol=0, abs_tol=0.00048)
    # m12.md, Equation 4, Vmp, with 8 and bVmp(Ee)
    assert math.isclose(r['v_mp'], 39.7, rel_tol=0, abs_tol=0.0004)
    # m12.md, Equation 5, Pmp
    assert math.isclose(r['p_mp'], 180.63500000000002, rel_tol=0, abs_tol=0.0018)
    # m12.md, Equation 9, Ix
    assert math.isclose(r['i_x'], 4.8, rel_tol=0, abs_tol=4.8e-05)
    # m12.md, Equation 10, Ixx
    assert math.isclose(r['i_xx'], 3.1999999999999997, rel_tol=0, abs_tol=3.2e-05)


def test_half_sun_warm_currents():
    module = dict(Isco=5.09, Impo=4.55, IXO=4.8, IXXO=3.2,
                  Voco=48.3, Vmpo=39.7, Aisc=0.0004, Aimp=0.0002, Bvoco=-0.15, Mbvoc=0.01, Bvmpo=-0.17, Mbvmp=-0.02,
                  N=1.25, Cells_in_Series=72, C0=1.02, C1=-0.02, C2=0.25, C3=-7.0,
                  C4=0.97, C5=0.03, C6=1.13, C7=-0.13)
    r = m12.sapm(500.0, 50.0, module)
    # m12.md, Equation 7, Isc
    assert math.isclose(r['i_sc'], 2.57045, rel_tol=0, abs_tol=2.6e-05)
    # m12.md, Equation 2, Imp
    assert math.isclose(r['i_mp'], 2.3092387499999996, rel_tol=0, abs_tol=2.3e-05)
    # m12.md, Equation 9, Ix
    assert math.isclose(r['i_x'], 2.3876399999999998, rel_tol=0, abs_tol=2.4e-05)
    # m12.md, Equation 10, Ixx
    assert math.isclose(r['i_xx'], 1.7125199999999998, rel_tol=0, abs_tol=1.7e-05)


def test_half_sun_warm_voltages():
    module = dict(Isco=5.09, Impo=4.55, IXO=4.8, IXXO=3.2,
                  Voco=48.3, Vmpo=39.7, Aisc=0.0004, Aimp=0.0002, Bvoco=-0.15, Mbvoc=0.01, Bvmpo=-0.17, Mbvmp=-0.02,
                  N=1.25, Cells_in_Series=72, C0=1.02, C1=-0.02, C2=0.25, C3=-7.0,
                  C4=0.97, C5=0.03, C6=1.13, C7=-0.13)
    r = m12.sapm(500.0, 50.0, module)
    # m12.md, Equation 3, Voc, with 8 and bVoc(Ee)
    assert math.isclose(r['v_oc'], 42.93781920415301, rel_tol=0, abs_tol=0.00043)
    # m12.md, Equation 4, Vmp, with 8 and bVmp(Ee)
    assert math.isclose(r['v_mp'], 34.472307859063015, rel_tol=0, abs_tol=0.00034)
    # m12.md, Equation 5, Pmp
    assert math.isclose(r['p_mp'], 79.60478911007783, rel_tol=0, abs_tol=0.0008)


def test_low_light_cold():
    module = dict(Isco=5.09, Impo=4.55, IXO=4.8, IXXO=3.2,
                  Voco=48.3, Vmpo=39.7, Aisc=0.0004, Aimp=0.0002, Bvoco=-0.15, Mbvoc=0.01, Bvmpo=-0.17, Mbvmp=-0.02,
                  N=1.25, Cells_in_Series=72, C0=1.02, C1=-0.02, C2=0.25, C3=-7.0,
                  C4=0.97, C5=0.03, C6=1.13, C7=-0.13)
    r = m12.sapm(200.0, 5.0, module)
    # m12.md, Equation 7, Isc
    assert math.isclose(r['i_sc'], 1.009856, rel_tol=0, abs_tol=1e-05)
    # m12.md, Equation 2, Imp
    assert math.isclose(r['i_mp'], 0.9208617600000001, rel_tol=0, abs_tol=9.2e-06)
    # m12.md, Equation 3, Voc, with 8 and bVoc(Ee)
    assert math.isclose(r['v_oc'], 47.668088149899205, rel_tol=0, abs_tol=0.00048)
    # m12.md, Equation 4, Vmp, with 8 and bVmp(Ee)
    assert math.isclose(r['v_mp'], 41.38008865880686, rel_tol=0, abs_tol=0.00041)
    # m12.md, Equation 5, Pmp
    assert math.isclose(r['p_mp'], 38.10534127130493, rel_tol=0, abs_tol=0.00038)
    # m12.md, Equation 9, Ix
    assert math.isclose(r['i_x'], 0.92946432, rel_tol=0, abs_tol=9.3e-06)
    # m12.md, Equation 10, Ixx
    assert math.isclose(r['i_xx'], 0.70373376, rel_tol=0, abs_tol=7e-06)


def test_bright_hot():
    module = dict(Isco=5.09, Impo=4.55, IXO=4.8, IXXO=3.2,
                  Voco=48.3, Vmpo=39.7, Aisc=0.0004, Aimp=0.0002, Bvoco=-0.15, Mbvoc=0.01, Bvmpo=-0.17, Mbvmp=-0.02,
                  N=1.25, Cells_in_Series=72, C0=1.02, C1=-0.02, C2=0.25, C3=-7.0,
                  C4=0.97, C5=0.03, C6=1.13, C7=-0.13)
    r = m12.sapm(1100.0, 65.0, module)
    # m12.md, Equation 7, Isc
    assert math.isclose(r['i_sc'], 5.6885840000000005, rel_tol=0, abs_tol=5.7e-05)
    # m12.md, Equation 2, Imp
    assert math.isclose(r['i_mp'], 5.034949920000001, rel_tol=0, abs_tol=5e-05)
    # m12.md, Equation 3, Voc, with 8 and bVoc(Ee)
    assert math.isclose(r['v_oc'], 42.50995629518543, rel_tol=0, abs_tol=0.00043)
    # m12.md, Equation 4, Vmp, with 8 and bVmp(Ee)
    assert math.isclose(r['v_mp'], 33.036414809261366, rel_tol=0, abs_tol=0.00033)
    # m12.md, Equation 5, Pmp
    assert math.isclose(r['p_mp'], 166.33669410097735, rel_tol=0, abs_tol=0.0017)
    # m12.md, Equation 9, Ix
    assert math.isclose(r['i_x'], 5.380573439999999, rel_tol=0, abs_tol=5.4e-05)
    # m12.md, Equation 10, Ixx
    assert math.isclose(r['i_xx'], 3.50203392, rel_tol=0, abs_tol=3.5e-05)


def test_low_light_reference_temperature():
    module = dict(Isco=5.09, Impo=4.55, IXO=4.8, IXXO=3.2,
                  Voco=48.3, Vmpo=39.7, Aisc=0.0004, Aimp=0.0002, Bvoco=-0.15, Mbvoc=0.01, Bvmpo=-0.17, Mbvmp=-0.02,
                  N=1.25, Cells_in_Series=72, C0=1.02, C1=-0.02, C2=0.25, C3=-7.0,
                  C4=0.97, C5=0.03, C6=1.13, C7=-0.13)
    r = m12.sapm(100.0, 25.0, module)
    # m12.md, Equation 3, Voc, with 8 and bVoc(Ee)
    assert math.isclose(r['v_oc'], 42.975658528369586, rel_tol=0, abs_tol=0.00043)
    # m12.md, Equation 4, Vmp, with 8 and bVmp(Ee)
    assert math.isclose(r['v_mp'], 35.61279956618039, rel_tol=0, abs_tol=0.00036)
    # m12.md, Equation 5, Pmp
    assert math.isclose(r['p_mp'], 16.495492631059097, rel_tol=0, abs_tol=0.00016)


def test_negative_voltage_is_zero():
    module = dict(Isco=5.09, Impo=4.55, IXO=4.8, IXXO=3.2,
                  Voco=1.0, Vmpo=0.5, Aisc=0.0004, Aimp=0.0002, Bvoco=-0.15, Mbvoc=0.01, Bvmpo=-0.17, Mbvmp=-0.02,
                  N=1.25, Cells_in_Series=72, C0=1.02, C1=-0.02, C2=0.25, C3=-7.0,
                  C4=0.97, C5=0.03, C6=1.13, C7=-0.13)
    r = m12.sapm(100.0, 45.0, module)
    # m12.md, Equation 3, Voc, with 8 and bVoc(Ee), card: voltage below zero is 0
    assert math.isclose(r['v_oc'], 0, rel_tol=0, abs_tol=1e-09)
    # m12.md, Equation 4, Vmp, with 8 and bVmp(Ee), card: voltage below zero is 0
    assert math.isclose(r['v_mp'], 0, rel_tol=0, abs_tol=1e-09)
    # m12.md, Equation 5, Pmp, card: voltage below zero is 0
    assert math.isclose(r['p_mp'], 0.0, rel_tol=0, abs_tol=1e-09)
