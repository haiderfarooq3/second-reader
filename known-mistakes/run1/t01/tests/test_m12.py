import math

import m12


def make_module():
    """A made-up module with round parameters (a new dict on every call)."""
    return {
        'Isco': 5.0, 'Impo': 4.5, 'Voco': 60.0, 'Vmpo': 48.0,
        'Aisc': 0.0005, 'Aimp': -0.0002,
        'Bvoco': -0.2, 'Mbvoc': 0.01, 'Bvmpo': -0.21, 'Mbvmp': 0.02,
        'C0': 1.01, 'C1': -0.01, 'C2': 0.3, 'C3': -7.0,
        'C4': 0.99, 'C5': 0.01, 'C6': 1.1, 'C7': -0.1,
        'N': 1.4, 'Cells_in_Series': 96, 'IXO': 4.9, 'IXXO': 3.2,
    }


def test_reference_conditions():
    out = m12.sapm(1000, 25, make_module())
    for key, want in (('i_sc', 5.0), ('i_mp', 4.5), ('v_oc', 60.0), ('v_mp', 48.0),
                      ('p_mp', 216.0), ('i_x', 4.9), ('i_xx', 3.2)):
        assert math.isclose(out[key], want), key


def test_currents_at_half_irradiance():
    out = m12.sapm(500, 25, make_module())
    assert math.isclose(out['i_sc'], 2.5)
    assert math.isclose(out['i_mp'], 4.5 * (1.01 * 0.5 - 0.01 * 0.25))
    assert math.isclose(out['i_x'], 4.9 * (0.99 * 0.5 + 0.01 * 0.25))
    assert math.isclose(out['i_xx'], 3.2 * (1.1 * 0.5 - 0.1 * 0.25))


def test_voltages_at_half_irradiance():
    # thermal voltage k T / q at 25 degC is 0.025692579 V
    d = 1.4 * 0.025692579121493725 * math.log(0.5)
    out = m12.sapm(500, 25, make_module())
    v_mp = 48.0 + 0.3 * 96 * d - 7.0 * 96 * d ** 2
    assert math.isclose(out['v_oc'], 60.0 + 96 * d, rel_tol=1e-9)
    assert math.isclose(out['v_mp'], v_mp, rel_tol=1e-9)
    assert math.isclose(out['p_mp'], out['i_mp'] * v_mp, rel_tol=1e-9)


def test_temperature_effect_at_full_irradiance():
    out = m12.sapm(1000, 45, make_module())
    assert math.isclose(out['i_sc'], 5.0 * 1.01)
    assert math.isclose(out['i_mp'], 4.5 * 0.996)
    assert math.isclose(out['i_x'], 4.9 * 1.01)
    assert math.isclose(out['v_oc'], 56.0)
    assert math.isclose(out['v_mp'], 43.8)


def test_ixx_uses_the_imp_temperature_coefficient():
    # Fails with the present module, see report.md.
    # King et al. (2004): Ixx = Ixxo (C6 Ee + C7 Ee**2) (1 + Aimp (Tc - To))
    out = m12.sapm(1000, 45, make_module())
    assert math.isclose(out['i_xx'], 3.2 * 0.996)


def test_voltage_coefficients_depend_on_irradiance():
    # at Ee = 0.5 the coefficients are -0.2 + 0.005 and -0.21 + 0.01
    d = 1.4 * (45 + 273.15) * 1.380649e-23 / 1.602176634e-19 * math.log(0.5)
    out = m12.sapm(500, 45, make_module())
    assert math.isclose(out['v_oc'], 60.0 + 96 * d - 0.195 * 20)
    assert math.isclose(out['v_mp'], 48.0 + 28.8 * d - 672 * d ** 2 - 0.2 * 20)


def test_darkness_gives_zero():
    out = m12.sapm(0, 25, make_module())
    for key in ('i_sc', 'i_mp', 'v_oc', 'v_mp', 'p_mp', 'i_x', 'i_xx'):
        assert out[key] == 0, key
