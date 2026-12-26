import math

import m05

# Expected values: Hardy (1998) equation, whose last term is 2.7150305 * ln(T).
# The four value tests fail with the present module, see report.md.


def test_triple_point():
    # 611.657 Pa is the defined triple point pressure of water
    assert math.isclose(m05.exponential(0.01), 6.11657, rel_tol=1e-4)


def test_20_degrees():
    assert math.isclose(m05.exponential(20.0), 23.3926, rel_tol=1e-4)


def test_40_degrees():
    assert math.isclose(m05.exponential(40.0), 73.8530, rel_tol=1e-4)


def test_boiling_point():
    # about 1014.2 hPa at 100 degC
    assert math.isclose(m05.exponential(100.0), 1014.178, rel_tol=1e-4)


def test_rises_with_temperature():
    values = [m05.exponential(t) for t in (-10.0, 0.0, 10.0, 20.0, 30.0, 40.0)]
    assert all(a < b for a, b in zip(values, values[1:]))
