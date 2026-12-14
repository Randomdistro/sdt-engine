# Chapter 38 Showcase pre-registration

Registered 18 November 2026 before the Showcase run. Object: exponential-disc kernel, effective source length inferred from the stored rotation table, and baryonic exponential-disc comparison. Rotation points are OBSERVED compiled literature data. Randomized scalar checks are SYNTHETIC. Disc profile is CONSTRUCTION; fitted enhancement exponents are excluded.

| ID | Registered check | Acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Bessel values, Wronskian and large-radius leading correction | Registered tolerances in companion |
| T1 | Log slope of inferred effective source length from 5–14 kpc | In `[0.9, 1.1]` |
| T2 | Reconstruction identity and engine closure at 100 radii | Relative error at most `1e-14` |
| T3 | Exponential-disc/scalar enclosed ratio | Peak and location finite and positive; ratio at 20 scale lengths within 2% of one |
| T4 | Single exponential disc against stored rotation curve | Registered ratios and decline checks in companion |

Build line: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch38_galactic_environments -Promote`
