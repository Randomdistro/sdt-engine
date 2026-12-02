# Chapter 25 — Hydrogen from the Circulation Boundary

*Volume IV — Atomic Recurrence, Spectra and Material Organisation.*  
Edition of 18 November 2026. $\mathrm{Om}=R/k^2$, $k=c/v$, and $z_{\rm depth}=\mathrm{Om}/r$; spectral redshift $z_{\rm spec}$ is separate.  
Executable companion: [`examples/ch25_hydrogen_from_the_circulation_boundary.cpp`](../examples/ch25_hydrogen_from_the_circulation_boundary.cpp). Output of record: [`validation/ch25_output.txt`](../validation/ch25_output.txt), 22 checks.

## 25.1 Hydrogen-like ladder

For nuclear count $Z$ and principal index $n$, the engine ladder is

$$v_{Zn}=\frac{Z\alpha c}{n},\qquad r_{Zn}=\frac{n^2a_0}{Z}. \tag{25.1}$$

Its boundary length and depth ratio are

$$\mathrm{Om}_Z=\frac{v_{Zn}^2r_{Zn}}{c^2}=Zr_e,\qquad
z_{\rm depth}=\frac{\mathrm{Om}_Z}{r_{Zn}}=\left(\frac{Z\alpha}{n}\right)^2,
\qquad k=\frac{n}{Z\alpha},\qquad z_{\rm depth}k^2=1. \tag{25.2}$$

![Impression 25.1: a small solid core with circulation routes at one, four and nine route radii](../figures/ch25_imp1.svg)

*Impression 25.1. Artist's impression: schematic, not to scale, not data. A small solid core and three circulation routes whose radii stand in the ratio $1:4:9$, with one circulating form on each; the push arriving from outside holds each form on its route.*

![Figure 25.1: flowchart from the circulation ladder to spectral routes and isotope shifts](../figures/ch25_fig1.svg)

*Figure 25.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

![Figure 25.2: depth against level for hydrogen](../figures/ch25_fig2.svg)

*Figure 25.2. The depth $z=(Z\alpha/n)^2$ of (25.2) for $Z=1$ and $n=1,\dots,10$ on a logarithmic axis; at $n=1$ it is $53.25$ ppm, the size scale quoted in Section 25.4 (test T4).*

Across $Z=1,\ldots,5$ and $n=1,\ldots,10$, maximum relative discrepancies for the first three identities are $3.33\times10^{-16}$, $3.33\times10^{-16}$ and $2.22\times10^{-16}$. The product identity follows from definitions sharing $v$ and $r$; its numerical closure is an internal algebra check.

The engine rotation-field function is $v_{\rm rot}(r)=c\alpha\sqrt{a_0/r}$. At radius $r_{Zn}$, this evaluates to $\alpha c/n$, or $v_{Zn}/\sqrt Z$. At $Z=1$ the function and ladder agree; for $Z>1$ the ratio is exactly $1/\sqrt Z$. For $Z=2$, the ratio is $0.707107$. A field relation that reproduces the full ladder for general $Z$ follows directly from $v^2r=c^2Zr_e$:

$$v_{\rm rot,Z}(r)=c\alpha\sqrt{\frac{Za_0}{r}}. \tag{25.3}$$

At $r=r_{Zn}$, equation (25.3) returns $Z\alpha c/n$. Equation (25.3) is a derived extension of the ladder relation.

## 25.2 Spectral scale and two wavelength routes

The engine derives a Rydberg scale from stored constants,

$$R_\infty^{\rm derived}=\frac{m_ec\alpha^2}{2h}. \tag{25.4}$$

The ratio to stored $R_\infty$ differs from unity by $1.08\times10^{-11}$; $hcR_\infty/e$ reproduces stored $\mathrm{Ry}=13.60569312299\ {\rm eV}$ to relative difference $3.77\times10^{-14}$. These are shared-input comparisons: the stored Rydberg and Rydberg-energy entries are derived from the same CODATA set.

For hydrogen, the wavelength from `emission_wavelength_m` agrees with $hc/\Delta E$ computed from `level_energy_eV` for both Lyman-$\alpha$ and Balmer-$\alpha$ to relative difference $1.08\times10^{-11}$. Leading-order wavelengths are $121.568446\ {\rm nm}$ and $656.469606\ {\rm nm}$. Their ratio follows the Rydberg level differences:

