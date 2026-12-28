# Fission yields by fissioning nucleus

Independent and cumulative fission yields for seven neutron-induced fissioners, from the IAEA
Nuclear Data Section live chart. U-235 is kept one level up. The spontaneous-fission library is
in [`endf_b8_sfy/`](endf_b8_sfy/README.md).

| | |
|---|---|
| Source | IAEA NDS live chart API, `nds.iaea.org/relnsd/v1/data?fields=independent_fy` (or `cumulative_fy`) `&parents=<A><SYM>`, serving the ENDF/B-derived evaluation |
| Retrieved | 2026-07-25 (the extraction date is also the last column of each CSV) |
| Columns | `*_thermal_fy`, `*_fast_fy`, `*_14mev_fy`, each with its `unc_*`. An empty column means that system does not fission at that energy. |
| Integrity | All 14 files re-hashed 2026-12-28; every SHA-256 prefix matches `../../MANIFEST.md` |

**Independent** yield is the nuclide as a primary fragment, before β decay: the scission
observable. **Cumulative** yield is after the β-decay chains have run to that nuclide.

## Files

Each fissioner has `IAEA_<A><Sym>_independent_FY.csv` and `IAEA_<A><Sym>_cumulative_FY.csv`,
with the same row count in both.

| Fissioner | Thermal | Fast | 14 MeV | Data rows |
|---|---|---|---|---|
| Th-232 | — | ✓ | ✓ | 1,046 |
| U-233 | ✓ | ✓ | ✓ | 1,268 |
| U-238 | — | ✓ | ✓ | 1,110 |
| Np-237 | ✓ | ✓ | — | 1,043 |
| Pu-239 | ✓ | ✓ | — | 1,135 |
| Pu-241 | ✓ | ✓ | — | 1,085 |
| Am-241 | ✓ | ✓ | — | 1,153 |

U-235 (thermal, fast, 14 MeV) is at `../IAEA_U235_independent_FY.csv` and
`../IAEA_U235_cumulative_FY.csv`. It comes from the same route and schema, with 1,228 data rows.
It is not duplicated here.

## Not served by this endpoint

The endpoint returns empty fields for the following. The data exist in the ENDF/JEFF/JENDL
fission-yield sublibraries (MT 454 independent, MT 459 cumulative), which need an ENDF parser.

- **Spontaneous fission.** U-238, Cm-244/246/248, Cf-250, Cf-252, Es-253 and Fm-254/256 are now on
  disk in `endf_b8_sfy/`. Pu-240(sf), Pu-242(sf) and Cm-242(sf) are not in that library and remain
  owed.
- **Neutron-induced.** Pu-240, Pu-242, Am-243, Cm-242/243/244/245, U-234, U-236, Np-238, Pa-231,
  Th-229 remain owed. They are logged as row F12 of `../../MUST_FETCH_2026-07-23.md`.
