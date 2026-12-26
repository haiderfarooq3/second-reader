# Melting temperature of an RNA/DNA duplex, nearest-neighbour model

One strand is RNA, the other is its perfect DNA complement. The free energy of the duplex is a sum over neighbouring base pairs plus one term for the start of the helix.

## Equations

    dH = dH_init + sum of dH over all neighbouring pairs
    dS = dS_init + sum of dS over all neighbouring pairs
    dG37 = dG37_init + sum of dG37 over all neighbouring pairs
    dG37 = dH - 310.15 K * dS

    Tm = dH / (dS + R ln k)          Tm in kelvin; subtract 273.15 for degrees Celsius

    k = CT/4            strands that are not self-complementary, equal concentrations
    k = CA - CB/2       different concentrations, CA is the larger one

From the two equations it follows that dG at the temperature Tm equals R Tm ln k. So Tm is exactly 37 degrees Celsius when ln k = dG37 / (R * 310.15 K).

## Symbols

| symbol | meaning | unit |
|---|---|---|
| dH | enthalpy change of duplex formation | kcal/mol (times 1000 for cal/mol in the Tm equation) |
| dS | entropy change | cal/(mol K) |
| dG37 | free energy change at 37 degrees Celsius | kcal/mol |
| R | gas constant, 1.987 | cal/(mol K) |
| CT, CA, CB | total strand concentration, concentration of each strand | mol/L |

## Published parameters for RNA/DNA, 1 M NaCl

The first strand is the RNA, read 5' to 3'. The second strand is the DNA, read 3' to 5'. Values are -dG37 in kcal/mol.

| pair | -dG37 | pair | -dG37 | pair | -dG37 | pair | -dG37 |
|---|---|---|---|---|---|---|---|
| rAA/dTT | 1.0 | rAC/dTG | 2.1 | rAG/dTC | 1.8 | rAU/dTA | 0.9 |
| rCA/dGT | 0.9 | rCC/dGG | 2.1 | rCG/dGC | 1.7 | rCU/dGA | 0.9 |
| rGA/dCT | 1.3 | rGC/dCG | 2.7 | rGG/dCC | 2.9 | rGU/dCA | 1.1 |
| rUA/dAT | 0.6 | rUC/dAG | 1.5 | rUG/dAC | 1.6 | rUU/dAA | 0.2 |

Helix initiation: dG37 = +3.1 kcal/mol, dH = +1.9 kcal/mol.

The separate dH and dS values of the 16 pairs are in the original paper (Sugimoto et al. 1995), which is not open access. They have to reproduce the dG37 values above through dG37 = dH - 310.15 K * dS, within the rounding to 0.1 kcal/mol.

## Example given in the source

    rAGGUC/dTCCAG:  dG37 = 3.1 - 1.8 - 2.9 - 1.1 - 1.5 = -4.2 kcal/mol

## Valid for

Short, perfectly matched duplexes that melt in one step, 1 M NaCl. For other salt concentrations a separate correction is needed.

## Sources

- SantaLucia J. (1998), A unified view of polymer, dumbbell, and oligonucleotide DNA nearest-neighbor thermodynamics, PNAS 95, 1460-1465, equation (3) and the text below it (Tm, k, R): https://www.pnas.org/doi/10.1073/pnas.95.4.1460
- Carlon E., Heim T., Thermodynamics of RNA/DNA hybridization in high density oligonucleotide microarrays, Table 1 and equation (1) (pair values of Sugimoto et al. 1995, strand orientation, example): https://arxiv.org/abs/q-bio/0411011
- Wu P., Nakano S., Sugimoto N. (2002), Temperature dependence of thermodynamic properties for DNA/DNA and RNA/DNA duplex formation, European Journal of Biochemistry (same 16 values and initiation 3.1): https://febs.onlinelibrary.wiley.com/doi/full/10.1046/j.1432-1033.2002.02970.x
- Sugimoto N. et al. (1996), Nucleic Acids Research 24, 4501-4505 (initiation 3.1 and 1.9 kcal/mol for RNA/DNA): https://academic.oup.com/nar/article/24/22/4501/2385845
- Original parameters: Sugimoto N. et al. (1995), Thermodynamic parameters to predict stability of RNA/DNA hybrid duplexes, Biochemistry 34, 11211-11216: https://doi.org/10.1021/bi00035a029
