"""python pilot/make_twins.py : cases_twin/ID/ = the correct function with a NEW mistake that never existed in public (written Dec 24, 2026, before any run with them).
Where the docstring or a comment shows the changed part, it carries the same mistake, as it did in about half of the real bugs."""
import os, shutil
base = os.path.dirname(os.path.abspath(__file__))
T = {
 'L01': ('two digits swapped in a constant, 0.296 -> 0.269', [('- (0.296 * sentences)', '- (0.269 * sentences)'), ('-(0.296*n\\ sentences', '-(0.269*n\\ sentences')]),
 'L02': ('list sorted the wrong way round', [('pKa_list = sorted(pKa_list)', 'pKa_list = sorted(pKa_list, reverse=True)')]),
 'L03': ('sign in the last coefficient of the cubic', [('tmp0 = count0 * diff * (1 - diff)', 'tmp0 = count0 * diff * (1 + diff)')]),
 'L04': ('sign inside the exponent of (1 + z), docstring too', [('(1.0 + self._w0 - self._wz)', '(1.0 + self._w0 + self._wz)'), ('\\left(1 + w_0 - w_z\\right)', '\\left(1 + w_0 + w_z\\right)')]),
 'L05': ('number of word types where the number of words belongs', [('(-1 / n_tokens)', '(-1 / len(x))')]),
 'L06': ('power 3 instead of 4 in the default variance', [('/ (4 * (d + 1) ** 4)', '/ (4 * (d + 1) ** 3)')]),
 'L08': ('two digits swapped in the start entropy, -3.9 -> -9.3', [('"init": (1.9, -3.9)', '"init": (1.9, -9.3)')]),
 'W01': ('a factor lost: cells in series in the quadratic term of v_mp', [("module['C3'] * cells_in_series * ((delta * logEe) ** 2)", "module['C3'] * ((delta * logEe) ** 2)")]),
 'W02': ('copy and paste: the third component uses the second', [('w_cont = sum(x**2 for x in w) / len(w)', 'w_cont = sum(x**2 for x in v) / len(v)')]),
 'W03': ('divided by 2 instead of 4 on mostly warm days, comment too', [('day = (tx - thresh) / 2 - (thresh - tn) / 4', 'day = (tx - thresh) / 2 - (thresh - tn) / 2'), ('CDD = [(tasmax - thresh)/2 - (thresh - tasmin)/4]', 'CDD = [(tasmax - thresh)/2 - (thresh - tasmin)/2]')]),
 'W04': ('two digits swapped in one coefficient, 0.000016261698 -> 0.000016216698', [('0.000016261698', '0.000016216698')]),
 'W05': ('bracket in the wrong place', [('h = 0.5555 * (e - 10.0)', 'h = 0.5555 * e - 10.0')]),
 'W06': ('two digits swapped in a constant, 0.6215 -> 0.6125', [('0.6215 * tc', '0.6125 * tc')]),
 'W07': ('root turned upside down in the branch for r = 0.75', [('return prop ** (4/3)\n', 'return prop ** (3/4)\n')]),
}
for c, (what, changes) in T.items():
    src, dst = os.path.join(base, 'cases', c), os.path.join(base, 'cases_twin', c)
    os.makedirs(dst, exist_ok=True)
    code = open(os.path.join(src, 'fixed.py'), encoding='utf8').read().replace('\r\n', '\n')
    bad = code
    for old, new in changes:
        assert bad.count(old) == 1, (c, old, bad.count(old))
        bad = bad.replace(old, new)
    for name, text in (('fixed.py', code), ('buggy.py', bad), ('what.txt', what + '\n')):
        open(os.path.join(dst, name), 'w', encoding='utf8', newline='\n').write(text)
    shutil.copy(os.path.join(src, 'formula.md'), dst)
print(len(T), 'twins')
