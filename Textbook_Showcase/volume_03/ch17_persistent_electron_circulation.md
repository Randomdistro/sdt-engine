# Chapter 17 — Persistent Electron Circulation

*Volume III — Persistent Structures and Nuclear Construction.*  
Edition of 18 November 2026. Hydrogen boundary length $r_e=\alpha^2a_0$; $\mathrm{Om}=R/k^2$, $k=c/v$, and durations are counts of a declared circulation.  
Executable companion: [`examples/ch17_persistent_electron_circulation.cpp`](../examples/ch17_persistent_electron_circulation.cpp). Output of record: [`validation/ch17_output.txt`](../validation/ch17_output.txt), 25 checks.

## 17.1 Route, boundary and interaction scale

A persistent structure requires an equilibrium route, phase closure around that route, and a restoring response to perturbations. The engine uses separate lengths for the hydrogen circulation route, its c-boundary, and the interaction radius appearing in the external force law. Their distinction makes the required contact calculation explicit.

On the hydrogen rung, the route is $a_0$, circulation speed is $v_H=\alpha c$, and the engine boundary length is $r_e=\alpha^2a_0$. Therefore

$$v_H^2a_0=c^2r_e. \tag{17.1}$$

The engine's ladder for nuclear count $Z$ and principal index $n$ is

$$v_{Zn}=\frac{Z\alpha c}{n},\qquad r_{Zn}=\frac{n^2a_0}{Z}. \tag{17.2}$$

Multiplication gives $v_{Zn}^2r_{Zn}=Z\alpha^2c^2a_0=Zc^2r_e$, independent of $n$. The phase relation and period are

$$m_ev_{Zn}r_{Zn}=n\hbar,\qquad T_{Zn}=\frac{2\pi r_{Zn}}{v_{Zn}}=\frac{2\pi n^3a_0}{Z^2\alpha c}. \tag{17.3}$$

The engine evaluation spans $Z=1\ldots5$ and $n=1\ldots10$. The three identity discrepancies are at most $3.3\times10^{-16}$ for the boundary product, $5.2\times10^{-12}$ for phase closure, and $2.2\times10^{-16}$ for the period scaling.

The stored lengths are $a_0=5.29177210544\times10^{-11}\,\mathrm m$, $\bar\lambda_C=3.861592674\times10^{-13}\,\mathrm m$, and $r_e=2.817940320\times10^{-15}\,\mathrm m$. Their ratios are $a_0:\bar\lambda_C:r_e=1:\alpha:\alpha^2$ to the precision of the stored constants. The angular rate $\alpha c/a_0=4.134137333\times10^{16}\,\mathrm{rad\,s^{-1}}$ agrees with the engine's locked electron-winding rate to $10^{-14}$.

These calculations use shared CODATA relations among $\alpha,a_0,m_e,\hbar$. The identities check internal consistency of the stored input set. The route length $a_0$, boundary $r_e$, and interaction radius remain different geometric roles.

| length | value (m) | role |
| --- | ---: | --- |
| $a_0$ | $5.291772105\times10^{-11}$ | hydrogen circulation route |
| $r_e$ | $2.817940320\times10^{-15}$ | hydrogen c-boundary |
| $R_{\rm int}=\sqrt{R_{p,\rm lock}r_e}$ | $1.539659647\times10^{-15}$ | engine interaction radius |
| $R_{p,\rm lock}=4\hbar/(m_pc)$ | $8.412356402\times10^{-16}$ | proton lock boundary used in $R_{\rm int}$ |

Table 17.1. Engine length roles. $a_0/r_e=18778.8651$ and $r_e/R_{\rm int}=R_{\rm int}/R_{p,\rm lock}=1.8302$.

![Impression 17.1: a small solid core with a circulating route far outside its boundary](../figures/ch17_imp1.svg)

*Impression 17.1. Artist's impression: schematic, not to scale, not data. A small solid core with its boundary ring, and a circulating form on a route far wider than the boundary; push arrows arrive from outside and hold the circulation on its route.*

![Figure 17.1: flowchart from the hydrogen route to radial response and the three radii](../figures/ch17_fig1.svg)

*Figure 17.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

![Figure 17.2: the three radii on a logarithmic ladder](../figures/ch17_fig2.svg)

*Figure 17.2. Diagram of Table 17.1: the route radius $a_0$, the boundary $r_e$, the interaction radius $R_{\rm int}$ and the lock boundary $R_{p,\rm lock}$ placed on a logarithmic length axis, with the ratios $18778.8651$ and $1.8302$ of test T5.*