$$\frac{\lambda_{\mathrm{Ly}\alpha}}{\lambda_{\mathrm{H}\alpha}}
=\frac{5/36}{3/4}=\frac5{27}. \tag{25.5}$$

![Figure 25.3: two wavelength routes meeting at the same value](../figures/ch25_fig3.svg)

*Figure 25.3. Diagram of the two wavelength routes of this section: the engine emission wavelength and the energy-difference route give Lyman-$\alpha$ $121.568446$ nm and Balmer-$\alpha$ $656.469606$ nm and agree to $1.1\times10^{-11}$ (test T2b).*

The instrument compares internal routes and closed forms; no measured line list is loaded.

## 25.3 Finite-nucleus response and isotope shifts

For nuclear mass $m_{\rm nuc}$, the reduced-mass factor is

$$\mu_r=\frac{m_{\rm nuc}}{m_e+m_{\rm nuc}}=\frac1{1+x},\qquad x=\frac{m_e}{m_{\rm nuc}}. \tag{25.6}$$

The level energy scales as $E_n=-\mathrm{Ry}\,\mu_r Z^2/n^2$. The first-order expansion is $\mu_r=1-x+O(x^2)$, with exact remainder

$$\mu_r-(1-x)=\frac{x^2}{1+x}. \tag{25.7}$$

![Figure 25.4: first-order shift and second-order error of the reduced-mass factor](../figures/ch25_fig4.svg)

*Figure 25.4. The first-order shift $x=m_e/m_{\rm nuc}$ and the second-order error $x^2/(1+x)$ of (25.7) against the nuclear-to-electron mass ratio (21 points, $1$ to $10^5$) on logarithmic axes. The error falls with slope $-2$ against the shift's slope $-1$ (test T3).*

The instrument tests (25.6) for proton, deuteron, triton and helion nuclei; the heavy-nucleus check at $10^3m_p$ reproduces the exact first-order remainder ratio within $10^{-8}$. Across the four nuclear masses, the maximum discrepancy in the second-order relation is $2.27\times10^{-9}$.

Since wavelength varies inversely with $\mu_r$, the calculated ratios are $\lambda_H/\lambda_D=1.000272099$ and $\lambda_D/\lambda_T=1.000090507$. Balmer-$\alpha$ shifts are $\lambda_H-\lambda_D=0.17858\ {\rm nm}$, $\lambda_H-\lambda_T=0.23797\ {\rm nm}$ and $\lambda_D-\lambda_T=0.05939\ {\rm nm}$. For hydrogen-like helion, the $n=2\to3$ wavelength is $164.057915\ {\rm nm}$ with finite helion mass and $164.028069\ {\rm nm}$ in the infinite-nucleus limit, a difference of $0.02985\ {\rm nm}$. These shifts use one mass-response law with no isotope-specific coefficient.

For a fixed transition $(n_l,n_h)$, the leading wavelength is

$$\lambda_{Z,n_l\to n_h}=\frac{hc}{\mathrm{Ry}\,Z^2\left(n_l^{-2}-n_h^{-2}\right)}\frac1{\mu_r}. \tag{25.8}$$

Since $1/\mu_r=1+x$, every transition in this leading model has the exact finite-mass ratio

$$\frac{\lambda(m_{\rm nuc})}{\lambda(\infty)}=1+\frac{m_e}{m_{\rm nuc}},\qquad \lambda_i-\lambda_j=\lambda(\infty)m_e\left(\frac1{m_i}-\frac1{m_j}\right). \tag{25.9}$$

The isotope difference factors into a transition scale and a mass contrast. The same mass contrast applies to each transition, while the absolute shift scales with the infinite-mass wavelength. Consequently, a pair of transitions gives a ratio test: dividing their isotope shifts removes the mass difference and leaves the ratio of their infinite-mass wavelengths. This is a closed consequence of the shared reduced-mass factor and provides an internal consistency check across a line set.

The logarithmic sensitivity of wavelength to nuclear mass follows from (25.9):

$$\frac{d\ln\lambda}{d\ln m_{\rm nuc}}=-\frac{x}{1+x}=-(1-\mu_r). \tag{25.10}$$

| quantity | executed value |
| --- | ---: |
| $\lambda_H/\lambda_D=\mu_D/\mu_H$ | $1.000272099179$ |
| $\lambda_D/\lambda_T=\mu_T/\mu_D$ | $1.000090507239$ |
| Balmer-$\alpha$ $\lambda_H-\lambda_D$ | $0.17858$ nm |
| Balmer-$\alpha$ $\lambda_H-\lambda_T$ | $0.23797$ nm |
| Balmer-$\alpha$ $\lambda_D-\lambda_T$ | $0.05939$ nm |
| He-3 ion, $n=2\to3$, helion mass | $164.057915$ nm |
| He-3 ion, $n=2\to3$, infinite nucleus | $164.028069$ nm |
| shift due to the helion mass | $0.02985$ nm |

