# Chapter 12 — Displacement and Resistance

*Volume II — Pressure Response, Inertia and Propagation.*  
Edition of 18 November 2026. Notation: $\mathrm{Om}=R/k^2$, $k=c/v$, $z_{\rm depth}=\mathrm{Om}/r$; spectral redshift $z_{\rm spec}$ is separate.  
Executable companion: [`examples/ch12_displacement_and_resistance.cpp`](../examples/ch12_displacement_and_resistance.cpp). Output of record: [`validation/ch12_output.txt`](../validation/ch12_output.txt), 27 checks.

## 12.1 The physical question and results

Law IV assigns inertial response to the reorganisation of displaced content. The angular distribution of relay arrivals supplies a directional momentum density when a form moves through the medium. Integration over the exclusion volume produces a momentum proportional to velocity. The same law connects mass, displaced volume and the relay-throughput scale.

This chapter derives that proportionality, integrates the engine's radial lock fraction to obtain its engaged and wake volumes, evaluates the resulting convergence floor, and records the nuclear volume ledger as a mass-derived construction.

The executed results are:

1. The isotropic second moment is $\int n_i n_j\,d\Omega=(4\pi/3)\delta_{ij}$. The first-order directional momentum gives $\vec p=m\vec v$ for the engine's electron and proton exclusion volumes, with relative discrepancy $6.7\times10^{-15}$.
2. For a spherical boundary $b$, the locked region has volume $8\pi b^3/7$, the wake volume is $4\pi b^3/21$, and their fractions are $6/7$ and $1/7$.
3. The engine's average resistance density is $2P_{\rm conv}/(7c^2)$, yielding the boundary-conditioned acceleration $7c^2/(6R_{\rm CMB})=1.100606\times10^{-10}\,\mathrm{m\,s^{-2}}$.
4. With measured nuclear masses as inputs, the deuteron, triton, and helion resistance changes reproduce the corresponding binding-energy values; the largest relative difference is $4.6\times10^{-13}$.
5. Doubling the numerical volume factor doubles $V_{\rm disp}$ and multiplies its spherical radius by $2^{1/3}=1.259921$.

![Impression 12.1: a solid form moving to the right in the arrival, meeting more head-on than from behind](../figures/ch12_imp1.svg)

*Impression 12.1. Artist's impression: schematic, not to scale, not data. A solid form with a movement to the right (the white arrow). At rest the arrival is the same from every direction; the movement weights the arrivals toward the front, so the front arrows are heavier than those from behind.*

![Figure 12.1: flowchart from a moving form in the arrival to resistance and the convergence floor](../figures/ch12_fig1.svg)

*Figure 12.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

## 12.2 Premises and state variables

The calculation uses the isotropic arrival field and pressure bookkeeping of Chapters 4 and 9. The exclusion volume $V_{\rm disp}$ diverts the content that would otherwise traverse the form. For velocity $\vec v$ in the first-order regime, the angular content per unit solid angle is

$$\phi'(\hat n)=\frac{\Phi}{4\pi}\left(1+\frac{\vec v\cdot\hat n}{c}\right). \tag{12.1a}$$

The content momentum density is its content density divided by $c$, as used in the Law IV derivation. Let $\ell_P$ denote the stored relay pitch and $\Phi$ the throughput. This chapter's continuum angular integrals are checked before use against the unit sphere's exact moments.

## 12.3 Resistance from the directional moment

The momentum carried by the displaced content is the integral of the directional momentum over the volume and angular distribution:

$$\vec p=\frac{V_{\rm disp}}{\ell_P^3c}\frac{\Phi}{4\pi}\oint\left(1+\frac{\vec v\cdot\hat n}{c}\right)\hat n\,d\Omega. \tag{12.1}$$

The monopole vanishes by inversion symmetry, $\oint\hat n\,d\Omega=0$. Rotational symmetry gives the second moment

$$\oint n_i n_j\,d\Omega=\frac{4\pi}{3}\delta_{ij},\qquad \oint(\vec v\cdot\hat n)\hat n\,d\Omega=\frac{4\pi}{3}\vec v. \tag{12.2}$$

