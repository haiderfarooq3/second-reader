# Test copy, not for real use: a function of Biopython (Biopython License or BSD-3-Clause), changed on 24 December 2026, see ORIGIN.md. The original: https://github.com/biopython/biopython
"""Melting temperature of RNA/DNA duplexes from nearest neighbor thermodynamics."""
import math

# Enthalpy (dH) and entropy (dS) values for nearest neighbors and the
# initiation process. The key is either "init" or a nearest neighbor duplex
# sequence (e.g., GT/CA, to read 5'GT3'-3'CA5'). The values are tuples of
# dH (kcal/mol), dS (cal/mol K). U is written as T.

# RNA/DNA
# Sugimoto et al. (1995), Biochemistry 34: 11211-11216
R_DNA_NN1 = {
    "init": (1.9, -9.3),
    "TT/AA": (-11.5, -36.4), "GT/CA": (-7.8, -21.6), "CT/GA": (-7.0, -19.7),
    "AT/TA": (-8.3, -23.9), "TG/AC": (-10.4, -28.4), "GG/CC": (-12.8, -31.9),
    "CG/GC": (-16.3, -47.1), "AG/TC": (-9.1, -23.5), "TC/AG": (-8.6, -22.9),
    "GC/CG": (-8.0, -17.1), "CC/GG": (-9.3, -23.2), "AC/TG": (-5.9, -12.3),
    "TA/AT": (-7.8, -23.2), "GA/CT": (-5.5, -13.5), "CA/GT": (-9.0, -26.1),
    "AA/TT": (-7.8, -21.9)}


def _check(seq):
    """Return a sequence in upper case, U as T, without any other character."""
    seq = seq.upper().replace("U", "T")
    return "".join(base for base in seq if base in "ACGT")


def Tm_NN(seq, nn_table=None, dnac1=25, dnac2=25):
    """Return the Tm using nearest neighbor thermodynamics.

    Arguments:
     - seq: The primer/probe sequence as string (5'->3').
       For RNA/DNA hybridizations seq must be the RNA sequence.
     - nn_table: Thermodynamic NN values.
       For RNA/DNA hybridizations:

        - R_DNA_NN1: values from Sugimoto et al. (1995) (default)
          Note that ``seq`` must be the RNA sequence.

     - dnac1: Concentration of the higher concentrated strand [nM]. Typically
       this will be the primer (for PCR) or the probe. Default=25.
     - dnac2: Concentration of the lower concentrated strand [nM]. In
       oligo/oligo hybridization experiments, dnac1 equals dnac2. Default=25.

    The values hold for perfectly matched duplexes in 1 M NaCl. Tm is returned
    in degrees Celsius.
    """
    # Set defaults
    if not nn_table:
        nn_table = R_DNA_NN1

    seq = _check(seq)
    # take perfect complement
    c_seq = seq.translate(str.maketrans("ACGT", "TGCA"))
    delta_h = 0
    delta_s = 0
    d_h = 0  # Names for indexes
    d_s = 1  # 0 and 1

    # Type: General initiation value
    delta_h += nn_table["init"][d_h]
    delta_s += nn_table["init"][d_s]

    # Finally, the 'zipping'
    for basenumber in range(len(seq) - 1):
        neighbors = (
            seq[basenumber : basenumber + 2]
            + "/"
            + c_seq[basenumber : basenumber + 2]
        )
        if neighbors in nn_table:
            delta_h += nn_table[neighbors][d_h]
            delta_s += nn_table[neighbors][d_s]
        elif neighbors[::-1] in nn_table:
            delta_h += nn_table[neighbors[::-1]][d_h]
            delta_s += nn_table[neighbors[::-1]][d_s]
        else:
            # We haven't found the key...
            raise ValueError("no thermodynamic data for neighbors %r available" % neighbors)

    k = (dnac1 - (dnac2 / 2.0)) * 1e-9
    R = 1.987  # universal gas constant in Cal/degrees C*Mol
    melting_temp = (1000 * delta_h) / (delta_s + (R * (math.log(k)))) - 273.15

    return melting_temp
