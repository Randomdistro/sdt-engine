# Chapter 44 Showcase pre-registration

Registered 18 November 2026 before the Showcase run. Object: Planck integral identities, peak roots, wavelength/energy/number temperature readings, mixed-spectrum shape, octave ratios and engine temperature-map inverses. FIRAS $T_{\rm CMB}$ and SI bridges are MEASURED-INPUT. The 3000 K fixture, mixture temperatures and octave origin are SYNTHETIC or CALIBRATED as labeled.

| ID | Registered check | Acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Dimensionless integrals, peak roots and constants | Registered tolerances in companion |
| T1 | Computed $a,b$ against stored rounded values | Relative differences within `1e-4` and `1e-5` |
| T2 | Three readings on single Planck spectra and frequency-peak conversion | Relative error at most `1e-8` |
| T3 | Equal-energy mixture and near-equal components | Reading spread at least 10%; fit residual at least 0.02; near-equal residual below `1e-3` |
| T4 | Octave temperature/energy ratios and Earth-diameter origin | Exact octave ratios; nearest integer 44 |
| T5 | Engine temperature inverse and Wien mapping | Registered tolerances in companion |

Build line: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch44_thermal_recurrence -Promote`
