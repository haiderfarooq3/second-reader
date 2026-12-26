"""Unit tests for m04. Numbers are worked out from the source (m04.md), see expected/m04.json."""
import math

import m04


def test_arithmetic():
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = 1
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], 1), 6.4, rel_tol=0, abs_tol=6.4e-09)


def test_harmonic():
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = -1
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], -1), 4.639175257731959, rel_tol=0, abs_tol=4.6e-09)


def test_squares():
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = 2
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], 2), 6.985699678629192, rel_tol=0, abs_tol=7e-09)
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = -2
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], -2), 3.829960617804964, rel_tol=0, abs_tol=3.8e-09)


def test_cubes():
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = 3
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], 3), 7.390101203292136, rel_tol=0, abs_tol=7.4e-09)
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = -3
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], -3), 3.289809124286254, rel_tol=0, abs_tol=3.3e-09)


def test_square_roots():
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = 0.5
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], 0.5), 6.020462636393873, rel_tol=0, abs_tol=6e-09)
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = -0.5
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], -0.5), 5.112816302877474, rel_tol=0, abs_tol=5.1e-09)


def test_cube_roots():
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = 0.3333
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], 0.3333333333333333), 5.880919910787903, rel_tol=0, abs_tol=5.9e-09)
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = -0.3333
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], -0.3333333333333333), 5.272331212682096, rel_tol=0, abs_tol=5.3e-09)


def test_uncommon_exponents():
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = 0.7
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], 0.7), 6.179494247290178, rel_tol=0, abs_tol=6.2e-09)
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = -1.6
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], -1.6), 4.122664509900994, rel_tol=0, abs_tol=4.1e-09)
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = 4
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], 4), 7.675733881343696, rel_tol=0, abs_tol=7.7e-09)
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = -4
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], -4), 2.958323992982163, rel_tol=0, abs_tol=3e-09)
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = 0.25
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], 0.25), 5.808908041765325, rel_tol=0, abs_tol=5.8e-09)
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = -0.25
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], -0.25), 5.351543224324025, rel_tol=0, abs_tol=5.4e-09)
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = 0.6667
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], 0.6666666666666666), 6.153648076207242, rel_tol=0, abs_tol=6.2e-09)


def test_exponents_with_own_branch():
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = 1.5
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], 1.5), 6.719885916331479, rel_tol=0, abs_tol=6.7e-09)
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = -1.5
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], -1.5), 4.202811730302611, rel_tol=0, abs_tol=4.2e-09)
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = 0.75
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], 0.75), 6.217761719131195, rel_tol=0, abs_tol=6.2e-09)
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r), r = -0.75
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], -0.75), 4.873639244202584, rel_tol=0, abs_tol=4.9e-09)


def test_zero_property_negative_exponent():
    # m04.md, Range, equation 1.2.22: M(r) = 0 for r < 0 and one a_j = 0
    assert math.isclose(m04.mixing_power([0.4, 0.6], [0.0, 3.0], -1), 0.0, rel_tol=0, abs_tol=1e-12)
    assert math.isclose(m04.mixing_power([0.4, 0.6], [0.0, 3.0], -2), 0.0, rel_tol=0, abs_tol=1e-12)
    assert math.isclose(m04.mixing_power([0.4, 0.6], [0.0, 3.0], -0.5), 0.0, rel_tol=0, abs_tol=1e-12)
    assert math.isclose(m04.mixing_power([0.4, 0.6], [0.0, 3.0], -1.6), 0.0, rel_tol=0, abs_tol=1e-12)


def test_zero_property_positive_exponent():
    # m04.md, DLMF 1.2.21, M(r) = (sum p a^r)^(1/r)
    assert math.isclose(m04.mixing_power([0.4, 0.6], [0.0, 3.0], 0.5), 1.0799999999999998, rel_tol=0, abs_tol=1.1e-09)
    assert math.isclose(m04.mixing_power([0.4, 0.6], [0.0, 3.0], 2), 2.32379000772445, rel_tol=0, abs_tol=2.3e-09)
