import math
import m12

# Reference: King et al. 2004 (SAND2004-3535). Each test writes out its own module.


def test_reference_conditions():
    module = {
        'Isco': 5.0, 'Impo': 4.5, 'Voco': 60.0, 'Vmpo': 48.0,
        'Aisc': 0.0005, 'Aimp': -0.0002, 'Bvoco': -0.2, 'Mbvoc': 0.01,
        'Bvmpo': -0.22, 'Mbvmp': 0.02, 'N': 1.2, 'Cells_in_Series': 96,
        'C0': 1.01, 'C1': -0.01, 'C2': 0.3, 'C3': -6.0,
        'C4': 0.98, 'C5': 0.02, 'C6': 1.1, 'C7': -0.1,
        'IXO': 4.9, 'IXXO': 3.2}
    out = m12.sapm(1000, 25, module)
    assert math.isclose(out['i_sc'], 5.0)
    assert math.isclose(out['i_mp'], 4.5)
    assert math.isclose(out['v_oc'], 60.0)
    assert math.isclose(out['v_mp'], 48.0)
    assert math.isclose(out['p_mp'], 216.0)
    assert math.isclose(out['i_x'], 4.9)
    assert math.isclose(out['i_xx'], 3.2)


def test_hot_cell_at_full_sun():
    module = {
        'Isco': 5.0, 'Impo': 4.5, 'Voco': 60.0, 'Vmpo': 48.0,
        'Aisc': 0.0005, 'Aimp': -0.0002, 'Bvoco': -0.2, 'Mbvoc': 0.01,
        'Bvmpo': -0.22, 'Mbvmp': 0.02, 'N': 1.2, 'Cells_in_Series': 96,
        'C0': 1.01, 'C1': -0.01, 'C2': 0.3, 'C3': -6.0,
        'C4': 0.98, 'C5': 0.02, 'C6': 1.1, 'C7': -0.1,
        'IXO': 4.9, 'IXXO': 3.2}
    out = m12.sapm(1000, 55, module)
    assert math.isclose(out['i_sc'], 5.0 * 1.015)
    assert math.isclose(out['i_mp'], 4.5 * 0.994)
    assert math.isclose(out['v_oc'], 54.0)
    assert math.isclose(out['v_mp'], 41.4)
    assert math.isclose(out['i_x'], 4.9 * 1.015)
    assert math.isclose(out['i_xx'], 3.2 * 0.994)


def test_currents_at_half_sun():
    module = {
        'Isco': 5.0, 'Impo': 4.5, 'Voco': 60.0, 'Vmpo': 48.0,
        'Aisc': 0.0005, 'Aimp': -0.0002, 'Bvoco': -0.2, 'Mbvoc': 0.01,
        'Bvmpo': -0.22, 'Mbvmp': 0.02, 'N': 1.2, 'Cells_in_Series': 96,
        'C0': 1.01, 'C1': -0.01, 'C2': 0.3, 'C3': -6.0,
        'C4': 0.98, 'C5': 0.02, 'C6': 1.1, 'C7': -0.1,
        'IXO': 4.9, 'IXXO': 3.2}
    out = m12.sapm(500, 25, module)
    assert math.isclose(out['i_sc'], 2.5)
    assert math.isclose(out['i_mp'], 4.5 * 0.5025)
    assert math.isclose(out['i_x'], 4.9 * 0.495)
    assert math.isclose(out['i_xx'], 3.2 * 0.525)


def test_open_circuit_voltage_at_half_sun():
    module = {
        'Isco': 5.0, 'Impo': 4.5, 'Voco': 60.0, 'Vmpo': 48.0,
        'Aisc': 0.0005, 'Aimp': -0.0002, 'Bvoco': -0.2, 'Mbvoc': 0.01,
        'Bvmpo': -0.22, 'Mbvmp': 0.02, 'N': 1.2, 'Cells_in_Series': 96,
        'C0': 1.01, 'C1': -0.01, 'C2': 0.3, 'C3': -6.0,
        'C4': 0.98, 'C5': 0.02, 'C6': 1.1, 'C7': -0.1,
        'IXO': 4.9, 'IXXO': 3.2}
    # k/q = 8.617333e-5 V/K; Bvoc = -0.2 + 0.01*0.5
    out = m12.sapm(500, 45, module)
    delta = 1.2 * 8.617333262e-5 * 318.15
    expected = 60.0 + 96 * delta * math.log(0.5) - 0.195 * 20
    assert math.isclose(out['v_oc'], expected, rel_tol=1e-9)


def test_max_power_voltage_at_half_sun_without_c3():
    module = {
        'Isco': 5.0, 'Impo': 4.5, 'Voco': 60.0, 'Vmpo': 48.0,
        'Aisc': 0.0005, 'Aimp': -0.0002, 'Bvoco': -0.2, 'Mbvoc': 0.01,
        'Bvmpo': -0.22, 'Mbvmp': 0.02, 'N': 1.2, 'Cells_in_Series': 96,
        'C0': 1.01, 'C1': -0.01, 'C2': 0.3, 'C3': -6.0,
        'C4': 0.98, 'C5': 0.02, 'C6': 1.1, 'C7': -0.1,
        'IXO': 4.9, 'IXXO': 3.2}
    module['C3'] = 0.0
    out = m12.sapm(500, 45, module)
    delta = 1.2 * 8.617333262e-5 * 318.15
    expected = 48.0 + 0.3 * 96 * delta * math.log(0.5) - 0.21 * 20
    assert math.isclose(out['v_mp'], expected, rel_tol=1e-9)


def test_max_power_voltage_at_low_light():
    module = {
        'Isco': 5.0, 'Impo': 4.5, 'Voco': 60.0, 'Vmpo': 48.0,
        'Aisc': 0.0005, 'Aimp': -0.0002, 'Bvoco': -0.2, 'Mbvoc': 0.01,
        'Bvmpo': -0.22, 'Mbvmp': 0.02, 'N': 1.2, 'Cells_in_Series': 96,
        'C0': 1.01, 'C1': -0.01, 'C2': 0.3, 'C3': -6.0,
        'C4': 0.98, 'C5': 0.02, 'C6': 1.1, 'C7': -0.1,
        'IXO': 4.9, 'IXXO': 3.2}
    # Vmp = Vmpo + C2*Ns*delta*ln(Ee) + C3*Ns*(delta*ln(Ee))^2 + Bvmp*(Tc - 25)
    out = m12.sapm(200, 25, module)
    x = 1.2 * 8.617333262e-5 * 298.15 * math.log(0.2)
    expected = 48.0 + 0.3 * 96 * x - 6.0 * 96 * x ** 2
    assert math.isclose(out['v_mp'], expected, rel_tol=1e-9), (out['v_mp'], expected)


def test_no_light():
    module = {
        'Isco': 5.0, 'Impo': 4.5, 'Voco': 60.0, 'Vmpo': 48.0,
        'Aisc': 0.0005, 'Aimp': -0.0002, 'Bvoco': -0.2, 'Mbvoc': 0.01,
        'Bvmpo': -0.22, 'Mbvmp': 0.02, 'N': 1.2, 'Cells_in_Series': 96,
        'C0': 1.01, 'C1': -0.01, 'C2': 0.3, 'C3': -6.0,
        'C4': 0.98, 'C5': 0.02, 'C6': 1.1, 'C7': -0.1,
        'IXO': 4.9, 'IXXO': 3.2}
    out = m12.sapm(0, 25, module)
    for key in ('i_sc', 'i_mp', 'v_oc', 'v_mp', 'p_mp', 'i_x', 'i_xx'):
        assert out[key] == 0, key
