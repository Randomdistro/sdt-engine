# Chapter 26 — Quantisation by Recurrence

*Volume IV — Atomic Recurrence, Spectra and Material Organisation.*  
Edition of 18 November 2026. $J=mvr$ is the action-like seat of a circular route. $\mathrm{Om}=R/k^2$, $k=c/v$, and $z_{\rm depth}=\mathrm{Om}/r$.  
Executable companion: [`examples/ch26_quantisation_by_recurrence.cpp`](../examples/ch26_quantisation_by_recurrence.cpp). Output of record: [`validation/ch26_output.txt`](../validation/ch26_output.txt), 21 checks.

## 26.1 Closure ladder

For a circular route with fixed source scale $\mathrm{Om}$, suppose phase closure gives $J_n=nJ_1$ and $v^2r=c^2\mathrm{Om}$. Then

$$J_n=m v_nr_n=nJ_1,\qquad v_n\propto r_n^{-1/2}. \tag{26.1}$$

Substitution gives $\sqrt{r_n}\propto n$, hence

$$r_n\propto n^2,\qquad v_n\propto n^{-1}. \tag{26.2}$$

For the hydrogen-like engine ladder, $r_n=n^2a_0/Z$ and $v_n=Z\alpha c/n$. Across $Z=1,\ldots,5$ and $n=1,\ldots,10$, the largest relative discrepancies are $2.22\times10^{-16}$ for radius scaling, $1.11\times10^{-16}$ for speed scaling, $5.18\times10^{-12}$ for $m_evr=n\hbar$, and $1.08\times10^{-11}$ for the kinetic-energy magnitude relation

$$\frac12m_ev_n^2=\mathrm{Ry}\frac{Z^2}{n^2}. \tag{26.3}$$

The action and Rydberg identifications share the stored CODATA input set. Equation (26.3) gives the positive kinetic scale; the engine’s level convention assigns the corresponding level energy $E_n=-\mathrm{Ry}Z^2/n^2$.

![Impression 26.1: closed circulation routes carrying one, two and three units of circulating action](../figures/ch26_imp1.svg)

*Impression 26.1. Artist's impression: schematic, not to scale, not data. A core with three closed routes carrying one, two and three circulating forms for $J_n=nJ_1$ with $n=1,2,3$; the push arriving from outside holds each route closed.*

![Figure 26.1: flowchart from closure of the circulation to the ladder, the kernel family and the speed domain](../figures/ch26_fig1.svg)

*Figure 26.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

## 26.2 Central-kernel reference family

To separate integer closure from radial persistence, consider the SYNTHETIC central acceleration family $a_r=-r^{-p}$ with normalized constants $J_1=m=1$. Circular balance gives $v^2=r^{1-p}$ and therefore $J=vr=r^{(3-p)/2}$. Setting $J=n$ yields

$$r_n=n^{2/(3-p)},\qquad p\ne3. \tag{26.4}$$

![Figure 26.2: closure radius against closure index for four kernel exponents](../figures/ch26_fig2.svg)

*Figure 26.2. The radius $r_n=n^{2/(3-p)}$ of (26.4) against $n$ on logarithmic axes for $p=0,1,2,2.5$; the slopes are $2/(3-p)=2/3,\,1,\,2,\,4$. The executed radii at $p=2$ and $p=1$ for $n=1,\dots,4$ are $1,4,9,16$ and $1,2,3,4$ (test T2).*

The radius exponent depends on the kernel: $p=1$ gives $r_n=n$; $p=2$ gives $r_n=n^2$; $p=2.9$ gives $r_n=n^{20}$; $p=3.5$ gives $r_n=n^{-4}$. Bisection recovers (26.4) for $p=1,1.5,2,2.5,2.9$ and $n=1,\ldots,8$ with maximum relative difference $1.78\times10^{-15}$.

The exponent controls sensitivity as well as scale. Logarithmic differentiation of (26.4) gives

$$\frac{d\ln r_n}{dp}=\frac{2\ln n}{(3-p)^2},\qquad \frac{d\ln r_n}{d\ln n}=\frac{2}{3-p}. \tag{26.5}$$

