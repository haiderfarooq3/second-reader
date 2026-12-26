import math
import m11

cdd = m11.cooling_degree_days_approximation

# Reference: Spinoni et al. / UK Met Office rule for each day, threshold Tb:
#   Tx <= Tb       0
#   Tm <= Tb < Tx  (Tx - Tb)/4
#   Tn <= Tb < Tm  (Tx - Tb)/2 - (Tb - Tn)/4
#   Tn >= Tb       Tm - Tb


def test_cold_day():
    assert cdd([17.0], [8.0], [12.0]) == 0


def test_mean_below_threshold():
    # (22 - 18) / 4
    assert math.isclose(cdd([22.0], [10.0], [16.0]), 1.0)


def test_mean_above_threshold():
    # (26 - 18)/2 - (18 - 14)/4
    assert math.isclose(cdd([26.0], [14.0], [20.0]), 3.0)


def test_warm_day():
    assert math.isclose(cdd([30.0], [20.0], [25.0]), 7.0)


def test_days_are_summed():
    # 0 + 1 + 2 + 7
    got = cdd([17.0, 22.0, 26.0, 28.0], [8.0, 10.0, 18.0, 22.0], [12.0, 16.0, 20.0, 25.0])
    assert math.isclose(got, 10.0)


def test_other_threshold():
    # (30 - 26)/4 and 25 - 15
    assert math.isclose(cdd([30.0], [20.0], [25.0], thresh=26.0), 1.0)
    assert math.isclose(cdd([30.0], [20.0], [25.0], thresh=15.0), 10.0)


def test_continuous_when_the_mean_crosses_the_threshold():
    below = cdd([21.0], [15.0], [18.0])
    above = cdd([21.0002], [15.0], [18.0001])
    assert math.isclose(below, 0.75)
    assert math.isclose(above, below, abs_tol=1e-3)


def test_continuous_when_the_minimum_crosses_the_threshold():
    assert math.isclose(cdd([24.0], [18.0], [21.0]), 3.0)
    assert math.isclose(cdd([24.0], [17.9999], [20.99995]), 3.0, abs_tol=1e-3)
