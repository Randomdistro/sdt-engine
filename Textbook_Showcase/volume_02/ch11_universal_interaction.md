# Chapter 11 — Universal Interaction

*Volume II — Pressure Response, Inertia and Propagation.*  
Edition of 18 November 2026. Notation: $\mathrm{Om}=R/k^2$, $k=c/v$, $z_{\rm depth}=\mathrm{Om}/r$; spectral redshift $z_{\rm spec}$ is separate.  
Executable companion: [`examples/ch11_universal_interaction.cpp`](../examples/ch11_universal_interaction.cpp). Output of record: [`validation/ch11_output.txt`](../validation/ch11_output.txt), 77 checks. Graphics: `figures/ch11_*.svg`, drawn from `figures/data/` and `figures/specs/`.

## 11.1 The physical question and results

Can one geometrical interaction law carry electric, gravitational and nuclear force scales? Chapter 9 derived the axial push from an angular deficit. Chapter 10 integrated the finite projected overlap and showed that the same inverse-square expression holds for two spheres at every non-overlapping separation. This chapter assembles the geometric law with the engine's effective pressure, derives the stored Coulomb form, and follows the interaction scale through particle counts and the surface hierarchy.

The chapter's results are:

1. For two spherical bodies of radii $R_1,R_2$ separated by $r\ge R_1+R_2$, the exact force magnitude is $F=(\pi/4)P_{\rm eff}R_1^2R_2^2/r^2$. The coefficient comes from the isotropic content per steradian, the projected shadow, and the target cross-section.
2. The engine's $P_{\rm eff}$ has three mutually consistent expressions: a lock-boundary form, a mass/action form, and electron rest energy per interaction volume. The executed value is $5.227251568861\times10^{31}\,\mathrm{Pa}$.
3. The interaction-radius substitution gives $F_{\rm C}(r)=\alpha\hbar c/r^2$. The identity with the stored unit-bridge constants holds to their stored precision.
4. The nuclear-electron count rule is linear in the source count $Z$. At $r=a_0/Z$, the resulting circular speed is $Z\alpha c$.
5. A disc-to-spation-sphere area ratio gives the hierarchy factor $H=2.268662\times10^{39}$ for the lock boundary. The algebraic force conversion and the output form $G_{\rm equiv}=\ell_P^2c^3/\hbar$ are reproduced by the instrument.

These statements have distinct input status. Geometric identities are DERIVED from the preceding chapters; stored-constant evaluations are COMPUTED; the hydrogen balance is a CONSTRUCTION; measured anchors remain OBSERVED or CALIBRATED as identified in the input ledger.

![Impression 11.1: one push arriving on the surfaces of seven nested structures, from the spation to the hydrogen route](../figures/ch11_imp1.svg)

*Impression 11.1. Artist's impression: schematic, not to scale, not data. The same push lands on whatever surface a structure presents; the seven rungs of Table 11.2 are drawn at equal spacing in rank order; their true radii span 24.5 orders of magnitude.*

![Figure 11.1: flowchart from the seeds to the two receiving surfaces](../figures/ch11_fig1.svg)

*Figure 11.1. Flowchart of the chapter: the seeds fix $R_{\rm lock}$ and $r_e$, hence $P_{\rm eff}$ and the Coulomb form with its count law; the stored $\ell_P$ fixes the surface ratio $H$ and with it the gravity-class form and the output constant. Boxes carry the equation and the executed check.*

## 11.2 Premises and domain

The derivation uses the following premises from earlier chapters and the engine:

| id | premise | role |
| --- | --- | --- |
| P1–P6 | Isotropic arrival, shell throughput, response to removed content, and the directional push account of Chapters 4 and 9 | Set the content and response factors |
| P7–P8 | Common source ball and the engaged-target response cases of Chapter 9 | Fix the pressure-domain bookkeeping |
| P9 | A solid body blocks every ray intersecting its projected outline | Extends the angular account to finite target area; Chapter 10 |
| P10 | The proton lock boundary and hydrogen c-boundary are the engine's source lengths | Set the forward interaction-pressure scale |
| P11 | Nuclear-electron interaction count is proportional to source count $Z$ | Supplies the count rule used by the engine |

