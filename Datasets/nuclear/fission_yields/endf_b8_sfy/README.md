# ENDF/B-VIII.0 spontaneous-fission yield sublibrary (NSUB 5)

| | |
|---|---|
| Source | `https://www.nndc.bnl.gov/endf-b8.0/zips/ENDF-B-VIII.0_sfy.zip`, linked from `https://www.nndc.bnl.gov/endf-b8.0/download.html` |
| Retrieved | 2026-10-05 |
| Checksums | MD5 `f79ea0a091c87e6447f80bcc5d26aa3b`, SHA-1 `d32a8cfa4333604942fd2e280d8d65e125e6517d`. These equal NNDC's published values and were recomputed 2026-12-28. |
| Evaluation | T. R. England and B. F. Rider, ENDF-349 (1992), carried over from ENDF/B-VII.1 |
| Quantity | MF 8, MT 454 (independent) and MT 459 (cumulative), after prompt-neutron emission |

## Contents

- `ENDF-B-VIII.0_sfy.zip`: the archive as downloaded.
- `ENDF-B-VIII.0_sfy/`: the unpacked archive, holding nine materials (`sfy-092_U_238.endf`,
  `sfy-096_Cm_244/246/248`, `sfy-098_Cf_250/252`, `sfy-099_Es_253`, `sfy-100_Fm_254/256`) and NNDC's
  own `README.txt`, `CHANGELOG.txt`, `sfy.list` and `sfy-releaseNotes.pdf`. Those are third-party
  files, left as distributed.

## Coverage and use

This library partly satisfies row F12 of `../../../MUST_FETCH_2026-07-23.md`. Pu-240(sf), Pu-242(sf),
Cm-242 and the neutron-induced minor actinides are not in it. Its reader is
`Investigations/05_Nuclear_Physics/NP35_Flay_Not_Split/np35_sf_holdout.py`.