Table 25.1. Isotope and finite-nuclear-mass shifts from one reduced-mass response (test T3). The three Balmer-$\alpha$ differences obey $0.17858+0.05939=0.23797$ nm.

For a heavy nucleus, $x\ll1$ and the fractional sensitivity is approximately $-m_e/m_{\rm nuc}$. A small relative mass error therefore produces a smaller wavelength error by the mass ratio factor, while a shared electron-mass or Rydberg-scale uncertainty remains correlated across all isotope lines. The line-set covariance should separate those common scale terms from isotope-specific mass inputs.

## 25.4 Approximation scale

The first omitted movement-budget term has relative scale $(Z\alpha/n)^2$. At $n=1$ this is $53.25\ {\rm ppm}$ for $Z=1$ and $47,926.22\ {\rm ppm}$ for $Z=30$, approximately $4.79\%$. Chapter 27 derives the successive kinetic terms; the next horizon propagates that series through the route closure and transition ledger across $Z,n$.

## 25.5 Reference-model contract and input ledger

| Element | Specification |
|---|---|
| State | Integer pair $(Z,n)$ and declared nuclear mass |
| Governing relations | Equations (25.1), (25.4), (25.6) |
| Closure | Rydberg scale and reduced-mass response from stored constants |
| Known answers | $zk^2=1$, $5/27$ wavelength ratio, exact reduced-mass expansion |
| Numerical method | Closed forms and two route evaluations; no time integration |
| Domain | Tested $Z=1..5$, $n=1..10$; named isotope mass entries |

| Quantity | Provenance | Role |
|---|---|---|
| $\alpha,a_0,r_e,m_e,m_p,m_d,m_t,m_h,h,c$ | Engine measured entries | MEASURED-INPUT |
| $R_\infty,\mathrm{Ry}$ | Engine stored constants | Shared-input comparison entries |
| Equation (25.1)–(25.3) | Engine ladder and algebra | COMPUTED / derived extension |
| Wavelengths and isotope shifts | Equations (25.4)–(25.7) | COMPUTED |
| Measured spectral lines | Not loaded in this instrument | Independent comparison dataset |

## 25.6 The next horizon

1. Implement the general-$Z$ field relation (25.3) in an isolated atomic reference model and compare with the existing hydrogen-only field over its stated domain (A, P).
2. Add a sourced hydrogen and hydrogen-like line list, then evaluate absolute and isotope-shift discrepancies without changing the mass-response law (A, S).
3. Propagate Chapter 27's kinetic series through the closed orbital response and compare transition order across $Z,n$ (A, P).
4. Derive the restoring operator for each rung and calculate mode stability from the same circulation boundary (A, K).
5. Define an independent operational map between $z_{\rm depth}$, circulation speed and spectral redshift (A, Z).

## 25.7 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch25_hydrogen_from_the_circulation_boundary -Promote
```

The instrument checks reduced-mass identities, 50 ladder states, two wavelength routes, the Rydberg ratio, isotope shifts and the leading omitted-term scale. **All 22 checks met.**

## 25.8 Exercises and answers

**Exercise 1.** Derive $z_{\rm depth}k^2=1$.  
*Answer.* $z_{\rm depth}=v^2/c^2$ and $k=c/v$, so their product is one.

**Exercise 2.** Derive equation (25.3).  
*Answer.* Use $v^2r=c^2Zr_e=c^2Z\alpha^2a_0$ and solve for positive $v$.

**Exercise 3.** Derive the wavelength ratio (25.5).  
*Answer.* The Lyman and Balmer level gaps are $3R/4$ and $5R/36$; wavelengths invert those gaps, producing $5/27$.

**Exercise 4.** Show that the reduced-mass correction after first order is quadratic.  
*Answer.* Subtract $1-x$ from $1/(1+x)$ to obtain $x^2/(1+x)$.

## 25.9 Results and connections

Chapter 17 separates route, boundary and interaction lengths. Chapter 24 supplies multipole descriptors for fixed configurations. Chapter 26 derives discrete ladder closure; the present chapter supplies its hydrogen scale and finite-nucleus response.