For finite spheres, the geometric domain is $r\ge R_1+R_2$. The hierarchy evaluations use the stored Planck length $\ell_P$ and stored measured lengths. Equations involving $G$ below are comparison/output forms; $G$ does not enter the forward pressure or force calculation.

## 11.3 Assembly of the universal force law

Let $U$ be the content density of an isotropic arrival and $q=U/(4\pi)$ its amount per steradian. A sphere of radius $R_1$ subtends the cosine-weighted projected solid angle $\pi R_1^2/r^2$ at separation $r$. The target sphere presents cross-section $\pi R_2^2$. Multiplication gives

$$F=q\left(\frac{\pi R_1^2}{r^2}\right)(\pi R_2^2)=\frac{\pi}{4}U\frac{R_1^2R_2^2}{r^2}. \tag{11.1}$$

Chapter 10's overlap integral proves (11.1) for finite spheres throughout $r\ge R_1+R_2$, including contact. The partial coverage outside the centre-ray cap and the cosine weighting inside the cap combine to the same product of projected areas. The force magnitude is symmetric under $R_1\leftrightarrow R_2$.

Replacing the arrival density with the effective interaction pressure gives the engine form

$$F_{\rm occ}(R_1,R_2,r)=\frac{\pi}{4}P_{\rm eff}\frac{R_1^2R_2^2}{r^2},\qquad r\ge R_1+R_2. \tag{11.2}$$

The inverse-square exponent follows from the solid angle subtended by the source. The registered instrument evaluates the logarithmic slope over six decades; the largest deviation from $-2$ is $4.4\times10^{-16}$. The geometry contributes the factor $\pi/4$ and the radii; $P_{\rm eff}$ fixes the magnitude.

For an extended convex body, the far-field replacement is by projected area $A_i(\hat n)$ along the line of centres:

$$F\simeq \frac{q}{r^2}A_1(\hat n)A_2(\hat n),\qquad r\gg R_1,R_2. \tag{11.3}$$

For a convex body of surface area $S$, the mean projected area over isotropic orientations is $S/4$ (Chapter 10, Proposition 10.2). Independent random orientations therefore give $\langle F\rangle=US_1S_2/(64\pi r^2)$ in the far field. For spheres, $S_i=4\pi R_i^2$, recovering (11.2).

## 11.4 Effective pressure and its equivalent forms

The forward pressure is built from the proton lock boundary $R_{\rm lock}$ and the hydrogen c-boundary $r_e$:

$$P_{\rm eff}=\frac{4\alpha\hbar c}{\pi R_{\rm lock}^2r_e^2},\qquad R_{\rm lock}=\frac{4\hbar}{m_pc},\qquad r_e=\alpha^2a_0. \tag{11.4}$$

The stored values are $R_{\rm lock}=8.412356\times10^{-16}\,\mathrm m$ and $r_e=2.817940\times10^{-15}\,\mathrm m$. Define the interaction radius and interaction volume by

$$R_{\rm int}=\sqrt{R_{\rm lock}r_e},\qquad V_{\rm int}=\frac{\pi}{4}R_{\rm lock}^2r_e. \tag{11.5}$$

Then $R_{\rm int}=1.539660\times10^{-15}\,\mathrm m$, $V_{\rm int}=1.566235\times10^{-45}\,\mathrm m^3$, and the pressure has the equivalent forms

$$P_{\rm eff}=\frac{m_p^2m_e^2c^5}{4\pi\alpha\hbar^3}=\frac{m_ec^2}{V_{\rm int}}=5.227251568861\times10^{31}\,\mathrm{Pa}. \tag{11.6}$$

