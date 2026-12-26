"""Tests for m12 with a made-up 72-cell module (C0+C1 = C4+C5 = C6+C7 = 1, so the
reference condition 1000 W/m2 and 25 C returns the rated values)."""
import math

import m12


def test_reference_condition():
    module = dict(
        Isco=5.0, Impo=4.5, Voco=44.0, Vmpo=35.0, IXO=4.9, IXXO=3.2,
        Aisc=0.0005, Aimp=-0.0002, Bvoco=-0.15, Mbvoc=0.01, Bvmpo=-0.16, Mbvmp=0.02,
        N=1.2, Cells_in_Series=72,
        C0=1.01, C1=-0.01, C2=0.3, C3=-6.0, C4=0.99, C5=0.01, C6=1.1, C7=-0.1)
    r = m12.sapm(1000, 25, module)
    want = dict(i_sc=5.0, i_mp=4.5, v_oc=44.0, v_mp=35.0, p_mp=157.5, i_x=4.9, i_xx=3.2)
    assert set(r) == set(want)
    for key in want:
        assert math.isclose(r[key], want[key], rel_tol=1e-12), key


def test_temperature_at_full_sun():
    module = dict(
        Isco=5.0, Impo=4.5, Voco=44.0, Vmpo=35.0, IXO=4.9, IXXO=3.2,
        Aisc=0.0005, Aimp=-0.0002, Bvoco=-0.15, Mbvoc=0.01, Bvmpo=-0.16, Mbvmp=0.02,
        N=1.2, Cells_in_Series=72,
        C0=1.01, C1=-0.01, C2=0.3, C3=-6.0, C4=0.99, C5=0.01, C6=1.1, C7=-0.1)
    # 20 degrees above reference
    r = m12.sapm(1000, 45, module)
    assert math.isclose(r['i_sc'], 5.0 * 1.01)
    assert math.isclose(r['i_mp'], 4.5 * 0.996)
    assert math.isclose(r['v_oc'], 44.0 - 3.0)
    assert math.isclose(r['v_mp'], 35.0 - 3.2)
    assert math.isclose(r['i_x'], 4.9 * 1.01)
    assert math.isclose(r['i_xx'], 3.2 * 0.996)


def test_currents_at_half_sun():
    module = dict(
        Isco=5.0, Impo=4.5, Voco=44.0, Vmpo=35.0, IXO=4.9, IXXO=3.2,
        Aisc=0.0005, Aimp=-0.0002, Bvoco=-0.15, Mbvoc=0.01, Bvmpo=-0.16, Mbvmp=0.02,
        N=1.2, Cells_in_Series=72,
        C0=1.01, C1=-0.01, C2=0.3, C3=-6.0, C4=0.99, C5=0.01, C6=1.1, C7=-0.1)
    r = m12.sapm(500, 25, module)
    assert math.isclose(r['i_sc'], 2.5)
    assert math.isclose(r['i_mp'], 4.5 * (0.505 - 0.0025))
    assert math.isclose(r['i_x'], 4.9 * (0.495 + 0.0025))
    assert math.isclose(r['i_xx'], 3.2 * (0.55 - 0.025))


def test_voltages_at_half_sun():
    module = dict(
        Isco=5.0, Impo=4.5, Voco=44.0, Vmpo=35.0, IXO=4.9, IXXO=3.2,
        Aisc=0.0005, Aimp=-0.0002, Bvoco=-0.15, Mbvoc=0.01, Bvmpo=-0.16, Mbvmp=0.02,
        N=1.2, Cells_in_Series=72,
        C0=1.01, C1=-0.01, C2=0.3, C3=-6.0, C4=0.99, C5=0.01, C6=1.1, C7=-0.1)
    # kT/q at 25 C is 0.0256926 V
    x = 1.2 * 0.0256926 * math.log(0.5)
    r = m12.sapm(500, 25, module)
    assert math.isclose(r['v_oc'], 44.0 + 72 * x, rel_tol=1e-6)
    assert math.isclose(r['v_mp'], 35.0 + 0.3 * 72 * x - 6.0 * 72 * x * x, rel_tol=1e-6)


def test_irradiance_dependence_of_temperature_coefficients():
    module = dict(
        Isco=5.0, Impo=4.5, Voco=44.0, Vmpo=35.0, IXO=4.9, IXXO=3.2,
        Aisc=0.0005, Aimp=-0.0002, Bvoco=-0.15, Mbvoc=0.01, Bvmpo=-0.16, Mbvmp=0.02,
        N=1.2, Cells_in_Series=72,
        C0=1.01, C1=-0.01, C2=0.3, C3=-6.0, C4=0.99, C5=0.01, C6=1.1, C7=-0.1)
    # at half sun: Bvoc = -0.15 + 0.005, Bvmp = -0.16 + 0.01; kT/q at 45 C is 0.0274160 V
    x = 1.2 * 0.0274160 * math.log(0.5)
    r = m12.sapm(500, 45, module)
    assert math.isclose(r['v_oc'], 44.0 + 72 * x - 0.145 * 20, rel_tol=1e-6)
    assert math.isclose(r['v_mp'], 35.0 + 0.3 * 72 * x - 6.0 * 72 * x * x - 0.15 * 20, rel_tol=1e-6)


def test_power_is_current_times_voltage():
    module = dict(
        Isco=5.0, Impo=4.5, Voco=44.0, Vmpo=35.0, IXO=4.9, IXXO=3.2,
        Aisc=0.0005, Aimp=-0.0002, Bvoco=-0.15, Mbvoc=0.01, Bvmpo=-0.16, Mbvmp=0.02,
        N=1.2, Cells_in_Series=72,
        C0=1.01, C1=-0.01, C2=0.3, C3=-6.0, C4=0.99, C5=0.01, C6=1.1, C7=-0.1)
    r = m12.sapm(700, 40, module)
    assert math.isclose(r['p_mp'], r['i_mp'] * r['v_mp'])
    assert 0 < r['v_mp'] < r['v_oc'] and 0 < r['i_mp'] < r['i_sc']


def test_dark_module():
    module = dict(
        Isco=5.0, Impo=4.5, Voco=44.0, Vmpo=35.0, IXO=4.9, IXXO=3.2,
        Aisc=0.0005, Aimp=-0.0002, Bvoco=-0.15, Mbvoc=0.01, Bvmpo=-0.16, Mbvmp=0.02,
        N=1.2, Cells_in_Series=72,
        C0=1.01, C1=-0.01, C2=0.3, C3=-6.0, C4=0.99, C5=0.01, C6=1.1, C7=-0.1)
    r = m12.sapm(0, 25, module)
    assert all(r[key] == 0 for key in ('i_sc', 'i_mp', 'v_oc', 'v_mp', 'p_mp', 'i_x', 'i_xx'))
