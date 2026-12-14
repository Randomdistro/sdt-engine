# Chapter 33 Showcase pre-registration

Registered 18 November 2026 before the Showcase run. Object: circular similarity identities, hydrogen ladder, Sun-system boundary length from six observed orbital-element pairs, Earth surface/lunar comparison, pressure-state derivative identity, and hydrogen/proton radius ratios. Illustrative $x=4$ and smooth state functions are SYNTHETIC. Orbital elements retain OBSERVED (processed) provenance.

| ID | Registered check | Acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Circular relations at $x=4$ | Relative error at most `1e-14` |
| T1 | Master relations at nine system points | Relative error at most `1e-12` |
| T2 | Hydrogen ladder $n=1..8$ | Relative error at most `1e-14` |
| T3 | Six planetary estimates of solar $\mathrm{Om}$ | Spread at most `2e-3`; logarithmic trend magnitude below `1e-4` |
| T4 | Earth surface/lunar $\mathrm{Om}$ ratio | In `[0.98, 1.02]` |
| T5 | Logarithmic derivative identity | Relative error at most `1e-8` |
| T6 | Stored hydrogen and proton radius ratios | Values printed |

Build line: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch33_circular_similarity_across_scales -Promote`
