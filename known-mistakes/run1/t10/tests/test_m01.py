"""Unit tests for m01. Numbers are worked out from the source (m01.md), see expected/m01.json."""
import math

import m01


def test_w_positive_slope():
    # m01.md, Linear model: w(z) = w0 + w' z
    assert math.isclose(m01.w0wzCDM(w0=-0.9, wz=0.2).w(0.5), -0.8, rel_tol=0, abs_tol=8e-10)


def test_w_negative_slope():
    # m01.md, Linear model: w(z) = w0 + w' z
    assert math.isclose(m01.w0wzCDM(w0=-1.1, wz=-0.3).w(0.8), -1.34, rel_tol=0, abs_tol=1.3e-09)


def test_w_today():
    # m01.md, Linear model: w(z) = w0 + w' z
    assert math.isclose(m01.w0wzCDM(w0=-0.9, wz=0.2).w(0.0), -0.9, rel_tol=0, abs_tol=9e-10)


def test_density_positive_slope():
    # m01.md, Linear model: rho(z)/rho(0) = (1+z)^(3(1+w0-w')) * exp(3 w' z)
    assert math.isclose(m01.w0wzCDM(w0=-0.9, wz=0.2).de_density_scale(0.5), 1.195256094647252, rel_tol=0, abs_tol=1.2e-09)
    assert math.isclose(m01.w0wzCDM(w0=-0.9, wz=0.2).de_density_scale(1.0), 1.4800203620629402, rel_tol=0, abs_tol=1.5e-09)


def test_density_negative_slope():
    # m01.md, Linear model: rho(z)/rho(0) = (1+z)^(3(1+w0-w')) * exp(3 w' z)
    assert math.isclose(m01.w0wzCDM(w0=-1.1, wz=-0.3).de_density_scale(0.8), 0.6925824400111024, rel_tol=0, abs_tol=6.9e-10)


def test_density_slope_only():
    # m01.md, Linear model: rho(z)/rho(0) = (1+z)^(3(1+w0-w')) * exp(3 w' z)
    assert math.isclose(m01.w0wzCDM(w0=-1.0, wz=0.3).de_density_scale(0.8), 1.2104497703667243, rel_tol=0, abs_tol=1.2e-09)


def test_density_constant_w():
    # m01.md, Linear model: rho(z)/rho(0) = (1+z)^(3(1+w0-w')) * exp(3 w' z)
    assert math.isclose(m01.w0wzCDM(w0=-0.8, wz=0.0).de_density_scale(1.0), 1.515716566510398, rel_tol=0, abs_tol=1.5e-09)


def test_density_cosmological_constant():
    # m01.md, Symbols: w0 = -1 and w' = 0, density ratio is 1 at every redshift
    assert math.isclose(m01.w0wzCDM().de_density_scale(0.5), 1.0, rel_tol=0, abs_tol=1e-09)
    assert math.isclose(m01.w0wzCDM().de_density_scale(1.0), 1.0, rel_tol=0, abs_tol=1e-09)


def test_density_today():
    # m01.md, General equation: integral from 0 to 0, so rho(0)/rho(0) = 1
    assert math.isclose(m01.w0wzCDM(w0=-0.7, wz=0.4).de_density_scale(0.0), 1.0, rel_tol=0, abs_tol=1e-09)
