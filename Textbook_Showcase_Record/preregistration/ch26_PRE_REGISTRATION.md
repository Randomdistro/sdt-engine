# Chapter 26 Showcase instrument: registered criteria

Registered 18 November 2026 before the Showcase companion was modified or run. Object: recurrence closure scaling, central-kernel exponent family, transition ledger identities and leading-order speed budget. The kernel exponent sweep is a SYNTHETIC reference-model family. Source registration and run history remain under `Textbook/validation/`.

| id | check | acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Two known-answer roots | Relative error at most `1e-12` |
| T1 | $r_n/r_1=n^2$, $v_n/v_1=1/n$, action and energy scales across registered $Z,n$ | Registered tolerances |
| T2 | Closure radius $n^{2/(3-p)}$ for $p=1,1.5,2,2.5,2.9$; radial squared-frequency ratio $3-p$; $p=3.5$ closure radius and response ratio | Relative radius error at most `1e-12`; exact family ratios |
| T3 | Ritz combination, series limit and $Z^2$ scaling | Registered tolerances |
| T4 | Largest integer $Z$ with $Z\alpha<1$ | Exactly 137 |

The $p$ family describes central-kernel reference models, not measured atomic states. Stored $\hbar$ and Rydberg identities retain shared-input status.

## Showcase extension registration — 19 November 2026

The reference-model contract now records the convergence order of the geometric bisection used for the central-kernel closure. For the exact case $p=2,n=3,r=9$, compute relative radius errors after 12 and 14 bisections. The observed order is $p_{\rm obs}=\log_2(e_{12}/e_{14})/2$, because the logarithmic bracket width contracts by a factor of four across two steps. Acceptance: $|p_{\rm obs}-1|\le0.05$. The output prints both errors and the estimated order. No model parameter or physical data input changes.

### Amendment — 19 November 2026, before revision

The first refinement execution showed oscillation in point-error ratios from the binary location of the exact root within successive brackets. The convergence metric is therefore the certified log-radius half-width $h_N=\tfrac12\ln(r_{\rm hi}/r_{\rm lo})$, which bounds midpoint log-radius error and halves per bisection. Estimate order by $p_{\rm obs}=\log_2(h_{12}/h_{14})/2$. Acceptance: $|p_{\rm obs}-1|\le10^{-10}$. The output retains point errors as diagnostics and reports the bracket-bound estimate as the convergence result.

Build line:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch26_quantisation_by_recurrence -Promote
```
