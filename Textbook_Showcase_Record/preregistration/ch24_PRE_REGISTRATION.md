# Chapter 24 Showcase instrument: registered criteria

Registered 18 November 2026 before the Showcase companion was modified or run. Object: rotation-invariant multipole content, rotational averaging of a traceless tensor, and labelled point-set inversion symmetry. Source registration and run remain under `Textbook/validation/`.

| id | check | acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Traceless tensor, equal-pair dipole invariant and Legendre values | Relative/absolute tolerance `1e-14` |
| T1 | Multipole ranks of tetrahedron, cube, octahedron and icosahedron | Registered normalized zero/nonzero thresholds |
| T2 | Accidental rank-two cancellation and alpha, pair and bent-triton moments | Registered thresholds |
| T3 | Orientation average of three traceless tensors using Euler quadrature | Components at most `1e-13` of largest intrinsic component |
| T4 | Inversion of five labelled configurations with kind preservation | Exact classification |

Every point-set geometry, weight and normalized length is a SYNTHETIC mathematical fixture. No measured spin, parity or moment labels enter the instrument.

Build line:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch24_spin_parity_and_nuclear_moments -Promote
```
