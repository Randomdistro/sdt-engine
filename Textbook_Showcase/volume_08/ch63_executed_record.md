# Chapter 63 — The Executed Record

*Volume VIII. Edition of 18 November 2026. Companion and output: [`ch63_executed_record.py`](../examples/ch63_executed_record.py), [`ch63_output.txt`](../validation/ch63_output.txt).* Reproducibility requires preserved output, source lineage, and a digest bound to each captured run.

## 63.1 Manifest

The Showcase record stores every edition run under a numbered filename. A SHA-256 digest binds each output to its captured bytes; the generated [`SHOWCASE_RUN_MANIFEST.csv`](../../Textbook_Showcase_Record/SHOWCASE_RUN_MANIFEST.csv) lists each filename and digest. Identical digests are valid for deterministic repeat executions. A digest establishes byte equality, while the registration, companion source and environment establish the run's procedural context.

The instrument checks a known SHA-256 answer, inventories reader chapters, companion programs, registrations, promoted outputs and run captures, then confirms that every promoted output contains its completion marker. The manifest links each captured execution to its digest and registration context.

## 63.2 Input ledger

| Quantity | Provenance | Label |
|---|---|---|
| Reader sources and companion programs | Edition tree | OBSERVED |
| Registered criteria | Showcase record | OBSERVED |
| Output hashes and inventory | Direct instrument run | COMPUTED |

## The next horizon

- Bind executable builds, compiler version and source revision to every output digest (Z).
- Add input-data hashes and provenance manifests to data-set-backed chapters (A, C).
- Derive a compact reproducibility contract that preserves sufficient state for resumed computations (Z).

## Implementation and verification

The executed instrument met all registered checks. Execute: `python -I Textbook_Showcase\examples\ch63_executed_record.py`. The CSV manifest and individual run captures are recorded alongside their registrations.

## Exercises with answers

1. **Does a matching digest prove the physical model?** No; the digest binds captured bytes. Physical interpretation depends on inputs, derivation and measurement chain.
2. **Why retain repeated outputs?** Repeated hashes can document deterministic reruns and preserve their registration context.

## Results and connections

Chapter 64 organizes the research programme as a dependency graph whose shared contact response and state progression feed the larger-scale branches.
