# Quarantine of 2026-07-03: retracted, do not cite

The two files here were quarantined by the HUNTER adversarial audit, on James's authorisation,
on 2026-07-03. Nothing in this folder may be cited.

| File | Size |
|---|---|
| `SDT_Complete_Canonical_Compendium.md` | 45,762,548 bytes; 772,164 lines |
| `canonical_outline.html` | 6,103,046 bytes, from the same lineage |

## Why they were retracted

1. **Most of the compendium is generated filler.** It has 34,757 stub sections reading "This
   section synthesizes the content implied by `<path>`" (counted again 2026-12-28): the sources
   named were never read. The audit put the filler at about 97% of the file.
2. **Every checkable number in the authored remainder** (about 1.2%) is either a target fed in
   and quoted back, or a coefficient fitted from the answer. For example:
   - The neutron moment −1.91304272 μ_N, "0.002% ✓", is the CODATA value entered as g_n/2 and
     returned.
   - The deuteron B = 2.2246 MeV, "exact match", uses k = 4.240962 MeV/sr, which was fitted from
     2.2246.
   - The alpha binding, "18 × 1.57 MeV = 28.3 MeV, 0.05%", uses 1.57 = 28.3/18.
   - "One equation, all nuclear physics, zero free parameters" is false: alpha binding was
     PENDING and the neutron barrier open.
   - Its "Axiom 1.4" makes quarks, a prohibited primitive, into an axiom. A partial patch on
     2026-07-02 missed one instance, which showed that line-by-line repair could not keep up.
3. **It is an orphaned build product** of an external companion repository. Its `Book.md`
   intermediates are not here, so it cannot be regenerated or maintained.
4. **It plays the same part as the De Rerum treatise** deleted on 2026-07-02: a completion
   narrative over results that did not exist.

## What stays

The hypotheses the compendium names remain legitimate open targets. Current results are in
`Engine/include/sdt/laws.hpp`, `Benchmarks/` and the investigations' assessments, not here. The
`Volume_*.md` outlines, `source_index.md` and the generator scripts one level up, in
`Investigations/PV_canon/`, are kept as an index of the companion repository.

## Evidence

- `Investigations/HUNTER_SCOUR_2026-07-02/MASTER_LEDGER.md`: fabricated item 7, and the origin section.
- `Investigations/HUNTER_SCOUR_2026-07-02/NP_12-21.md`: the neutron moment.
- `Investigations/HUNTER_SCOUR_2026-07-02/THEORY_ATOMICUS_HUBBLE.md`: faults 2 and 3.
- The 2026-07-03 deep scan: a per-file grep table, a stub census, and spot reads across ten
  volumes. It corrected one claim: the fabricated Lamb shift of 1051.8 MHz does not appear in this
  corpus. That number travelled laws.hpp → B04 → De Rerum only.