## 17.2 Equilibrium and radial response

A route drawn in space specifies a candidate geometry. Persistence also requires a restoring response computed from the same interaction law. The supplied point-source kernel provides a central-force response, which can be used to execute that equilibrium-plus-perturbation method.

Consider the synthetic central law $a_r=-A r^{-p}$, with angular momentum per unit response weight $L=r^2\dot\varphi$. The radial equation is

$$\ddot r=\frac{L^2}{r^3}-Ar^{-p}. \tag{17.4}$$

For a circular route at radius $r_0$, equilibrium requires $L^2/r_0^3=Ar_0^{-p}$ and $\omega^2=Ar_0^{-p-1}$. Hold $L$ fixed and perturb $r=r_0+\delta r$. Linearisation gives

$$\delta\ddot r=-(3-p)\omega^2\delta r,\qquad \kappa^2=(3-p)\omega^2. \tag{17.5}$$

![Figure 17.3: radial frequency of a perturbed route against the central-law exponent](../figures/ch17_fig3.svg)

*Figure 17.3. The ratio $\kappa/\omega=\sqrt{3-p}$ of (17.5) against the exponent $p$ (7 points); the executed responses of test T3 give $1.414214$ at $p=1$, $1.000000$ at $p=2$ (the route closes) and $0.316228$ at $p=2.9$. Beyond $p=3$ the radial root is imaginary and the route departs.*

For $p<3$, the radial mode oscillates. At $p=3$, the linear mode is marginal. For $p>3$, the mode grows exponentially. The equation separates existence of a circular solution from its response spectrum.

The instrument uses unit normalisation $A=r_0=\omega=1$ and a SYNTHETIC radial perturbation $\delta=10^{-6}$. At $p=1,2,2.9$, RK4 reproduces $\delta r=\delta\sin(\kappa t)/\kappa$ through the registered times with relative errors below $4.0\times10^{-6}$ of $\delta/\kappa$. At $p=3$, $\delta r(6)=5.99999993\times10^{-6}$ against $6\delta$. At $p=3.5$, $\delta r(6)=4.919552\times10^{-5}$ against the linear prediction $4.919837\times10^{-5}$. For $p=2$, radial and azimuthal frequencies coincide; the radial deviation at $2\pi$ is $-1.3\times10^{-14}$.

The integrator is checked on the analytic isotropic oscillator. Under step halving $h=0.1,0.05,0.025$, the full-state errors are $1.181337\times10^{-6}$, $7.383904\times10^{-8}$ and $4.615026\times10^{-9}$, giving observed RK4 order $3.99989$.

## 17.3 Engine pair-kernel response

The engine's two-body kernel supplies another $p=2$ case. For source lengths $\varpi=(10^3,3\times10^3)\,\mathrm m$ at separation $d=10^9\,\mathrm m$, add a small relative radial speed while preserving weighted barycentre momentum. RK4 evolution gives

$$\delta d(t)=\frac{u}{\omega}\sin(\omega t),\qquad \omega=c\sqrt{\frac{\varpi_1+\varpi_2}{d^3}}. \tag{17.6}$$

At four registered fractions of the orbital period, maximum relative deviation is $3.81\times10^{-6}$ of $u/\omega$. The result is the radial response of the engine's two-body route under its point-source kernel.

The electron construction requires a larger operator: contact traction over the circulating form, a cross-section and wake response, phase closure, and the linearised deformation operator. Equation (17.5) evaluates the route response under the point kernel; it is not a substitute for that construction operator.

## 17.4 Reference-model contract and input ledger

| feature | specification |
| --- | --- |
| State | Planar central route $(r,\varphi,\dot r,\dot\varphi)$ |
| Governing law | $a_r=-Ar^{-p}$; fixed angular momentum for radial perturbation |
| Parameter family | $p\in\{-1,1,2,2.9,3,3.5\}$, SYNTHETIC |
| Equilibrium | $L^2/r_0^3=Ar_0^{-p}$ |
| Linear response | $\kappa^2=(3-p)\omega^2$ |
| Conservation ledger | $L$ fixed by construction; central-force energy conserved by the continuous law |
| Known answers | Isotropic oscillator at $p=-1$; marginal $p=3$; analytic harmonic radial mode at $p=2$ |
| Numerical method | RK4; step-halving order $3.99989$ on the analytic oscillator |
| Domain | Central, point-source, planar, fixed-angular-momentum route; no finite-body contact response |

