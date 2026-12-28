# SDT Engine

The computational and documentary home of **Spatial Displacement Theory (SDT)**,
by James Christopher Tyndall, Melbourne.

SDT holds that space is a medium of discrete units (spations) under convergent
pressure. Matter is a displacement of that medium, and the forces are pressure
pushes by occlusion. This repository holds the theory's formal statement, a
header-only C++20 engine that encodes its relations, a benchmark suite that
compares the engine's outputs with measurement, and the record of every
investigation run against it, including the ones that failed.

*Rewritten 2026-12-28. The previous README was the May 2026 release account of the
CQ18 redshift solvers, with dated correction notes layered on top. Its paths, its
benchmark totals and its Hubble-tension headline are superseded. It stays in git
history.*

---

## Two quantities, two names

| Name | Symbol | Definition | Kind | Sun |
|---|---|---|---|---|
| **koppa** | k | c / v at a body's surface | pure number | 686.4 |
| **Om** | Ѻ | v² R / c², the same for every orbit around the body | length | 1476.6 m |

They are related by Ѻ = R / k². With z = Ѻ / r and k = c / v at the same radius,
the surface relation is z k² = 1. `GM = c² Ѻ` is an output of the Om. G and M
are never inputs. Some older files label the length ϟ or "koppa". Read those
as Om.

---

## Current state

**Benchmark replay, 2026-12-28 at `8b64c99`** (`Benchmarks/B01_B25/benchmarks_suite.cpp`,
rebuilt with g++):

- 59 of 62 earned predictions within their tolerances.
- The three outside tolerance are the open B11 J2 comparisons (Mars 22%, Uranus 66%, Neptune 18%).
  They are counted in the denominator.
- 29 construction checks. These are definitional: shown for consistency, never tallied.
- 4 CALIBRATED rows, each with one documented fitted parameter.
- 5 PENDING note-only rows.

Quote these numbers only after rebuilding. The suite's own output is the record,
not this file.

**Where the theory stands.** In the engine's own labels and the audit record:

- **Convergent.** These results land on the same numbers as Newtonian gravity, general
  relativity or the Standard Model: orbital mechanics from the Om, limb light
  deflection, the Shapiro delay, the solar redshift, the hydrogen spectrum. Agreement
  is recorded as convergence (`GATEWAY_BEHAVIOURAL.md` §3.8). It does not, by itself,
  discriminate between the frameworks.
- **Discriminating tests.** These are listed in [`Experiments/README.md`](Experiments/README.md).
  None has yet been run to a result that is consistent with SDT and inconsistent with
  the comparison framework. E105 (the sungrazer terminal kick) is pre-registered and not run.
- **Cosmology.** On the Pantheon+ supernova magnitudes, the renewed record
  (`Investigations/07_Cosmology_and_Redshift/CR09_Hubble_Tension_and_Dark_Energy/`) grades the
  n = 1 static-space redshift law G2, open. It tracks the raw magnitudes with n fitted, and leaves a
  residual of about 0.064 mag in the lowest-redshift bin. The physical T⁴ model was excluded before
  the renewal (`Hubble/data/17_Pantheon_Proof.md`). The Hubble-tension claim of the May release is
  not established.
- **Audit record.** [`Audits/SDT_ADVERSARIAL_REFEREE_REPORT.md`](Audits/SDT_ADVERSARIAL_REFEREE_REPORT.md)
  is a hostile reading of the framework against its own files. Read it before submitting anything.
- **Investigations.** On 2026-10-06 `Investigations/` was renewed from a blank slate
  ([`Investigations/RESET_2026-10-06/STATUS.md`](Investigations/RESET_2026-10-06/STATUS.md)).
  Earlier verdicts are archived in `ARCHIVE_PRE_RESET_2026-10-06/` and are not cited as current.

---

## Where to read

| For | Read |
|---|---|
| Repository layout and ownership | [`REPOSITORY_MAP.md`](REPOSITORY_MAP.md) |
| Rules binding on any model working here | [`GATEWAY_BEHAVIOURAL.md`](GATEWAY_BEHAVIOURAL.md), [`GATEWAY_PROCEDURAL.md`](GATEWAY_PROCEDURAL.md), [`CLAUDE.md`](CLAUDE.md) |
| Axioms, prohibitions, derivation rules | [`Theory/00_Ruleset.md`](Theory/00_Ruleset.md), then the rest of `Theory/` in numbered order |
| The Six Laws | [`Laws/`](Laws/) |
| How each input scale sits (bridge, seat, rung, clock) | [`derivelist/README.md`](derivelist/README.md) |
| Open problems | [`Theory/03_Open_Problems.md`](Theory/03_Open_Problems.md) |
| Investigations and their dependencies | [`Investigations/INVESTIGATION_STACK.md`](Investigations/INVESTIGATION_STACK.md) |
| Falsifiable predictions | [`Experiments/README.md`](Experiments/README.md) |
| Plain-language account | [`Papers/SDT_FOR_PEOPLE.md`](Papers/SDT_FOR_PEOPLE.md) |
| Current total model | [`Papers/SDT_THEORETICAL_MODEL.md`](Papers/SDT_THEORETICAL_MODEL.md) |
| Website source | `Release/HTML_SDT_Website/` (`docs/` is generated, not stored) |

---

## Building

The engine is header-only: `Engine/include/sdt/laws.hpp` is the single source of every
constant and relation.

```bash
g++ -std=c++20 -O2 -IEngine/include Benchmarks/B01_B25/benchmarks_suite.cpp -o sdt-benchmarks
./sdt-benchmarks
```

Investigation tools are standalone `.cpp` files that compile the same way and print their
own results.

**Known fault:** the CMake target `sdt-benchmarks` still builds the retired
`Benchmarks/B01_B25/benchmarks_b01_b25.cpp`, which no longer compiles (it calls the
removed `nuclear::R_He_predicted`). Until `Benchmarks/CMakeLists.txt` is pointed at
`benchmarks_suite.cpp`, use the g++ line above.

---

## Prohibited inputs

From [`Theory/00_Ruleset.md`](Theory/00_Ruleset.md):

- G and M as fundamentals. Gravity comes from surface speed and radius.
- Wavefunctions, fields as primitives, wave–particle duality, quarks and gluons.
- Dark matter, dark energy, ΛCDM.

`sdt::laws::measured` is the only place measured values enter, and nothing fitted enters there.

---

## Author

James Christopher Tyndall, Melbourne, Australia. All rights reserved; contact the
author about research collaboration or licensing.
