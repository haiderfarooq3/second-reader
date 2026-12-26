import math
import m05

# Reference: Hardy (1998), ITS-90 saturation vapour pressure over water.


def test_triple_point():
    # 611.657 Pa
    assert math.isclose(m05.exponential(0.01), 6.11657, rel_tol=2e-4)


def test_20_degrees():
    assert math.isclose(m05.exponential(20.0), 23.3926, rel_tol=2e-4)


def test_25_degrees():
    assert math.isclose(m05.exponential(25.0), 31.6992, rel_tol=2e-4)


def test_40_degrees():
    assert math.isclose(m05.exponential(40.0), 73.8530, rel_tol=2e-4)


def test_normal_boiling_point():
    # water boils at 99.974 degC at 1013.25 hPa
    assert math.isclose(m05.exponential(99.974), 1013.25, rel_tol=2e-4)


def test_rises_with_temperature():
    values = [m05.exponential(t) for t in range(-20, 61, 10)]
    assert values == sorted(values)
    assert len(set(values)) == len(values)


def test_rough_size_against_magnus():
    # Magnus formula, a coarse check to 1 percent
    for t in (0.0, 15.0, 30.0):
        magnus = 6.112 * math.exp(17.62 * t / (243.12 + t))
        assert math.isclose(m05.exponential(t), magnus, rel_tol=0.01)
