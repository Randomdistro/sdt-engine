# Chapter 23 Showcase instrument: registered criteria

Registered 18 November 2026 before the Showcase companion was modified or run. Object: binding energies from stored nuclear masses, variation across four fixed contact graphs, separation-energy finite differences, and bulk-radius arithmetic. The source contains an earlier registration and two source runs; those records remain under `Textbook/validation/`.

| id | check | acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Deuteron and triton mass-derived binding energies; helion equals its stored nuclear-mass expression; alpha nuclear-mass comparison is reported | Registered source tolerances; alpha comparison is not a criterion |
| T1 | Relative spread of $B/E_{\rm contacts}$ over d, t, He-3 and He-4 | `1.1149` within relative tolerance `1e-4` |
| T2 | Separation-energy mass forms and triton/helion mirror identity | Registered source tolerances |
| T3 | Close-packing fraction and radius-law scaling | Registered source tolerance `1e-12` |

The four contact graphs are fixed in Chapters 19 and 21. Stored mass entries and the typed alpha binding value retain separate provenance. The instrument reports quantities without asserting a universal contact-energy law.

Build line:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch23_binding_and_stability -Promote
```
