# Spation Dynamics Textbook (edition of 18 November 2026)

A reader edition in 64 chapters, across eight volumes. Each chapter gives:

- its premises and derivations;
- the numerical and measured inputs it uses;
- a provenance ledger;
- a section on the next horizon;
- its links to the neighbouring chapters.

Each chapter also has a companion program in `examples/` and a promoted output in `validation/`.

**Author:** James Christopher Tyndall, Melbourne.

## Start here

- [Contents and chapter status](CONTENTS_AND_STATUS.md)
- [Notation ledger](NOTATION_LEDGER.md)
- [Equation and execution index](EQUATION_INDEX.md)
- [Sources and provenance ledger](SOURCE_LEDGER.md)
- [Figure index](FIGURE_INDEX.md)
- [Chapter 64: the research programme](volume_08/ch64_open_derivations_and_research_frontier.md)

| Volume | Chapters | Subject |
|---|---:|---|
| I | 1–8 | Ontology, geometry and admissible states |
| II | 9–16 | Pressure response, inertia and propagation |
| III | 17–24 | Persistent structures and nuclear construction |
| IV | 25–32 | Atomic recurrence, spectra and material organisation |
| V | 33–40 | Bodies, fields and propagation |
| VI | 41–48 | State, pressure history and coupled ratios |
| VII | 49–56 | Measurement and cross-domain applications |
| VIII | 57–64 | Engine reference, computation and research programme |

## Reproducing a chapter

From the repository root, run the chapter's companion with the command printed in its
implementation section:

- C++ companions run through `Textbook_Showcase/tools/sb_run.ps1`.
- Python companions run in isolated mode, `python -I`.

Each chapter's promoted output is `validation/chNN_output.txt`. Run captures, pre-registrations,
the formulation audit of 2026-11-19 and the failed-run manifest are in `../Textbook_Showcase_Record/`.
The edition was not re-executed on 2026-12-28.

## Labels

| Label | Meaning |
|---|---|
| `MEASURED-INPUT` | A measurement used as an input |
| `DERIVED` | An algebraic consequence |
| `COMPUTED` | An executed numerical result |
| `CALIBRATED(n)` | Uses the stated number of calibration inputs |
| `OBSERVED` | An external record or compiled observation |
| `CONSTRUCTION` | A declared geometric or synthetic setting |
| `PENDING` | A named route for acquisition or comparison |

Chapter 6 uses Planck-spectrum integrals only to compare thermal quantities and spectra. The
occupation-number representation is not used as a mechanism.

**Terms.** Koppa is the pure number k = c/v. The Om, Ѻ = v²R/c², is a length. Where a chapter
written before the separation gives the length as ϟ or calls it koppa, read it as Om.