Table 17.2. Central-route reference-model contract.

![Figure 17.4: RK4 error against step size on the isotropic oscillator](../figures/ch17_fig4.svg)

*Figure 17.4. The full-state error of RK4 on the analytic oscillator ($p=-1$) at $h=0.1,0.05,0.025$ (test T6): $1.181\times10^{-6}$, $7.384\times10^{-8}$, $4.615\times10^{-9}$, observed order $3.99989$.*

| quantity | label | provenance |
| --- | --- | --- |
| $\alpha,a_0,\bar\lambda_C,r_e,m_e,m_p,\hbar$ | MEASURED-INPUT | CODATA 2022 engine lookup; shared-input identities retained as such |
| $c$ | unit bridge | Engine relay-speed scale |
| $v_{Zn},r_{Zn}$ and periods | COMPUTED | Engine atomic ladder |
| $R_{p,\rm lock},R_{\rm int}$ | COMPUTED | Engine lock definition and geometric mean |
| Central-law exponent $p$, amplitude, radius and perturbation | SYNTHETIC | Declared response family |
| Pair source lengths, separation and radial speed | SYNTHETIC | Engine integration fixture |
| Epicyclic relation | DERIVED | Linearisation of (17.4) |
| RK4 responses and convergence order | COMPUTED | Registered executions |

## 17.5 The next horizon

1. Derive the electron contact operator $T[X]$ for route, cross-section, phase and surrounding relay state; this would provide the equilibrium and perturbation equations for the physical construction (K, P).
2. Derive $M_{\rm eff}$ from the engaged displacement of the electron mode; this would set the inertial coefficient for its small oscillations (P).
3. Derive the restoring operator $K_{\rm eff}$ from the same contact geometry and compute its spectrum; this would determine the persistence response and recurrence closure (K, P).
4. Derive external polarisation, scattering and transition responses from that common operator; this would connect one construction to multiple observables without separate radii (A).
5. Derive the independent operational map from spectral measurements to a boundary length; this would connect the route and boundary geometry to a measured spectral observable (A).

## 17.6 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch17_persistent_electron_circulation -Promote
```

The instrument evaluates the hydrogen identities, 50-state circulation ladder, central-route response family, engine pair response, three stored lengths, and RK4 convergence. Generic response parameters print as `[SYNTHETIC]`. The output of record reports **25 checks, all criteria met**.

## 17.7 Exercises and answers

**Exercise 1.** Derive (17.5) from (17.4).

*Answer.* The equilibrium condition gives $L^2=Ar_0^{3-p}$. The derivative of the radial right-hand side is $-3L^2/r_0^4+pAr_0^{-p-1}=-(3-p)Ar_0^{-p-1}$. Since $\omega^2=Ar_0^{-p-1}$, (17.5) follows.

**Exercise 2.** Show $v_{Zn}^2r_{Zn}=Zc^2r_e$.

*Answer.* Substitute (17.2): $(Z\alpha c/n)^2(n^2a_0/Z)=Z\alpha^2c^2a_0=Zc^2r_e$.

**Exercise 3.** Derive $T_{Zn}/T_{11}=n^3/Z^2$.

*Answer.* From (17.3), $T_{Zn}=2\pi n^3a_0/(Z^2\alpha c)$ while $T_{11}=2\pi a_0/(\alpha c)$.

**Exercise 4.** Why does $r_e/R_{\rm int}=R_{\rm int}/R_{p,\rm lock}$?

*Answer.* $R_{\rm int}^2=R_{p,\rm lock}r_e$, so both ratios equal $\sqrt{r_e/R_{p,\rm lock}}$.

**Exercise 5.** At what exponent does the radial mode become marginal?

*Answer.* Equation (17.5) gives $\kappa^2=0$ at $p=3$.

**Exercise 6.** What additional operator is required to infer physical electron persistence from the route calculation?

*Answer.* A contact-derived linear response operator for shape, phase, cross-section and relay state, with its mass and restoring terms derived from the same construction.

## 17.8 Results and connections

Chapter 18 applies equilibrium and boundary closure to the proton. Chapters 25–30 derive atomic recurrence and spectral response. The interaction radius remains the separate scale used in Chapter 11; the route-response family here supplies a method, not an electron-specific closure.
