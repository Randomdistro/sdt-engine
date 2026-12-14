# Chapter 27 — Fine and Hyperfine Power Counting

*Volume IV — Atomic Recurrence, Spectra and Material Organisation.*  
Edition of 18 November 2026. $\beta=Z\alpha/n$ is circulation speed over $c$; $\mathrm{Ry}$ is the stored Rydberg energy.  
Executable companion: [`examples/ch27_fine_and_hyperfine_structure.cpp`](../examples/ch27_fine_and_hyperfine_structure.cpp). Output of record: [`validation/ch27_output.txt`](../validation/ch27_output.txt), 11 checks.

## 27.1 Power-counting parameter

For the leading hydrogen-like ladder, $\beta=Z\alpha/n$. A correction of relative order $\beta^2$ to a leading energy scale of order $\beta^2m_ec^2$ contributes at order $\beta^4m_ec^2$. The relative sizes are

$$\beta^2=(Z\alpha/n)^2=5.325\times10^{-5}\quad (Z,n)=(1,1),$$
$$1.331\times10^{-5}\quad (1,2),\qquad 4.793\times10^{-2}\quad (30,1). \tag{27.1}$$

These values rank candidate terms by scale. Coefficients and state dependence require a response operator.

## 27.2 Fine-structure scale and orbital dependence

The engine function is

$$\Delta E_{\rm scale}=\mathrm{Ry}\frac{\alpha^2Z^4}{n^3}. \tag{27.2}$$

Across $Z=1,\ldots,5$ and $n=1,\ldots,6$, the function agrees with (27.2) to maximum relative discrepancy $2.22\times10^{-16}$. At hydrogen $n=2$, the scale is $9.0565\times10^{-5}\ {\rm eV}$.

As a comparison, the standard $l$-dependent splitting form is

$$\Delta E_l=\mathrm{Ry}\frac{\alpha^2Z^4}{n^3l(l+1)}. \tag{27.3}$$

The ratio $\Delta E_{\rm scale}/\Delta E_l=l(l+1)$ for $l=1,2,3$, $n>l$, and the tested $Z$ range; maximum relative discrepancy is $3.33\times10^{-16}$. For the $n=2$ P pair, (27.3) is $4.5283\times10^{-5}\ {\rm eV}$ and the ratio is 2. For a D pair the ratio is 6. Equation (27.2) supplies an energy scale; the orbital-state factor in (27.3) supplies the comparison pattern. A native mode-response derivation must connect those terms before a line splitting can be computed from the construction.

The movement budget also gives a direct higher-order expansion for the kinetic part of a rung. Set $\beta=Z\alpha/n$ and use the persistence factor $\gamma=(1-\beta^2)^{-1/2}$ from Chapter 13. The exact kinetic response and its convergent binomial expansion are

$$K=(\gamma-1)m_ec^2=m_ec^2\left[\frac{\beta^2}{2}+\frac{3\beta^4}{8}+\frac{5\beta^6}{16}+\frac{35\beta^8}{128}+\cdots\right],\qquad |\beta|<1. \tag{27.4}$$

The leading ladder assigns $K_0=\tfrac12m_ec^2\beta^2=\mathrm{Ry}Z^2/n^2$ under the one-body mass convention. Therefore the first movement-budget correction is

$$\Delta K_4=\frac38m_ec^2\beta^4=\frac34K_0\beta^2,\qquad \frac{\Delta K_4}{K_0}=\frac34\left(\frac{Z\alpha}{n}\right)^2. \tag{27.5}$$

The next retained term is $\Delta K_6=\tfrac5{16}m_ec^2\beta^6$, with $\Delta K_6/\Delta K_4=\tfrac56\beta^2$. More generally, the coefficient of $\beta^{2j}$ in $K/(m_ec^2)$ is $a_j={2j\choose j}/4^j$ for $j\ge1$. The ratio of consecutive terms is

$$\frac{a_{j+1}\beta^{2j+2}}{a_j\beta^{2j}}=\frac{2j+1}{2j+2}\beta^2. \tag{27.6}$$

