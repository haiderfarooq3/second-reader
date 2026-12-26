# Test copy, not for real use: a function of astropy (BSD-3-Clause), changed on 24 December 2026, see ORIGIN.md. The original: https://github.com/astropy/astropy
"""Dark energy with an equation of state that is linear in redshift."""
from math import exp


class w0wzCDM:
    r"""
    FLRW cosmology with a variable dark energy equation of state.

    The equation for the dark energy equation of state uses the simple form:
    :math:`w(z) = w_0 + w_z z`.

    This form is not recommended for z > 1.

    Parameters
    ----------
    w0 : float, optional
        Dark energy equation of state at z=0. This is pressure/density for
        dark energy in units where c=1.

    wz : float, optional
        Derivative of the dark energy equation of state with respect to z.
        A cosmological constant has w0=-1.0 and wz=0.0.
    """

    def __init__(self, w0=-1.0, wz=0.0):
        self._w0 = float(w0)
        self._wz = float(wz)

    def w(self, z):
        r"""Returns dark energy equation of state at redshift ``z``.

        Parameters
        ----------
        z : float
            Input redshift.

        Returns
        -------
        w : float
            The dark energy equation of state.

        Notes
        -----
        The dark energy equation of state is defined as
        :math:`w(z) = P(z)/\rho(z)`, where :math:`P(z)` is the pressure at
        redshift z and :math:`\rho(z)` is the density at redshift z, both in
        units where c=1. Here this is given by :math:`w(z) = w_0 + w_z z`.
        """
        return self._w0 + self._wz * z

    def de_density_scale(self, z):
        r"""Evaluates the redshift dependence of the dark energy density.

        Parameters
        ----------
        z : float
            Input redshift.

        Returns
        -------
        I : float
            The scaling of the energy density of dark energy with redshift.

        Notes
        -----
        The scaling factor, I, is defined by :math:`\rho(z) = \rho_0 I`,
        and in this case is given by

        .. math::

           I = \left(1 + z\right)^{3 \left(1 + w_0 - w_z\right)}
                     \exp \left(3 w_z z\right)
        """
        return (z + 1.0) ** (3.0 * (1.0 + self._w0 - self._wz)) * exp(
            3.0 * self._wz * z
        )
