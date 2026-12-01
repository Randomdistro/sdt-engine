# Chapter 15 — Energy and Momentum Balance

*Volume II — Pressure Response, Inertia and Propagation.*  
Edition of 18 November 2026. Notation: $\varpi_i$ is the engine source length of body $i$; $c$ is the relay-speed unit bridge. Durations are reported as oscillator counts or ratios.  
Executable companion: [`examples/ch15_energy_and_momentum_balance.cpp`](../examples/ch15_energy_and_momentum_balance.cpp). Output of record: [`validation/ch15_output.txt`](../validation/ch15_output.txt), 22 checks.

## 15.1 A balance law for a specified region

A balance statement identifies a region, a stored quantity and every interface flux or internal exchange. For quantity $Q_V$ in region $V$ after count $m$,

$$Q_V(m+1)-Q_V(m)=F_{\rm in}-F_{\rm out}+S_V. \tag{15.1}$$

$S_V$ is computed only when an exchange mechanism is specified. For content in the recurrence model below, $S_V=0$ and the boundary fluxes close the ledger. Momentum also exchanges with the reversing agent; adding that agent's recoil gives a separate closed balance.

Three systems are evaluated: a finite region of the Chapter 14 two-stream reference model, the engine's weighted body kernel, and an emitter with a dipole angular pattern. All generic numerical parameters are tagged SYNTHETIC in the instrument output.

![Impression 15.1: two solid forms of unequal weight with the push arriving on their outer sides](../figures/ch15_imp1.svg)

*Impression 15.1. Artist's impression: schematic, not to scale, not data. Two solid forms of unequal weight, with their weighted centre marked by the ring. Fewer arrivals reach the facing sides than the outer sides, so each form is pushed toward the other.*

![Figure 15.1: flowchart from a regional balance to the invariants of a body and the flux of an emitter](../figures/ch15_fig1.svg)

*Figure 15.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

## 15.2 Reference-model regional ledger

Use the Chapter 14 update with $s=0.3$ on a 200-cell chain and region $V=\{50,\ldots,149\}$. A fixed generator sets initial nonnegative content. In one count, content changes only through the two interfaces, so $\Delta U_V=F_{\rm in}-F_{\rm out}$.

Define regional directional momentum as $P_V=\sum_{i\in V}(R_i-L_i)$, with one hop as the unit momentum per content. Reversing fraction $s$ changes momentum at cell $i$ by $-2s(R_i-L_i)$. The reversing agent takes the opposite amount, giving recoil

$$\mathrm{recoil}_V=\sum_{i\in V}2s(R_i-L_i). \tag{15.2}$$

With interface fluxes signed by direction, the regional momentum equation is

$$\Delta P_V+\mathrm{recoil}_V=F^{(P)}_{\rm in}-F^{(P)}_{\rm out}. \tag{15.3}$$

![Figure 15.2: a region with interface fluxes, a source and the recoil of reversals](../figures/ch15_fig2.svg)

*Figure 15.2. Diagram of the regional ledger (15.1)–(15.3): content and momentum enter and leave a region through its interface, a source adds content, and the reversals inside the region give the medium the recoil of (15.2).*

Across 100 counts, the largest content discrepancy relative to starting regional content is $1.28\times10^{-15}$; the largest momentum discrepancy with recoil included is $1.67\times10^{-15}$. Summed absolute recoil transfer is $10.969474$ content-hops. The reference model therefore supplies an explicit regional momentum exchange term from its own reversal rule.

## 15.3 Pair kernel and weighted body invariants

For body $i$ at position $\mathbf r_i$, the engine acceleration is

$$\mathbf a_i=c^2\sum_{j\ne i}\varpi_j\frac{\mathbf r_j-\mathbf r_i}{|\mathbf r_j-\mathbf r_i|^3}. \tag{15.4}$$

Each source weight $\varpi_j$ is a length. For each pair, multiplication by response weight $\varpi_i$ makes the two pair accelerations equal in magnitude and opposite in direction. The engine invariants are

$$\mathbf P=\sum_i\varpi_i\mathbf v_i,\qquad \mathbf L=\sum_i\varpi_i\mathbf r_i\times\mathbf v_i, \tag{15.5}$$

