"""Tests for m12: Sandia PV array performance model (King et al. 2004, eq. 1 to 10).

The module parameters are invented but have realistic sizes.
"""
import math

import m12


def make_module():
    return dict(Isco=5.0, Impo=4.5, IXO=4.9, IXXO=3.2, Voco=44.0, Vmpo=35.0,
             Aisc=0.0005, Aimp=-0.0003, Bvoco=-0.15, Mbvoc=0.01, Bvmpo=-0.16, Mbvmp=0.02,
             N=1.1, Cells_in_Series=72, C0=1.01, C1=-0.01, C2=0.3, C3=-6.0,
             C4=0.99, C5=0.01, C6=1.1, C7=-0.1)


def test_reference_conditions():
    r = m12.sapm(1000, 25, make_module())
    expected = dict(i_sc=5.0, i_mp=4.5, v_oc=44.0, v_mp=35.0, p_mp=157.5, i_x=4.9, i_xx=3.2)
    for key, value in expected.items():
        assert math.isclose(r[key], value, rel_tol=1e-9), key


def test_currents_at_half_a_sun_and_45_degrees():
    r = m12.sapm(500, 45, make_module())
    # 5 * 0.5 * (1 + 0.0005 * 20)
    assert math.isclose(r['i_sc'], 2.525, rel_tol=1e-9)
    # 4.5 * (1.01*0.5 - 0.01*0.25) * (1 - 0.0003 * 20)
    assert math.isclose(r['i_mp'], 2.2476825, rel_tol=1e-9)


def test_voltages_at_half_a_sun_and_45_degrees():
    r = m12.sapm(500, 45, make_module())
    d = 1.1 * 1.380649e-23 * 318.15 / 1.602176634e-19
    dl = d * math.log(0.5)
    v_oc = 44 + 72 * dl + (-0.15 + 0.01 * 0.5) * 20
    v_mp = 35 + 0.3 * 72 * dl - 6 * 72 * dl ** 2 + (-0.16 + 0.02 * 0.5) * 20
    assert math.isclose(r['v_oc'], v_oc, rel_tol=1e-6)
    assert math.isclose(r['v_mp'], v_mp, rel_tol=1e-6)
    assert math.isclose(r['v_oc'], 39.594934, rel_tol=1e-6)
    assert math.isclose(r['v_mp'], 31.359712, rel_tol=1e-6)


def test_power_is_current_times_voltage():
    r = m12.sapm(500, 45, make_module())
    assert math.isclose(r['p_mp'], 2.2476825 * 31.359711725, rel_tol=1e-6)


def test_fourth_point_i_x():
    # equation 9, with aIsc: 4.9 * (0.99*0.5 + 0.01*0.25) * (1 + 0.0005 * 20)
    assert math.isclose(m12.sapm(500, 45, make_module())['i_x'], 2.4621275, rel_tol=1e-9)


def test_fifth_point_i_xx():
    # equation 10, with aImp: 3.2 * (1.1*0.5 - 0.1*0.25) * (1 - 0.0003 * 20)
    assert math.isclose(m12.sapm(500, 45, make_module())['i_xx'], 1.66992, rel_tol=1e-9)


def test_fifth_point_i_xx_at_reference_temperature():
    # no temperature term: 3.2 * (1.1*0.5 - 0.1*0.25)
    assert math.isclose(m12.sapm(500, 25, make_module())['i_xx'], 1.68, rel_tol=1e-9)


def test_dark_module_gives_zero():
    r = m12.sapm(0, 25, make_module())
    assert all(value == 0 for value in r.values())
