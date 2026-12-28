# Loading, EC reseating and neutrino coupling: continuation run of 2026-10-03

A continuation of `../PROMPT.md` after its Phase 0 (`../PHASE0_ASSESSMENT.md`). The hypothesis is
that electron capture, the reseating of alpha, deuteron and triton modules, and neutrino transport
couple into one loading mechanism. This run predates the 2026-10-06 renewal.

## Outcome (from `VERDICT.md`)

**The EC hypothesis as a whole is not validated and is dynamically incomplete.**

- Phases 0 and 1, and the construction and numerical branches, were executed.
- Phases 2–5 stopped at interface and identifiability gates: the native laws they need do not
  exist.
- Phase 6 has no sealed comparison with independent measurement, so no paper was generated.

| Claim | Standing |
|---|---|
| Reference depth | Derived, conditional on an inverse-square profile |
| Atomic compression | Derived, conditional on a fixed action and nonrelativistic resistance |
| Spectroscopy | Computed, conditional. Quantisation is not derived. |
| Alpha/D/T reseating | Computed as a construction. Finite-path closure open. |
| Collective connectivity, conversion accessibility, capture kinetics, many-contact energy, neutrino transport, bulk instability | Open |

**Numbers from the run.**

- Release build: 4 of 4 CTest targets and the native self-test consistent. The separate
  canonical-header build is the same. The two headers differ only in provenance comments.
- Construction validator: 221 of 221 selectable isotopes built, with 4 failures, all from missing
  canonical tokens. 213 exact EC inventory pairs; maximum contact-graph degree 7.
- Atomic force balance: 1,840 conditional cases, maximum relative residual 6.8 × 10⁻¹⁶. For the
  hydrogen ground seat, R = 5.2947 × 10⁻¹¹ m, k = 137.035999 and z = 5.325 × 10⁻⁵. The 2→1
  wavelength is 121.568 nm.
- Compression work agrees with direct force integration at 1,024, 2,048 and 4,096 intervals; the
  worst relative residual is 4.7 × 10⁻⁹. That convergence supplies no plasma or event-rate closure.

Read `VERDICT.md` with `QUALIFICATION_NOTES.md`. Solver labels refer to numerical gates.
Constructions, calibrations, physical predictions and held-out validation keep separate statuses.

## Reproduction

Every artefact of this run is in this directory. The parent `RUN_LOG.md` receives appended
entries. Canonical engines, release sources and the earlier Phase 0 outputs are preserved.

```powershell
$run = 'Investigations/SDT_Loading_EC_Reseating_Neutrino_Coupling/run_2026-10-03_continuation'
cmake -S $run -B "$run/build" -G 'Visual Studio 17 2022' -A x64
cmake --build "$run/build" --config Release --parallel 4
ctest --test-dir "$run/build" -C Release --output-on-failure
cmake -S $run -B "$run/build-canonical" -G 'Visual Studio 17 2022' -A x64 -DSDT_CANONICAL=ON
cmake --build "$run/build-canonical" --config Release --parallel 4
ctest --test-dir "$run/build-canonical" -C Release --output-on-failure
node "$run/compression_quadrature.js"
```

- `run.js` freezes the sources and runs the original nuclear validator with its result writes
  redirected. It refuses to run if a `SOURCE_FREEZE.json` already exists, so each new run needs its
  own directory.
- `construction_bridge.json` records the inventory and degree controls separately from any energy
  or clock claim.
- `finalize.js` assembles the status files from execution receipts, and fills no missing value
  with a prediction.

The toolchain was Node 22.14.0 and MSVC 19.44.35223.0 (C++20, x64 Release). No Python launcher
was available, so Node handled source hashing and output assembly. This run was not repeated on
2026-12-28.