Substituting (12.2) into (12.1) yields

$$\vec p=\frac{\Phi V_{\rm disp}}{3\ell_P^3c^2}\vec v\equiv m\vec v,\qquad m=\frac{\Phi V_{\rm disp}}{3\ell_P^3c^2}. \tag{12.3}$$

For a change in velocity over oscillator count $N_{\rm osc}$, $d\vec p/dN_{\rm osc}=m\,d\vec v/dN_{\rm osc}$. The resisting response is opposite the imposed change. The coefficient $1/3$ is fixed by the isotropic directional second moment, also responsible for the isotropic stress tensor in Chapter 9.

The instrument evaluates (12.1) by axisymmetric quadrature at $v=0.01c$ for both stored engine volumes. The calculated momentum divided by $mv$ is unity to $6.7\times10^{-15}$ in each case. Since the retained angular distribution is linear in $v$, the resulting ratio is independent of the evaluation speed within the first-order model.

![Figure 12.2: the arrival weight of a moving form against the angle to the velocity for three speeds](../figures/ch12_fig2.svg)

*Figure 12.2. The arrival weight $1+(v/c)\cos\theta$ of (12.1a) against the angle $\theta$ between the arrival direction and the velocity, for $v/c=0.2$, $0.5$ and $0.9$ (61 points each). The weight is $1+v/c$ head-on and $1-v/c$ from behind; its first moment gives $\vec p=m\vec v$ with the coefficient $1/3$ of (12.2).*

The spherical exclusion radius corresponding to a volume is

$$R_{\rm excl}=\left(\frac{3V_{\rm disp}}{4\pi}\right)^{1/3}. \tag{12.4}$$

| quantity | electron | proton | proton / electron |
|---|---|---|---|
| exclusion volume $V_{\rm disp}$ | $9.980898\times10^{-62}$ m$^3$ | $1.832645\times10^{-58}$ m$^3$ | $1836.152673$ |
| exclusion radius $R_{\rm excl}$ | $2.877577\times10^{-21}$ m | $3.523681\times10^{-20}$ m | $12.2453$ |
| momentum over $mv$ at $v=0.01c$ | $1$ to $6.7\times10^{-15}$ | $1$ to $6.7\times10^{-15}$ | $1$ |

Table 12.1. Comparison of the electron and proton exclusion volumes of Table 1.4 under (12.3) and (12.4). The volume ratio is $m_p/m_e$ (CONSTRUCTION: the volumes are derived from the measured masses); the radius ratio is its cube root, $1836.152673^{1/3}=12.2453$; and the momentum ratio $p/(mv)$ of (12.1) is unity to $6.7\times10^{-15}$ for both.

The volume relation carries the factor 3 from (12.3). A sensitivity calculation with coefficient 6 gives twice the volume at fixed measured mass and a radius ratio $2^{1/3}$. For the proton, the registered outputs are $V_{\rm disp}=1.832645\times10^{-58}\,\mathrm{m^3}$ and $R_{\rm excl}=3.523681\times10^{-20}\,\mathrm m$ at coefficient 3; the coefficient-6 sensitivity gives $3.665290\times10^{-58}\,\mathrm{m^3}$ and $4.439560\times10^{-20}\,\mathrm m$.

## 12.4 Engaged volume and wake

Within a spherical c-boundary of radius $b$, the engine assigns radial lock fraction $f_{\rm lock}(r)=\sqrt{r/b}$. The engaged volume is the radial integral of the available spherical shell volume weighted by that fraction:

$$V_{\rm eng}=4\pi\int_0^b r^2\sqrt{\frac rb}\,dr=\frac{8\pi}{7}b^3. \tag{12.5}$$

The full sphere has volume $4\pi b^3/3$. The complementary wake is therefore

$$V_{\rm wake}=\frac{4\pi}{3}b^3-V_{\rm eng}=\frac{4\pi}{21}b^3. \tag{12.6}$$

Consequently, $V_{\rm eng}/V=6/7$ and $V_{\rm wake}/V=1/7$. At $b=2.5$ in the instrument's declared length unit, quadrature gives $V_{\rm eng}=56.09986881410$ and $V_{\rm wake}=9.349978135684$. Their sum is $65.44984694979$, the enclosing-sphere volume.

