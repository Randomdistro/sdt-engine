# Spation Dynamics Textbook

Edition of 18 November 2026

This reader edition contains Chapters 1–64 in eight volumes. Each chapter presents its premises, derivations, numerical or measured inputs, a provenance ledger, a next-horizon section, and results connected to the adjoining chapters. Executable companions and promoted outputs are collected under `examples/` and `validation/`.

## Start here

- [Contents and chapter status](CONTENTS_AND_STATUS.md)
- [Notation ledger](NOTATION_LEDGER.md)
- [Equation and execution index](EQUATION_INDEX.md)
- [Sources and provenance ledger](SOURCE_LEDGER.md)
- [Figure index](FIGURE_INDEX.md)
- [Chapter 64: The Research Programme](volume_08/ch64_open_derivations_and_research_frontier.md)

## Volumes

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

From the repository root, execute the linked companion using the command printed in the chapter’s implementation section. C++ chapters use `Textbook_Showcase/tools/sb_run.ps1`; Python chapters use isolated mode, `python -I`. The promoted output corresponding to each chapter is `validation/chNN_output.txt`. Run captures and pre-registrations are held in the sibling `Textbook_Showcase_Record/` tree.

## Provenance labels

`MEASURED-INPUT` identifies a measurement used as an input. `DERIVED` identifies an algebraic consequence. `COMPUTED` identifies an executed numerical result. `CALIBRATED(n)` identifies a quantity using the stated number of calibration inputs. `OBSERVED` identifies an external record or compiled observation. `CONSTRUCTION` identifies a declared geometric or synthetic setting. `PENDING` identifies a named acquisition or comparison route.

Chapter 6 treats Planck-spectrum integrals as a comparison of thermal quantities and spectra. The occupation-number representation is not used as a causal mechanism in this account.
