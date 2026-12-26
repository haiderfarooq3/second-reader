"""Tests for m12 (Sandia PV array performance model).

The module parameters are made up, with round numbers and C0+C1 = C4+C5 = C6+C7 = 1.
"""
import math

import m12


def test_reference_conditions_return_the_reference_values():
    module = dict(Isco=5.0, Impo=4.5, Voco=60.0, Vmpo=48.0, IXO=4.9, IXXO=3.2,
                  Aisc=0.0005, Aimp=-0.0003, Bvoco=-0.2, Mbvoc=0.01, Bvmpo=-0.21,
                  Mbvmp=0.02, N=1.1, Cells_in_Series=96, C0=1.01, C1=-0.01,
                  C2=0.3, C3=-5.0, C4=0.99, C5=0.01, C6=1.1, C7=-0.1)
    out = m12.sapm(1000, 25, module)
    expected = dict(i_sc=5.0, i_mp=4.5, v_oc=60.0, v_mp=48.0, p_mp=216.0, i_x=4.9, i_xx=3.2)
    assert set(out) == set(expected)
    for k, v in expected.items():
        assert math.isclose(out[k], v, rel_tol=1e-12), k


def test_hot_cell_at_reference_irradiance():
    module = dict(Isco=5.0, Impo=4.5, Voco=60.0, Vmpo=48.0, IXO=4.9, IXXO=3.2,
                  Aisc=0.0005, Aimp=-0.0003, Bvoco=-0.2, Mbvoc=0.01, Bvmpo=-0.21,
                  Mbvmp=0.02, N=1.1, Cells_in_Series=96, C0=1.01, C1=-0.01,
                  C2=0.3, C3=-5.0, C4=0.99, C5=0.01, C6=1.1, C7=-0.1)
    # 20 degrees above reference: factors 1.01 (Aisc) and 0.994 (Aimp)
    out = m12.sapm(1000, 45, module)
    assert math.isclose(out['i_sc'], 5.05)
    assert math.isclose(out['i_mp'], 4.473)
    assert math.isclose(out['v_oc'], 56.0)
    assert math.isclose(out['v_mp'], 43.8)
    assert math.isclose(out['i_x'], 4.949)
    assert math.isclose(out['i_xx'], 3.1808)


def test_currents_at_half_irradiance():
    module = dict(Isco=5.0, Impo=4.5, Voco=60.0, Vmpo=48.0, IXO=4.9, IXXO=3.2,
                  Aisc=0.0005, Aimp=-0.0003, Bvoco=-0.2, Mbvoc=0.01, Bvmpo=-0.21,
                  Mbvmp=0.02, N=1.1, Cells_in_Series=96, C0=1.01, C1=-0.01,
                  C2=0.3, C3=-5.0, C4=0.99, C5=0.01, C6=1.1, C7=-0.1)
    out = m12.sapm(500, 25, module)
    assert math.isclose(out['i_sc'], 2.5)
    assert math.isclose(out['i_mp'], 4.5 * 0.5025)
    assert math.isclose(out['i_x'], 4.9 * 0.4975)
    assert math.isclose(out['i_xx'], 3.2 * 0.525)


def test_voltages_at_half_irradiance():
    module = dict(Isco=5.0, Impo=4.5, Voco=60.0, Vmpo=48.0, IXO=4.9, IXXO=3.2,
                  Aisc=0.0005, Aimp=-0.0003, Bvoco=-0.2, Mbvoc=0.01, Bvmpo=-0.21,
                  Mbvmp=0.02, N=1.1, Cells_in_Series=96, C0=1.01, C1=-0.01,
                  C2=0.3, C3=-5.0, C4=0.99, C5=0.01, C6=1.1, C7=-0.1)
    # thermal voltage kT/q at 25 degC is 25.6926 mV
    x = 1.1 * 0.025692579 * math.log(0.5)
    out = m12.sapm(500, 25, module)
    assert math.isclose(out['v_oc'], 60 + 96 * x, rel_tol=1e-7)
    assert math.isclose(out['v_mp'], 48 + 0.3 * 96 * x - 5 * 96 * x**2, rel_tol=1e-7)


def test_irradiance_dependence_of_the_temperature_coefficients():
    module = dict(Isco=5.0, Impo=4.5, Voco=60.0, Vmpo=48.0, IXO=4.9, IXXO=3.2,
                  Aisc=0.0005, Aimp=-0.0003, Bvoco=-0.2, Mbvoc=0.01, Bvmpo=-0.21,
                  Mbvmp=0.02, N=1.1, Cells_in_Series=96, C0=1.01, C1=-0.01,
                  C2=0.3, C3=-5.0, C4=0.99, C5=0.01, C6=1.1, C7=-0.1)
    # At 500 W/m2: Bvoc = -0.2 + 0.01*0.5, Bvmp = -0.21 + 0.02*0.5; T = 35 degC
    x = 1.1 * 1.380649e-23 * 308.15 / 1.602176634e-19 * math.log(0.5)
    out = m12.sapm(500, 35, module)
    assert math.isclose(out['v_oc'], 60 + 96 * x - 1.95, rel_tol=1e-10)
    assert math.isclose(out['v_mp'], 48 + 28.8 * x - 480 * x**2 - 2.0, rel_tol=1e-10)


def test_power_is_current_times_voltage():
    module = dict(Isco=5.0, Impo=4.5, Voco=60.0, Vmpo=48.0, IXO=4.9, IXXO=3.2,
                  Aisc=0.0005, Aimp=-0.0003, Bvoco=-0.2, Mbvoc=0.01, Bvmpo=-0.21,
                  Mbvmp=0.02, N=1.1, Cells_in_Series=96, C0=1.01, C1=-0.01,
                  C2=0.3, C3=-5.0, C4=0.99, C5=0.01, C6=1.1, C7=-0.1)
    out = m12.sapm(730, 52, module)
    assert math.isclose(out['p_mp'], out['i_mp'] * out['v_mp'])
    assert 0 < out['v_mp'] < out['v_oc'] and 0 < out['i_mp'] < out['i_sc']


def test_night_gives_zero():
    module = dict(Isco=5.0, Impo=4.5, Voco=60.0, Vmpo=48.0, IXO=4.9, IXXO=3.2,
                  Aisc=0.0005, Aimp=-0.0003, Bvoco=-0.2, Mbvoc=0.01, Bvmpo=-0.21,
                  Mbvmp=0.02, N=1.1, Cells_in_Series=96, C0=1.01, C1=-0.01,
                  C2=0.3, C3=-5.0, C4=0.99, C5=0.01, C6=1.1, C7=-0.1)
    out = m12.sapm(0, 10, module)
    assert all(v == 0 for v in out.values()), out
