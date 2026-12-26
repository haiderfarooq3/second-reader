# Where the 14 functions come from

The files in `cases/ID` and `cases_twin/ID` are changed copies, made on 24 December 2026: cut out of the package, simplified, and in `cases_twin` with a mistake put in on purpose. The first line of each file says so too. **Don't use them for anything but tests of readers and of tests.** Each keeps the licence of its package. What was changed is in `cases/ID/meta.json`.

| Case | Package | Licence | Text | The fix |
|---|---|---|---|---|
| L01 | textstat | MIT | `LICENSES/textstat.txt` | [commit b607e5f](https://github.com/textstat/textstat/commit/b607e5f3b111a6136253560b52f36c54a30c8613) |
| L02 | pyEQL | LGPL-3.0 | `LICENSES/LGPL-3.0.txt`, `GPL-3.0.txt` | [commit 739e9ba](https://github.com/KingsburyLab/pyEQL/commit/739e9bacc97ae639d333bcab83794905cd722a02) |
| L03 | statsmodels | BSD-3-Clause | `LICENSES/statsmodels.txt` | [commit 0fc9661](https://github.com/statsmodels/statsmodels/commit/0fc9661d82e0d528e99f87e5385e6ca622c77521) |
| L04 | astropy | BSD-3-Clause | `LICENSES/astropy.txt` | [PR 14991](https://github.com/astropy/astropy/pull/14991) |
| L05 | quanteda.textstats (R, carried over to Python) | GPL-3.0 | `LICENSES/GPL-3.0.txt`, authors in `quanteda.textstats.txt` | [PR 47](https://github.com/quanteda/quanteda.textstats/pull/47) |
| L06 | scikit-bio | BSD-3-Clause | `LICENSES/scikit-bio.txt` | [PR 2695](https://github.com/scikit-bio/scikit-bio/pull/2695) |
| L08 | Biopython | Biopython License or BSD-3-Clause | `LICENSES/biopython.txt` | [PR 3281](https://github.com/biopython/biopython/pull/3281) |
| W01 | pvlib | BSD-3-Clause | `LICENSES/pvlib.txt` | [PR 2019](https://github.com/pvlib/pvlib-python/pull/2019) |
| W02 | MetPy | BSD-3-Clause | `LICENSES/MetPy.txt` | [PR 3757](https://github.com/Unidata/MetPy/pull/3757) |
| W03 | xclim | Apache-2.0 | `LICENSES/xclim.txt` | [PR 2273](https://github.com/Ouranosinc/xclim/pull/2273) |
| W04 | pythermalcomfort | MIT | `LICENSES/pythermalcomfort.txt` | [PR 376](https://github.com/pythermalcomfort/pythermalcomfort/pull/376) |
| W05 | thermofeel (ECMWF) | Apache-2.0 | `LICENSES/thermofeel.txt` | [commit 19dda4e](https://github.com/ecmwf/thermofeel/commit/19dda4ed3d2cd63f6e15d65566ff12b3f1480fd1) |
| W06 | thermofeel (ECMWF) | Apache-2.0 | `LICENSES/thermofeel.txt` | [commit 12a0c3d](https://github.com/ecmwf/thermofeel/commit/12a0c3dba2) |
| W07 | chemicals | MIT | `LICENSES/chemicals.txt` | [PR 80](https://github.com/CalebBell/chemicals/pull/80) |

All of these mistakes were reported and fixed in the open, by the people who look after the packages or with them. On 24 December 2026 four of the fixes weren't in a normal release yet: textstat, statsmodels, scikit-bio and chemicals. See `release_with_fix` in `meta.json`.