For $|\beta|<1$, the ratio is below one and the terms decrease; the exact binomial series converges to the movement-budget kinetic response. At fixed $Z$, increasing $n$ suppresses the first omitted term as $n^{-2}$ relative to the leading rung. Increasing $Z$ at fixed $n$ raises that ratio as $Z^2$. Equation (27.5) therefore gives a state-indexed correction to kinetic energy, rather than merely naming an order. The computed values of $\beta^2$ in equation (27.1) insert directly into (27.5); for example, the hydrogen ground-rung fractional kinetic correction is three quarters of $5.325\times10^{-5}$.

This expansion does not by itself equal a spectral correction. A circular state energy combines kinetic response, source response and the radius selected by the closure condition. When the kinetic operator changes, the stationary radius can shift as well; the first-order change of the total energy includes the source term and the induced route variation. A state-independent kinetic increment cannot generate the $l$ dependence in (27.3). Equation (27.5) supplies the movement-budget contribution and fixes its coefficient; a complete fine-structure calculation still requires the route orientation and central-response operator from the electron model. This separation identifies exactly which term follows from the kinematic budget and which term must follow from the closed-route closure.

The finite truncation error can be bounded without numerical quadrature. Define $K_N=m_ec^2\sum_{j=1}^{N}a_j\beta^{2j}$. Because the ratio of consecutive terms in (27.6) is at most $\beta^2$, the positive tail obeys

$$0<K-K_N\le m_ec^2\frac{a_{N+1}\beta^{2N+2}}{1-\beta^2},\qquad 0\le\beta^2<1. \tag{27.7}$$

The upper estimate is conservative because every ratio of consecutive terms is below $\beta^2$ and later ratios increase toward $\beta^2$. At small $\beta$, the first omitted term dominates; near the movement-budget endpoint, the denominator $1-\beta^2$ enlarges the guaranteed tail. A requested relative tolerance can be converted into a maximum admissible $Z/n$ by applying (27.7) to each rung. This creates a direct computational rule for the kinetic series while leaving route-response uncertainty outside the truncation estimate.

For a transition with lower rung $n_l$ and upper rung $n_h$, the fourth-order kinetic ledger difference is

$$K_4(n_l)-K_4(n_h)=\frac38m_ec^2(Z\alpha)^4\left(n_l^{-4}-n_h^{-4}\right). \tag{27.8}$$

This difference has the correct rung dependence for a candidate transition contribution, and it vanishes as $n_h\to n_l$. The emission-energy correction equals (27.8) only if the source-response and route-shift terms cancel or are separately included in the same amount. The closed transition expression is therefore a kinematic component ledger, with the total line displacement determined by the coupled response calculation.

The route shift can be separated from the direct kinetic term by a stationary perturbation expansion. Let $r$ parameterize a closed route and write a declared effective energy family as

$$\mathcal E(r;\epsilon)=\mathcal E_0(r)+\epsilon\mathcal E_1(r)+\epsilon^2\mathcal E_2(r)+O(\epsilon^3),\qquad \epsilon=\beta^2. \tag{27.9}$$

At a stable leading route $r_0$, assume $\mathcal E_0'(r_0)=0$ and curvature $H=\mathcal E_0''(r_0)>0$. Expanding the stationarity equation gives the first route displacement and optimized energy:

