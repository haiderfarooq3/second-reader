"""Tests for m12: Sandia PV array performance model (King et al. 2004, SAND2004-3535)."""
import math

import m12


def test_reference_conditions():
    # at 1000 W/m2 and 25 C the model returns the reference values (C0+C1 = C4+C5 = C6+C7 = 1)
    module = {
        'Isco': 5.0, 'Impo': 4.5, 'Voco': 60.0, 'Vmpo': 48.0, 'IXO': 4.9, 'IXXO': 3.2,
        'Aisc': 0.0004, 'Aimp': 0.0002, 'Bvoco': -0.22, 'Mbvoc': 0.0, 'Bvmpo': -0.24, 'Mbvmp': 0.0,
        'C0': 1.01, 'C1': -0.01, 'C2': 0.28, 'C3': -7.2, 'C4': 0.99, 'C5': 0.01, 'C6': 1.15, 'C7': -0.15,
        'N': 1.4, 'Cells_in_Series': 96}
    out = m12.sapm(1000, 25, module)
    expected = {'i_sc': 5.0, 'i_mp': 4.5, 'v_oc': 60.0, 'v_mp': 48.0, 'p_mp': 216.0, 'i_x': 4.9, 'i_xx': 3.2}
    assert set(out) == set(expected)
    for key in expected:
        assert math.isclose(out[key], expected[key]), key


def test_currents_at_half_irradiance():
    module = {
        'Isco': 5.0, 'Impo': 4.5, 'Voco': 60.0, 'Vmpo': 48.0, 'IXO': 4.9, 'IXXO': 3.2,
        'Aisc': 0.0004, 'Aimp': 0.0002, 'Bvoco': -0.22, 'Mbvoc': 0.0, 'Bvmpo': -0.24, 'Mbvmp': 0.0,
        'C0': 1.01, 'C1': -0.01, 'C2': 0.28, 'C3': -7.2, 'C4': 0.99, 'C5': 0.01, 'C6': 1.15, 'C7': -0.15,
        'N': 1.4, 'Cells_in_Series': 96}
    out = m12.sapm(500, 25, module)
    assert math.isclose(out['i_sc'], 2.5)
    assert math.isclose(out['i_mp'], 4.5 * (0.505 - 0.0025))
    assert math.isclose(out['i_x'], 4.9 * (0.495 + 0.0025))
    assert math.isclose(out['i_xx'], 3.2 * (0.575 - 0.0375))


def test_temperature_coefficients():
    # 20 C above the reference
    module = {
        'Isco': 5.0, 'Impo': 4.5, 'Voco': 60.0, 'Vmpo': 48.0, 'IXO': 4.9, 'IXXO': 3.2,
        'Aisc': 0.0004, 'Aimp': 0.0002, 'Bvoco': -0.22, 'Mbvoc': 0.0, 'Bvmpo': -0.24, 'Mbvmp': 0.0,
        'C0': 1.01, 'C1': -0.01, 'C2': 0.28, 'C3': -7.2, 'C4': 0.99, 'C5': 0.01, 'C6': 1.15, 'C7': -0.15,
        'N': 1.4, 'Cells_in_Series': 96}
    out = m12.sapm(1000, 45, module)
    assert math.isclose(out['i_sc'], 5.0 * 1.008)
    assert math.isclose(out['i_mp'], 4.5 * 1.004)
    assert math.isclose(out['i_x'], 4.9 * 1.008)
    assert math.isclose(out['i_xx'], 3.2 * 1.004)
    assert math.isclose(out['v_oc'], 60.0 - 4.4)
    assert math.isclose(out['v_mp'], 48.0 - 4.8)


