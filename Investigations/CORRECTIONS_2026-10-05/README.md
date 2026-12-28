# Correction pass of 2026-10-05

The pass that followed the October audit
(`../AUDIT_ALL_INVESTIGATIONS_2026-10-05/ERRORED_INVESTIGATIONS.md`, 138 errored investigations).
The instruction was to correct every error inside SDT structure: no G and no GM; mass only as a
baryon count with its spatial resistance; no fields or wavefunctions as primitives. The blank-slate
renewal of the next day (`../RESET_2026-10-06/`) superseded it as the route to current results.

## Files

| File | Content |
|---|---|
| `ledger_bulk.csv` | One row per corrected folder (138 rows): status, action, what remains |
| `ledger.csv` | The four folders given full repairs, with the same columns |
| `PROPOSALS_awaiting_approval.md` | Renames, canon items and model decisions that need James's ruling. None was carried out. |

The full table (problem, correction, action) is in the audit folder, as `ERRORED_INVESTIGATIONS.md`
and `.csv`.

## What the pass did

1. **Annotation.** Each corrected folder's `PROMPT.md` received a dated "Audit correction
   2026-10-05" block giving the finding, the correction, and a status of ANNOTATED, RULE
   RECORDED or OWED.
2. **Repairs, where they could be made.** New or corrected tools, each validated before use:
   - the GD06 lensing eikonal integrator, OP01 v2, the PM03 evolved pulse, GD03 v2, GD04 v2, and PM04
     v2 with a portable normal generator;
   - compiled output for CR04;
   - 24 measurable gaps written into prompts;
   - data added with provenance (the PREM table, BOSS DR12 BAO Table 3);
   - dead paths fixed and banners reconciled;
   - NP35's gates re-scored, NP24's count reproduced, and the APS13 prompt restored from git.
3. **Audit findings overturned.** Two findings were partly overturned on checking: APS04 was
   withdrawn, and GOM_DAT9 and NSEQ15 were amended. The audit entries were corrected to match.

## Constraints kept

- Nothing was deleted.
- Nothing in `Engine/`, `Laws/` or `Release/` was edited.
- Replaced files stay beside their replacements, labelled as superseded.
- Nothing was committed by the pass itself.

## Two results worth keeping in view

- **Mass inputs.** The galactic tools convert catalogue masses to baryon counts at the engine
  entry (N_b = M/m_p), which is permitted. GOM06 multiplies an Om length by catalogue masses. That
  is shared input, and the debt is to derive the chirp length from the measured f(t).
- **PM04's six-seed ensemble.** The spread of P2 across seeds exceeds every gate, so the earlier
  single-run P2 results (+61.8% and −6.8%) carry no evidential weight (`PM04_VERDICT.md`).
