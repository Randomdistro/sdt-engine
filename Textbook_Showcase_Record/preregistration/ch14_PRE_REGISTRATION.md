# Chapter 14 edition instrument: registered criteria

Registered 18 November 2026, before copying or extending the showcase companion. Object: a parameterised one-dimensional contact-recurrence reference model, its exact dispersion and diffusion relations, a ray-integrator known-answer case, and the engine acoustic relation.

The previously registered full criteria are in `Textbook/validation/ch14_PRE_REGISTRATION.md`. The edition selects positive model-conservation, known-answer, dispersion, causal-front, diffusion, ray, and acoustic checks. Model parameter $s$ is SYNTHETIC and is not a measured medium property.

| id | check | acceptance |
| --- | --- | --- |
| V0-V2 | Shared quadrature helpers, recurrence limits, and eigenvalue fixtures | As printed / registered |
| T1 | Nonnegative content and total-content conservation under the two-stream update | $10^{-12}$ and $10^{-13}$ |
| T2 | Plane-wave eigenvalue evolution on a periodic grid | $10^{-11}$ relative |
| T3, T3e | Closed band edge, decay, phase/group velocity and central-difference group velocity | Registered tolerances |
| T4 | Front support within one hop per recurrence count, with the endpoint amplitude | $10^{-12}$ relative |
| T5 | Analytic persistent-direction variance against direct simulation | $10^{-12}$ relative |
| T6 | Known-circle ray path under $n=1/y$ | $10^{-10}$ absolute |
| T7 | Engine acoustic speed at registered loading values and monotonic decrease | $10^{-12}$ / exact ordering |

One edition execution evaluates all listed criteria. Output parameters must carry a `[SYNTHETIC]` tag. Results apply to the declared reference model and engine relation only.

Amendment, registered 18 November 2026 before the ray integrator was extended: add E8, the observed order of the RK4 circular-ray fixture under step halving $h=0.004,0.002,0.001$. Compute maximum path-position error against $(\sin s,\cos s)$ through path length $1.2$ for each step; accept observed order $p=\log_2(e_h/e_{h/2})$ within $0.2$ of 4, and require the $h=0.001$ error below $10^{-9}$. The existing V/T criteria remain unchanged.
