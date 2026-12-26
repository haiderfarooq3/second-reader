"""Tests for m12: Sandia PV array performance model (made-up module)."""
import math

import m12


def module(**changes):
    m = dict(C0=1.01, C1=-0.01, C2=0.3, C3=-5.0, C4=0.99, C5=0.01, C6=1.1,
             C7=-0.1, Isco=5.0, Impo=4.5, Voco=40.0, Vmpo=32.0, Aisc=0.0005,
             Aimp=-0.0003, Bvoco=-0.15, Mbvoc=0.0, Bvmpo=-0.16, Mbvmp=0.0,
             N=1.1, Cells_in_Series=60, IXO=4.9, IXXO=3.2)
    m.update(changes)
    return m


def test_reference_conditions_give_the_module_values():
    out = m12.sapm(1000, 25, module())
    expected = dict(i_sc=5.0, i_mp=4.5, v_oc=40.0, v_mp=32.0, p_mp=144.0,
                    i_x=4.9, i_xx=3.2)
    assert set(out) == set(expected)
    for key, value in expected.items():
        assert math.isclose(out[key], value, rel_tol=1e-9), key


def test_currents_at_half_sun_and_45_degrees():
    out = m12.sapm(500, 45, module())
    # 5 * 0.5 * 1.01
    assert math.isclose(out['i_sc'], 2.525, rel_tol=1e-9)
    # 4.5 * (0.505 - 0.0025) * 0.994
    assert math.isclose(out['i_mp'], 2.2476825, rel_tol=1e-9)
    # 4.9 * (0.495 + 0.0025) * 1.01
    assert math.isclose(out['i_x'], 2.4621275, rel_tol=1e-9)


def test_i_xx_uses_the_imp_temperature_coefficient():
    # King et al. (2004): Ixx = Ixxo (C6 Ee + C7 Ee^2) (1 + Aimp (Tc - 25))
    # 3.2 * (0.55 - 0.025) * (1 - 0.0003 * 20)
    got = m12.sapm(500, 45, module())['i_xx']
    assert math.isclose(got, 1.66992, rel_tol=1e-9), got


def test_voltages_and_power_at_half_sun_and_45_degrees():
    out = m12.sapm(500, 45, module())
    # delta = 1.1 k 318.15 / q = 0.0301573 V, delta ln(0.5) = -0.0209034 V
    # 40 + 60*(-0.0209034) - 0.15*20
    assert math.isclose(out['v_oc'], 35.745779, abs_tol=1e-4)
    # 32 + 0.3*60*(-0.0209034) - 5*60*0.0209034^2 - 0.16*20
    assert math.isclose(out['v_mp'], 28.292644, abs_tol=1e-4)
    assert math.isclose(out['p_mp'], 2.2476825 * 28.292644, abs_tol=1e-3)


def test_irradiance_dependent_voltage_coefficients():
    base = m12.sapm(500, 45, module())
    out = m12.sapm(500, 45, module(Mbvoc=0.02, Mbvmp=-0.03))
    # changes of Mb * (1 - 0.5) * 20
    assert math.isclose(out['v_oc'] - base['v_oc'], 0.2, abs_tol=1e-9)
    assert math.isclose(out['v_mp'] - base['v_mp'], -0.3, abs_tol=1e-9)


def test_no_light_gives_zero():
    out = m12.sapm(0, 25, module())
    for key, value in out.items():
        assert value == 0, key
