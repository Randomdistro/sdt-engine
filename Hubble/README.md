# Hubble — the redshift and H₀ suite (pre-renewal)

This folder holds the April–July 2026 cosmological work: the Hubble-tension investigation, the
`zk²` tool suite, and the 21 result notes the tools produced. It predates the 2026-10-06
renewal, and nothing here is cited as a current result. Current cosmology is in
[`../Investigations/07_Cosmology_and_Redshift/`](../Investigations/07_Cosmology_and_Redshift/).

*Rewritten 2026-12-28. The previous README marked the investigation ACTIVE and listed fifteen
claims with statuses ("CONFIRMED", "DERIVED") that the later records overtook. Its links to
`SDT laws/` and `Experiments/E08` no longer resolved.*

---

## Where the questions stand now

| Question | Current record | Standing |
|---|---|---|
| Does a static-space redshift law track the Pantheon+ magnitudes? | `CR09_Hubble_Tension_and_Dark_Energy/CR09_RESET_ASSESSMENT_2026-10-08.md` | G2, open. The n = 1 law tracks the raw magnitudes with n fitted (CALIBRATED(1)). The lowest-redshift bin (0.010 < z < 0.022) sits about 0.064 mag fainter than the law, at more than 5 standard errors. |
| The physical T⁴ redshift model | `data/17_Pantheon_Proof.md` (pre-renewal) | Excluded. BIC 271 against 8 for ΛCDM on 16 Hubble-flow points. The note's original title is retracted in the file. |
| Does the Hubble tension dissolve as a local-density effect? | `INVESTIGATION_Hubble_Tension.md`, `data/18_H0_Gradient.md` (pre-renewal) | Not established. The required local underdensity, δ = −0.077, falls outside the KBC void range. |
| The universe's age (~46 Gyr from r_s/θ_s) | `data/03_Light_Sample_And_Neutrino_Timing.md` | Rests on the Planck ΛCDM sound horizon r_s = 147 Mpc, so it is not an SDT-native number. |

---

## Contents

**Investigations**

- [`INVESTIGATION_Hubble_Tension.md`](INVESTIGATION_Hubble_Tension.md): tension reframing, apparent
  acceleration, compression coefficient κ.
- [`INVESTIGATION_Flyby_Anomaly.md`](INVESTIGATION_Flyby_Anomaly.md): flyby anomaly, close-approach
  bodies, magnetospheric modulation.

**Result notes (`data/`).** Notes 17–21 are UTF-16 encoded.

| Notes | Subject |
|---|---|
| 01–06 | H₀ catalogue; the amplitude-to-wavelength redshift mechanism; sight-line sample and neutrino timing; photon versus neutrino; energy source; zk² = 1 applied to SN Ia |
| 07–16 | zk² = 1 applied to M31 stellar types, planet hunting, ε Eridani, solar spation profile, system maps and comparisons, Jovian integers, all planets, amplitude test, dark stars |
| 17–21 | Pantheon+ multi-model fit, H₀ against survey depth, solar opacity exponent, SN Ia host-mass step, lattice-parameter inference |

**Tools (`tools/`).** There are 19 standalone `zk2_*.cpp` programs and a copy of `cq18a_solar_zdecomp.cpp`.
Each compiles alone (`g++ -std=c++20 -O2 -I../Engine/include tools/<file>.cpp`). The data tables
are hard-coded in the sources, and no tool opens a data file.
[`results_root_exe_runs_2026-10-05/`](results_root_exe_runs_2026-10-05/README.md) records a 2026-10-05
rerun of all of them: 17 of 18 reproduced, and `zk2_m31` was blocked by a Defender heuristic.

## Terms used in these files

These files write the length v²r/c² as ϟ or call it koppa. In current usage, that length is the
**Om** (Ѻ), and **koppa** is the pure number k = c/v. The relation zk² = 1 holds at a body's
surface with z = Ѻ/R.

**Author:** James Christopher Tyndall, Melbourne.