The first equality follows by substituting $R_{\rm lock}=4\hbar/(m_pc)$ and $r_e=\alpha^2a_0$, then using $a_0=\hbar/(\alpha m_ec)$. For the volume form, $V_{\rm int}=(\pi/4)R_{\rm lock}^2r_e$ and the stored Coulomb identity $\alpha\hbar c=m_ec^2r_e$ reduce (11.4) to $m_ec^2/V_{\rm int}$. The three instrument comparisons differ by at most $1.04\times10^{-11}$, within the stored-constant consistency.

Dimensional closure is direct. With $[\alpha]=1$, $[\hbar]=ML^2T^{-1}$, $[c]=LT^{-1}$, and $[R]=[r_e]=L$,

$$[P_{\rm eff}]=\frac{(ML^2T^{-1})(LT^{-1})}{L^4}=ML^{-1}T^{-2}=[\text{pressure}]. \tag{11.7}$$

The exponent form in (11.6), $m_p^2m_e^2c^5/\hbar^3$, gives the same $ML^{-1}T^{-2}$. The instrument checks both forms, the force dimension, and the dimensionless hierarchy ratio using integer exponent vectors.

Logarithmic sensitivities follow from the closed form:

$$P_{\rm eff}\propto m_p^2c^3\alpha^{-3}\hbar^{-1}a_0^{-2},\qquad \nabla_{\ln(m_p,c,\alpha,\hbar,a_0)}\ln P_{\rm eff}=(2,3,-3,-1,-2). \tag{11.8}$$

Central differences with fractional step $10^{-4}$ reproduce the five exponents to within $8.0\times10^{-11}$ absolute. The exponents also give the direct sensitivity ranking: the pressure responds quadratically to proton mass and Bohr-radius scale, cubically to propagation speed, inversely to action, and with exponent $-3$ to the fine-structure ratio.

## 11.5 The pressure ladder

The ladder distinguishes radiation density, isotropic radiation pressure, cosmological convergence content and the atomic interaction scale.

| quantity | executed value | construction |
| --- | ---: | --- |
| $u_{\rm CMB}=a_{\rm rad}T^4$ | $4.174801\times10^{-14}\,\mathrm{Pa}$ | Radiation energy density |
| $P_{\rm rad}=u_{\rm CMB}/3$ | $1.391600\times10^{-14}\,\mathrm{Pa}$ | Radiation pressure |
| $P_{\rm conv}=Nu_{\rm CMB}$ | $2.460833\times10^{48}\,\mathrm{Pa}$ | Law I convergence content |
| $P_{\rm cf}=P_{\rm conv}/3$ | $8.202775\times10^{47}\,\mathrm{Pa}$ | Effective resistance pressure |
| $P_{\rm eff}$ | $5.227252\times10^{31}\,\mathrm{Pa}$ | Atomic and nuclear interaction scale |
| $f=P_{\rm eff}/P_{\rm conv}$ | $2.124180\times10^{-17}$ | Pressure transfer ratio |

Table 11.1. Executed pressure values. The energy-density and pressure rows retain their separate meanings.

![Figure 11.2: the pressure ladder on a logarithmic axis](../figures/ch11_fig2.svg)

*Figure 11.2. The ladder of Table 11.1 on a logarithmic axis (test G1; $u_{\rm CMB}=3P_{\rm rad}$ exactly). The atomic interaction scale $P_{\rm eff}$ sits $4.71\times10^{16}$ below the convergence content $P_{\rm conv}$ and $3.76\times10^{45}$ above the radiation pressure; the transfer ratio $f$ of (11.9) is the quotient of the first by the second.*

The relay count is $N=R_{\rm CMB}/\ell_P=5.894491\times10^{61}$. The instrument evaluates $P_{\rm conv}/u_{\rm CMB}=N$, $P_{\rm cf}=P_{\rm conv}/3$, and $V_{\rm disp,e}P_{\rm conv}=3m_ec^2$. The transfer ratio also obeys

$$f=\frac{P_{\rm eff}}{P_{\rm conv}}=\frac{V_{\rm disp,e}}{3V_{\rm int}}. \tag{11.9}$$

