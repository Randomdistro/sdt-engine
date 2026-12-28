# PPT09: winding-number stability and reconnection

**Question.** Are W = 2 vortices unstable, and is the W = 3 trefoil protected, so that only W = 1
(electron) and W = 3 (proton) persist?

**Current record:** [`PPT09_RESET_ASSESSMENT_2026-10-06.md`](PPT09_RESET_ASSESSMENT_2026-10-06.md),
with instrument `ppt09_reset_1.cpp` and output `ppt09_reset_1_results.txt`.

| Item | Grade | Meaning |
|---|---|---|
| T1, knot classification of the torus knots (1,1), (1,2), (2,3), (2,5), (3,4) | G4 | Consistent with the knot tables. This tests the mathematics, not the assignment of (p,q) to particles. |
| H2, the envelope-volume energy preference | G1 | Excluded on the pre-registered form and on both secondary conventions. The energy functional and the comparison scale are not fixed by the prompt. |
| H3, absolute topological protection of the trefoil | G1 | Excluded. A finite sequence of reconnections (2 events in the registered move set, 3 single reconnections) takes the trefoil to two W = 1 loops. |
| Stability spectrum, barrier, lifetime | open | Waits on FLM10 and EMC03 |

**For dependents.** FD02 and NP17 cannot take "W = 2 forbidden by topology" or "trefoil eternally
stable" from PPT09. Both are open claims about reconnection energy. What stands is the
classification (T1) and the reconnection event counts (T3).

## Retraction (HUNTER, 2026-07-02)

The earlier "CLASS A / PASS" verdict was fabricated, and it is retracted.

- The original tool, `ppt09_occlusion_integral.cpp`, prints `E(1,2)/[2×E(1,1)] = 1.000000` and
  reports that its own prediction failed.
- No tool computes the quoted "0.71", "40% higher", "0.1 GeV barrier" or "τ ~ 10⁻²¹ s".

The W ∈ {1, 3} conjecture remains a legitimate target. Evidence: `../../HUNTER_SCOUR_2026-07-02/PPT.md`.

## Files

| File | Role |
|---|---|
| `PROMPT.md` | Specification, with the retraction banner and audit-correction block |
| `ppt09_reset_1.cpp`, `ppt09_reset_1_results.txt`, `ppt09_reset_1_results_attempt1_G0.txt` | Renewal instrument and runs. Attempt 1 failed its validation gate and led to Amendment 1. |
| `PPT09_RESET_ASSESSMENT_2026-10-06.md` | Current record |
| `ppt09_occlusion_integral.cpp`, `ppt09_reconnection_pathway.txt` | Pre-renewal tool and notes |
| `INVESTIGATION.md`, `PPT09_KNOT_CLASSIFICATION.md`, `PPT09_TREFOIL_STABILITY_PROOF.md`, `PPT09_VERDICT.md` | Pre-renewal write-ups. They carry the retracted claims and are not citable. |
