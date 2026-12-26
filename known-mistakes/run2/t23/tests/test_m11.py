import math
import m11


def test_day_below_threshold():
    assert m11.cooling_degree_days_approximation([17], [5], [11]) == 0


def test_mean_below_threshold_maximum_above():
    # (22 - 18) / 4
    assert math.isclose(m11.cooling_degree_days_approximation([22], [10], [16]), 1.0)


def test_mean_above_threshold_minimum_below():
    # (26 - 18)/2 - (18 - 14)/4
    assert math.isclose(m11.cooling_degree_days_approximation([26], [14], [20]), 3.0)


def test_whole_day_above_threshold():
    assert math.isclose(m11.cooling_degree_days_approximation([32], [20], [25.5]), 7.5)


def test_sum_over_days():
    got = m11.cooling_degree_days_approximation(
        [17, 22, 26, 32], [5, 10, 14, 20], [11, 16, 20, 25.5])
    assert math.isclose(got, 11.5)


def test_other_threshold():
    # (26 - 22)/4 and 27 - 22
    got = m11.cooling_degree_days_approximation([26, 30], [14, 24], [20, 27], thresh=22.0)
    assert math.isclose(got, 6.0)


def test_continuous_between_the_cases():
    # symmetric day of half-range 5 warming through each boundary
    def cdd(mean):
        return m11.cooling_degree_days_approximation([mean + 5], [mean - 5], [mean])
    for boundary in (13.0, 18.0, 23.0):
        assert math.isclose(cdd(boundary - 1e-7), cdd(boundary + 1e-7), abs_tol=1e-6)