This equality follows from $V_{\rm disp,e}=3m_ec^2/P_{\rm conv}$ and $V_{\rm int}=m_ec^2/P_{\rm eff}$. Both volumes use the same electron energy scale, which cancels in the ratio.

## 11.6 Interaction form, count scaling and the hydrogen route

Insert $R_1=R_{\rm lock}$ and $R_2=r_e$ into (11.2), then use (11.4):

$$F_{\rm C}(r)=\frac{\pi}{4}P_{\rm eff}\frac{R_{\rm lock}^2r_e^2}{r^2}=\frac{\alpha\hbar c}{r^2}. \tag{11.10}$$

At $r=a_0$, the executed value is $8.238723504\times10^{-8}\,\mathrm N$. The coefficient $\alpha\hbar c$ agrees with the stored unit-bridge product $k_e e^2$ to $7.8\times10^{-12}$ relative. Here the unit-bridge product is a comparison representation of the same coefficient.

For source count $Z$, the engine's effective nuclear radius-squared count is $ZR_{\rm lock}^2$. For two source counts,

$$F(Z_1,Z_2,r)=\frac{\pi}{4}P_{\rm eff}\frac{(Z_1R_{\rm lock}^2)(Z_2r_e^2)}{r^2}=Z_1Z_2\frac{\alpha\hbar c}{r^2},\qquad F_{\rm nuc-e}(Z,r)=Z\frac{\alpha\hbar c}{r^2}. \tag{11.11}$$

The instrument evaluates the two-count identity for $1\le Z_1,Z_2\le12$ and the nuclear-electron count through $Z=20$. The worst relative difference is $4.4\times10^{-16}$ for the first comparison and $4.4\times10^{-16}$ for the one-count comparison. The same count law can be written using the engine's displacement length $\mathrm{Om}_Z=Zr_e$:

$$\frac{F_{\rm nuc-e}(Z,r)}{m_e}=c^2\frac{\mathrm{Om}_Z}{r^2},\qquad \mathrm{Om}_Z=Zr_e. \tag{11.12}$$

At the hydrogen route $r=a_0/Z$, the circular relation $v^2=c^2\mathrm{Om}_Z/r$ gives

$$v=\sqrt{\frac{c^2Zr_e}{a_0/Z}}=Z\alpha c,\qquad F_{\rm nuc-e}(Z,a_0/Z)=\frac{m_e(Z\alpha c)^2}{a_0/Z}. \tag{11.13}$$

The equality uses $r_e=\alpha^2a_0$. This is an algebraic identity between the count-scaled force and the circular acceleration form. The instrument evaluates the relation for $Z=1\ldots20$ and at three separations for the force-per-mass expression.

For hydrogen, the constructed balance at $a_0$ compares the interaction magnitude with $m_e(\alpha c)^2/a_0$. Both evaluations are $8.238723504\times10^{-8}\,\mathrm N$ at printed precision. The measured proton boundary $R_p=8.414000\times10^{-16}\,\mathrm m$ and the lock boundary differ by $1.9538\times10^{-4}$ fractionally; replacing one boundary in the squared radius factor changes the force by $3.9080\times10^{-4}$.

## 11.7 Surface hierarchy and gravity-class conversion

For any length $r$ the area relative to the sphere of a spation radius $\ell_P$ is $(r/\ell_P)^2$. Table 11.2 lists the engine's successive surfaces.

| surface | radius (m) | $(r/\ell_P)^2$ |
| --- | ---: | ---: |
| spation | $1.616255\times10^{-35}$ | $1$ |
| electron exclusion surface | $2.877577\times10^{-21}$ | $3.170\times10^{28}$ |
| proton exclusion surface | $3.523681\times10^{-20}$ | $4.753\times10^{30}$ |
| proton boundary $R_p$ | $8.414000\times10^{-16}$ | $2.710\times10^{39}$ |
| interaction radius $R_{\rm int}$ | $1.539660\times10^{-15}$ | $9.075\times10^{39}$ |
| hydrogen c-boundary $r_e$ | $2.817940\times10^{-15}$ | $3.040\times10^{40}$ |
| hydrogen route $a_0$ | $5.291772\times10^{-11}$ | $1.072\times10^{49}$ |

