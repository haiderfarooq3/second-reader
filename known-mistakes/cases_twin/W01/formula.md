# Five points on the current-voltage curve of a photovoltaic module (Sandia performance model)

## Equations

Effective irradiance in "suns":

    Ee = E / Eo

Short-circuit current (from the definition of Ee, equation 7):

    Isc = Isco * Ee * {1 + aIsc * (Tc - To)}

Current at the maximum-power point (equation 2):

    Imp = Impo * {C0*Ee + C1*Ee^2} * {1 + aImp * (Tc - To)}

Open-circuit voltage (equation 3):

    Voc = Voco + Ns * d(Tc) * ln(Ee) + bVoc(Ee) * (Tc - To)

Voltage at the maximum-power point (equation 4):

    Vmp = Vmpo + C2 * Ns * d(Tc) * ln(Ee) + C3 * Ns * {d(Tc) * ln(Ee)}^2 + bVmp(Ee) * (Tc - To)

Power at the maximum-power point (equation 5):

    Pmp = Imp * Vmp

Thermal voltage per cell (equation 8):

    d(Tc) = n * k * (Tc + 273.15) / q

Fourth point, current at V = 0.5 * Voc (equation 9):

    Ix = Ixo * {C4*Ee + C5*Ee^2} * {1 + aIsc * (Tc - To)}

Fifth point, current at V = 0.5 * (Voc + Vmp) (equation 10):

    Ixx = Ixxo * {C6*Ee + C7*Ee^2} * {1 + aImp * (Tc - To)}

Temperature coefficients of the voltages, with their dependence on irradiance:

    bVoc(Ee) = bVoco + mbVoc * (1 - Ee)
    bVmp(Ee) = bVmpo + mbVmp * (1 - Ee)

## Symbols

| Symbol | Meaning | Unit |
| --- | --- | --- |
| E | effective irradiance reaching the cells | W/m2 |
| Eo | reference irradiance | 1000 W/m2 |
| Ee | effective irradiance | - ("suns") |
| Tc | cell temperature | degC |
| To | reference cell temperature | 25 degC |
| Isco, Impo, Ixo, Ixxo | currents at Ee = 1 and Tc = To | A |
| Voco, Vmpo | voltages at Ee = 1 and Tc = To | V |
| aIsc | temperature coefficient of Isc, divided by Isco | 1/degC |
| aImp | temperature coefficient of Imp, divided by Impo | 1/degC |
| bVoco, bVmpo | temperature coefficients of Voc and Vmp at 1000 W/m2 | V/degC |
| mbVoc, mbVmp | irradiance dependence of those coefficients, usually 0 | V/degC |
| C0 ... C7 | fitted coefficients (C0-C1 for Imp, C2-C3 for Vmp, C4-C5 for Ix, C6-C7 for Ixx) | -, C3 in 1/V |
| n | diode factor | - |
| Ns | number of cells in series | - |
| k | Boltzmann constant | J/K |
| q | elementary charge | C |

## Constants

The report gives k = 1.38066E-23 J/K and q = 1.60218E-19 C. The exact SI values since 2019 are k = 1.380649E-23 J/K and q = 1.602176634E-19 C. Both are in use; the difference changes the voltages by less than one part in 100,000.

## Range

The logarithm needs Ee > 0. At Ee = 1 and Tc = 25 degC every quantity equals its reference value (with C0 + C1 = 1, C4 + C5 = 1 and C6 + C7 = 1). The coefficients come from outdoor measurements of each module.

## Source

D. L. King, W. E. Boyson, J. A. Kratochvil: Photovoltaic Array Performance Model. Sandia Report SAND2004-3535, Sandia National Laboratories, Albuquerque, New Mexico, 2004. Equations 1 to 10 on page 9, temperature coefficients on pages 16 and 17.
https://www.osti.gov/servlets/purl/919131
