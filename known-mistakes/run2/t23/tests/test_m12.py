import math
import m12


def _module(**changes):
    m = dict(Isco=5.0, Impo=4.5, Voco=40.0, Vmpo=32.0, Aisc=0.001, Aimp=-0.0005,
             Bvoco=-0.15, Mbvoc=0.0, Bvmpo=-0.16, Mbvmp=0.0, N=1.2,
             Cells_in_Series=60, C0=1.01, C1=-0.01, C2=0.3, C3=-7.0,
             C4=0.99, C5=0.01, C6=1.12, C7=-0.12, IXO=4.9, IXXO=3.2)
    m.update(changes)
    return m


def test_reference_conditions_return_the_rated_values():
    out = m12.sapm(1000, 25, _module())
    want = dict(i_sc=5.0, i_mp=4.5, v_oc=40.0, v_mp=32.0, p_mp=144.0, i_x=4.9, i_xx=3.2)
    assert set(out) == set(want)
    for k in want:
        assert math.isclose(out[k], want[k], rel_tol=1e-12), k


def test_currents_at_half_irradiance():
    out = m12.sapm(500, 25, _module())
    assert math.isclose(out['i_sc'], 2.5)
    assert math.isclose(out['i_mp'], 4.5 * (0.505 - 0.0025))
    assert math.isclose(out['i_x'], 4.9 * (0.495 + 0.0025))
    assert math.isclose(out['i_xx'], 3.2 * (0.56 - 0.03))


def test_voltages_at_half_irradiance():
    # kT/q at 25 degC = 0.025692579 V
    out = m12.sapm(500, 25, _module())
    x = 1.2 * 0.025692579 * math.log(0.5)
    assert math.isclose(out['v_oc'], 40 + 60 * x, rel_tol=1e-8)
    assert math.isclose(out['v_mp'], 32 + 0.3 * 60 * x - 7 * 60 * x ** 2, rel_tol=1e-8)
    assert math.isclose(out['p_mp'], out['i_mp'] * out['v_mp'])


def test_temperature_coefficients():
    # 20 degrees above reference; i_x follows Aisc, i_xx follows Aimp
    out = m12.sapm(1000, 45, _module())
    assert math.isclose(out['i_sc'], 5.0 * 1.02)
    assert math.isclose(out['i_mp'], 4.5 * 0.99)
    assert math.isclose(out['v_oc'], 37.0)
    assert math.isclose(out['v_mp'], 28.8)
    assert math.isclose(out['i_x'], 4.9 * 1.02)
    assert math.isclose(out['i_xx'], 3.2 * 0.99)


def test_irradiance_dependence_of_voltage_coefficients():
    # at Ee = 0.5 the coefficients change by 0.5 * Mb; 10 degrees above reference
    a = m12.sapm(500, 35, _module())
    b = m12.sapm(500, 35, _module(Mbvoc=0.02, Mbvmp=-0.04))
    assert math.isclose(b['v_oc'] - a['v_oc'], 0.1, rel_tol=1e-9)
    assert math.isclose(b['v_mp'] - a['v_mp'], -0.2, rel_tol=1e-9)


def test_no_light():
    out = m12.sapm(0, 25, _module())
    assert all(v == 0 for v in out.values()), out


def test_voltage_is_never_negative():
    out = m12.sapm(1000, 400, _module())
    assert out['v_oc'] == 0 and out['v_mp'] == 0
