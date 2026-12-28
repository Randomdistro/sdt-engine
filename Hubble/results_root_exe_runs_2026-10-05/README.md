# Runs of the root `zk2_*.exe` files (2026-10-05) and a Linux replay (2026-12-28)

This folder holds the output of every `zk2` tool in `../tools/`, captured from the 18 untracked
`zk2_*.exe` binaries that were in the repository root on James's machine (`.gitignore` excludes
`*.exe`).

## The run of 2026-10-05 (Windows)

- Each exe ran once from a scratch folder, with stdin closed and a 90 s timeout. The outputs are
  the `*.out.txt` files here.
- All 18 tools are self-contained. None opens or writes a file: their data tables are hard-coded in
  `../tools/zk2_*.cpp` and printed.
- 17 of 18 outputs were identical, ignoring trailing whitespace, to fresh MSVC 19.44 `/O2` builds of
  the current sources. `zk2_mapper` prints its usage and exits 1, because it needs an argument
  (`star`, `orbit` or `system`).
- **`zk2_m31`.** The April exe ran normally (71 lines). Twice, Microsoft Defender flagged a fresh
  build of `zk2_m31_stars.cpp` as `Trojan:Win64/Injector.NA!MTB`, a heuristic machine-learning
  class, and removed or blocked it, so no comparison was possible that day. Static inspection
  found only standard-library includes, and no process, memory, network or shell calls.
  Defender scans of the original exe and the scratch folders found nothing further. The full
  record is in [`INVESTIGATION_m31_defender_2026-10-05.md`](INVESTIGATION_m31_defender_2026-10-05.md).

## The replay of 2026-12-28 (Linux)

All 19 `../tools/zk2_*.cpp` sources were rebuilt with g++ (`-std=c++20 -O2 -IEngine/include`)
and run with stdin closed. All 18 stored outputs are reproduced exactly, ignoring trailing
whitespace and line endings. **That includes `zk2_m31`**: the current source gives the same 71
lines as the April exe. This fits the reading of the Defender detection as a heuristic false
positive on a freshly compiled, unsigned binary. It does not prove that reading.

## Executable to source

| Exe | Source (`../tools/`) |
|---|---|
| `allp` | `zk2_all_planets.cpp` |
| `amptest` | `zk2_amplitude_test.cpp` |
| `candle` | `zk2_candle_normaliser.cpp` |
| `epseri` | `zk2_epsilon_eridani.cpp` |
| `jovint` | `zk2_jovian_integers.cpp` |
| `jscan` | `zk2_jov_scan.cpp` |
| `m31` | `zk2_m31_stars.cpp` |
| `mapper` | `zk2_system_mapper.cpp` |
| `spation` | `zk2_spation_profile.cpp` |
| `spation_deep`, `spdeep` | `zk2_spation_deep.cpp` (identical output) |
| `syscmp` | `zk2_system_compare.cpp` |
| `exponent_derivation`, `h0_gradient`, `host_mass`, `lattice_inference`, `pantheon`, `pantheon_proof` | the source of the same name |

`zk2_dark_investigation.cpp` and `zk2_flyby_anomaly.cpp` had no `zk2_` exe in the root. A
`flyby_anomaly.exe` was there instead.

These tools predate the 2026-10-06 renewal. Their outputs are records, not current results (see
`../README.md`).
