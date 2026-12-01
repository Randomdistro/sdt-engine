# Chapter 25 Showcase instrument: registered criteria

Registered 18 November 2026 before the Showcase companion was modified or run. Object: hydrogen-like circulation ladder, boundary/depth identities, rotation-field scaling, Rydberg and wavelength routes, reduced-mass isotope shifts, and leading correction size. Criteria follow the final source registration; source runs remain under `Textbook/validation/`.

| id | check | acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Reduced-mass identity for four stored nuclei and a heavy-nucleus first-order check | Registered tolerances |
| T1 | Ladder identities over $Z=1..5$, $n=1..10$ and rotation-field scaling | Relative error at most `1e-14` |
| T2 | Rydberg/Ry shared-input identities, two wavelength/energy routes, wavelength ratio | Registered tolerances |
| T3 | H-D-T and helion reduced-mass shifts; second-order remainder | Registered tolerances |
| T4 | Leading omitted-term magnitude at $Z=1$ and $Z=30$ | Reported closed-form values |

No measured spectral-line list enters the instrument. Stored Rydberg quantities share the same CODATA input set as the derived value.

Build line:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch25_hydrogen_from_the_circulation_boundary -Promote
```
