# Chapter 16 edition instrument: registered criteria

Registered 18 November 2026 before the showcase companion was copied. Object: exact ring conservation, the chain-to-telegraph scaling limit in Fourier and real space, conservation properties of two discretisations of a diffusion equation, and the engine's hard-lock transport-kernel ratios and scaling.

The original criteria are in `Textbook/validation/ch16_PRE_REGISTRATION.md`. Generic chain, Gaussian, scheme, and transport-evaluation settings are SYNTHETIC. Engine kernel inputs remain separately tokenised.

| id | check | acceptance |
| --- | --- | --- |
| V0-V2 | Shared helpers, conservative Fourier-mode step, known telegraph solution limits | As printed |
| T1 | Ring content invariant and directional-momentum recurrence | $10^{-12}$ relative |
| T2 | Fourier eigenvalue scaling to telegraph eigenvalues across four hop sizes; observed order near one | Registered tolerance/order interval |
| T3 | Real-space Gaussian solution versus telegraph Fourier solution at three grid spacings; observed order near one | Registered relative error/order interval |
| T4 | Flux-form scheme preserves ring sum to round-off; expanded scheme step-halving drift order | $10^{-12}$ / registered range |
| T5a-T5c | Engine transport coefficients, Pr/Sc/Le ratios, input scalings and rigid-sphere ratio | Registered tolerances |

One execution evaluates every criterion with fixed thresholds. The output tags generic parameters `[SYNTHETIC]` and retains the engine transport results as computations from the stated model domain.
