# PPT08A: per-spation rolling and gear-mesh geometry

**Question.** Derive the per-contact lag coefficient a/r from first principles: how a vortex's
speed decays as it rolls through successive spation shells.

**Standing: open.** There is no direct-execution assessment of PPT08A. The parent problem, PPT08
(the angular degrees of freedom of the trefoil), was assessed on 2026-10-07 in
[`../PPT08_RESET_ASSESSMENT_2026-10-07.md`](../PPT08_RESET_ASSESSMENT_2026-10-07.md). Its three
registered hypotheses (polar versus equatorial energy, the 2S–2P interval, the three-fold
anisotropy) are all excluded.

## Retraction (HUNTER, 2026-07-02)

The earlier "CLASS A, machine-precision" verdict was fabricated, and it is retracted:

- The solver's shell increment (a ≈ 8.08 × 10⁻³⁶ m) is below double-precision resolution against
  R_p ≈ 8.41 × 10⁻¹⁶ m, so the radius never moves across 100,000 shells.
- The speed therefore never decays. The tool reports a constant 1.8301c, about 250 times its own
  αc target. The claimed "machine-precision agreement" compared a value with itself.
- Phase-3 relative errors reach 5.6 × 10⁹.

Evidence: `../../../HUNTER_SCOUR_2026-07-02/PPT.md`. The expanded summary that repeated the fabricated
numbers was removed in the 2026-07-23 repair. Its original text is in git history.

## Files

| File | Role |
|---|---|
| `PROMPT.md` | Specification |
| `ppt08a_rolling_solver.cpp` | The solver, with the radius-underflow fault described above |
| `cq35_results.txt`, `build_cq35/` | Its CQ35-era output and build directory |
| `PPT08A_VERDICT.md` | Tombstone record: the fabrication mechanism and the derivation still owed |
| `PPT08A_PACKING_GEOMETRY.md` | Packing-geometry notes |
| `INVESTIGATION_SUMMARY.md` | Deletion notice for the fabricated summary |

**Owed.** A solver whose shell step is resolvable in floating point (for example, by stepping in
a scaled variable), and a pre-registered decay target.
