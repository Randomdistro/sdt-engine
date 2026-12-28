# SDT Investigations

Every investigation applies SDT's rules (`../Theory/00_Ruleset.md`, `../Engine/include/sdt/laws.hpp`)
to one question: it derives a prediction, then compares it with measurement. Each folder holds
a `PROMPT.md` (the pre-registration: thresholds and rejection criteria fixed before any tool
runs), its tools, its output and its record.

*Rewritten 2026-12-28. The previous index listed the top-level `E##` and `CQ##` folders as the
active programme. Those were superseded by the numbered categories below, and the index
predated the 2026-10-06 renewal.*

---

## What counts as current

- **The renewal.** On 2026-10-06 the programme was restarted from a blank slate:
  [`RESET_2026-10-06/STATUS.md`](RESET_2026-10-06/STATUS.md) gives the protocol and progress.
- **Citable conclusions.** Only direct-execution assessments (`*_ASSESSMENT.md`, including
  `*_RESET_ASSESSMENT_*`) count (`../GATEWAY_PROCEDURAL.md` §1.4).
- **Older records.** `*_VERDICT*.md` files are pre-renewal and kept for history. The full
  pre-renewal tree is in `../ARCHIVE_PRE_RESET_2026-10-06/Investigations/`.
- **Master index.** [`INVESTIGATION_STACK.md`](INVESTIGATION_STACK.md) records what rests on what,
  and the open-problem cascade.
- **Labels.** Agreement with a Standard-Model, GR or Newtonian result is recorded as convergent.
  Whether a result discriminates between frameworks is stated separately
  (`../GATEWAY_BEHAVIOURAL.md` §3.8).

---

## Categories

| Folder | Investigations | Index |
|---|---|---|
| `00_Master_Cascade` | 4 | — |
| `01_Foundations_and_Lattice_Mechanics` | 16 | — |
| `02_Particle_Physics_and_Topology` | 16 | — |
| `03_Electromagnetism` | 4 | — |
| `04_Atomic_Physics_and_Spectroscopy` | 17 | — |
| `04_Atomic_and_Spectroscopy` | 2 | — |
| `05_Nuclear_Physics` | 70 | [README](05_Nuclear_Physics/README.md) |
| `06_Gravitation_and_Orbital_Mechanics` | 57 | — |
| `07_Cosmology_and_Redshift` | 17 | — |
| `08_Galactic_Dynamics` | 14 | — |
| `09_Particle_Physics_and_Topology` | 2 | — |
| `09_Stellar_Astrophysics_and_Radiation` | 10 | — |
| `10_Fluid_Dynamics` | 12 | [README](10_Fluid_Dynamics/README.md) |
| `11_Thermodynamics_and_Statistical_Mechanics` | 9 | [README](11_Thermodynamics_and_Statistical_Mechanics/README.md) |
| `12_Condensed_Matter_Physics` | 8 | [README](12_Condensed_Matter_Physics/README.md) |
| `13_Quantum_Foundations_and_Measurement` | 8 | [README](13_Quantum_Foundations_and_Measurement/README.md) |
| `14_Plasma_Physics_and_Magnetism` | 8 | [README](14_Plasma_Physics_and_Magnetism/README.md) |
| `15_Optics_and_Photonics` | 10 | [README](15_Optics_and_Photonics/README.md) |
| `16_Chemistry_and_Molecular_Bonding` | 9 | [README](16_Chemistry_and_Molecular_Bonding/README.md) |
| `17_Reactions_and_Thrust_Mechanics` | 2 | [README](17_Reactions_and_Thrust_Mechanics/README.md) |

Two numbers are used twice: `04` (`04_Atomic_Physics_and_Spectroscopy` and
`04_Atomic_and_Spectroscopy`) and `09` (`09_Particle_Physics_and_Topology` and
`09_Stellar_Astrophysics_and_Radiation`). The smaller folder of each pair is a split that has
not been merged.

---

## Other folders at this level

| Folder or file | Role |
|---|---|
| `RESET_2026-10-06/` | Blank-slate renewal: protocol, status, shadow analyses, solar-lens and solar-renormalisation records |
| `AUDIT_ALL_INVESTIGATIONS_2026-10-05/`, `CORRECTIONS_2026-10-05/`, `REOPEN_2026-10-05/` | The October audit (138 errored investigations, dependency graph), the correction pass, and the reopen protocol that the renewal superseded |
| `HUNTER_SCOUR_2026-07-02/`, `HUNTER_REPAIR_2026-07-02/`, `HUNTER_PROTOCOL.md` | The July audit that found and withdrew fabricated results, and the protocol it established |
| `PV_canon/` | Canonical outline and subject volumes; its `QUARANTINE_2026-07-03/` subfolder holds material withdrawn in the July repair |
| `_QUARANTINE_strict_blade_2026-07-23/` | Quarantined material, kept as a record |
| `E##_*` (e.g. `E29_Deuteron_Binding_from_Occlusion`) | Superseded first homes of investigations that graduated from `../Experiments/` into the numbered categories. See `../Experiments/README.md` for where each went. |
| `CQ##_*`, `CQ/` | Superseded codebase-question folders from the May 2026 programme. The CQ scheme is retired; for example, CQ18's redshift decomposition continues as `07_Cosmology_and_Redshift/CR01_Redshift_Decomposition`. |
| `Atmospheric_Spallation/` | Consolidated spallation work (Q01–Q06 theoretical, A01–A06 archival) |
| `SDT_Deep_Dive_2026-11-27/`, `SDT_Spation_Scale_Determination_2026-11-27/`, `SDT_Emission_Depth_Rotation_Audit_2026-10-07/`, `SDT_Alpha_Contact_Energy_Phase_Closure/`, `SDT_Loading_EC_Reseating_Neutrino_Coupling/` | Dated standalone studies |
| `GalacticCalculator/`, `tools/` | Shared tools |
| `ADJUDICATION_REGISTER.md` | Rulings on contested labels |
| `TERMINOLOGY.md` | Investigation vocabulary. The gateway's §1 terms control where the two differ. |
| `PERFECT_PROMPT_TEMPLATE.md`, `PROMPT_EXECUTION_PROTOCOL.md`, `OPERATING_PROTOCOL.md` | How a PROMPT is written and run |
| `EXTERNAL_AUDIT_2026-10-16_ASSESSMENT.md`, `FIELD_ADVERSARIAL_REVIEW_2026-10-16.md` | The October external audit and the field-by-field adversarial review |
| Other dated `.md` files (`DIRECT_RERUN_*`, `RECONCILIATION_*`, `REOPENED_FAILURES_*`, `REPAIR_LEDGER.md` and similar) | Dated records of passes over the programme |

---

## Adding an investigation

- Place it in the numbered category it belongs to, and continue that category's sequence.
- Write the `PROMPT.md` first. Thresholds and rejection criteria are registered before any tool exists.
- Validate the instrument on known answers before it touches the object of study.
- Record the conclusion as `<ID>_ASSESSMENT.md`, and add a row to the category README where there is one.
