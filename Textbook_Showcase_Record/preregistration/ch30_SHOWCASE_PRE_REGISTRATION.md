# Chapter 30 Showcase pre-registration

Registered 18 November 2026 before the Showcase run. Object: correspondence between atomic and nuclear geometric observables under a global similarity, followed by symmetry-rank comparison of the engine atomic seats and three nuclear shell constructions. Random geometries and magnitude vectors are SYNTHETIC fixtures. No isotope-chain fit is included.

| ID | Registered check | Acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Exact 12-point similarity recovery at scale 2.7 | Residual and scale error at most `1e-12` |
| T1 | 500 fixed-seed geometry pairs and magnitude sets of length 3, 6, 12 | Global-fit medians at least 0.3; geometry fraction within 5% at most 1%; individual factors reproduce magnitudes exactly |
| T2 | Rank content of cube, icosahedron, cuboctahedron directions and atomic seats for electron counts 2–10 | Nuclear ranks 1–3 vanish; atomic rank 2 stays positive; collinear two-seat value is 1 |

Build line: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch30_atomic_nuclear_correspondence -Promote`
