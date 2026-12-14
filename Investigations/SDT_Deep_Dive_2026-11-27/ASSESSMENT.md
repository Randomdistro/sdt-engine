# SDT deep dive — assessment (2026-11-27)

Author: James Christopher Tyndall, Melbourne. Direct execution; no delegated output. Both Gateways were read before any label below was assigned. Arithmetic: `deep_dive_checks.py` → `deep_dive_checks_run.txt` (C1–C9). Canon (`Engine/include/sdt/`, `Laws/`, `Theory/00_Ruleset.md`) is propose-and-wait: nothing in it was edited; every canon change is in `PROPOSALS.md` as current text → proposed text.

## 1. Scope and limits

Read in full: both Gateways; `Theory/00`–`06`; `REPOSITORY_MAP.md`; `Theory/CONDENSA…` (headers, term counts); `Engine/include/sdt/cosmology.hpp` (lines 55–165); the `laws.hpp` regions cited below (about 700 of 2,918 lines: measured seats, Law III, bridge/koppa, release_acoustics, depth_closure, law_VI winding, the OPEN PROBLEMS block); `state28d.hpp` 168–215; `derivelist/03` (from HEAD); the repo's own ledgers (`CANON_PROPOSALS_2026-10-03`, `CANON_FLAGS_from_K_deepening`, `OPEN_INVESTIGATIONS_TRIAGE_2026-10-05`, `EXTERNAL_AUDIT_2026-10-16_ASSESSMENT`, `REPAIR_LEDGER` cells 1–2).

