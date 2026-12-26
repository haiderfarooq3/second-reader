import math
import m11


def test_day_below_threshold():
    assert m11.cooling_degree_days_approximation([15.0], [5.0], [10.0]) == 0


def test_mean_below_threshold_max_above():
    # (22 - 18) / 4
    assert math.isclose(m11.cooling_degree_days_approximation([22.0], [10.0], [16.0]), 1.0)


def test_mean_above_threshold_min_below():
    # (26 - 18) / 2 - (18 - 14) / 4
    assert math.isclose(m11.cooling_degree_days_approximation([26.0], [14.0], [20.0]), 3.0)


def test_whole_day_above_threshold():
    assert math.isclose(m11.cooling_degree_days_approximation([30.0], [20.0], [25.0]), 7.0)


def test_sum_over_days():
    got = m11.cooling_degree_days_approximation(
        [15.0, 22.0, 26.0, 30.0], [5.0, 10.0, 14.0, 20.0], [10.0, 16.0, 20.0, 25.0])
    assert math.isclose(got, 11.0)


def test_other_threshold():
    # (30 - 22) / 2 - (22 - 20) / 4
    got = m11.cooling_degree_days_approximation([30.0], [20.0], [25.0], thresh=22.0)
    assert math.isclose(got, 3.5)


def test_branches_meet_at_their_borders():
    f = m11.cooling_degree_days_approximation
    # mean at the threshold, symmetric day: both formulas give 1.5
    assert math.isclose(f([24.0], [12.0], [18.0]), 1.5)
    assert math.isclose(f([24.0], [12.0], [18.0 + 1e-9]), 1.5)
    # minimum at the threshold: both formulas give 3
    assert math.isclose(f([24.0], [18.0], [21.0]), 3.0)
    assert math.isclose(f([24.0], [18.0 - 1e-9], [21.0]), 3.0, rel_tol=1e-8)
