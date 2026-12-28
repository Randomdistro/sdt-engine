# Redshift-Correction Bookkeeping Demonstration

A dependency-free C++20 audit harness. Each record carries signed redshift-correction terms,
with a flag saying whether the source catalogue has already applied each term. The harness
subtracts each term exactly once and reports what it did, so that a correction subtracted twice
becomes visible and testable.

This package is not affiliated with, endorsed by or certified by NASA, JPL, Caltech or the
SPHEREx mission. It is a software demonstration, not a SPHEREx pipeline product and not a
cosmological result.

**Author:** James Christopher Tyndall, Melbourne, Australia.

## Why it exists: the withdrawn H₀ solve

This folder first held the CQ18d/e/f H₀ "correction", and that result is withdrawn. It used ten
selected calibrators below a standard Hubble-flow cut and hand-assigned position-angle factors. It
subtracted observer-frame terms twice. It depended on a cosmological residual while claiming to
replace it. That it landed near a CMB value is not evidence.

The three sources (`cq18d_sne_h0_correction.cpp`, `cq18e_zladder.cpp`,
`cq18f_great_attractor.cpp`) are kept for provenance. They are excluded from CMake and stop
compilation unless `SDT_ENABLE_WITHDRAWN_CQ18` is defined. This package claims nothing about the
Hubble tension or the Great Attractor. Its only result is whether the supplied terms were applied
once.

## Input

```text
id,distance_mpc,z_input,
z_host_grav,z_host_rotation,z_observer_motion,z_other,
host_grav_already_applied,host_rotation_already_applied,
observer_motion_already_applied,other_already_applied
```

- The correction terms are signed.
- A flag of `1` means the catalogue already removed that term, so the harness subtracts zero.
- A flag of `0` means the term is still in `z_input`, so it is subtracted once.
- Malformed values, flags other than 0 or 1, duplicate identifiers and non-positive distances are
  rejected.
- No correction is inferred from a source name, sky position, catalogue frame or target H₀. Those
  terms and their provenance belong upstream.

## Fixture run

`examples/synthetic_redshift_components.csv` holds five synthetic records. They are a known-answer
test of the harness, not observational data:

- Four low-z rows recover the registered synthetic value exactly.
- One row at z = 0.2 checks that the linear cz/d diagnostic is suppressed outside the declared
  z ≤ 0.1 scope.

Rebuilt with g++ and rerun on 2026-12-28 at `8b64c99`, the maximum H₀ error is 0.000000, and gates
R0–R6 are all consistent within tolerance. This matches `RUN_LOG.md`.

## Build and run

```bash
cmake -S Release/JPL_SPHEREx_H0_Correction -B build-jpl-redshift
cmake --build build-jpl-redshift --config Release
ctest --test-dir build-jpl-redshift -C Release --output-on-failure

build-jpl-redshift/redshift_bookkeeping_demo \
  --input Release/JPL_SPHEREx_H0_Correction/examples/synthetic_redshift_components.csv \
  --output-csv redshift_results.csv --output-json redshift_summary.json --fixture-gates
```

With MSVC the binary is under `build-jpl-redshift/Release/`.

**Outputs.**

- A CSV with the residual redshift, the corrections actually subtracted, the low-z linear
  diagnostic where it applies, and leave-one-component-in sensitivity deltas.
- A JSON file with gate statuses, `scientific_result=false` and `external_target_h0=null`.
- Exit status: 0, 1 or 2, as for the Horizons demonstration.

## Files

| File | Role |
|---|---|
| `redshift_bookkeeping_demo.cpp` | Parser, correction ledger, sensitivity output, JSON summary |
| `examples/synthetic_redshift_components.csv` | Synthetic known-answer fixture |
| `DEMONSTRATION_PROTOCOL.md` | Pre-registered scope, schema and gates R0–R6 |
| `RUN_LOG.md` | First run and gate results |
| `cq18d_*.cpp`, `cq18e_*.cpp`, `cq18f_*.cpp` | Withdrawn sources, excluded from the build |
| `sdt/include/laws.hpp` | Standalone export of `Engine/include/sdt/laws.hpp`. CMake checks that the two are byte-identical; they are identical at `8b64c99`. |
| `CMakeLists.txt` | Standalone build and the export-integrity check |

**Licence.** Apache 2.0, free for research and academic use with attribution. See [`LICENSE`](LICENSE).
