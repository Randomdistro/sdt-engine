# Deep dive — change proposals (propose-and-wait)

Ids match `ASSESSMENT.md`. Nothing here is applied. Each item gives current text, proposed text, the downstream to check, and the approval it needs. Apply item by item on the author's word. No deletion is scripted; section P7 lists role statements for per-item approval.

## P1 — `Engine/include/sdt/cosmology.hpp` (K2, K3, R4)

Current `:120-125`:
```
//  SDT AGE AND DISTANCE
//
//  R_CMB = ln(1 + z_rec) / sigma_0 ~ 9.53e26 m
//  Without expansion, comoving distance = physical distance
//  Age ~ 48 Gyr (standard comoving distance / c)
```
Proposed (the origin line waits for the author's statement, K2):
```
//  SDT DISTANCE AND CROSSING TIME
//
//  R_CMB = 9.527e26 m is the class-X observed scale of laws.hpp. Its origin: <author states>.
//  t_light_travel = R_CMB / c is the crossing time of a constant-c, constant-s lattice.
//  It is not the age of this iteration: the age is the sum of hop periods along the
//  relay front and depends on the hop index where the exponent changes.
```
Current `:132-138` (`age_SDT_Gyr = 48.0`, `age_SDT_s`): mark `// imported standard comoving distance over c — class X, not an SDT age` and remove from the "age" name by renaming to `imported_comoving_light_time_Gyr` at the same change (consumers: grep `age_SDT`). Current `:113` "was KILLED by CR09" → "was excluded by CR09". Check: B-suite rows or site text quoting 48 Gyr.

## P2 — `laws.hpp:191-198` R_CMB provenance (K2)

Current `:194` "input_dependency: measured-observable // from H_0 + z_rec" and `:196` "DOES NOT pass delete-test". Proposed: state the origin the author gives, in one line, and drop the other two statements. Two cases:
- origin ln(1+z)/σ₀: keep class X, add "compounding form; no SDT derivation cites it (cosmology.hpp guard)";
- origin an independent observed distance: record the dataset and date, and delete "from H_0 + z_rec".
Computed reference: ln(1+z)/σ₀ = 9.599×10²⁶ m (Planck H₀, z = 1089), 8.858×10²⁶ m (SH0ES).

## P3 — ℓ_P from one observed koppa (K1, M1)

Current `laws.hpp:99` (stored literal, disclosure `:111-119`):
```cpp
inline constexpr double l_P = 1.616'255e-35;   // [m] Planck length
```
Proposed, after `m_p` (`:146`) inside `measured` (move the declaration; check nothing between `:99` and `:146` uses `l_P`):
```cpp
// Observed baryon koppa Ѻ_b = G m_p / c² (G CODATA 2022 = 6.674'30e-11, torsion-balance).
// OBSERVED. Contaminating input for every quantity built on it: G, via those measurements.
inline constexpr double koppa_baryon_obs = 1.242'115'849e-54;   // [m]
namespace detail {
    [[nodiscard]] constexpr double csqrt(double x) noexcept {
        double r = x;
        for (int i = 0; i < 400; ++i) r = 0.5 * (r + x / r);
        return r;
    }
}
// FLM07 lock wake: ƛ_p = R_p_lock/4 = ħ/(m_p c). Spation closure: ℓ_P = √(Ѻ_b · ƛ_p).
inline constexpr double l_P = detail::csqrt(koppa_baryon_obs * (hbar / (m_p * c)));
```
Computed: ℓ_P = 1.616255×10⁻³⁵ m, ratio to the stored literal 1.000000 (C1). Relative uncertainty ½u_r(G) = 1.1×10⁻⁵. With the measured R_p/4 as wake the value is 1.000098 ℓ_P (R_p uncertainty 0.2% → 0.1% on ℓ_P); the lock wake is used because `P_eff` already uses it. The header `:100-119` is rewritten: provenance = closure from one observed koppa and the integer W+1; tier of the stored number: replaces "CALIBRATED(1)" by MEASURED-INPUT (Ѻ_b,obs) with named shared input G; the 2026-10-16 disclosure paragraph stays as the record of why.
Second route (Procedural §3.4, M4): inverting `release_acoustics` from an observed ruler gives s/ℓ_P = 1.071 (136.11 Mpc, SN-calibrated), 1.016 (143.5), 0.991 (147.09, Planck r_d; ΛCDM-inferred, shared input). Recorded as a cross-check, not a determination.
Downstream: `bridge::koppa_per_baryon` (`:1120`) keeps its form; `lP_from_closure_floor` (`:2899`) becomes a consistency check against `koppa_baryon_obs`, still identity-grade for the lock wake and 1.000098 for the measured wake (state this in the comment). Rebuild the suite, expect changes below 10⁻⁶ relative on ℓ_P-dependent rows, then the website pipeline (CLAUDE.md "Website pipeline").

## P3b — files carrying their own ℓ_P literal (K12)

Migrate one at a time to `#include <sdt/laws.hpp>` and `sdt::laws::measured::l_P`: `Benchmarks/neutrino_investigation.cpp` (also local `e_charge`), `sdt_hierarchy_occlusion_verify_corrected.cpp`, and under `Projects/sdt-investigations/Investigations/`: `00_Master_Cascade/Outstanding_Closure_Iteration42/outstanding_closure_suite.py`; `01_Foundations_and_Lattice_Mechanics/` FLM01 (`flm01_r2_hierarchy_and_scales.cpp`, `flm01_scroller.html`), FLM02 (`flm02_r2_zero_force_on_crn.py`, `flm02_scroller.html`), FLM03 (`flm03_spation_rotation_map.cpp`), FLM06 (`flm06_closure.js`, `flm06_koppa.js`, `spation_packing_resonance.html` ×4), FLM12 (`flm12_d1_recovery.py`); `02_Particle_Physics_and_Topology/` PPT04, PPT05 (cpp, scroller), PPT06 (cpp, scroller), PPT08A; `03_Electromagnetism/` EMC01 scroller, EMC02 (`emc02_charge_solver.cpp`, `run_cq37.cpp`); `04_*` APS01, APS02 scrollers; `04_Atomic_and_Spectroscopy/AS02`; `06_Gravitation_and_Orbital_Mechanics/GOM09` (three cpp). HTML and JS files cannot include the header; they take the value from the generated `dist/laws.hpp` through the site build. The list is partial (the search hit its time limit); regenerate with the repository's grep after P3.

## P4 — `Theory/00_Ruleset.md`, `04_Notation.md` (K4, K5, K7, R1)

Ruleset T16, current `dτ/dt = √(1 − zR/r)` → proposed `dτ/dt = 1 − z`, z = ϟ/r (GOM22, `laws.hpp:2859`). T11 (special relativity, motion) keeps its form.
Ruleset T8, current "Charge quantisation: R_charge = √(R_p r_e)" → "Pair interaction radius: R_pair = √(R_p r_e)".
Ruleset R2, current "Transmission is nearest-neighbour only at rate c = ℓ_P / t_P" → "Transmission is nearest-neighbour; the hop is spation to spation. Locally c = s/t, s the local spation length, t the local hop period."
Ruleset R4, current "The lattice has N = R_CMB/ℓ_P radial shells" → "The lattice has N radial shells, a count. R_CMB = N s only where s is constant; in general the path is the sum of hop lengths."
Add to Notation: Λ = λ/s, invariant along the ladder (redshift is the ratio of spations, 1 + z = s_now/s_then).
Notation row ℶ / Ruleset T17: Ѻ in place of ℶ (K7), at first touch.
Prohibitions line "Any constant not derivable from {ℓ_P, c, ħ, k_B, T_CMB, α, m_e, m_p}" → "Any constant not derivable from the seat of `Theory/06` (one observed baryon koppa, the mass/action seat, T_CMB)" after P3 is approved.

## P5 — identifiers (R1, R2, R8)

`R_charge` → `R_pair`: `laws.hpp:506,514,541-544,2349-2350`; `Compiler/include/sdt/compiler/dimension_engine.hpp:186`; `types.hpp:358` (and its description); `Laws/SDT_Complete_Laws.md:1692`; `SPATIAL_DISPLACEMENT_THEORY.md:119,121`. `Compiler/output/*` is regenerated by the tool (not hand-edited).
`e_charge` → `e_SI`: `laws.hpp:126,201,2370`; `materials.hpp:180`; `Benchmarks/B01_B25/benchmarks_b01_b25.cpp:539`; `Benchmarks/B01_B25/benchmarks_suite.cpp:40`; `Benchmarks/neutrino_investigation.cpp:15` (local copy, remove with P3b). `materials.hpp:149-176` parameter `circulating_charge_C` → `circulation_unit_C`, with the comment rewritten as circulation direction and rate.
`nuclear.hpp:658` "charge conservation" → "conservation of the circulation-direction count".
One change, all consumers, in one commit; rebuild suite and site check after.

## P6 — `derivelist/03_l_P_planck_length/DERIVATION.md` (K6)

Current "The spation radius is ℓ_P/2." → "The spation is a surface of cross-section ℓ_P²; it has no radius." Add under Numerical implementation the closure of P3 and the second route (M4). File lives in `Desktop/sdt-website/derivelist/` (tracked in HEAD of this repo, absent from the working tree).

## P7 — per-item move/removal candidates (P4 of assessment); none approved

| Item | Role | Proposal |
|---|---|---|
| `Laws/laws string.txt` (0 bytes, tracked) | empty placeholder | remove on approval |
| `Laws/~$T_Complete_Laws.md` (162 bytes, untracked) | Office lock file | remove on approval |
| `_archive/Investigations/04_Atomic_Physics_and_Spectroscopy/APS03_Universal_Drafting_Crossover/aps03_verify_2026-08-15.exe` | compiled binary beside its source | untrack; source stays |
| `tmp/pdfs/gom25_trk218_1996/page-01.png … page-24.png` | page renders of a PDF used for GOM25 | move to `Datasets/` with a manifest row (sha256, provenance, date) or untrack |
| `tmp/refine_site.py`, `tmp/reorganise_site.py` | site-restructure scratch scripts | read, then move to the scratchpad or `scripts/` |

## P8 — `CLAUDE.md`, `REPOSITORY_MAP.md`, `Theory/02:3` (P1, P2)

Replace directory pointers by their present locations (`ASSESSMENT.md` P1); change "runs B01-B25" to "runs the full suite (B01 to B39 at this date; tally printed by the run)"; list the separation state (7,768 uncommitted working-tree deletions of 2026-11-10) under "Directory layout".

## P9 — `Theory/07_Cyclic_Reiteration.md` (P3, M6)

The file holds one line. Populate from the author's chain (Shapiro → T–P–c identities → IR → gamma, c_far → 0). Record available: `M-COS-1.md` closing items (c = c₀(T₀/T)² along the ladder, P_bath ∝ s⁻⁴, crossing time of the fixed-N region ∝ 1/s, cyclic return needing the N–T dynamics). Needs the author's text; no physics is invented here.

## P10 — `state28d.hpp` (K8, K9, R6)

`:174-179`: add that the stated candidate S ~ P_conv/R_torus is 48–53 decades above the coded 10¹⁰ Pa/m, so it is not a closure of that scale; keep the term. `:174,204`: "HUNTER P11/P12" → "audit flag 2026-07-03 (P11/P12)", "OPEN/DEAD" → "open; the enclosing function has no caller".
