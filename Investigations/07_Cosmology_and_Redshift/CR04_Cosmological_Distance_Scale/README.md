# CR04: cosmological distance scale

**Question.** Can R_CMB, the distance to recombination, be derived from SDT, along with the BAO
scale and the k-hierarchy pattern?

**Current record:** [`CR04_RESET_ASSESSMENT_2026-10-08.md`](CR04_RESET_ASSESSMENT_2026-10-08.md).

| Phase | Grade | Reason |
|---|---|---|
| 1. BAO scale from lattice resonance | G2, open, not run | The sound speed c/√3 is native (radiation pressure u/3, Law I), but the "coupled epoch duration" has no native definition, and the engine has no expansion history |
| 2. R_CMB from H(z) | G2, open, not run | H(z) as a strain rate is undefined, and the prompt itself makes H₀ the bottleneck |
| 3. Linking ratio | G3, construction | Arithmetic from W_e + W_p over an assumed W_H; no decoupling equation |
| 4. k_Hubble pattern | not run | A census against a target; withdrawn as a method |

**Inconsistent targets.** The prompt names two values for R_CMB: 4.4 × 10²⁶ m in the objective,
and 9.527 × 10²⁶ m (`measured::R_CMB`) in the acceptance criteria. They differ by a factor of 2.17.

**Owed.** A native relay-depth rule for R_CMB, stated in relay terms and registered before
comparison. The supplier statements are N = R_CMB/ℓ_P and the FLM06 closure ℓ_P² = Ѻ·ƛ.

## Process correction (HUNTER, 2026-07-02)

The June write-up was marked "INVESTIGATION COMPLETE", but at that point:

- the tool did not compile (`std::puts` applied to a `std::string`, and a missing `<string>`);
- `cr04_results.txt` was written by hand, not produced by the tool.

The fixed tool's output is `cr04_results_compiled_2026-10-05.txt`. It integrates c/H(z) with
H₀ taken from Planck and a ΛCDM reference model, so its R_CMB is not an SDT-native number.

## Files

| File | Role |
|---|---|
| `PROMPT.md` | Specification |
| `CR04_RESET_ASSESSMENT_2026-10-08.md` | Current record |
| `cr04_cosmological_derivation.cpp`, `cr04_results_compiled_2026-10-05.txt` | Pre-renewal tool and its compiled output |
| `cr04_results.txt` | Hand-written June results. Not tool output; not citable. |
| `CR04_COMOVING_DISTANCE.md`, `CR04_K_HIERARCHY_QUANTISATION.md`, `CR04_LATTICE_RESONANCE.md`, `CR04_TOPOLOGICAL_TRANSITION.md`, `CR04_VERDICT.md` | Pre-renewal write-ups |
| `run_cq39.ps1` | CQ39-era run script |
