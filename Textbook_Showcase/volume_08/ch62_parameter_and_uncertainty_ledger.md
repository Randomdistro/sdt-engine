# Chapter 62 — Parameter and Uncertainty Ledger

*Volume VIII. Edition of 18 November 2026. Companion and output: [`ch62_parameter_and_uncertainty_ledger.py`](../examples/ch62_parameter_and_uncertainty_ledger.py), [`ch62_output.txt`](../validation/ch62_output.txt).* The ledger records provenance separately from numerical uncertainty and calibration.

## 62.1 Shared-input covariance

For measured vector $x$ with covariance $C_x$ and linearised ratios $y=Wx$, covariance propagates as

$$C_y=WC_xW^T. \tag{62.1}$$

With $W=[[1,-1,0],[1,0,-1]]$ and $C_x=\mathrm{diag}(1,4,9)\times10^{-6}$, $C_y=10^{-6}[[5,1],[1,10]]$. Correlation is 0.1414. The difference variance is $13\times10^{-6}$ with covariance and $15\times10^{-6}$ if covariance is omitted, a 15.38% overstatement. Monte Carlo gives $\mathrm{var}(y_1-y_2)=1.294\times10^{-5}$.

For a boundary-truncated Gaussian with $m=0.3$ and $\sigma=0.5$, $\Phi(-0.6)=0.27425$ lies below the boundary. The admissible-draw mean is 0.52843 versus analytic truncated mean 0.52957. For nonlinear $f=x^2$, first-order uncertainty gives standard deviation 0.01000 while exact value is 0.01732, ratio 1.732.

Calibration and prediction are distinguished by withheld data: degree-five fit to eight points has training RMSE 0.01487 and withheld RMSE 0.08676; degree-two withheld RMSE is 0.02262.

## 62.2 Edition ledger

The companion extracts labelled rows from reader chapter tables into [`PARAMETER_LEDGER.csv`](../sources/PARAMETER_LEDGER.csv). Row counts, recognised label counts and chapter coverage are printed in the promoted output. Explicit reference-model settings retain construction labels; measured inputs retain their observation chain.

| Quantity | Provenance | Label |
|---|---|---|
| Covariance fixture | Declared matrix | CONSTRUCTION |
| Gaussian and polynomial fixtures | Registered numerical cases | SYNTHETIC |
| Propagated covariance and fit errors | Companion | COMPUTED |
| Edition chapter ledgers | Reader source | OBSERVED |

## The next horizon

- Propagate measured input covariance through contact-response and particle-route calculations (K, P).
- Replace synthetic boundary and calibration cases with apparatus records (A).
- Derive nonlinear uncertainty propagation for coupled parameter families (Z).

## Implementation and verification

The executed instrument met all registered criteria. Execute: `python -I Textbook_Showcase\examples\ch62_parameter_and_uncertainty_ledger.py`.

## Exercises with answers

1. **Why is $\mathrm{var}(y_1-y_2)$ smaller with positive covariance?** The subtraction term $-2\,\mathrm{cov}(y_1,y_2)$ reduces variance.
2. **When does first-order propagation understate uncertainty?** When the response is sufficiently nonlinear over the input spread; $f=x^2$ gives the registered example.
3. **What does a lower training RMSE establish?** Fit to the fitted points; withheld error tests interpolation or generalisation.

## Results and connections

Chapter 63 binds captured outputs to run digests; Chapter 64 maps the research programme to explicit derivation routes.