Table 11.2. Area ladder from stored lengths, computed relative to $\ell_P$.

The proton-electron interaction presents a disc cross-section $\pi R_{\rm int}^2$. Relative to the full sphere $4\pi\ell_P^2$, the area ratio is

$$H_{\rm lock}=\frac{\pi R_{\rm int}^2}{4\pi\ell_P^2}=\frac{R_{\rm lock}r_e}{4\ell_P^2}=2.268661500028\times10^{39}. \tag{11.14}$$

![Figure 11.3: conversion of surfaces, the interaction disc against the surface of a spation](../figures/ch11_fig3.svg)

*Figure 11.3. Diagram. The proton–electron pair presents the disc $\pi R_{\rm int}^2$; a spation presents the sphere $4\pi\ell_P^2$. Their ratio $H$ is the ratio of the handed interaction to its gravity-class counterpart; the factor 4 is the disc-to-sphere factor.*

The measured-boundary counterpart is $H(R_p)=R_pr_e/(4\ell_P^2)=2.269104748887\times10^{39}$. Their distinction follows directly from the choice of proton boundary in the numerator. The lock form has the equivalent seed expression

$$H_{\rm lock}=\frac{\alpha\hbar^2}{m_pm_ec^2\ell_P^2}. \tag{11.15}$$

In the surface-conversion reading, the gravity-class force uses the spation-scale surface in place of the full interaction surface:

$$F_{\rm grav}(r)=\frac{F_{\rm C}(r)}{H_{\rm lock}}=\frac{\pi}{4}P_{\rm eff}\frac{R_{\rm int}^2(2\ell_P)^2}{r^2}=\frac{\ell_P^2c^3m_pm_e}{\hbar r^2}. \tag{11.16}$$

The last expression follows by substituting the stored lock and c-boundary relations into (11.16). The output-form constant

$$G_{\rm equiv}=\frac{\ell_P^2c^3}{\hbar}=6.674299798285\times10^{-11}\,\mathrm{m^3\,kg^{-1}\,s^{-2}} \tag{11.17}$$

matches the CODATA 2022 comparison value $6.67430\times10^{-11}$ at the precision of the stored $\ell_P$. Equivalently, defining $\varpi_b=r_e/H$ and $G_{\rm out}=c^2\varpi_b/m_p$ gives $G_{\rm out}(R_{\rm lock})=G_{\rm equiv}$; using $R_p$ scales the output by $R_{\rm lock}/R_p$.

The measured ratio $F_{\rm C}(a_0)/(Gm_pm_e/a_0^2)$ is $2.268661431475\times10^{39}$ for the registered CODATA comparison input. The lock hierarchy value differs by $3.022\times10^{-8}$ relative, within the stored-length and measured-constant precision used by the comparison. The surface identity is exact algebraically for the stored inputs; the measurement comparison retains the provenance of $\ell_P$.

![Figure 11.4: Coulomb and gravity-class force of the proton–electron pair against separation](../figures/ch11_fig4.svg)

*Figure 11.4. The two force classes of the pair from the edge of the law's domain, $r_0=R_{\rm lock}+r_e=3.659176\times10^{-15}$ m, to $10^{-9}$ m (31 points, test G2). Both fall as $r^{-2}$ (log-slope $-2$ to $8.9\times10^{-16}$) and stand a constant factor $H=2.268662\times10^{39}$ apart (to $2.2\times10^{-16}$). At $a_0$ the Coulomb form is $8.238724\times10^{-8}$ N and the gravity-class form $3.631535\times10^{-47}$ N.*

