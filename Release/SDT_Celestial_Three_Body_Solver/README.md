# SDT Celestial and Multibody Solver (3.0.0)

A deterministic numerical instrument for N-body initial-value problems in which bodies move
under SDT occlusion rather than attraction. Each ordered pair of bodies faces each other through
seven finite cross-sections (a 6-around-1 pattern), so a state with N bodies evaluates 49·N(N−1)
directed relations. Occlusion propagates at c, shielding by intervening bodies is computed, and
each body responds with its Law IV displacement resistance and its Law V movement budget. The
same C++20 source builds a command-line tool, a C ABI and a WebAssembly module for the browser.

**Author:** James Christopher Tyndall, Melbourne. The direct-execution record is
[`GOM43_ASSESSMENT.md`](GOM43_ASSESSMENT.md).

## What it establishes, from the record

| Item | Classification | Result |
|---|---|---|
| Point Om N-body kernel and deterministic runner (inverse-square, collision-stop, fixed step) | VALIDATED | — |
| Native versus WebAssembly output | QUALIFIED | Byte-identical trajectories for the circular pair, the DE441 fixture and the v3 fixture |
| Retarded seven-cone celestial route | COMPUTED | Against the DE441 Sun–Earth–Moon fixture, the one-minute maximum residual is 0.0041 m and 1.35 × 10⁻⁴ m/s |
| Figure-eight orbit with finite retardation | COMPUTED | After one point-Om period, the orbit departs from the instantaneous solution by 4.5 × 10⁶ m RMS. This is reported as the effect of retardation and was not tuned away. |
| Arbitrary-N route | COMPUTED | 98, 294 and 2058 relations for 2, 3 and 7 bodies; 1,000 bodies take one step in 19.1 s, within the registered 60 s limit |
| Displacement and slingshot campaign | COMPUTED | 34 of 34 registered gates and 25 of 25 catalogue one-step gates consistent within tolerance |
| Anti-solar transported tail (stage 8) | PENDING | Does not drive the state. Its endpoint is a shared-input construction. |

**Scope.**

- The point-Om comparison (Ѻ = v²r/c² = GM/c²) is a shared-input construction. Agreement with
  JPL is convergent and does not discriminate between frameworks.
- JPL values enter as OBSERVED comparisons. They are not fitted.
- Six literature flyby rows are retained, not executed: their published data lack the position
  vectors the registered endpoint formula needs.
- The solver does not do adaptive stepping, contacts, damping or flexible media. It is not
  flight software.

## Reproduction on 2026-12-28

A Linux rebuild (GCC 13.3, `cmake -DCMAKE_BUILD_TYPE=Release`) passes CTest 3 of 3. The
`--celestial-self-test` gates C0–C8 are all consistent within their limits, and the solver
reports the current `laws.hpp` hash (`e420040e…`). The record above was made with MSVC 19.44
against an earlier `laws.hpp` (`b4212524…`). The full DE441 fixture was not rerun here: it
exceeded the memory available in this container. The program's labels still print "koppa" for
the Om, and "IDENTITY" for what the gateway now calls a construction.

## Build and run

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release        # MSVC: -G "Visual Studio 17 2022" -A x64
cmake --build build --config Release --parallel
ctest --test-dir build -C Release --output-on-failure
build/sdt-celestial-solver --celestial-self-test
build/sdt-celestial-solver examples/celestial/jpl-sun-earth-moon-j2000.sdtcase.json
```

The CLI also takes `--chunk CASE STEPS` and `--resume CASE CHECKPOINT STEPS`. A case without
`duration_s` or `max_steps` becomes a caller-controlled session.

**Browser.** Serve `web/` over HTTP. `index.html` is the three-body instrument, and
`dynamics-lab/index.html` is the arbitrary-N laboratory. Both call only the exported WASM ABI;
the rendering clock never advances the solver state.

## Contents

| Path | Role |
|---|---|
| `src/`, `include/`, `tests/` | Solver, C ABI, CLI, self-tests |
| `contracts/` | Versioned JSON schemas for cases and results (1.0.0 to 3.0.0) |
| `examples/celestial/` | 28 case files and `catalog.json`, including the DE441 Sun–Earth–Moon fixture, spacecraft, Trojan, figure-eight, Lagrange, hierarchical, eclipse and slingshot cases, and transformed controls |
| `datasets/`, `build_displacement_ledgers.py` | DE441 J2000 initial state, flyby comparison rows, and the Sun and Earth composition ledgers (99.913% and 99.61% of atomic mass), giving exact proton and neutron counts |
| `PROMPT*.md` | Pre-registrations: the main solver, celestial occlusion, displacement slingshot, multibody seven-circle |
| `RUN_LOG.md`, `QUALIFICATION_MANIFEST.json` | Run history, toolchains, floating-point policy, hashes |
| `ARCHITECTURE.md` | Design |
| `web/` | Browser instruments (Three.js 0.185.1 vendored, MIT) |

The reusable seven-circle geometry and Law V response are promoted to
`Engine/include/sdt/occlusion.hpp`. Everything else stays at the release boundary.

**Licence.** CC-BY-NC-ND-4.0 ([`LICENSE.txt`](LICENSE.txt), [`CITATION.cff`](CITATION.cff)).