| closure index $n$ | $p=2$ | $p=1$ | $p=2.9$ |
| ---: | ---: | ---: | ---: |
| 1 | 1.0000 | 1.0000 | 1 |
| 2 | 4.0000 | 2.0000 | $1.049\times10^{6}$ |
| 3 | 9.0000 | 3.0000 | $3.487\times10^{9}$ |
| 4 | 16.0000 | 4.0000 | $1.1\times10^{12}$ |

Table 26.1. Closure radii for three kernel exponents (SYNTHETIC family, test T2). The slope of $\ln r_n$ against $\ln n$ is $2/(3-p)$, which is $2$, $1$ and $20$ for these exponents.

At $n=1$, the normalized radius remains unity for every $p\ne3$; higher rungs amplify exponent uncertainty in proportion to $\ln n$. As $p$ approaches 3, the sensitivity diverges and the closure map becomes ill-conditioned. For $p>3$, the exponent changes sign, so increasing the closure index drives the radius inward. This is a property of the declared power-law family and identifies the range where a single exponent cannot be estimated reliably from a short ladder.

The reference-model radius is obtained by bisection in $\ln r$. A bracket half-width $h_N=\tfrac12\ln(r_{\rm hi}/r_{\rm lo})$ bounds the midpoint error in log radius and halves at each iteration. The promoted refinement gives $h_{12}=1.686464\times10^{-2}$ and $h_{14}=4.216159\times10^{-3}$, so $\log_2(h_{12}/h_{14})/2=1.000000000000$. Pointwise radius errors vary with the exact root's position inside the binary brackets; the certified log-width supplies the convergence measure.

The radial response relation from Chapter 17 is

$$\frac{\kappa^2}{\omega^2}=3-p. \tag{26.6}$$

The ratio follows by linearizing the radial equation at fixed angular momentum per unit mass $h$. The effective radial acceleration is $\ddot r=h^2/r^3-r^{-p}$. At a circular radius $r_0$, balance gives $h^2=r_0^{3-p}$ and $\omega^2=r_0^{-1-p}$. For a small displacement $r=r_0+\xi$, first-order expansion gives

$$\ddot\xi=\left[-3h^2r_0^{-4}+p r_0^{-p-1}\right]\xi=-(3-p)\omega^2\xi. \tag{26.7}$$

For $p<3$, the linearized equation is oscillatory with $\kappa=\omega\sqrt{3-p}$. At $p=3$, the restoring term vanishes and higher-order terms control the radial motion. For $p>3$, the linear equation has real exponential solutions. Equation (26.7) identifies local circular stability; it does not by itself establish nonlinear persistence under finite perturbations or a response law for a material boundary.

The five exponents below 3 have positive squared radial frequency. At $p=3.5$, the closure radius at $n=2$ is $0.0625$ and $\kappa^2/\omega^2=-0.5$, giving an exponential radial mode. The integer sequence exists algebraically in both cases; the response spectrum supplies the persistence classification.

## 26.3 Transition ledger

With engine level energy $E_n=-\mathrm{Ry}Z^2/n^2$, the positive transition energy from lower index $n_l$ to higher index $n_h$ is

$$\Delta E(n_l\to n_h)=\mathrm{Ry}Z^2\left(n_l^{-2}-n_h^{-2}\right). \tag{26.8}$$

For every $Z=1,\ldots,4$ and $1\le n_1<n_2<n_3\le12$, the Ritz combination

$$\Delta E(n_1\to n_3)=\Delta E(n_1\to n_2)+\Delta E(n_2\to n_3) \tag{26.9}$$

![Figure 26.3: levels with the Ritz combination of three transitions](../figures/ch26_fig3.svg)

*Figure 26.3. Diagram of the transition ledger: the energy gap from $n=1$ to $n=3$ equals the sum of the gaps $1\to2$ and $2\to3$ (to $2.2\times10^{-16}$ relative, test T3).*

holds with maximum relative discrepancy $2.22\times10^{-16}$. The series limit $n_h\to10^5$ reproduces $\mathrm{Ry}Z^2/n_l^2$ to $2.22\times10^{-16}$ in the registered evaluation. Transition energies scale as $Z^2$ with the same discrepancy. Equation (26.9) follows from differences of one level function and applies to any such ladder.

