# Chapter 40 Showcase pre-registration

Registered 18 November 2026 before the Showcase run. Object: circular branch speed ratios, conditionally regular uniform-density interior, remote-coordinate-time integral and local-duration integral under the active $c_{\rm far}=c(1-\mathrm{Om}/r)^2$ profile, and angular-impulse scale at the boundary. Interior density and radial initial conditions are SYNTHETIC. No compact-object observation is loaded.

| ID | Registered check | Acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Coordinate-time and local-duration antiderivatives | Relative error at most `1e-7` |
| T1 | Circular branch at $r=\mathrm{Om}$ and interior sample ratios | Relative error at most `1e-14` |
| T2 | Uniform-density radial oscillation through centre | Period/speed relative error at most `1e-9`; acceleration ratio at `0.01R` within `1e-12` |
| T3 | Coordinate-time and local-duration integration to $\delta=10^{-3}$ | Relative error at most `1e-6`; late-time product within `5e-3` |
| T4 | Boundary angular-impulse scale | Values printed |

Build line: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch40_compact_objects_and_singularity_tests -Promote`

Run 1 was interrupted before output capture because the delta-squared step schedule made late-time integration impractical. Run 2 was interrupted after a coordinate-time step proportional to $\delta$ remained inefficient for $\dot\delta\propto-\delta^2$. Run 3 uses $h=\min(10^{-4}/\delta,0.05)$, which bounds relative changes in $\delta$ while advancing coordinate time. Governing equations and acceptance criteria remain unchanged.
