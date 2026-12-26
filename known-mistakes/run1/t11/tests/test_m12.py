"""Tests for m12. Made-up module with round parameters; expected values from m12.md.

rel_tol 1e-5 for voltages allows both sets of k and q named in m12.md.
"""
import math

import m12


def _module():
    return dict(Isco=5.0, Impo=4.5, IXO=4.9, IXXO=3.2, Voco=44.0, Vmpo=35.0,
                Aisc=0.0005, Aimp=-0.0003, Bvoco=-0.15, Mbvoc=0.01, Bvmpo=-0.16, Mbvmp=0.02,
                N=1.2, Cells_in_Series=72, C0=1.01, C1=-0.01, C2=0.3, C3=-6.0,
                C4=0.99, C5=0.01, C6=1.1, C7=-0.1)


def test_reference_conditions():
    r = m12.sapm(1000, 25, _module())
    expected = dict(i_sc=5.0, i_mp=4.5, v_oc=44.0, v_mp=35.0, p_mp=157.5, i_x=4.9, i_xx=3.2)
    assert set(r) == set(expected)
    for key in expected:
        assert math.isclose(r[key], expected[key], rel_tol=1e-9), key


def test_currents_at_half_sun_45_degc():
    r = m12.sapm(500, 45, _module())
    assert math.isclose(r['i_sc'], 5 * 0.5 * 1.01)
    assert math.isclose(r['i_mp'], 4.5 * (0.505 - 0.0025) * 0.994)
    assert math.isclose(r['i_x'], 4.9 * (0.495 + 0.0025) * 1.01)
    assert math.isclose(r['i_xx'], 3.2 * (0.55 - 0.025) * 0.994)


def test_voltages_at_half_sun_45_degc():
    r = m12.sapm(500, 45, _module())
    d_ln = 1.2 * 1.380649e-23 * 318.15 / 1.602176634e-19 * math.log(0.5)
    v_oc = 44 + 72 * d_ln + (-0.15 + 0.01 * 0.5) * 20
    v_mp = 35 + 0.3 * 72 * d_ln - 6 * 72 * d_ln ** 2 + (-0.16 + 0.02 * 0.5) * 20
    assert math.isclose(r['v_oc'], v_oc, rel_tol=1e-5)
    assert math.isclose(r['v_mp'], v_mp, rel_tol=1e-5)
    assert math.isclose(r['v_oc'], 39.45811, rel_tol=1e-5)
    assert math.isclose(r['v_mp'], 31.28278, rel_tol=1e-5)


def test_power_is_current_times_voltage():
    r = m12.sapm(500, 45, _module())
    assert math.isclose(r['p_mp'], 2.2476825 * 31.282783, rel_tol=1e-5)


def test_temperature_effect_at_full_sun():
    # Ee = 1: no logarithm and no Mb terms; 10 K above the reference
    r = m12.sapm(1000, 35, _module())
    assert math.isclose(r['i_sc'], 5 * 1.005)
    assert math.isclose(r['i_mp'], 4.5 * 0.997)
    assert math.isclose(r['v_oc'], 44 - 1.5)
    assert math.isclose(r['v_mp'], 35 - 1.6)


def test_dark_module_gives_zero():
    r = m12.sapm(0, 25, _module())
    assert all(value == 0 for value in r.values())
