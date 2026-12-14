# Chapter 29 Showcase instrument: registered criteria

Registered 18 November 2026 before the Showcase companion was modified or run. Object: one-electron limit, analytic gradient check, multi-start neutral minimization, Hessian stability, first-ionization comparison and vertical/adiabatic relaxation. Randomized log-radius vectors and optimizer starts are SYNTHETIC numerical fixtures. Source registrations and runs remain under `Textbook/validation/`.

| id | check | acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | One-electron radius and energy for $Z=1..10$ | Relative error at most `1e-9` |
| T1 | Analytic gradient against Richardson-extrapolated central difference, 360 cases | Relative error at most `1e-6` |
| T2 | Neutral solver convergence and independent 40-start BFGS comparison for $Z=1..10$ | At least five starts converge per element; force residual below `1e-8`; lowest energy comparison within `1e-7 Ry` |
| T3 | Finite-difference Hessian at each neutral minimum | Positive definite |
| T4 | Hydrogen ionization identity and first ten element comparison | Hydrogen relative tolerance `1e-9`; every listed residual within 10% |
| T5 | Vertical versus separately relaxed ionization for $Z=2..10$ | Vertical energy at least adiabatic energy within `1e-9 Ry` |

Computed ionization values are emitted before the instrument loads the observed comparison list. The comparison window is fixed at 10%.

Build line:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch29_many_electron_organisation -Promote
```
