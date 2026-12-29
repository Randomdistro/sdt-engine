# Chapter 13 — Movement Budget

*Volume II — Pressure Response, Inertia and Propagation.*  
Edition of 18 November 2026. Notation: $\mathrm{Om}=R/k^2$, $k=c/v$, $z_{\rm depth}=\mathrm{Om}/r$; spectral redshift $z_{\rm spec}$ is separate.  
Executable companion: [`examples/ch13_movement_budget.cpp`](../examples/ch13_movement_budget.cpp). Output of record: [`validation/ch13_output.txt`](../validation/ch13_output.txt), 39 checks.

## 13.1 The allocation rule

A persistent displacement structure carries circulation while its centre of structure translates through the contact medium. Law V represents the finite relay-processing budget as a quadratic allocation between those modes:

$$v_{\rm circ}^2+v^2=c^2. \tag{13.1}$$

Here $v$ is translational speed in a declared frame, $v_{\rm circ}$ is the effective persistence allocation, and $c$ is the applicable relay limit. This chapter develops the algebraic and kinematic consequences of the saturated branch. The geometric identification of circulation budget with any particular microscopic phase speed requires a separate recurrence and contact map.

Define $\beta=v/c$, $\chi=v_{\rm circ}/c$, and $\gamma=1/\chi$ on the persistent branch. Normalisation gives

$$\chi^2+\beta^2=1,\qquad \chi=\sqrt{1-\beta^2},\qquad \gamma=(1-\beta^2)^{-1/2}. \tag{13.2}$$

The allocation circle admits the parameterisation $\beta=\sin\zeta$, $\chi=\cos\zeta$, $0\le\zeta<\pi/2$. Differentiation yields

$$\frac{d\chi}{d\beta}=-\frac\beta\chi,\qquad \frac{d\gamma}{d\beta}=\beta\gamma^3. \tag{13.3}$$

The last relation explains the growing response near $\beta=1$: a small increase in translation consumes a progressively larger fraction of the remaining persistence allocation.

![Impression 13.1: a solid form dividing a budget between movement and persistence](../figures/ch13_imp1.svg)

*Impression 13.1. Artist's impression: schematic, not to scale, not data. A solid form whose budget is divided between movement (the long white arrow) and persistence (the ring arrow). At $\beta=0.8$ the ring share is $\chi=0.6$; the arrivals push from the left.*

![Figure 13.1: flowchart from the movement budget to directional resistance and the radiative endpoint](../figures/ch13_fig1.svg)

*Figure 13.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

## 13.2 Recurrence and oscillator rate

Let one local cycle traverse effective recurrence length $\ell_{\rm circ}(v)$. The cycle period and its ratio to the rest period are

$$T(v)=\frac{\ell_{\rm circ}(v)}{v_{\rm circ}(v)},\qquad \frac{T(v)}{T_0}=\frac{\lambda_{\rm circ}}\chi,\qquad \lambda_{\rm circ}=\frac{\ell_{\rm circ}(v)}{\ell_{\rm circ,0}}. \tag{13.4}$$

Since oscillator rate is the inverse period ratio,

$$\frac{d\tau}{dt}=\frac{T_0}{T(v)}=\frac{\chi}{\lambda_{\rm circ}}. \tag{13.5}$$

For unchanged recurrence length, $\lambda_{\rm circ}=1$ and the oscillator ratio is $\chi=\sqrt{1-v^2/c^2}=1/\gamma$. For a deforming recurrence path, $\lambda_{\rm circ}$ remains explicit until contact geometry determines its response. Under quasistatic variation in a homogeneous medium,

$$\tau(t_1)-\tau(t_0)=\int_{t_0}^{t_1}\sqrt{1-v^2(t)/c^2}\,dt. \tag{13.6}$$

The integral assumes structural relaxation fast enough to follow the imposed motion. A time-varying path length contributes through (13.5).

## 13.3 Round-trip closure and longitudinal extent

