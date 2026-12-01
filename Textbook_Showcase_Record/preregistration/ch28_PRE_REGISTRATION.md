# Chapter 28 Showcase instrument: registered criteria

Registered 18 November 2026 before the Showcase companion was modified or run. Object: causal exponential response, independent profile convolution, Fourier harmonics of a closed central route, and hydrogen recoil ledger. Source registration and run remain under `Textbook/validation/`.

| id | check | acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Bessel integral representation known answers | Registered tolerances |
| T1 | Finite transform of causal exponential and FWHM | Transform error at most `1e-9`; half-width error at most `1e-8` |
| T2 | Lorentzian/Gaussian convolution, detector variance and Voigt FWHM | Registered tolerances |
| T3 | Circular and eccentric route harmonics | Circular higher harmonics at most `1e-9`; Bessel amplitude formula at most `1e-6` relative |
| T4 | Hydrogen 1-to-2 recoil energy and total event ledger | Registered tolerances |
| T5 (amended before run 3) | RK4 step-halving on one eccentric Kepler period at 128, 256 and 512 steps; full-state return, energy drift and angular-momentum drift | Observed order `4.0 ± 0.3`; fine return error below `1e-6`; relative invariant drifts each below `1e-5` |

Response width, convolution settings, route geometry and eccentricity are SYNTHETIC reference-model fixtures. The hydrogen transition energy and mass inputs use stored engine values. The T5 amendment adds numerical convergence and conservation checks for the central-route integrator; the step range was refined after run 2 to resolve full-state return below the registered bound.

Build line:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch28_emission_absorption_and_linewidth -Promote
```
