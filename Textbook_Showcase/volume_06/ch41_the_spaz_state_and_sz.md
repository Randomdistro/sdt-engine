# Chapter 41 — The Spaz State and Sz

*Volume VI — Sz, Pressure History and Coupled Ratios.* Edition of 18 November 2026. $S$ indexes a branch of coupled response; Sz is a proposed reporting convention. For positive $Q_i$, define $a_i=d\ln Q_i/dS$, $k=c/v$, and $\mathrm{Om}=R/k^2$. Executable companion: [`examples/ch41_the_spaz_state_and_sz.cpp`](../examples/ch41_the_spaz_state_and_sz.cpp). Output: [`validation/ch41_output.txt`](../validation/ch41_output.txt), 19 checks.

## 41.1 Finite ratios and state coordinates

The operational object is a family of finite ratios $Q_i(S)/Q_i(S_0)$ under specified composition, orientation, boundary and history conditions. The log chart

$$x_i=\ln\frac{Q_i(S)}{Q_i(S_0)} \tag{41.1}$$

turns products into sums. Under a monotone reparameterization $S'=f(S)$, finite ratios remain unchanged; derivatives transform as

$$\frac{d\ln Q}{dS'}=\frac1{f'(S)}\frac{d\ln Q}{dS}. \tag{41.2}$$

The numerical spacing of state marks therefore has no physical meaning without a calibration. For $Q=e^{-0.8S}$, the log-derivative is constant in $S$ with coefficient of variation $3.63\times10^{-13}$; under $S'=S^2$ its coefficient of variation is 0.416.

## 41.2 Compatibility identities and route freedom

For $c=P_l/P_t$, $v=c/k$, and $k^2=r/\mathrm{Om}$,

$$a_c=a_{P_l}-a_{P_t},\qquad a_v=a_c-a_k,\qquad 2a_k=a_r-a_{\rm Om}. \tag{41.3}$$

The Showcase checked these identities over 20 synthetic state values and smooth positive functions; maximum deviations were $3.15\times10^{-13}$, $3.52\times10^{-13}$ and $2.45\times10^{-13}$.

Compatibility does not choose a constitutive route. Route A with $P_l=e^S,P_t=e^{S/2}$ and route B with $P_l=e^{2S},P_t=e^{3S/2}$ both give $c=e^{S/2}$ at every state; $a_{P_l}$ is 1 on A and 2 on B. A measured ratio can constrain the response manifold while leaving the path through that manifold undetermined.

## 41.3 Chart domains

The logarithm requires positive arguments. Across 1000 points on $S\in[0.1,6.2]$, $Q=\sin S$ is nonpositive at 501 points. The signed chart $\sinh^{-1}(Q/Q_{\rm ref})$ remains finite at all 1000 points, but does not convert products to sums. For positive $A,B$, the maximum sampled difference $|\sinh^{-1}(AB)-\sinh^{-1}A-\sinh^{-1}B|$ is 1.4884; logarithmic additivity discrepancy is $2.34\times10^{-16}$. A multi-chart description can retain both sign-crossing coverage and product-additive algebra, with transition maps defined on overlap regions.

## 41.4 Reference-model contract and input ledger

State: scalar parameter $S$ plus positive response quantities. Rule: finite ratios and the derivative map (41.2). Numerical method: Richardson-extrapolated log differences; fixed-seed smooth response functions; analytic transformation under $f(S)$. Ledger: compatibility discrepancies, chart domain counts and rate variation. Validation uses exact exponentials and identity (41.3). Sensitivity: derivative values depend on state parameterization; finite ratios do not. Domain: positive quantities for the log chart; signed quantities require an alternate chart.

| Quantity | Provenance |
|---|---|
| Response functions and paths | CONSTRUCTION: SYNTHETIC |
| Finite-ratio invariance and derivative transformation | DERIVED |
| Compatibility identities | DERIVED; COMPUTED checks |
| Chart counts and rate variation | COMPUTED |

## 41.5 The next horizon

- **Z:** define an operational Sz reference with a reproducible physical spacing; calibrate state intervals.
- **Z:** add coordinates for polarization, anisotropy, phase fractions and memory; define state-space dimension.
- **Z:** specify overlapping charts and transition maps across zeros and topology changes; preserve product relations.
- **A:** compare measured ratio families at matched physical states; constrain constitutive routes.

## 41.6 Implementation and verification

Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch41_the_spaz_state_and_sz -Promote`. The executed instrument met all 19 registered checks. All generated functions and reparameterizations print `[SYNTHETIC]`.

## 41.7 Exercises with answers

1. **How does $a$ transform under $S'=f(S)$?** $a'=a/f'(S)$.
2. **Derive the last identity in (41.3).** Differentiate $2\ln k=\ln r-\ln\mathrm{Om}$.
3. **Give routes with the same $c$ and different $a_{P_l}$.** $P_l=e^S,P_t=e^{S/2}$ and $P_l=e^{2S},P_t=e^{3S/2}$.
4. **What does the signed chart preserve?** Finiteness across sign changes; the logarithmic product rule is replaced by a nonadditive composition law.
5. **Why does a constant rate per Sz mark need calibration?** A nonlinear reparameterization changes derivative constancy while preserving finite ratios.

## 41.8 Results and connections

Finite-ratio invariance, derivative covariance and constitutive freedom define the state-reporting layer. Chapter 42 treats the exact relation hypergraph and its invariant structure.