Consider a longitudinal recurrence extent $L$ in a structure translating uniformly at speed $v$. Relay fronts moving in the reference frame at $c$ require

$$t_+=\frac{L}{c-v},\qquad t_-=\frac{L}{c+v}. \tag{13.7}$$

Summing both legs gives

$$T_{\rm round}=t_++t_- =\frac{2Lc}{c^2-v^2}=\frac{2L\gamma^2}{c}. \tag{13.8}$$

At rest, $T_{\rm round,0}=2L_0/c$. Synchronising the longitudinal closure cycle to the persistence period, $T_{\rm round}=\gamma T_{\rm round,0}$, gives

$$L=\frac{L_0}{\gamma}. \tag{13.9}$$

![Figure 13.2: round trip along the movement, outward at c minus v and back at c plus v](../figures/ch13_fig4.svg)

*Figure 13.2. Diagram of the round-trip closure (13.7)–(13.9): outward in $t_+=L/(c-v)$ and back in $t_-=L/(c+v)$, so that $T_{\rm round}=2L\gamma^2/c$ and the extent is $L=L_0/\gamma$.*

This result uses two relay legs, uniform translation during the cycle, and a common reference clock. It fixes longitudinal extent for the stated closure construction. Transverse extent requires its own geometric relation and does not follow from the longitudinal result alone.

## 13.4 Persistence action, energy and momentum

Chapter 12 gives the rest resistance $E_0=P_{\rm cf}V_{\rm disp}$ and coefficient $m_0=E_0/c^2$. A persistence-action reconstruction adds the premise that each local cycle carries fixed action magnitude $J_0$. If $\nu_0$ is the rest recurrence rate, $E_0=J_0\nu_0$, and the action is

$$\mathcal A=-J_0\int dN_{\rm local}=-E_0\int\sqrt{1-v^2/c^2}\,dt. \tag{13.10}$$

The corresponding free-persistence Lagrangian is $\mathscr L=-E_0\sqrt{1-v^2/c^2}$. Its velocity derivative yields momentum,

$$\mathbf p=\frac{\partial\mathscr L}{\partial\mathbf v}=m_0\gamma\mathbf v. \tag{13.11}$$

The Legendre transform gives energy,

$$E=\mathbf p\cdot\mathbf v-\mathscr L=\gamma E_0. \tag{13.12}$$

Using $\chi=1/\gamma$ and $\beta^2=1-1/\gamma^2$ then gives

$$E^2-c^2p^2=E_0^2. \tag{13.13}$$

The chain is explicit: the movement allocation fixes $\chi$; recurrence converts $\chi$ into oscillator rate; fixed action per local cycle gives $\mathscr L$; the derivatives give $\mathbf p$ and $E$. Constant action per cycle is the additional structural premise in this reconstruction. It does not set an absolute action scale.

Kinetic energy is $K=(\gamma-1)E_0$. A rationalised form avoids subtraction of nearby values:

$$K=\frac{\gamma^2\beta^2}{\gamma+1}E_0=\left(\frac{\beta^2}{2}+\frac{3\beta^4}{8}+\frac{5\beta^6}{16}+\frac{35\beta^8}{128}+O(\beta^{10})\right)E_0. \tag{13.14}$$

![Figure 13.3: kinetic energy over the rest energy, exact and Newtonian, against speed](../figures/ch13_fig3.svg)

*Figure 13.3. The kinetic energy $K/E_0=\gamma-1$ of (13.14), the leading term $\beta^2/2$ and the two-term series $\beta^2/2+3\beta^4/8$, against $\beta$ (96 points). At $\beta=0.6$ the exact value is $0.25$.*

With $E_0=m_0c^2$, the leading term is $m_0v^2/2$. The showcase instrument verifies the rationalised expression against the direct expression for $\beta\ge0.01$ and checks the series through the $\beta^8$ coefficient.

## 13.5 Directional resistance

Differentiate momentum at fixed $m_0$ and $c$:

$$\mathbf F=\dot{\mathbf p}=m_0\gamma\mathbf a+m_0\gamma^3\frac{\mathbf v\cdot\mathbf a}{c^2}\mathbf v. \tag{13.15}$$

![Figure 13.4: the parallel and perpendicular resistance factors against speed](../figures/ch13_fig2.svg)

*Figure 13.4. The resistance factors of (13.16), $\gamma^3$ along the movement and $\gamma$ across it, against $\beta$ on a logarithmic axis (96 points, $\beta=0,\dots,0.95$). At $\beta=0.8$ the factors are $4.629630$ and $1.666667$.*

| $\beta$ | $\chi$ | $\gamma$ | $F_\parallel/(m_0a_\parallel)=\gamma^3$ | $F_\perp/(m_0a_\perp)=\gamma$ | $a_\parallel/a_{\rm budget,\parallel}=\chi^3$ | $a_\perp/a_{\rm budget,\perp}=\chi$ |
|---|---|---|---|---|---|---|
| 0.2 | 0.979796 | 1.020621 | 1.063147 | 1.020621 | 0.940604 | 0.979796 |
| 0.6 | 0.800000 | 1.250000 | 1.953125 | 1.250000 | 0.512000 | 0.800000 |
| 0.8 | 0.600000 | 1.666667 | 4.629630 | 1.666667 | 0.216000 | 0.600000 |
| 0.9 | 0.435890 | 2.294157 | 12.074512 | 2.294157 | 0.082819 | 0.435890 |

Table 13.1. Comparison of the directional resistance and the response to the budget at four speeds, from (13.16) and (13.17). The response along the movement is reduced by $\chi^3$ and across it by $\chi$; at $\beta=0.8$ these are the $0.216$ and $0.6$ of Section 13.5.

Resolving along the velocity direction gives

$$F_\parallel=m_0\gamma^3a_\parallel,\qquad F_\perp=m_0\gamma a_\perp. \tag{13.16}$$

For a rest-resistance acceleration budget $\mathbf a_{\rm budget}=\mathbf F/m_0$, inversion gives

$$\mathbf a=\frac{\mathbf a_{\rm budget,\parallel}}{\gamma^3}+\frac{\mathbf a_{\rm budget,\perp}}\gamma. \tag{13.17}$$

If the budget magnitude is $A$ and its heading differs from the velocity by $\psi$, the output components, magnitude, and heading are

$$a_\parallel=A\chi^3\cos\psi,\qquad a_\perp=A\chi\sin\psi, \tag{13.18}$$

$$|\mathbf a|=A\sqrt{\chi^6\cos^2\psi+\chi^2\sin^2\psi},\qquad \psi_a=\operatorname{atan2}(\chi\sin\psi,\chi^3\cos\psi). \tag{13.19}$$

The $\operatorname{atan2}$ form preserves the response quadrant. At $\beta=0.8$, $\chi=0.6$: parallel acceleration is $0.216$ of its budget component and perpendicular acceleration is $0.6$. For a $45^\circ$ budget heading, $a_\perp/a_\parallel=\gamma^2=25/9$ and the response heading is $70.2011^\circ$. At $\beta=0.6$ with equal input components, $\tan\psi_a=0.8/0.512=1.5625$.

The instrument evaluates spherical-locus responses over four speeds and five input angles. Maximum relative magnitude error is $1.6\times10^{-14}$; maximum heading error is $4.5\times10^{-16}$ radians. A transverse force has zero instantaneous power $\mathbf F\cdot\mathbf v$ while changing heading. For an already specified circular path of curvature radius $\rho$, $a_\perp=v^2/\rho$ and $F_\perp=m_0\gamma v^2/\rho$.

## 13.6 Engine depth and relay-duration relations

The engine's depth closure uses $z_{\rm depth}=\mathrm{Om}/r$ and oscillator factor $C_{\rm depth}=e^{-z_{\rm depth}}$. A compatible squared allocation is

$$\chi_{\rm depth}^2=e^{-2z_{\rm depth}},\qquad \Lambda_{\rm depth}=1-\chi_{\rm depth}^2=1-e^{-2z_{\rm depth}}. \tag{13.20}$$