Not done: the roughly 1,400 research files under `Projects/sdt-investigations/` and the sibling trees were not read line by line (their status is taken from the repo's ledgers, cited as such); the benchmark suite was not rebuilt or re-run; the website pipeline was not run; the 7,768 working-tree deletions (separation of 2026-11-10) were not touched or committed.

## 2. Corrections to my own record (applied)

| # | Item | Correction |
|---|---|---|
| S1 | Spation-scale route A was withdrawn as "circular because G appears". `GATEWAY_BEHAVIOURAL.md` §3.8 names that reasoning as the error: Ѻ_b = G m_p/c² is a legitimate observed value of the baryon's koppa. Correct grade: **shared-input, discriminating = no** — contaminating input: G (CODATA 2022) — measured via torsion-balance determinations — enters at `spation_scale.py` (`G_OBS`) and, for the stored length, at `laws.hpp:99` (disclosed `laws.hpp:111-119`). The value is a determination of s from one measurement, which is the form you asked for. | The withdrawal existed only in conversation. `SDT_Spation_Scale_Determination_2026-11-27/ASSESSMENT.md` already carried the correct trace ("G is a measurement of Ѻ_b, not a law input"); a dated grade line is appended there |
| S2 | "Strict lower bound 100.70 Gyr" | Already withdrawn in that file (item 1 of the age section). 100.70 Gyr is the crossing time of a constant-c, constant-s lattice over R_CMB. |
| S3 | My statement that the engine's `koppa_per_baryon` closure "has the same fault" | Wrong. `laws.hpp:1120` takes ℓ_P as input and returns Ѻ_b; it is a consistency check by the header's own words (`:1124-1125`). The remedy is a change of direction (PROPOSALS P3), not a fault. |

## 3. Findings in canon (file:line, COMPUTED where a number is given)

Each row is a revision, correction or deletion candidate; the action is in `PROPOSALS.md` under the same id.

| id | Where | Finding | Basis |
|---|---|---|---|
| K1 | `laws.hpp:99`, `derivelist/03` | The length ℓ_P is stored as a CODATA literal. Closure from one observed koppa and the FLM07 lock wake returns it exactly: ℓ_P = √(Ѻ_b,obs · ħ/(m_p c)) = 1.616255×10⁻³⁵ m (ratio 1.000000); with measured R_p/4 as wake, 1.000098. | C1 |
| K2 | `cosmology.hpp:122-125` vs `:94-100` vs `laws.hpp:194-198` | Three statements of where R_CMB comes from disagree. `:122` writes R_CMB = ln(1+z_rec)/σ₀; `:94-100` names that compounding law as the form the canon falsifies; `laws.hpp:194` records "from H_0 + z_rec" while the 2026-07-08 ledger strike records a typed observed literal. ln(1+z)/σ₀ gives 9.599×10²⁶ m (Planck H₀, z = 1089) and 8.858×10²⁶ m (SH0ES) against the literal 9.527×10²⁶ m. The literal's origin is not recorded in one place. | C5 |
| K3 | `cosmology.hpp:124,135` vs `:129-130` | Two ages in one namespace: `age_SDT_Gyr = 48.0` (imported standard comoving distance over c) and `t_light_travel = R_CMB/c` = 100.70 Gyr. They differ by a factor 2.098. Neither is an age of this iteration: the first is imported, the second is a constant-c crossing time. | C6 |
| K4 | `00_Ruleset.md` T16, `laws.hpp:2859` | Ruleset T16 gives dτ/dt = √(1 − zR/r). `depth_closure::clock_rate` is 1 − z (GOM22 repair). At the solar surface the two differ by a factor 2 (318.2 vs 636.3 m/s; measured 633). T16 is stale. | C7 |
| K5 | `00_Ruleset.md` R2, R4; `04_Notation.md` rows c, N | R2 (c = ℓ_P/t_P) and R4 (N = R_CMB/ℓ_P) treat ℓ_P as a fixed length. The canon's own `depth_closure` (1)–(3) makes the closure local: ℓ_P(r) = ℓ_P,∞(1−z), c_far = c(1−z)². With the spation fluctuating with displacement, only ratios are invariant: λ/s, the hop count N as a count, and the hop period relative to the local one. | statement by the author (2026-11-27) + `laws.hpp:2803-2806` |
| K6 | `derivelist/03` ("The spation radius is ℓ_P/2") | Conflicts with the spation as a surface with a cross-section and no radius. | author statement 2026-11-27 |
| K7 | `04_Notation.md:20`, `00_Ruleset.md` T17 | Uses ℶ for R/k². Author ruling (2026-10-09): R/k² is Ѻ; the files mix ϟ, ℶ and Ѻ. Do not mass-rename; fix at first touch. | memory ledger |
| K8 | `state28d.hpp:174-179` | Stated closure candidate S ~ P_conv/R_torus gives 2.5×10⁵⁸–8.8×10⁶² Pa/m against the coded 10¹⁰ Pa/m: gap of 48–53 decades, so the candidate does not reproduce the scale. The term is dormant (T_5 = 0). | C4 |
| K9 | `state28d.hpp:204-208` | "OPEN/DEAD" and "HUNTER P12": the quantity 10⁻²⁰ J is un-derived and the enclosing function has no caller. Retired vocabulary (HUNTER role cancelled 2026-07-31). Candidate for quarantine, not deletion. | read |
| K10 | `laws.hpp:2476` vs `:838` | Electron body scale: `r_electron_body_open` = 3.0×10⁻²⁰ m (from 1.2 mm/s) against `R_excl_e` = 2.878×10⁻²¹ m: factor 10.43, no record of which the engine treats as the electron's body. | C8 |
| K12 | files that redefine engine constants (Procedural §1.1: no file redefines a constant the engine exposes) | `Benchmarks/neutrino_investigation.cpp:15` declares its own `e_charge` and carries an ℓ_P literal; `sdt_hierarchy_occlusion_verify_corrected.cpp` (repo root) carries an ℓ_P literal; the working-tree search (partial: it hit its time limit) lists 40+ further files with the literal, all under `Projects/sdt-investigations/` and `Laws/laws_scroller.html`, the generated mirrors under `docs/`, and `Textbook_Showcase/figures/impressions_src/ch11_fig3_and_imp1.py`. This is the spread you described. Migration list: `PROPOSALS.md` P3b. | git grep + working-tree grep |
| K11 | `laws.hpp:143,144` | `proton_wake` (`:1119`) uses the measured R_p = 8.414×10⁻¹⁶ m; `P_eff` (`:473`) uses R_p_lock = 4ħ/(m_p c) = 8.4124×10⁻¹⁶ m. Both are documented; the 0.02% split is not stated at the consumer. | read |

## 4. Retired register in active canon and theory (Gateway behavioural §1)

| id | Where | Term | Action |
|---|---|---|---|
| R1 | `laws.hpp:506,514,541-544,2349-2350`; 7 files, 16 hits | identifier `R_charge` and the phrase "charge quantisation" (T8) | rename to a geometric name (PROPOSALS P5); consumers listed |
| R2 | `laws.hpp:126,201,2370`; `materials.hpp:149,156,176-180`; 5 files, 7 hits | identifier `e_charge`, `circulating_charge_C` | rename (P5); SI exact value unchanged |
| R3 | `laws.hpp:143,210`; `nuclear.hpp:658` | "charge radius" (literature name, quoted), "charge conservation" | `nuclear.hpp:658` rewrite as circulation-direction conservation; the two quoted names are a quotation exception, kept |
| R8 | `Compiler/include/sdt/compiler/types.hpp:358` | the description string "Charge radius defines the planar boundary of the charge region"; `dimension_engine.hpp:186` registers `R_charge` | rewrite with the identifier rename (P5) |
| R4 | `cosmology.hpp:113` | "KILLED by CR09" | "excluded by CR09" |
| R5 | `laws.hpp:177,2715` | "OWED", "owed" | "open" |
| R6 | `state28d.hpp:174,204` | "HUNTER", "DEAD" | "audit flag", "no caller" |
| R7 | `Laws/SDT_Complete_Laws.md` (33), `SPATIAL_DISPLACEMENT_THEORY.md` (15), `…_PAPER.md` (14), `Theory/CONDENSA…` (12; also "honest" ×4, "KILLED" ×5), `Laws/LAW_OF_VORTEX_TOPOLOGY…` (5), `Theory/06_Input_Elimination.md` (6), `THE_RELEASE_CASCADE_THEOREM.md` (2), `00_Ruleset.md` (1), `01_Closure…` (1), `02_Inputs…` (1) | counts of "charge" (case-insensitive) and other retired terms | rewrite at first touch; Laws/ files are canon: propose-and-wait |

## 5. Structure and stale pointers

| id | Finding |
|---|---|
| P1 | `CLAUDE.md`, `Theory/02:3`, `Theory/06`, `REPOSITORY_MAP.md` point at `derivelist/`, `Hubble/`, `Experiments/`, `Papers/`, `Release/`, `ATOMICUS/`, `Audits/`, `_archive/`. All are tracked in HEAD and absent from the working tree. Locations now: `derivelist/`, `ATOMICUS/`, `Audits/`, `Release/`, `Papers/`, `_archive/` in `Desktop/sdt-website/`; `Hubble/`, `Experiments/` in `Desktop/sdt-investigations/`; investigations also in `Projects/sdt-investigations/`. |
| P2 | `CLAUDE.md` says the suite runs B01–B25. The suite file holds 39 benchmark functions; the ledger records 64/64 earned after 2026-10-16. |
| P3 | `Theory/07_Cyclic_Reiteration.md` is one line, empty. `Theory/03` calls the chain "COMPUTED (Shapiro → T–P–c identities → IR → gamma c_far→0)" and `CLAUDE.md` lists the file as a required read. The record that backs the ledger row is not in the file. |
| P4 | Tracked scratch and binary files: 27 tracked files match `*.exe`, `*.obj`, `tmp/`, `build*`: one executable (`_archive/Investigations/04_Atomic_Physics_and_Spectroscopy/APS03_Universal_Drafting_Crossover/aps03_verify_2026-08-15.exe`), 24 page images under `tmp/pdfs/gom25_trk218_1996/`, and `tmp/refine_site.py`, `tmp/reorganise_site.py` (Procedural §4: scratch lives in the scratchpad, never committed). `Laws/laws string.txt` is tracked and 0 bytes. `Laws/~$T_Complete_Laws.md` (162 bytes, Office lock file) is on disk and untracked. Local `Benchmarks/nuclear_grammar.exe` and `.obj` are untracked. Candidates for move: item by item in `PROPOSALS.md` P7; none deleted. |
| P5 | Working tree is mid-separation: 7,768 tracked files deleted from the working tree, uncommitted. Not touched. |

## 6. Items that should be included and are not

| id | Item | Why / source |
|---|---|---|
| M1 | A measured baryon koppa seat Ѻ_b,obs in `measured::` (class OBSERVED, named input G), with ℓ_P derived from it and the lock wake | K1; `derivelist/03` requires "a new independent numerical input path must document its koppa and wake provenance separately" |
| M2 | Ratio-frame statement: λ/s = Λ invariant, redshift = spation ratio, hop count N a count, hop = spation to spation | K5; author statement |
| M3 | Age of this iteration as Σ(hop periods) with the hop index of the exponent change (z_x) as the stated free input; the engine carries two unrelated constants (K3) | spation age assessment F2: 3.1×10¹⁰ Gyr (z_x = 1.6) to 8×10⁴ Gyr (z_x = 20) at fixed hop count |
| M4 | Second-route check for the baryon koppa: inverting `release_acoustics` from an observed ruler gives s/ℓ_P = 1.071 (136.11 Mpc), 1.016 (143.5), 0.991 (147.09) | Procedural §3.4; engine L_present = 145.83 Mpc against 147 (class X, ΛCDM-inferred: shared input) |
| M5 | Ledger rows for engine-comment open items not in `Theory/03`: K8, K9, K10; `T_rec`/`z_rec` migration (`laws.hpp:177`); Lamb absolute interval and atomic extension beyond Ne (`laws.hpp:2780-2786`); R_CMB origin (K2) | read both |
| M6 | Body of `Theory/07_Cyclic_Reiteration.md` (P3) | |
| M7 | Pointer map after separation (P1) | |

## 7. Candidate relation recorded as exploratory (UNREGISTERED; not an earned result)

With λ/s invariant and the self-similarity wager at the present epoch, s_far = √(λ³/R_CMB) = 1.123×10⁻¹⁸ m (Wien λ) to 1.60×10⁻¹⁸ m (photon-number peak). Then P_conv(s_far) = R_CMB u_CMB/s_far = 3.54×10³¹ Pa to 2.48×10³¹ Pa against P_eff = 5.227×10³¹ Pa, so f = P_eff/P_conv = 1.48 to 2.10 in place of 2.12×10⁻¹⁷ (C2). Reading: ℓ_P as stored is the spation at the matter boundary (the local, compressed value) and the far-field spation is ℓ_P/f_stored ≈ 7.6×10⁻¹⁹ m. If it holds, the transfer function f is O(1) and the f-calibration debt (`laws.hpp:485-488`, Law I §31.3) leaves the ledger. Same scaling applied to V_disp ∝ s gives R_excl_e = 1.18×10⁻¹⁵ m (C3), the order of r_e. Choice of wager made after seeing outcomes; wavelength definition spread 1.4×; R_CMB class X (K2). Requires a pre-registration before it is quoted.

## 8. Open-item dispositions

Closed, with evidence:

| Item | Evidence |
|---|---|
| T3/T4 label mismatch (held for the Operator, `EXTERNAL_AUDIT_2026-10-16_ASSESSMENT.md` last line) | `laws.hpp:517-519` reads "Theorem T3; T4 = the same mechanism … label corrected 2026-10-16"; header lines `:10`, `:452` read "T3–T4"; `git grep` finds no other T4 use |
| CANON_PROPOSALS P1–P3 | applied (`laws.hpp:2362-2365`, `:529-534`); header of that file says applied |
| Spation-scale route A grade (S1) and age bound (S2) | corrected above |

Not closable by edit (each needs a derivation, a measurement or an author decision; stated so rather than marked closed):

| Item | What closes it |
|---|---|
| α's integer 137 from winding topology (`Theory/06` [PARTIAL]) | derivation from W=1 torus mode partition |
| Absolute mass/action seat magnitude | Law-IV engaged-volume normalisation without consuming a mass |
| R_p = (W+1)ħ/(m_p c) premise | derivation of the W+1 boundary from lock/action dynamics (note: it is what makes ƛ_p = ħ/(m_p c) and so ℓ_P = ƛ_p √α_G) |
| Law-III origin of `koppa_per_baryon` without ℓ_P↔G (PARKED_PERMANENT) | the proton's own c-boundary (v_surface 1.831c gives the hydrogen Ѻ = r_e, not the gravitational koppa per baryon; r_e/Ѻ_b = 2.27×10³⁹ = R_p r_e/(4ℓ_P²) is the closure restated) |
| W=2 stability, barrier, lifetime | lattice reconnection calculation |
| Hop index of the exponent change z_x / relay-front law, hence the age | pre-registered fit using the BAO hop-front plus a relay-front law |
| R_CMB origin (K2) | the author states the origin; if ln(1+z)/σ₀, the class-X label stands and the compounding guard applies |
| Flyby anomaly, Hayabusa2 control, Cassini frames, superheavy N ≥ 168, Lamb amplitude, atomic extension beyond Ne | data not in repo or computation not done |
| Native sound-speed rule in a compressed medium (BAO 143.5 Mpc) | not found in the repo; needs the author's rule |

## 9. Labels

Constants and read values: MEASURED-INPUT. K1–K11 numbers: COMPUTED (arithmetic restatements of repo formulas). Section 7: unregistered, exploratory. No result in this file is promoted.
