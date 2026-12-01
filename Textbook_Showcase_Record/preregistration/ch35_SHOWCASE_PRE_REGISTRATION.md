# Chapter 35 Showcase pre-registration

Registered 18 November 2026 before the Showcase run. Object: seven-circle channel geometry, disc solid-angle quadrature, half-plane occultation, and fixed-point retarded-time contraction. Geometry fixtures and quadrature reference grids are SYNTHETIC. The channel construction is treated as the declared numerical boundary model.

| ID | Registered check | Acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Quadrature moments and channel-weight sum | Absolute error at most `1e-14` |
| T1 | Seven-circle contact geometry and area weights | Absolute error at most `1e-14` |
| T2 | Axial and off-axis disc solid-angle quadrature | Registered distance-dependent bounds in companion |
| T3 | Partial occultation over 4001 edge positions | Monotone; endpoint values exact; seven-circle maximum error at most 0.1; Boolean comparison exceeds it |
| T4 | Retarded-time contraction for $\beta=0.01..0.99$ | Ratio error at most `1e-6`; iteration count within one of analytic prediction |

Build line: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch35_retarded_many_body_occlusion -Promote`
