# Chapter 20 Showcase instrument: registered criteria

Registered 18 November 2026 before the Showcase companion was modified or run. Object: exact integer alpha-core and helion-base grammars, validity wedges, embedded natural-isotope table aggregates, binary rearrangement identities, and the coordinate relabelling between module counts and $(Z,N)$. Criteria follow the source registration; source registration and runs remain under `Textbook/validation/`.

| id | check | acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Independent Cramer's-rule compositions and helion-base helium-3 | Exact integers |
| T1 | Unimodular inversion on the registered count and $(Z,A)$ grids | Zero mismatches |
| T2 | Alpha and helion validity equivalences on the full registered grid | Zero mismatches |
| T3 | Embedded isotope list ordering, validity set, seven aggregates and derived sums | Exact values |
| T4 | Binary rearrangement identities and class on all registered in-wedge splits | Exact integers and labels |
| T5 | $(Z,N)$ relabelling determinant, inverse and overlay quantities | Zero mismatches |

All evaluations use exact integer arithmetic. No physical binding, stability or lifetime conclusion follows from grammar exactness alone.

Build line:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch20_exact_nuclear_grammar -Promote
```