![Figure 12.3: the engaged volume and the full sphere against the radius, with the lock fraction](../figures/ch12_fig3.svg)

*Figure 12.3. The full-sphere volume fraction $(r/b)^3$, the engaged volume fraction $(6/7)(r/b)^{7/2}$ of (12.5) and the lock fraction $\sqrt{r/b}$ against the radius over the c-boundary radius (101 points). The engaged volume reaches $6/7$ of the sphere at the boundary, leaving the wake $1/7$; at $b=2.5$ the executed volumes are $56.099869$ and $9.349978$.*

![Figure 12.4: a c-boundary shaded by its lock fraction, with the engaged and wake volumes](../figures/ch12_fig4.svg)

*Figure 12.4. Diagram of (12.5) and (12.6). The shading marks the lock fraction $f_{\rm lock}(r)=\sqrt{r/b}$ at each radius, from zero at the centre to one at the boundary. The shading shows the weighting and does not divide the sphere into regions.*

## 12.5 Convergence floor

The resistance assigned to the engaged volume is $(P_{\rm conv}/3)V_{\rm eng}$. Dividing by the full-sphere volume and $c^2$ gives the average resistance density:

$$\rho_{\rm eng}=\frac{(P_{\rm conv}/3)V_{\rm eng}}{(4\pi b^3/3)c^2}=\frac{2P_{\rm conv}}{7c^2}. \tag{12.7}$$

Chapter 4 gives the pressure-gradient magnitude $|\nabla P|=P_{\rm conv}/(3R_{\rm CMB})$. The ratio of gradient to resistance density is

$$a_{\rm floor}=\frac{|\nabla P|}{\rho_{\rm eng}}=\frac{7c^2}{6R_{\rm CMB}}=1.100606390812\times10^{-10}\,\mathrm{m\,s^{-2}}. \tag{12.8}$$

The execution uses $R_{\rm CMB}=9.527000\times10^{26}\,\mathrm m$ and reproduces the engine's convergence-floor function within $2.4\times10^{-16}$ relative. The result is COMPUTED from the stored boundary and constants; the acceleration inherits the boundary input.

## 12.6 Nuclear volume bookkeeping

When component forms synchronise, the resistance change associated with the volume difference is

$$\Delta\mathcal R=\frac{P_{\rm conv}}{3}(V_{\rm joint}-V_{\rm parts}),\qquad V_{\rm parts}=\sum_i V_{\rm disp,i}. \tag{12.9}$$

The registered instrument obtains each volume from the corresponding measured mass using (12.3). The resulting ledger is:

| nucleus | $V_{\rm joint}$ ($\mathrm{m^3}$) | $V_{\rm parts}$ ($\mathrm{m^3}$) | reduction ($\mathrm{m^3}$) | reduction fraction |
| --- | ---: | ---: | ---: | ---: |
| deuteron | $3.663471\times10^{-58}$ | $3.667817\times10^{-58}$ | $4.345052\times10^{-61}$ | $1.186048\times10^{-3}$ |
| triton | $5.486421\times10^{-58}$ | $5.502988\times10^{-58}$ | $1.656675\times10^{-60}$ | $3.019592\times10^{-3}$ |
| helion | $5.485387\times10^{-58}$ | $5.500462\times10^{-58}$ | $1.507488\times10^{-60}$ | $2.748189\times10^{-3}$ |

Table 12.2. Executed mass-derived exclusion-volume ledger. The reduction fraction (reduction divided by $V_{\rm joint}$) equals $B/(Mc^2)$ for each row, with $M$ the joint mass. Since measured masses enter both sides, the table is a CONSTRUCTION showing consistent application of the volume identity. A geometry-derived joint volume is the route that would turn the ledger into an independent binding calculation.

## 12.7 Input ledger