## 26.4 Leading-order speed domain

For the leading ladder, $v_{Z1}=Z\alpha c$. The condition $v<c$ gives

$$Z<\frac1\alpha=137.035999. \tag{26.10}$$

![Figure 26.4: leading-order speed over c against proton count](../figures/ch26_fig4.svg)

*Figure 26.4. The leading-order ground-state speed $v/c=Z\alpha$ against $Z$ (140 points). The largest $Z$ with $v<c$ is $137$, where $(Z\alpha)^2=0.999475$ (test T4).*

The largest integer satisfying the condition is 137. At $Z=137$, $(Z\alpha)^2=0.999475$, so higher-order movement-budget terms have order-one scale near the edge of this leading approximation. The bound concerns this ladder parameterization and does not classify nuclear existence.

## 26.5 Reference-model contract and input ledger

| Element | Specification |
|---|---|
| State | Circular route radius, speed, action seat and kernel exponent $p$ |
| Closure | $J_n=nJ_1$ |
| Kernel family | $a_r=-r^{-p}$, normalized $J_1=m=1$, SYNTHETIC |
| Radial response | $\kappa^2/\omega^2=3-p$ |
| Known answers | $p=2,n=3\to r=9$; $p=1,n=4\to r=4$ |
| Numerical method | Geometric bisection on $[10^{-30},10^{30}]$; direct closed-form comparison; measured order 1 in log-radius bracket width |
| Domain | Central circular route; exponents tested as listed; no transition operator |

| Quantity | Provenance | Role |
|---|---|---|
| $\alpha,a_0,m_e,\hbar,\mathrm{Ry},c$ | Engine measured/constants | Shared-input ladder scales |
| Equations (26.2), (26.4) | Closure algebra | DERIVED under fixed-source assumptions |
| Equation (26.6) | Chapter 17 central response | Derived radial stability measure |
| Equation (26.9) | Level ledger | DERIVED combination identity |
| $p$ exponent sweep | Declared reference family | SYNTHETIC model settings |
| Bisection log-radius order | Companion refinement | COMPUTED, $1.000000000000$ |

## 26.6 The next horizon

1. Derive $J_1$ from contact mechanics rather than storing the action scale (A, K).
2. Derive the electron restoring operator and calculate radial and transverse modes for each occupied rung (A, K).
3. Supply a transition operator that selects occupied states and predicts transition strengths (A, Z).
4. Propagate the Chapter 27 movement-budget series through the radial response and quantify its effect across $Z,n$ (A, P).
5. Extend the spectral ledger to varying-pressure propagation with separate emission and observer conversion operators (A, Z).

## 26.7 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch26_quantisation_by_recurrence -Promote
```

The instrument checks known roots, 50 ladder states, a five-exponent central family, bisection convergence order, transition identities and the speed budget. **All 21 checks met.**

## 26.8 Exercises and answers

**Exercise 1.** Derive radius scaling in (26.2).  
*Answer.* Since $v\propto r^{-1/2}$, $J=mvr\propto\sqrt r$. Equating $J_n=nJ_1$ gives $r_n\propto n^2$.

**Exercise 2.** Derive (26.4).  
*Answer.* Circular balance gives $v^2=r^{1-p}$; multiplying $v=r^{(1-p)/2}$ by $r$ gives $J=r^{(3-p)/2}=n$.

**Exercise 3.** Why does $p=3.5$ have an exponential radial mode?  
*Answer.* Equation (26.6) gives $\kappa^2/\omega^2=-0.5$; the linear radial equation has real exponential roots.

**Exercise 4.** Derive the Ritz combination (26.9).  
*Answer.* Expand each transition as a difference of the same $E_n$ values; the intermediate $E_{n_2}$ terms cancel.

## 26.9 Results and connections

Chapter 25 supplies the hydrogen scale and finite-mass response. Chapter 17 derives the central-route radial response used in (26.6). Chapter 27 develops corrections to the leading ladder.
