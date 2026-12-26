import math
import m06


def test_osd_counts():
    assert m06.osd([0, 1, 1, 2, 5, 0, 2, 1]) == (6, 3, 2)


def test_chao1_bias_corrected():
    # S=8, F1=4, F2=2: 8 + 4*3 / (2*3)
    assert math.isclose(m06.chao1([1, 1, 1, 1, 2, 2, 3, 5]), 10.0)


def test_chao1_uncorrected():
    # 8 + 4**2 / (2*2)
    assert math.isclose(m06.chao1([1, 1, 1, 1, 2, 2, 3, 5], bias_corrected=False), 12.0)


def test_chao1_uncorrected_falls_back_without_doubletons():
    # S=5, F1=3, F2=0: 5 + 3*2/2
    assert math.isclose(m06.chao1([1, 1, 1, 3, 4], bias_corrected=False), 8.0)


def test_variance_bias_corrected_equation_6():
    # F1=4, F2=2: 12/6 + 4*49/(4*9) + 16*2*9/(4*3**4) = 2 + 49/9 + 8/9
    # Last term is F2 * (d chao1 / d F2)**2, hence (F2+1)**4.
    got = m06._chao1_var([1, 1, 1, 1, 2, 2, 3, 5])
    assert math.isclose(got, 25 / 3, rel_tol=1e-9), got


def test_ci_bias_corrected():
    # T=2, var=25/3
    lo, hi = m06.chao1_ci([1, 1, 1, 1, 2, 2, 3, 5])
    k = math.exp(1.96 * math.sqrt(math.log(1 + 25 / 12)))
    assert math.isclose(lo, 8 + 2 / k, rel_tol=1e-9), lo
    assert math.isclose(hi, 8 + 2 * k, rel_tol=1e-9), hi


def test_ci_uncorrected():
    # F1/F2=2: var = 2*(2 + 8 + 4) = 28, T=4
    lo, hi = m06.chao1_ci([1, 1, 1, 1, 2, 2, 3, 5], bias_corrected=False)
    k = math.exp(1.96 * math.sqrt(math.log(1 + 28 / 16)))
    assert math.isclose(lo, 8 + 4 / k)
    assert math.isclose(hi, 8 + 4 * k)


def test_ci_without_doubletons():
    # F1=3, chao1=8: var = 3 + 18.75 - 81/32 = 19.21875, T=3
    lo, hi = m06.chao1_ci([1, 1, 1, 3, 4])
    k = math.exp(1.96 * math.sqrt(math.log(1 + 19.21875 / 9)))
    assert math.isclose(lo, 5 + 3 / k)
    assert math.isclose(hi, 5 + 3 * k)


def test_ci_without_singletons():
    # n=10, S=3, P=exp(-10/3); the lower bound is cut at S
    lo, hi = m06.chao1_ci([2, 3, 5])
    assert lo == 3
    assert math.isclose(hi, 3.763926, rel_tol=1e-5), hi


def test_negative_counts_are_rejected():
    try:
        m06.chao1([1, -2])
    except ValueError:
        return
    assert False, 'no ValueError'