$$r_*(\epsilon)=r_0-\epsilon\frac{\mathcal E_1'(r_0)}H+O(\epsilon^2),\qquad
\mathcal E(r_*;\epsilon)=\mathcal E_0(r_0)+\epsilon\mathcal E_1(r_0)+\epsilon^2\left[\mathcal E_2(r_0)-\frac{\mathcal E_1'(r_0)^2}{2H}\right]+O(\epsilon^3). \tag{27.10}$$

The first-order total shift is the correction evaluated on the unperturbed route; route displacement enters the optimized value at second order through the curvature term. A spectral splitting further requires route-orientation coordinates and the corresponding coupled Hessian. Equations (27.9)–(27.10) define the calculation sequence for a state-resolved model: derive the leading route, derive the correction operator, solve the perturbed stationarity condition, then compare transition differences. The scalar kinetic expansion supplies one part of $\mathcal E_1$; contact and source-response terms complete the functional.

## 27.3 Hyperfine and finite-size scales

For hydrogen with proton mass, the executed order estimates relative to the leading ladder are

| Contribution | Relative order | Energy scale using $\mathrm{Ry}=13.605693\ {\rm eV}$ |
|---|---:|---:|
| Fine | $\alpha^2=5.325\times10^{-5}$ | $7.245\times10^{-4}\ {\rm eV}$ |
| Hyperfine order | $\alpha^2m_e/m_p=2.900\times10^{-8}$ | $3.946\times10^{-7}\ {\rm eV}$ |
| Finite-size geometry | $(R_p/a_0)^2=2.528\times10^{-10}$ | $3.440\times10^{-9}\ {\rm eV}$ |

Table 27.1. Power-counting scales. Hyperfine and finite-size entries are orders, without derived coefficients.

The ratios of adjacent scales are approximately $1.9\times10^4$ for leading-to-fine, 1,836 for fine-to-hyperfine, and 114.7 for hyperfine-to-finite-size. The last ratio places both terms within roughly two orders of magnitude before coefficients. Coefficient derivations determine the resulting observable order.

## 27.4 Reference-model contract and input ledger

| Element | Specification |
|---|---|
| State | $(Z,n,l)$ plus nuclear input for finite-size and hyperfine scales |
| Leading parameter | $\beta=Z\alpha/n$ |
| Fine scale | Equation (27.2) |
| Comparison form | Equation (27.3), used as a comparison formula |
| Hyperfine order | $\alpha^2m_e/m_p$ |
| Finite-size order | $(R_p/a_0)^2$ |
| Numerical method | Closed-form arithmetic; no measured splitting loaded |
| Domain | Registered $Z,n,l$ sweep and hydrogen order estimates |

| Quantity | Provenance | Role |
|---|---|---|
| $\alpha,\mathrm{Ry},m_e,m_p,R_p,a_0$ | Engine measured/constants | MEASURED-INPUT |
| Equation (27.2) | Engine atomic function | COMPUTED scale |
| Equation (27.3) | Standard comparison expression | Comparison form, not an input |
| Table 27.1 | Registered order formulas | COMPUTED scales; no correction coefficients |
| Measured line splittings | Not included in this instrument | Future comparison dataset |

## 27.5 The next horizon

1. Derive the $l$-dependent operator from route orientation and coupled circulation, then map (27.2) to state-resolved splittings (A, K).
2. Derive hyperfine coupling from nuclear geometry, overlap and transfer using a single frozen configuration (A, P).
3. Calculate near-core mode exposure to obtain finite-size coefficients for each transition (A, K).
4. Source a measured multiplet dataset and evaluate discrepancies against the derived coefficients with conventions matched (A, S).
5. Couple the kinetic series to the radial and angular response operators, then evaluate state-resolved convergence across $Z,n$ (A, P).

## 27.6 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch27_fine_and_hyperfine_structure -Promote
```

The instrument checks comparison arithmetic, the engine scale, the $l(l+1)$ ratio and three power-counting orders. **All 11 checks met.**

## 27.7 Exercises and answers

**Exercise 1.** Evaluate (27.2) for hydrogen $n=2$.  
*Answer.* $\mathrm{Ry}\alpha^2/8=9.0565\times10^{-5}\ {\rm eV}$.

**Exercise 2.** Why does a relative $\beta^2$ correction have order $\beta^4m_ec^2$?  
*Answer.* The leading scale is order $\beta^2m_ec^2$; multiplication by a relative $\beta^2$ gives $\beta^4m_ec^2$.

**Exercise 3.** What is the ratio between (27.2) and (27.3) for $l=2$?  
*Answer.* $l(l+1)=6$.

**Exercise 4.** Why are hyperfine and finite-size powers not widely separated?  
*Answer.* Their evaluated ratio is 114.7 before coefficient factors.

## 27.8 Results and connections

Chapter 26 derives the leading recurrence ladder. Chapter 24 defines geometric multipole content; a frozen nuclear configuration can supply orientation inputs for hyperfine response. Chapter 28 develops emission and absorption response.
