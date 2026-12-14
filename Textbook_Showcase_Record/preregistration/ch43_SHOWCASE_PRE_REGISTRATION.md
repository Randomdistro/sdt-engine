# Chapter 43 Showcase pre-registration

Registered 18 November 2026 before the Showcase run. Object: constrained quadratic allocation with KKT multipliers, sensitivity-matrix identifiability and measurement-time design. Allocation matrix and response curves are SYNTHETIC parameterized models.

| ID | Registered check | Acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Analytic two-variable KKT case and Jacobi eigenvalues | Relative/absolute error at most `1e-12` |
| T1 | Four-channel optimum, stationarity and dual sensitivity | Residual at most `1e-12`; finite-difference dual error at most `1e-8` |
| T2 | Sensitivity matrix conditioning as exponential separation decreases | Condition number rises as $\Delta$ falls; $\Delta=0$ has smallest singular value below `1e-6` of largest |
| T3 | Repeated versus later sampling times at $\Delta=0.1$ | Duplicate condition number invariant within `1e-12`; later samples reduce condition by factor at least 2 |

Build line: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch43_constitutive_response -Promote`