Here $\chi_{\rm depth}=e^{-z}$ is the engine oscillator factor, so $\chi_{\rm depth}^2=e^{-2z}$ and the complementary loading is $\Lambda_{\rm depth}=1-\chi_{\rm depth}^2$. This $\chi_{\rm depth}$ is distinct from the persistence share $v_{\rm circ}/c=\sqrt{1-z}$ in (13.25); the latter satisfies $v_{\rm circ}^2/c^2=1-z$. The contact transport law for the complementary loading remains a derivation target. At depths $0,0.01,0.1,0.25,0.5,0.9$, the instrument evaluates the share $e^{-2z}$ plus the loading $1-e^{-2z}$ as 1 to printed precision. It also reproduces the engine's oscillator factor $e^{-z}$ and far-speed factor $e^{-2z}$ to $1.1\times10^{-16}$.

Let $P_l(z)$ be hop length, $\Delta\tau_{\rm hop}$ local hop duration, and $C_{\rm depth}=d\tau/dt$. Reference duration is $\Delta t_{\rm hop}=\Delta\tau_{\rm hop}/C_{\rm depth}$, so

$$c_{\rm far}=\frac{P_lC_{\rm depth}}{\Delta\tau_{\rm hop}}. \tag{13.21}$$

For normalised hop-length factor $L_h=P_l/P_{l,\infty}$ and duration factor $H_h=\Delta\tau_{\rm hop}/\Delta\tau_{\rm hop,\infty}$,

$$\frac{c_{\rm far}}{c_\infty}=\frac{L_hC_{\rm depth}}{H_h}. \tag{13.22}$$

The engine branch uses $L_h=C_{\rm depth}=e^{-z}$ and $H_h=1$. A candidate linear far-speed branch $c_{\rm far}/c_\infty=1-2z$ would require

$$H_h=\frac{e^{-2z}}{1-2z},\qquad z<\frac12. \tag{13.23}$$

Equation (13.23) specifies the local duration response implied by that branch. It separates the measurement transformation from the constitutive response selecting a physical duration.

## 13.7 Changing environment, circular branch and radiative endpoint

If $c$ varies physically while $v$ is held fixed, differentiation of $\gamma=(1-v^2/c^2)^{-1/2}$ gives

$$\dot\gamma=-\gamma^3\beta^2\frac{\dot c}{c},\qquad \dot{\mathbf p}=m_0\gamma\mathbf a+m_0\dot\gamma\mathbf v+\dot m_0\gamma\mathbf v. \tag{13.24}$$

Environmental changes in $m_0$ or $c$ therefore contribute to momentum balance. A complete varying-medium model requires the force and energy-exchange law for the environment.

The circular branch uses $v_{\rm orb}=c\sqrt{\mathrm{Om}/r}$. Under compatible local speed and depth definitions, the persistence allocation is

$$v_{\rm circ}=c\sqrt{1-\mathrm{Om}/r},\qquad r>\mathrm{Om}. \tag{13.25}$$

As $r$ approaches $\mathrm{Om}$, the circular massive branch consumes the complete translation budget. A central passage instead requires accounting for angular-momentum transfer among body, source, medium and outgoing flux:

$$\frac{d}{dt}(\mathbf L_{\rm body}+\mathbf L_{\rm source}+\mathbf L_{\rm medium})+\boldsymbol{\mathcal J}_{L,\rm out}=\boldsymbol{\mathcal N}_{\rm external}. \tag{13.26}$$

At the radiative endpoint, $\beta\to1$ and $\chi\to0$. A finite-energy family is obtained by taking $E_0=E_*/\gamma$:

$$E=\gamma E_0=E_*,\qquad p=\frac{E_*\beta}{c}\longrightarrow\frac{E_*}{c}. \tag{13.27}$$

The instrument reproduces the finite-energy and momentum limits at $\beta=1-10^{-8}$. A physical transition requires the release process that carries the energy, momentum and angular-momentum flux across the structural change.