| quantity | executed | comparison value | relative difference | label |
| --- | ---: | ---: | ---: | --- |
| $R_{\rm lock}$ | $8.412356\times10^{-16}$ m | measured proton boundary $R_p=8.414000\times10^{-16}$ m | $1.9538\times10^{-4}$ | COMPUTED against OBSERVED |
| $P_{\rm eff}$, engine form | $5.227251568861\times10^{31}$ Pa | $m_p^2m_e^2c^5/(4\pi\alpha\hbar^3)=5.227251568807\times10^{31}$ Pa | $1.0\times10^{-11}$ | COMPUTED |
| $\alpha\hbar c$ | $2.307077550768\times10^{-28}$ J m | $k_ee^2$ of the stored constants, $2.307077550786\times10^{-28}$ J m | $7.8\times10^{-12}$ | unit bridge |
| $F_{\rm C}(a_0)$ | $8.238723503795\times10^{-8}$ N | $m_e(\alpha c)^2/a_0=8.238723503752\times10^{-8}$ N | $5.2\times10^{-12}$ | CONSTRUCTION |
| $H_{\rm lock}$ | $2.268661500028\times10^{39}$ | $F_{\rm C}(a_0)\big/\big(Gm_pm_e/a_0^2\big)=2.268661431475\times10^{39}$ | $3.0\times10^{-8}$ | CONSTRUCTION; shared input: $G$ through the stored $\ell_P$ |
| $G_{\rm equiv}=\ell_P^2c^3/\hbar$ | $6.674299798285\times10^{-11}$ | CODATA 2022, $6.67430\times10^{-11}$ | $-3.0\times10^{-8}$ | CONSTRUCTION; shared input as above |
| $G_{\rm out}(R_p)$ | $6.672996\times10^{-11}$ | CODATA 2022, $6.67430\times10^{-11}$ | $-1.954\times10^{-4}$ | CONSTRUCTION; follows $R_{\rm lock}/R_p$ |

Table 11.3. Comparison of executed values with measured anchors or equivalent forms (tests T1, T2, T5, T6, E3, E4). Agreement of $F_{\rm C}$ with the standard Coulomb coefficient is convergence of two routes to one number; the $G$ rows share the stored $\ell_P$ as input.

## 11.8 Input ledger

| quantity or relation | label | provenance and use |
| --- | --- | --- |
| Isotropic geometry, projected areas, inverse-square exponent | DERIVED | Chapters 9–10; applied in (11.1)–(11.3) |
| $R_{\rm lock}$, $r_e$, $R_{\rm int}$, $V_{\rm int}$ | COMPUTED | Engine seed relations and (11.4)–(11.5) |
| $P_{\rm eff}$ and its three forms | COMPUTED | Engine forward form; stored constants; (11.4)–(11.8) |
| $a_0$, $m_e$, $m_p$, $c$, $\hbar$, $\alpha$ | MEASURED-INPUT | Engine's CODATA 2022 lookup; roles specified by the relevant equations |
| $\ell_P$ | CALIBRATED(1) | Stored Planck length; enters the pressure count and area hierarchy |
| $R_p$ | OBSERVED | Stored proton-boundary comparison value; used only for the alternate hierarchy row |
| $R_{\rm CMB}$ and $T$ | OBSERVED | Stored boundary and spectrum inputs to $N$ and $u_{\rm CMB}$ |
| $G$ | OBSERVED | CODATA 2022 comparison input for the measured hierarchy ratio |
| $k_e e^2$ | unit bridge | Comparison coefficient for $\alpha\hbar c$ |
| $Z$-linear nuclear-electron count | CONSTRUCTION | Engine count rule evaluated in (11.11)–(11.13) |
| Hydrogen balance at $a_0$ | CONSTRUCTION | Equality evaluated using $a_0=\hbar/(\alpha m_ec)$ |
| $H$, $F_{\rm grav}$, $G_{\rm equiv}$ | COMPUTED | Surface conversion from stored $\ell_P$ and interaction geometry |

## 11.9 The next horizon

