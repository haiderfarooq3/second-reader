import math
import m12


def _module(**changes):
    m = dict(Isco=5.0, Impo=4.5, Voco=40.0, Vmpo=32.0, Aisc=0.001, Aimp=-0.0005,
             Bvoco=-0.15, Mbvoc=0.02, Bvmpo=-0.14, Mbvmp=0.01, N=1.2, Cells_in_Series=60,
             IXO=4.8, IXXO=3.2, C0=1.01, C1=-0.01, C2=0.3, C3=-5.0, C4=0.98, C5=0.02,
             C6=1.1, C7=-0.1)
    m.update(changes)
    return m


def test_reference_conditions_return_reference_values():
    out = m12.sapm(1000, 25, _module())
    for key, want in dict(i_sc=5.0, i_mp=4.5, v_oc=40.0, v_mp=32.0, p_mp=144.0,
                          i_x=4.8, i_xx=3.2).items():
        assert math.isclose(out[key], want), (key, out[key])


def test_currents_at_half_irradiance():
    out = m12.sapm(500, 25, _module())
    assert math.isclose(out['i_sc'], 2.5)
    assert math.isclose(out['i_mp'], 4.5 * (0.505 - 0.0025))
    assert math.isclose(out['i_x'], 4.8 * (0.49 + 0.005))
    assert math.isclose(out['i_xx'], 3.2 * (0.55 - 0.025))


def test_voltages_at_half_irradiance():
    # kT/q at 25 degC = 0.02569258 V
    out = m12.sapm(500, 25, _module())
    x = 1.2 * 0.02569258 * math.log(0.5)
    assert math.isclose(out['v_oc'], 40 + 60 * x, rel_tol=1e-7)
    assert math.isclose(out['v_mp'], 32 + 0.3 * 60 * x - 5 * 60 * x ** 2, rel_tol=1e-7)


def test_temperature_coefficients_at_full_irradiance():
    out = m12.sapm(1000, 45, _module())
    assert math.isclose(out['i_sc'], 5.0 * 1.02)
    assert math.isclose(out['i_x'], 4.8 * 1.02)
    assert math.isclose(out['i_mp'], 4.5 * 0.99)
    assert math.isclose(out['i_xx'], 3.2 * 0.99)
    assert math.isclose(out['v_oc'], 40 - 3.0)
    assert math.isclose(out['v_mp'], 32 - 2.8)


def test_voltage_coefficients_depend_on_irradiance():
    # Bvoc = -0.15 + 0.02*0.5 = -0.14, Bvmp = -0.14 + 0.01*0.5 = -0.135
    out = m12.sapm(500, 45, _module())
    x = 1.2 * 8.617333262e-5 * 318.15 * math.log(0.5)
    assert math.isclose(out['v_oc'], 40 + 60 * x - 2.8, rel_tol=1e-8)
    assert math.isclose(out['v_mp'], 32 + 18 * x - 300 * x ** 2 - 2.7, rel_tol=1e-8)


def test_power_is_current_times_voltage():
    out = m12.sapm(700, 40, _module())
    assert math.isclose(out['p_mp'], out['i_mp'] * out['v_mp'])


def test_no_light():
    # holds for C2 > 0 and C3 < 0, see report.md for other signs
    out = m12.sapm(0, 25, _module())
    assert all(v == 0 for v in out.values()), out