| quantity or relation | label | provenance and role |
| --- | --- | --- |
| $\Phi$, $P_{\rm conv}$, $c$, $\ell_P$ | MEASURED-INPUT / CALIBRATED(1) | Engine throughput, pressure, speed, and stored pitch; used in the Law IV scale |
| Isotropic angular moments | DERIVED | Exact sphere integrals; quadrature checked by V1 |
| $m=\Phi V_{\rm disp}/(3\ell_P^3c^2)$ | DERIVED | First-order directional momentum relation |
| Electron and proton $V_{\rm disp}$ | COMPUTED | Engine volumes associated with stored measured masses |
| $f_{\rm lock}=\sqrt{r/b}$ | CONSTRUCTION | Engine radial lock rule within boundary $b$ |
| $V_{\rm eng}$ and $V_{\rm wake}$ | DERIVED | Exact integral and spherical complement |
| $R_{\rm CMB}$ | OBSERVED | Stored cosmological boundary used by the floor calculation |
| $a_{\rm floor}$ | COMPUTED | Boundary-conditioned ratio in (12.8) |
| Nuclear masses and binding energies | MEASURED-INPUT | Engine's CODATA and nuclear-value lookup; used in Table 12.2 |
| Table 12.2 volume reduction | CONSTRUCTION | Both volume sides are generated from the measured mass ledger |

## 12.8 The next horizon

1. Derive the finite-speed angular distribution from a transport rule valid across the full movement range; this would close the response coefficient beyond the first-order regime (K).
2. Derive the exclusion volume from the geometry and dynamics of a persistent form without using its measured mass; this would make mass an output of the displacement calculation (P, N).
3. Derive the engaged-boundary traction tensor from the same directional response used in (12.1); this would connect the volume factor to contact mechanics (K).
4. Derive the gravity-class shadow from the same displacement volume that sets inertial response; this would connect the mass relation to the scale hierarchy of Chapter 11 (K, B).

## 12.9 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch12_displacement_and_resistance -Promote
```

The Showcase instrument evaluates the angular, volume, floor, nuclear-ledger and sensitivity criteria. The output of record reports **27 checks, all criteria met**.

## 12.10 Exercises and answers

**Exercise 1.** Evaluate $\oint(\vec v\cdot\hat n)\hat n\,d\Omega$ using isotropy.

*Answer.* Rotational symmetry makes the integral proportional to $\vec v$. Contracting with $\vec v$ gives $v^2\int\mu^2d\Omega=(4\pi/3)v^2$, so the vector coefficient is $4\pi/3$.

**Exercise 2.** Derive (12.3) from (12.1).

*Answer.* The monopole term vanishes; substituting the second moment (12.2) leaves $V_{\rm disp}\Phi/(3\ell_P^3c^2)\,\vec v$.

**Exercise 3.** Derive the engaged fraction and wake fraction.

*Answer.* Divide $8\pi b^3/7$ by $4\pi b^3/3$ to obtain $6/7$. Subtracting from one gives $1/7$.

**Exercise 4.** Derive the convergence-floor expression from (12.7) and the Chapter 4 gradient.

*Answer.* $[P_{\rm conv}/(3R_{\rm CMB})]/[2P_{\rm conv}/(7c^2)]=7c^2/(6R_{\rm CMB})$.

**Exercise 5.** Show why the nuclear volume fractions in Table 12.2 equal $B/(Mc^2)$ under the construction.

*Answer.* Equation (12.3) makes each displaced volume proportional to mass with common coefficient $3\ell_P^3c^2/\Phi$. The fractional difference between component and joint volumes is therefore the corresponding mass defect divided by the joint mass; multiplying the volume difference by $P_{\rm conv}/3$ gives the resistance change.

**Exercise 6.** Derive the radius response when the displacement volume doubles.

*Answer.* From (12.4), $R_{\rm excl}\propto V_{\rm disp}^{1/3}$; doubling the volume multiplies the radius by $2^{1/3}$.

## 12.11 Results and connections

Chapter 13 derives the movement-budget response factors used when velocity changes along or across the current direction. Chapters 22–23 develop geometry-based nuclear seating and binding. Chapters 33 and 49 connect the c-boundary and the mass relation to the gravity-class scale. This chapter provides the shared displacement-volume and resistance equations for those developments.
