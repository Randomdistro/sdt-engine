# Chapter 41 Showcase pre-registration

Registered 18 November 2026 before the Showcase run. Object: finite-ratio invariance, log-derivative transformation, compatibility identities, constitutive route freedom, chart domain across sign changes, and state-spacing dependence. Every response function and reparameterisation is SYNTHETIC.

| ID | Registered check | Acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Known log-derivative values | Relative error at most `1e-8` |
| T1 | Ratios and derivatives under $S'=S+0.3S^3$ | Ratio error at most `1e-14`; derivative error at most `1e-7` |
| T2 | Three log-derivative compatibility identities | Deviation at most `1e-7` |
| T3 | Two routes with identical $c$ and differing $a_{P_l}$ | Ratio difference at most `1e-14`; slope difference equals one |
| T4 | Log and signed chart domains and product composition | Signed chart finite over 1000 points; composition difference exceeds `1e-2` |
| T5 | Constant-rate transformation under $S'=S^2$ | Variation coefficient above `0.3` |

Build line: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch41_the_spaz_state_and_sz -Promote`
