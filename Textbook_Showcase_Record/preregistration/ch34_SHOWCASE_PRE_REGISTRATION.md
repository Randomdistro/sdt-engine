# Chapter 34 Showcase pre-registration

Registered 18 November 2026 before the Showcase run. Object: radial equation, turning points, apsidal advance under a $-\kappa/r^3$ radial acceleration, and open-trajectory periapsis and deflection. Dimensionless initial conditions and $\kappa$ are SYNTHETIC. Source condition is a point source of fixed strength.

| ID | Registered check | Acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Eccentricity from apoapsis data | Relative error at most `1e-14` |
| T1 | RK4 closed ellipses at $e=0.3,0.6,0.9$ | Turning-point and period errors below `1e-8`; invariant drift below `1e-9`; radial residual below `1e-7` |
| T2 | Zero and nonzero $\kappa$ apsidal angles | Zero case within `1e-7` rad; perturbed result within `2e-4` relative |
| T3 | Hyperbolic periapsis and deflection | Periapsis relative error below `1e-8`; deflection error below `1e-5` rad |

Build line: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch34_noncircular_trajectories -Promote`
