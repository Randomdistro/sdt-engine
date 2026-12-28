# Investigation reading register (from 27 October 2026)

This register records which source files have been read, as opposed to merely found, during the
source-acquisition pass for the textbook. James asked for it on 27 October 2026. Textbook
writing was suspended during the pass. The register accepts or rejects no physics claim.

## Standing (`PROGRESS.json`, 2026-10-28)

- 197 complete-file receipts, against 5,892 distinct hashed contents in the inventory.
- Status as recorded: "full reading incomplete; mathematical closure not established".

## Scope

The register covers `sdt-engine` and the adjacent project folders: `sdt-investigations`,
`sdt-website` (with its archives, papers, audits and Atomicus), `SDT solar system` and
`Spatial_displacement_theoriser`. The candidate roots came from a desktop folder inventory. Roots
found later through references are still to be added.

## Rules of the register

- **`inventory.json` lists what was found:** paths, sizes, full hashes of text files, duplicate
  groups, classification and filesystem errors. Being in the inventory never means being read.
  Byte-identical duplicates may share one receipt; differing revisions each need their own.
- **`READING_RECEIPTS.jsonl` lists what was read.** It is append-only, and records the text ranges
  actually shown to the main session, the source hashes, the findings and the unresolved
  references.
  - A complete-file receipt requires the whole file to have been read, with no tool truncation.
  - Search hits, filenames, parsing, hashing and script ingestion do not count as reading.
  - Reading is not execution or verification.
- **Datasets, plots, PDFs, office documents and archives** are recorded separately. Binary files
  are not assumed to have been read, and executables are not run.
- **Missing, inaccessible or unconverted sources** stay in the denominator, marked pending.
- **Modifications.** No canonical header, theory file, earlier investigation or adjacent
  repository is changed. New records live only in this directory.

## Checks run during the pass

Each check was pre-registered here before it was run:

| Check | Registration | Result |
|---|---|---|
| Relay-lock kernel quadrature | `KERNEL_CHECK_REGISTRATION.md` | `KERNEL_CHECK_RESULTS.json`. The independent dimensionless quadrature is consistent, with the finest relative error below 1.63 × 10⁻⁹. |
| PPT09 reset replay | — | `PPT09_BUILD_2026-10-27.txt`, `PPT09_REPLAY_2026-10-27.txt`. The unchanged C++ replay meets its validations, and two polynomial routes agree across 25 cases. |
| PPT20/CR17 conditional check | `PPT20_CR17_CHECK_REGISTRATION.md` | `PPT20_CR17_CHECK_RESULTS.json`, `PPT20_CR17_FINDINGS.md`. 15 controls are consistent. |
| FLM10 stiffness | `FLM10_STIFFNESS_CHECK_REGISTRATION.md` | `FLM10_STIFFNESS_CHECK_RESULTS.json`, `FLM10_STIFFNESS_FINDINGS.md` |
| Benchmark B15 replay and its FD05 response | `B15_REPLAY_REGISTRATION.md` | `B15_BUILD_2026-10-28.txt` (with a second attempt), `B15_REPLAY_2026-10-28.txt`, `B15_FD05_RESPONSE_LEDGER.md` |

`CLOSURE_DEPENDENCIES.md` maps what each closure rests on. `PARTIAL_READING.json` lists the files
read only in part.

**Tools:** `inventory.cjs` (builds the inventory), `read-range.cjs` (records a receipt),
`check-*.cjs` (the checks above).