1. Carry $P_{\rm eff}$ from the forward form (11.4) to a contact-response derivation through the electropause balance and the lock-path premises (K).
2. Derive the handed redirection rule that assigns the interaction its sign and leaves the magnitude law as it stands (P).
3. Obtain the gravity-class receiving pressure directly from the c-boundary and spation contact geometry, as a second response channel beside the surface conversion (K, B).
4. Derive the proton lock boundary and the hydrogen c-boundary from the same contact and seating rules, so that the forward chain closes on its own lengths (P, N).
5. Fix the spation pitch by a route that does not pass through a gravitational measurement; the hierarchy and its output constant then stand as an independent prediction (K, Z).

## 11.10 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch11_universal_interaction -Promote
```

The companion covers the geometry, pressure, force, slope, count, hydrogen and transfer checks, the pressure ladder, the seven-surface table, the hierarchy conversion, dimensions, closed forms and logarithmic sensitivities, and the data of Figures 11.2 and 11.4. The output of record reports **77 checks, all criteria met**; every numeric evaluation in this chapter is a line of that output. Figures 11.2 and 11.4 are drawn by `tools/sb_figs.py` from `figures/data/ch11_fig2.csv` and `ch11_fig4.csv`, Figure 11.1 by `tools/sb_diagram.py`, Figure 11.3 and Impression 11.1 by `figures/impressions_src/ch11_fig3_and_imp1.py`.

## 11.11 Exercises and answers

**Exercise 1.** Derive the factor $\pi/4$ in (11.1) from $q=U/(4\pi)$ and the projected source and target areas.

*Answer.* $q(\pi R_1^2/r^2)(\pi R_2^2)=U\pi R_1^2R_2^2/(4r^2)$.

**Exercise 2.** Reduce (11.4) to (11.6) using the definitions of $R_{\rm lock}$, $r_e$, and $a_0$.

*Answer.* Substitute $R_{\rm lock}=4\hbar/(m_pc)$ and $r_e=\alpha^2a_0$, then $a_0=\hbar/(\alpha m_ec)$. Collecting powers gives $P_{\rm eff}=m_p^2m_e^2c^5/(4\pi\alpha\hbar^3)$. The identity $\alpha\hbar c=m_ec^2r_e$ gives the interaction-volume form.

**Exercise 3.** Show $F_{\rm nuc-e}(Z,r)=Z F_{\rm C}(r)$ and derive $v=Z\alpha c$ at $r=a_0/Z$.

*Answer.* Equation (11.11) gives linear scaling in $Z$. Equation (11.12) sets $\mathrm{Om}_Z=Zr_e$; thus $v^2=c^2Zr_e/(a_0/Z)=c^2Z^2\alpha^2$.

**Exercise 4.** Compute the force change when $R_{\rm lock}$ is replaced by the measured $R_p$ in the squared source-radius factor.

*Answer.* The ratio is $(R_p/R_{\rm lock})^2=1.000390796212$, a relative increase of $3.9080\times10^{-4}$.

**Exercise 5.** Show $f=V_{\rm disp,e}/(3V_{\rm int})$.

*Answer.* Substitute $V_{\rm disp,e}=3m_ec^2/P_{\rm conv}$ and $V_{\rm int}=m_ec^2/P_{\rm eff}$; cancellation gives $P_{\rm eff}/P_{\rm conv}$.

**Exercise 6.** Prove that (11.14) is dimensionless and recover (11.17) as an output form.

*Answer.* Both $R_{\rm lock}r_e$ and $\ell_P^2$ have dimension $L^2$. With $\varpi_b=r_e/H$, substitution into $G_{\rm out}=c^2\varpi_b/m_p$ gives the registered output relation for the lock form.

## 11.12 Results and connections

Chapter 12 develops the inertial response paired with the hydrogen-route acceleration. Chapter 13 carries the circular-speed relation into the movement budget. Chapters 33–36 develop the gravity-class interaction through the c-boundary. This chapter supplies their common geometry, pressure normalization, count rule, and surface-conversion equations.
