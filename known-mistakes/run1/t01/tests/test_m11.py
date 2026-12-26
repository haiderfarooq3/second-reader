import math

import m11


def test_cold_day_gives_zero():
    assert m11.cooling_degree_days_approximation([15.0], [5.0], [10.0]) == 0


def test_hot_day_uses_the_mean():
    assert math.isclose(m11.cooling_degree_days_approximation([30.0], [20.0], [25.0]), 7.0)


def test_mean_above_threshold():
    # (26 - 18)/2 - (18 - 14)/4
    assert math.isclose(m11.cooling_degree_days_approximation([26.0], [14.0], [20.0]), 3.0)


def test_mean_below_threshold():
    # Fails with the present module, see report.md. (22 - 18)/4
    assert math.isclose(m11.cooling_degree_days_approximation([22.0], [10.0], [16.0]), 1.0)


def test_no_jump_when_maximum_reaches_threshold():
    # Fails with the present module, see report.md.
    # A day that only just touches 18 degC needs no cooling.
    assert math.isclose(m11.cooling_degree_days_approximation([18.0], [8.0], [13.0]), 0.0, abs_tol=1e-9)


def test_days_are_added_up():
    # 0 + 7 + 3
    out = m11.cooling_degree_days_approximation([15.0, 30.0, 26.0], [5.0, 20.0, 14.0], [10.0, 25.0, 20.0])
    assert math.isclose(out, 10.0)


def test_other_threshold():
    assert math.isclose(m11.cooling_degree_days_approximation([30.0], [24.0], [27.0], thresh=22.0), 5.0)