## 13.8 Input ledger

| quantity or relation | label | provenance |
| --- | --- | --- |
| $v_{\rm circ}^2+v^2=c^2$ | CONSTRUCTION | Native saturated Law V allocation |
| $c$ | unit bridge | Engine relay speed in the declared frame |
| $E_0$, $m_0$ | DERIVED | Law IV displacement resistance from Chapter 12 |
| $\chi$, $\gamma$, oscillator ratio | DERIVED | Budget and recurrence geometry |
| $\mathbf p$, $E$, invariant | DERIVED, conditional | Persistence action with fixed action per local cycle |
| Directional response | DERIVED | Momentum derivative; spherical engine response evaluated |
| $z_{\rm depth}$ and $c_{\rm far}$ | COMPUTED | Engine depth closure and relay-duration mapping |
| $\mathrm{Om}$ | COMPUTED | Engine length scale in the circular branch |
| Finite-energy endpoint family | CONSTRUCTION | $E_0=E_*/\gamma$ joint limit |

## 13.9 The next horizon

1. Derive the circulation/translation mode inner product and its contact weighting; the result would give the microscopic geometry behind the scalar budget (K).
2. Derive persistence action per local cycle from the recurring displacement structure; the result would make the energy-momentum reconstruction follow from contact mechanics (P).
3. Derive transverse structural response and the environmental exchange terms for varying $c$ and $m_0$; the result would extend the fixed-state response operator (K, Z).
4. Derive the contact transport law for depth loading and the rule composing depth with translation; the result would determine the far-speed and oscillator response from one constitutive model (K, C).
5. Derive the release transition for the finite-energy endpoint with energy, momentum and angular-momentum flux; the result would connect persistence loss to a resolved outgoing state (P, Z).

## 13.10 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch13_movement_budget -Promote
```

The instrument checks budget quantities, round-trip closure, kinetic-energy forms, the spherical response operator, derivatives, depth identities, variable-$c$ response, the endpoint family, and worked response headings. The recorded output reports **39 checks, all criteria met**.

## 13.11 Exercises and answers

**Exercise 1.** For $\ell_{\rm circ}/\ell_{\rm circ,0}=\chi^a$, derive oscillator response.

*Answer.* Equation (13.5) gives $d\tau/dt=\chi^{1-a}$. Constant path length is $a=0$; path length proportional to $\chi$ gives $a=1$.

**Exercise 2.** Recover longitudinal contraction from (13.8) and the recurrence synchronisation condition.

*Answer.* Set $2L\gamma^2/c=\gamma(2L_0/c)$ and solve for $L=L_0/\gamma$.

**Exercise 3.** At $\beta=0.6$, calculate parallel and perpendicular response factors.

*Answer.* $\chi=0.8$, giving $\chi^3=0.512$ parallel and $\chi=0.8$ perpendicular.

**Exercise 4.** At $z_{\rm depth}=0.25$, find the complementary squared loading.

*Answer.* $\Lambda=2z-z^2=0.4375$ and $\chi_{\rm depth}^2=0.5625$.

**Exercise 5.** Show that fixed velocity does not guarantee fixed momentum if $c$ and $m_0$ vary.

*Answer.* Put $\mathbf a=0$ in (13.24). The terms $m_0\dot\gamma\mathbf v$ and $\dot m_0\gamma\mathbf v$ remain.

**Exercise 6.** Evaluate the finite-energy endpoint as $\beta\to1$.

*Answer.* With $E_0=E_*/\gamma$, $E=E_*$ and $p=E_*\beta/c\to E_*/c$.

## 13.12 Results and connections

Chapter 14 develops wave propagation and distinguishes recurrence, phase, group and front response. Chapters 33 and 34 use the circular and noncircular movement branches. Chapter 40 carries angular-momentum accounting into compact-boundary transitions; Chapter 49 develops the cross-domain inertial response. Equation (13.17) is the vector response operator shared by those applications.
