# Horizons Kinematics Demonstration

A dependency-free C++20 program. It reads a NASA/JPL Horizons vector table and estimates the
central body's **Om**, the length Ѻ = μ/c². It then propagates the first state under that one
parameter, and reports residuals against every Horizons state supplied. G and the central mass
are never separated.

```text
Ѻ    = μ / c²
a(r) = −c² Ѻ r / |r|³
```

This package is not affiliated with, endorsed by or certified by NASA, JPL, Caltech, Horizons or
SPICE. It is a research demonstration, not navigation software.

**Author:** James Christopher Tyndall, Melbourne, Australia.

## What it shows and what it does not

The program shows that a Horizons state history can be re-expressed through one length-valued
parameter. It records its provenance, uses no hidden fit, compares over the whole range in one
pass, and gives deterministic output.

Ѻ = μ/c² is an algebraic restatement of the gravitational parameter. Agreement with the
ephemeris is convergent, not discriminating. Because the estimate comes from the same data it is
compared with, agreement is not independent evidence. The program does not improve on DE441 and
does not model perturbations.

## Reference run

The registered run uses the bundled 397-row DE441 Earth-about-Sun table (2002, 900 s cadence).
It was rebuilt with g++ and rerun on 2026-12-28 at `8b64c99`, and it reproduces the recorded
values exactly:

| Quantity | Value |
|---|---|
| Median Ѻ | 1483.389092 m |
| Relative median absolute deviation | 0.000643 |
| Maximum two-body position residual | 1237.233 km |
| Maximum velocity residual | 0.005635 km/s |
| Gates O0–O5 | all consistent within tolerance |

The median sits 0.46% above the Sun's Om (1476.6 m), and the position residual reaches about
1,200 km. Both are expected from a single central parameter. The table follows the Earth's
centre, which moves around the Earth–Moon barycentre, and no planetary perturbation or
relativistic term is modelled. The program prints the estimate under the label `koppa`, from
before koppa (the pure number c/v) and Om were separated.

## Build and run

```bash
cmake -S Release/JPL_SSD_Orbital_Ephemeris -B build-jpl-orbit
cmake --build build-jpl-orbit --config Release
ctest --test-dir build-jpl-orbit -C Release --output-on-failure

build-jpl-orbit/jpl_horizons_demo \
  --input Release/JPL_SSD_Orbital_Ephemeris/examples/jpl_horizons_earth_heliocentric_2002_157_160.csv \
  --output-csv horizons_results.csv --output-json horizons_summary.json --fixture-gates
```

With MSVC the binary is `build-jpl-orbit/Release/jpl_horizons_demo.exe`. For another Horizons
table, leave out `--fixture-gates`. The parser requires `VECTORS` output, geometric Cartesian
states, CSV rows between `$$SOE` and `$$EOE`, and `KM-S` units.

**Outputs.**

- A CSV with the reference and propagated state at each epoch, and their residuals.
- A JSON file with source metadata, estimator, integrator, cadence, residual extremes and each gate.
- Exit status: 0 when every gate is consistent, 1 when a gate is not, 2 for malformed input.

## Files

| File | Role |
|---|---|
| `jpl_horizons_demo.cpp` | Parser, Om estimator, two-body velocity-Verlet propagator, CSV/JSON writer |
| `examples/jpl_horizons_earth_heliocentric_2002_157_160.csv` | Unedited DE441 fixture |
| `DEMONSTRATION_PROTOCOL.md` | Pre-registered scope, algorithm and gates |
| `RUN_LOG.md` | First run and gate results |
| `sdt/include/laws.hpp` | Standalone export of `Engine/include/sdt/laws.hpp`. In the repository, CMake checks that the two are byte-identical and prints the SHA-256. They are identical at `8b64c99`. |
| `cq18a_solar_zdecomp.cpp` | Retired CQ18a source. It is not built here; the maintained copy is in `../NEXSCI_Exoplanet_Solver/`. |
| `CMakeLists.txt` | Standalone build and the export-integrity check |

**Licence.** Apache 2.0, free for research and academic use with attribution. See [`LICENSE`](LICENSE).
