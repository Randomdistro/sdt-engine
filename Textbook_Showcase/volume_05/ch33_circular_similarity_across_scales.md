# Chapter 33 — Circular Similarity Across Scales

*Volume V — Bodies, Fields and Propagation.* Edition of 18 November 2026. $\mathrm{Om}=R/k^2$, $k=c/v$, $x=r/\mathrm{Om}$, and $z_{\rm depth}=\mathrm{Om}/r$ as a geometric ratio. Executable companion: [`examples/ch33_circular_similarity_across_scales.cpp`](../examples/ch33_circular_similarity_across_scales.cpp). Output: [`validation/ch33_output.txt`](../validation/ch33_output.txt), 16 checks.

## 33.1 Circular state family

For a circular state at reference radius $R$, define $k_R=c/v_R$ and $\mathrm{Om}=R/k_R^2$. Under the inverse-square circular-response relation,

$$v(r)=c\sqrt{\frac{\mathrm{Om}}r},\qquad z_{\rm depth}=\frac{\mathrm{Om}}r,\qquad k_r=\sqrt{\frac r{\mathrm{Om}}},\qquad v^2r=c^2\mathrm{Om},\qquad a=\frac{c^2\mathrm{Om}}{r^2}. \tag{33.1}$$

With $x=r/\mathrm{Om}$,

$$\frac vc=x^{-1/2},\qquad \frac{a\mathrm{Om}}{c^2}=x^{-2},\qquad \frac{P_{\rm orb}c}{\mathrm{Om}}=2\pi x^{3/2}. \tag{33.2}$$

At $x=4$, the three ratios are $1/2$, $1/16$ and $16\pi$. These are closed-form illustrations. Since $\mathrm{Om}$ is defined by $v^2r/c^2$ at a point, (33.2) is an identity there. Empirical content comes from constancy across radii and agreement of independent determinations.

## 33.2 Hydrogen ladder and length distinction

The engine hydrogen rung has $v_H=\alpha c$ at $a_0$, hence

$$k_H=1/\alpha,\qquad \mathrm{Om}_H=\alpha^2a_0=r_e. \tag{33.3}$$

For ladder indices $n=1\ldots8$, the computed product $v_n^2r_n/c^2$ equals stored $r_e$ to $1.1\times10^{-16}$ relative. This is shared-input with the stored CODATA set: the stored $a_0$ and $\alpha$ already encode the relation. The hydrogen boundary and proton lock radius are distinct stored lengths: $r_e/R_p=3.34911$ and $\mathrm{Om}_H/R_{p,\rm lock}=3.34976$.

## 33.3 Planetary determinations

For each planet, observed processed mean semi-major axis $a_i$ and sidereal period $T_i$ give

$$\mathrm{Om}_i=\frac{(2\pi a_i/T_i)^2a_i}{c^2}. \tag{33.4}$$

| Planet | $\mathrm{Om}_i$ (m) |
|---|---:|
| Mercury | 1476.637323 |
| Venus | 1476.649671 |
| Earth | 1476.640953 |
| Mars | 1476.678706 |
| Jupiter | 1478.104971 |
| Saturn | 1476.034751 |

The mean is 1476.791063 m. The max/min spread is $1.403\times10^{-3}$, below the registered $2\times10^{-3}$ window. The slope of $\ln\mathrm{Om}$ against $\ln x$ is $5.493\times10^{-5}$, below $10^{-4}$, across a 24.6-fold range in planetary radius. This is a cross-radius test from independently specified orbital elements. The largest positive offset is Jupiter’s, about $10^{-3}$, the size of the planet-to-Sun mass ratio $M_J/M_\odot=9.55\times10^{-4}$ in Kepler's third law; Saturn's ratio $2.9\times10^{-4}$ is not seen in its offset, and the current calculation does not otherwise decompose source-length and ephemeris-processing contributions to the discrepancy spread.

## 33.4 Earth surface and lunar orbit

The stored Earth surface speed and radius give $\mathrm{Om}_\oplus=4.434139\times10^{-3}$ m at $x=1.4368\times10^9$. The lunar orbit gives $4.477409\times10^{-3}$ m at $x=8.5853\times10^{10}$. The ratio is 1.00976, within the registered interval $[0.98,1.02]$ over a radius ratio of 60. The inputs are distinct; source-length effects and solar and oblateness perturbations are not separated in this comparison.

## 33.5 State variation and axis continuation

For a varying state parameter $S$,

$$\frac{d\ln v}{dS}=\frac{d\ln c}{dS}+\frac12\frac{d\ln\mathrm{Om}}{dS}-\frac12\frac{d\ln r}{dS}. \tag{33.5}$$

The companion used synthetic smooth functions $c(S)=3(1+0.3S)$, $\mathrm{Om}(S)=2e^{0.2S}$, and $r(S)=5(1+S^2)$. At $S=0.4$, finite difference gives 0.02302955668, matching the right side to $1.5\times10^{-9}$ relative. A change in $\mathrm{Om}$ alone does not determine the speed response; $c$ and $r$ responses enter the same derivative.

Circular similarity is defined for nonzero transverse extent. An axial transition requires a path-dependent formulation for circulation conversion, axial response, finite source stress and outgoing transport. The circular branch supplies boundary conditions for that calculation, rather than the continuation itself.

## 33.6 Input ledger

| Quantity | Provenance |
|---|---|
| Equations (33.1)–(33.2), (33.5) | DERIVED: circular-response identities |
| $\alpha,a_0,r_e$ | MEASURED-INPUT; ladder is shared-input |
| Earth surface speed and radius | MEASURED-INPUT: rounded stored values |
| Planetary and lunar elements | OBSERVED: processed mean orbital elements |
| Planetary spreads, slopes, ratios | COMPUTED: Showcase companion |
| $x=4$ example and state functions | CONSTRUCTION: SYNTHETIC |

## 33.7 The next horizon

- **K:** separate source-length effects and orbital-element processing in the planetary spread; reduce the discrepancy attribution range.
- **A:** obtain an atomic depth determination independent of stored $a_0$ and $\alpha$; remove shared-input dependence.
- **Z:** derive the joint response of $c$, $\mathrm{Om}$ and $r$ under state change; determine when widening $\mathrm{Om}$ lowers speed.
- **C:** formulate the circular-to-axial continuation with circulation conversion and outgoing transport.

## 33.8 Implementation and verification

Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch33_circular_similarity_across_scales -Promote`. The executed instrument met all 16 registered checks. Illustrative $x=4$ and state functions print `[SYNTHETIC]`; orbital inputs are documented as OBSERVED, processed.

## 33.9 Exercises with answers

1. **Derive the period ratio in (33.2).** Use $P=2\pi r/v$ and $v=c\sqrt{\mathrm{Om}/r}$.
2. **What is the cross-radius test?** Compare $\mathrm{Om}$ from independent radii or inputs rather than its pointwise definition.
3. **What planetary spread did the six values produce?** $1.403\times10^{-3}$.
4. **Why is the hydrogen ladder shared-input?** Stored $a_0$ and $\alpha$ already encode $\mathrm{Om}_H=r_e$.
5. **What variables enter the state derivative of $v$?** $c$, $\mathrm{Om}$ and $r$.

## 33.10 Results and connections

The central relation is tested across atomic, planetary and terrestrial orbital radii, with each evidence class retained. Chapter 34 generalizes the circular branch to noncircular trajectories and turning points.
