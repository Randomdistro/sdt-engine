# Chapter 18 Showcase instrument: registered criteria

Registered 18 November 2026 before the Showcase companion copy was modified or run. Object: proton lock void geometry, tetrahedral channel moments, action-length comparison, wake closure, and interaction-volume identity. The original registration and source output remain under `Textbook/validation/`.

| id | check | acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Simple-cubic void-radius routine | `sqrt(3)-1`, tolerance `1e-14` |
| T1 | Coordinate tetrahedral and octahedral void ratios, prices, minimum selection, integer relation | Registered source tolerances |
| T2 | Rank-two and rank-four tetrahedral channel moments, extrema, sphere average | Registered source tolerances; 20,000 deterministic generated direction fixtures are SYNTHETIC |
| T3 | Compute `R_p,lock` before reading stored `R_p`; report `C_g`, `W_eff`, and look-elsewhere calculations | Registered source tolerances; 1% comparison window |
| T4 | Baryon koppa closure and legacy ratio | Registered source tolerances |
| T5 | Interaction volume and pressure identities | `1e-9` |

All criteria and tolerances derive from `Textbook/validation/ch18_PRE_REGISTRATION.md`. No post-run criterion changes are permitted. Every execution remains in `Textbook_Showcase_Record/runs/`; only a zero-exit run may be promoted.

Build line:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch18_proton_topology_and_boundary -Promote
```