$$E=\frac12\sum_i\varpi_i v_i^2-c^2\sum_{i<j}\frac{\varpi_i\varpi_j}{r_{ij}}. \tag{15.6}$$

The pair contributions cancel in the derivative of $\mathbf P$. Since each pair response is central, the pair torques cancel in the derivative of $\mathbf L$. For one pair, let $\mathbf r=\mathbf r_j-\mathbf r_i$. The kinetic contribution to $\dot E$ is

$$-c^2\varpi_i\varpi_j\frac{(\mathbf v_j-\mathbf v_i)\cdot\mathbf r}{r^3},$$

while differentiating the pair term in (15.6) gives its negative. Thus the three quantities close under the stated kernel and weights. The equality between source strength and response weight is part of the engine definition.

The instrument executes two unequal source lengths, $\varpi=(10^3,3\times10^3)\,\mathrm m$, at separation $d=10^9\,\mathrm m$. Across 2,000 steps in one orbit, weighted-momentum discrepancies are at most $6.8\times10^{-16}$ for velocity-Verlet and $5.6\times10^{-16}$ for RK4; relative angular-momentum drift is $4.8\times10^{-15}$ and $2.6\times10^{-14}$.

For step order, both initial velocities are scaled by $0.7$, yielding eccentricity $0.51$ and semi-major axis $a=d/1.51$. Maximum relative energy deviation over one period is:

| steps per period | velocity-Verlet | RK4 |
| ---: | ---: | ---: |
| 400 | $7.196\times10^{-4}$ | $6.572\times10^{-8}$ |
| 800 | $1.801\times10^{-4}$ | $4.606\times10^{-9}$ |
| 1600 | $4.503\times10^{-5}$ | $3.041\times10^{-10}$ |

Table 15.1. Energy deviation in the synthetic eccentric-pair fixture.

![Figure 15.3: maximum energy deviation against steps per period for velocity-Verlet and RK4](../figures/ch15_fig3.svg)

*Figure 15.3. The maximum relative energy deviation of Table 15.1 against the number of steps per period on logarithmic axes (3 points per method, from the output of record). Velocity-Verlet falls with slope $-2$ (observed orders $1.999$, $2.000$) and RK4 with slope near $-4$ ($3.835$, $3.921$).*

Step-halving gives observed orders $1.999,2.000$ for velocity-Verlet and $3.835,3.921$ for RK4. A separate equal-source three-body fixture maintains equal triangle sides over a quarter period with relative spread $8.0\times10^{-15}$ and weighted momentum discrepancy $6.2\times10^{-16}$.

## 15.4 Finite-body contact boundary

The point-source kernel is advanced only while predicted bodies remain outside the sum of the declared collision radii. For two synthetic bodies with $\varpi=10^3\,\mathrm m$, collision radius $10^6\,\mathrm m$, and initial separation $10^8\,\mathrm m$, the stepper returns the collision status at step 15,689. The pre-contact state is preserved exactly; last accepted separation is $2.069003\times10^6\,\mathrm m$, against a contact distance of $2.000000\times10^6\,\mathrm m$. Chapter 21 supplies the three-slot contact-capacity constraint; finite-body response through contact is a next-horizon derivation.

## 15.5 Momentum flux of an anisotropic emitter

Let an emitter of luminosity $\mathcal L$ have angular intensity proportional to $1+\varepsilon\mu$, where $\mu$ is the cosine to a fixed axis. The emitted momentum flux divided by $\mathcal L/c$ is

$$\frac{\dot P}{\mathcal L/c}=\frac{\int_{-1}^{1}(1+\varepsilon\mu)\mu\,d\mu}{\int_{-1}^{1}(1+\varepsilon\mu)\,d\mu}=\frac\varepsilon3. \tag{15.7}$$

![Figure 15.4: momentum flux of a dipole emitter against its strength](../figures/ch15_fig4.svg)

*Figure 15.4. The emitted momentum flux $\dot P/(\mathcal L/c)=\varepsilon/3$ of (15.7) against the dipole strength $\varepsilon$ of the intensity $1+\varepsilon\mu$ (21 points); the synthetic patterns $\varepsilon=0.001,0.5,1$ give $3.33333\times10^{-4}$, $0.166667$ and $0.333333$.*

