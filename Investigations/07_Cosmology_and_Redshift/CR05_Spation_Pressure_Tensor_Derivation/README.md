# CR05: spation pressure tensor

**Question.** Can the spation pressure tensor and its freeze-out fix the local slope H₀ and the
transfer function f = P_eff/P_conv to within 5%?

**Current record:** [`CR05_RESET_ASSESSMENT_2026-10-13.md`](CR05_RESET_ASSESSMENT_2026-10-13.md).
**Standing: open, not instrumentable as specified, and the retraction stands.**

Computed for the record, from engine constants: f = P_eff/P_conv = 5.2273 × 10³¹ / 2.4608 × 10⁴⁸
= 2.12 × 10⁻¹⁷.

**Owed before a rerun.** A native statement of H₀, saying what sets the local slope in a framework
without expansion, together with its observable and a comparison value that is not a ΛCDM output.

## Retraction (HUNTER, 2026-07-02)

The June "capstone" claim of zero free parameters and a closed framework is withdrawn as
fabricated:

- H₀ was hardcoded to the Planck value (`H0_planck_SI = 2.198e-18`, line 58), and a later assignment
  (line 371 at the time of the audit, line 360 now) overwrote any computed value.
- The Ω_m, Ω_r and Ω_Λ values were Planck 2018 ΛCDM, labelled "from topology".
- `solve_H0_from_R_CMB` was never called.
- The tool's real output had r_c 51% too small, reported as "< 1%". Its printed "derived H₀" is
  2.03 × 10¹⁰ km/s/Mpc.
- The file's own sub-document concedes the circularity (`CR05_HUBBLE_EQUATION.md`: "Observations
  fix H₀ ≈ 67.4").

The closure is excluded. The hypothesis that H₀ follows from spation pressure remains open, and
CR03 states the open problem (R_CMB and H₀ are not derived). Evidence:
`../../HUNTER_SCOUR_2026-07-02/CR.md`.

## Files

| File | Role |
|---|---|
| `PROMPT.md` | Specification, with the gap added 2026-10-05 |
| `CR05_RESET_ASSESSMENT_2026-10-13.md` | Current record |
| `cr05_pressure_solver.cpp` | Pre-renewal solver containing the hardcoded H₀ |
| `CR05_PRESSURE_TENSOR.md`, `CR05_EQUATION_OF_STATE.md`, `CR05_HUBBLE_EQUATION.md`, `CR05_TOPOLOGICAL_FREEZEOUT.md`, `CR05_TRANSFER_FUNCTION_CLOSURE.md`, `CR05_VERDICT.md`, `EXECUTION_SUMMARY.txt` | Pre-renewal write-ups, carrying the retracted claims |