def test_open_circuit_voltage_at_half_irradiance():
    module = {
        'Isco': 5.0, 'Impo': 4.5, 'Voco': 60.0, 'Vmpo': 48.0, 'IXO': 4.9, 'IXXO': 3.2,
        'Aisc': 0.0004, 'Aimp': 0.0002, 'Bvoco': -0.22, 'Mbvoc': 0.0, 'Bvmpo': -0.24, 'Mbvmp': 0.0,
        'C0': 1.01, 'C1': -0.01, 'C2': 0.28, 'C3': -7.2, 'C4': 0.99, 'C5': 0.01, 'C6': 1.15, 'C7': -0.15,
        'N': 1.4, 'Cells_in_Series': 96}
    delta = 1.4 * 8.617333262e-5 * 298.15  # N * k/q * T
    expected = 60.0 + 96 * delta * math.log(0.5)
    assert math.isclose(m12.sapm(500, 25, module)['v_oc'], expected, rel_tol=1e-8)


def test_irradiance_dependent_voltage_coefficients():
    module = {
        'Isco': 5.0, 'Impo': 4.5, 'Voco': 60.0, 'Vmpo': 48.0, 'IXO': 4.9, 'IXXO': 3.2,
        'Aisc': 0.0004, 'Aimp': 0.0002, 'Bvoco': -0.22, 'Mbvoc': 0.0, 'Bvmpo': -0.24, 'Mbvmp': 0.0,
        'C0': 1.01, 'C1': -0.01, 'C2': 0.28, 'C3': -7.2, 'C4': 0.99, 'C5': 0.01, 'C6': 1.15, 'C7': -0.15,
        'N': 1.4, 'Cells_in_Series': 96}
    base = m12.sapm(500, 45, module)
    module['Mbvoc'] = -0.02
    module['Mbvmp'] = -0.04
    out = m12.sapm(500, 45, module)
    # Mb * (1 - 0.5) * 20 K
    assert math.isclose(out['v_oc'] - base['v_oc'], -0.2, rel_tol=1e-9)
    assert math.isclose(out['v_mp'] - base['v_mp'], -0.4, rel_tol=1e-9)


def test_max_power_voltage_at_half_irradiance():
    # Vmp = Vmpo + C2*Ns*delta*ln(Ee) + C3*Ns*(delta*ln(Ee))^2
    # Fails while the module leaves the number of cells Ns out of the C3 term.
    module = {
        'Isco': 5.0, 'Impo': 4.5, 'Voco': 60.0, 'Vmpo': 48.0, 'IXO': 4.9, 'IXXO': 3.2,
        'Aisc': 0.0004, 'Aimp': 0.0002, 'Bvoco': -0.22, 'Mbvoc': 0.0, 'Bvmpo': -0.24, 'Mbvmp': 0.0,
        'C0': 1.01, 'C1': -0.01, 'C2': 0.28, 'C3': -7.2, 'C4': 0.99, 'C5': 0.01, 'C6': 1.15, 'C7': -0.15,
        'N': 1.4, 'Cells_in_Series': 96}
    x = 1.4 * 8.617333262e-5 * 298.15 * math.log(0.5)
    expected = 48.0 + 0.28 * 96 * x - 7.2 * 96 * x ** 2
    out = m12.sapm(500, 25, module)
    assert math.isclose(out['v_mp'], expected, rel_tol=1e-8), (out['v_mp'], expected)


def test_no_light():
    module = {
        'Isco': 5.0, 'Impo': 4.5, 'Voco': 60.0, 'Vmpo': 48.0, 'IXO': 4.9, 'IXXO': 3.2,
        'Aisc': 0.0004, 'Aimp': 0.0002, 'Bvoco': -0.22, 'Mbvoc': 0.0, 'Bvmpo': -0.24, 'Mbvmp': 0.0,
        'C0': 1.01, 'C1': -0.01, 'C2': 0.28, 'C3': -7.2, 'C4': 0.99, 'C5': 0.01, 'C6': 1.15, 'C7': -0.15,
        'N': 1.4, 'Cells_in_Series': 96}
    out = m12.sapm(0, 25, module)
    assert all(out[key] == 0 for key in out), out