The numerator is $2\varepsilon/3$ and the denominator is 2. Four synthetic patterns $\varepsilon=0,0.001,0.5,1$ give fluxes $0$, $3.33333\times10^{-4}$, $0.166667$, and $0.333333$ in units of $\mathcal L/c$. Quadrature agrees with $\varepsilon/3$ within $5.6\times10^{-17}$. Isotropic emission has zero net momentum flux; a dipole component produces emitter recoil.

## 15.6 Input ledger

| quantity or relation | label | role |
| --- | --- | --- |
| Chain length, regional bounds, recurrence count, generator seed, $s$ | SYNTHETIC | Reference-model fixtures |
| Body source lengths, separation, velocities and collision radii | SYNTHETIC | Pair-kernel orbit and contact cases |
| $\varepsilon$ pattern settings | SYNTHETIC | Emitter angular fixtures |
| Engine pair rule and weighted invariants | DERIVED | Equations (15.4)–(15.6); checked by integration |
| RK4, velocity-Verlet | COMPUTED method | Time advancement with measured order in Table 15.1 |
| $c$ | unit bridge | Converts length and oscillator duration to SI presentation |
| Regional flux discrepancies, orbital invariants, recoil and emitted momentum | COMPUTED | Executed ledger values |

## 15.7 The next horizon

1. Derive relay-medium momentum transport around interacting finite bodies independently of the body invariant; this would close the medium exchange ledger (K).
2. Derive how the source length sets the response weight for each body composition; this would derive the shared source/response factor from contact structure (P, N).
3. Derive the physical storage and transport interpretation of the pair term in (15.6); this would connect the kernel invariant to the persistence energy of Chapter 13 (K).
4. Derive the finite-body contact operator through overlap, seating and outgoing channels; this would extend the stepper across the contact boundary (K, N).
5. Couple emitter recoil to the surrounding relay-state update; this would close energy and momentum accounting across emission (P).

## 15.8 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch15_energy_and_momentum_balance -Promote
```

The instrument checks regional balances, weighted invariants, eccentric-orbit step order, equilateral dynamics, contact-state preservation, and emitter recoil. Generic model values print as `[SYNTHETIC]`. The output of record reports **22 checks, all criteria met**.

## 15.9 Exercises and answers

**Exercise 1.** Prove $\sum_i\varpi_i\mathbf a_i=0$ from (15.4).

*Answer.* For each pair $(i,j)$ the weighted terms are $c^2\varpi_i\varpi_j\mathbf r_{ij}/r_{ij}^3$ and its negative. Summing over pairs gives zero.

**Exercise 2.** Derive the kernel energy identity for one pair.

*Answer.* Differentiate the kinetic terms using (15.4): the pair contributes $-c^2\varpi_i\varpi_j(\mathbf v_j-\mathbf v_i)\cdot\mathbf r/r^3$. Differentiating $-c^2\varpi_i\varpi_j/r$ contributes the opposite term.

**Exercise 3.** Evaluate the source-length ratio for body 2 to body 1 in the fixture.

*Answer.* $\varpi_2/\varpi_1=3\times10^3/10^3=3$.

**Exercise 4.** Derive the dipole flux coefficient in (15.7).

*Answer.* Odd terms integrate to zero except $\varepsilon\mu^2$ in the numerator. Hence numerator $2\varepsilon/3$, denominator 2, and the ratio is $\varepsilon/3$.

**Exercise 5.** Compute the RK4 observed order from the 400- and 800-step eccentric results.

*Answer.* $p=\log_2(6.572\times10^{-8}/4.606\times10^{-9})=3.835$.

**Exercise 6.** State the complete content balance for the region.

*Answer.* With no internal content source, equation (15.1) reduces to $\Delta U_V=F_{\rm in}-F_{\rm out}$. For momentum, include the explicitly computed reversing-agent recoil from (15.2).

## 15.10 Results and connections

Chapter 16 develops the continuum limit and transport coefficients of the recurrence ledger. Chapter 21 supplies an exact graph-capacity bound, while Chapter 22 supplies shell-count constraints. These set combinatorial limits for a finite-body model; the spatial contact operator is the next K-route derivation. Chapter 13 supplies the persistence action whose relation to the engine pair invariant is the next energy-closure route.
