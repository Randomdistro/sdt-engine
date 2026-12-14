# Chapter 46 Showcase pre-registration

Registered 18 November 2026 before the Showcase run. Object: hydrogen c-boundary/proton lock and measured-radius ratios; crossing criterion and state-coordinate integrals; fixed-coordinate versus contemporaneous trajectories; net-rate sensitivity. CODATA constants and stored proton boundary radius are MEASURED-INPUT. State-response rates are SYNTHETIC.

| ID | Registered check | Acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Reduced proton Compton length, classical electron radius, RK4 exact route | Registered tolerances in companion |
| T1 | Lock ratio and engine radius identity | Relative error at most `1e-9`; $|C_g-1|<1e-3$ |
| T2 | Constant and variable net-rate crossing; end-state ratio | Relative error at most `1e-9` |
| T3 | Crossing scaling with net rate and measured/lock log offset | Relative error at most `1e-9`; $|\ln C_g|<1e-3$ |

Build line: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch46_hydrogen_proton_boundary_crossing -Promote`
