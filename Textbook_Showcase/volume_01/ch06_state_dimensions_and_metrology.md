# Chapter 6 — State Dimensions and Metrology

*Volume I — Ontology, Geometry and Admissible States.*
Edition of 18 November 2026. Notation: $\mathrm{Om}=R/k^2$, $k=c/v$ as in the production default of `NOTATION_LEDGER.md`. Executable companion: `examples/ch06_state_dimensions_and_metrology.cpp`; output of record: `validation/ch06_output.txt` (51 checks, all met); classification of the engine's measured constants in `sources/MEASURED_CLASSIFICATION.md`.

## 6.1 The physical question and the results

A reported number has a role, a unit, a reference state and a measurement chain. A speed depends on a length standard, a counting standard and the frame in which it is read. A temperature depends on the spectral variable and on whether the thing measured is a distribution or a single quantum. This chapter sets down which dimensions the book uses, how many independent dimensionless numbers the engine's seed constants leave, which stored constants are inputs, which are unit bridges and which are outputs, and how the mechanical, spectral and thermal chains connect.

**Results of this chapter.**

1. The book uses four base dimensions (mass, length, the count of a declared oscillator, temperature) and three unit bridges (the second, the kelvin, the elementary unit $e$). A product of quantities is independent of the choice of units exactly when $Dw=0$ (6.1), and the number of independent dimensionless products is $n-\operatorname{rank}D$. All 32 relations of Chapters 1–9 and the seed relations tested are dimensionally homogeneous.
2. The engine's seed leaves few independent dimensionless numbers, computed in exact rational arithmetic: one for $\{\ell_P,c,\hbar,k_B,T_{\rm CMB}\}$, namely $\theta=\ell_Pk_BT_{\rm CMB}/(\hbar c)=1.923723\times10^{-32}$; two when $R_{\rm CMB}$ is added, $\theta$ and $N=5.894491\times10^{61}$; two for the mass seat, $m_p/m_e=1836.152673$ and $\ell_Pm_ec/\hbar=4.185462\times10^{-23}$; six for the full measured set (Table 6.1).
3. The stored constants form one consistent edition: five redundancies hold to about $10^{-11}$ (Table 6.2), and the radiation constant, computed from $k_B$, $h$ and $c$, reproduces the Planck integral to $2\times10^{-15}$.
4. The thermal chain closes: $u_{\rm CMB}=a_{\rm rad}T^4=4.174801\times10^{-14}$ J m$^{-3}$ equals the Planck energy density; the three spectral conventions at $T_{\rm CMB}$ give characteristic wavelengths $1.063207$ mm, $1.346433$ mm and $1.871012$ mm (Table 6.3); and the CMB photon number density is $410.727$ cm$^{-3}$ with mean photon energy $2.701178\,k_BT$.
5. Every one of the 47 entries of the engine's `measured` namespace has a stated role, and the classification table equals the namespace (47 and 47).

![Impression 6.1: a solid receiver in an isotropic push, with three rings marking the three conventions for the peak of one spectrum](../figures/ch06_imp1.svg)

*Impression 6.1. Artist's impression: schematic, not to scale, not data. A receiver in a push that arrives equally from every direction. The three dashed rings stand for the three conventions of Table 6.3, which name three different peak wavelengths for the same bath; their spacing is schematic.*

![Figure 6.1: flowchart from units to the measured namespace](../figures/ch06_fig1.svg)

*Figure 6.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

## 6.2 Dimensions and the count of independent numbers

The base dimensions are mass M, length L, count T of a declared oscillator, and temperature K. The SI second is a unit bridge from the count of the caesium oscillator to the count of any other, and the kelvin is a unit bridge from a temperature to an energy through $k_B$. No dimension for electric quantities is introduced: the elementary unit $e$ is a unit bridge, and $k_ee^2$ enters the framework only through the Coulomb identity $k_ee^2=\alpha\hbar c$.

Let $Q_1\ldots Q_n$ be positive quantities and $Q_{i0}$ reference values, and write $x_i=\ln(Q_i/Q_{i0})$. Let $D$ be the $4\times n$ matrix whose column $i$ holds the exponents of $\mathrm{M},\mathrm L,\mathrm T,\mathrm K$ in $Q_i$. A change of units multiplies each $Q_i$ by a product of unit factors $u_j^{D_{ji}}$, so $x$ moves by $D^{\!\top}\ln u$, a vector in the row space of $D$. A product $\prod_iQ_i^{w_i}$ is unaffected by a change of units exactly when

$$D\,w=0, \tag{6.1}$$

because then $w^{\!\top}D^{\!\top}\ln u=(Dw)^{\!\top}\ln u=0$ for every choice of units. The independent dimensionless products are the null space of $D$, and their number is $n-\operatorname{rank}D$ (the Buckingham count). A pure change of units cannot alter such a product. A physical change of state can.

**Worked case.** For $S_1=\{\ell_P,c,\hbar,k_B,T_{\rm CMB}\}$ the matrix is

$$D=\begin{pmatrix}0&0&1&1&0\\1&1&2&2&0\\0&-1&-1&-2&0\\0&0&0&-1&1\end{pmatrix}\quad\begin{matrix}\mathrm M\\\mathrm L\\\mathrm T\\\mathrm K\end{matrix}$$

with columns in the order $\ell_P,c,\hbar,k_B,T$. The rows give $w_\hbar+w_{k}=0$ (M), $w_\ell+w_c+2(w_\hbar+w_k)=0$ so that $w_\ell=-w_c$ (L), $-w_c-w_\hbar-2w_k=0$ so that $w_c=w_\hbar$ (T) and $w_T=w_k$ (K). The null space is spanned by $(1,-1,-1,1,1)$, whose product is $\theta=\ell_Pk_BT/(\hbar c)$; the rank is 4 and the Buckingham count is $5-4=1$.

**Relations of the book are homogeneous.** The instrument checked 32 relations of Chapters 1–9 and the engine's seed relations (for example $mc^2=P_{\rm conv}V_{\rm disp}/3$, $V_{\rm disp}=3m\ell_P^3c^2/\Phi$, $\Gamma=2\pi c_{\rm b}\mathrm{Om}$, $F=(\pi/4)UR_1^2R_2^2/r^2$, $P_{\rm eff}=4\alpha\hbar c/(\pi R_p^2r_e^2)$ and $a_{\rm rad}=8\pi^5k_B^4/(15h^3c^3)$). All have equal dimensions on both sides. The checker was validated first on force, pressure and the half-unit exponent of a square root (V2), and its sensitivity was confirmed on three dimensionally inconsistent relations ($F=PR$, $E=mc$, $P_{\rm conv}=\Phi/\ell_P$), which it flagged (test T1).

**The seed has few free numbers.** The exact rational rank and null space of $D$ for four sets of seed constants gave Table 6.1 (test T2; the routine was validated on matrices of known rank and null space, V0r).

| set | quantities | rank | independent dimensionless numbers | values |
| --- | --- | --- | --- | --- |
| $S_1$ | $\ell_P,\ c,\ \hbar,\ k_B,\ T_{\rm CMB}$ | 4 | 1 | $\theta=\ell_Pk_BT_{\rm CMB}/(\hbar c)=1.923723\times10^{-32}$ |
| $S_2$ | $S_1$ and $R_{\rm CMB}$ | 4 | 2 | $\theta$; $N=R_{\rm CMB}/\ell_P=5.894491\times10^{61}$ |
| $S_3$ | $c,\ \hbar,\ m_e,\ \ell_P,\ m_p$ | 3 | 2 | $m_p/m_e=1836.152673$; $\ell_Pm_ec/\hbar=4.185462\times10^{-23}$ |
| $S_4$ | $S_2\cup\{m_e,m_p,a_0,R_p\}$ | 4 | 6 | $\theta$; $\ell_Pm_ec/\hbar$; $\ell_Pm_pc/\hbar=7.685148\times10^{-20}$; $N$; $a_0/\ell_P=3.274095\times10^{24}$; $R_p/\ell_P=5.205862\times10^{19}$ |

Table 6.1. Dimension matrices of seed constants, executed. $m_p/m_e$ agrees with the CODATA 2022 value $1836.152673426$ to $2.4\times10^{-12}$.

![Figure 6.2: independent dimensionless numbers of the four seed sets](../figures/ch06_fig2.svg)

*Figure 6.2. The number of independent dimensionless numbers, $n-\operatorname{rank}D$ of (6.1), for the four seed sets of Table 6.1 (exact rational ranks, test T2): 1, 2, 2 and 6. Each set is labelled with its number of quantities and the rank of its dimension matrix.*

The fine-structure constant $\alpha$ is dimensionless already and adds one more number to each set. Table 6.1 states what dimensional analysis alone allows. With the five constants of $S_1$, the state of the medium and its present boundary temperature fix one number, $\theta$, the ratio of thermal energy $k_BT_{\rm CMB}$ to energy $\hbar c/\ell_P$. The sources collapse $\hbar$, $m_e$ and $m_p$ to one mass and action seat (derivelist items 2, 5, 6), so $m_p/m_e$ is a relation within the seat and not a separate input (Chapters 18 and 56).

## 6.3 Matched operational definitions

A ratio such as $k=c/v$ is meaningful only when numerator and denominator have compatible roles. A far-frame numerator divided by a local circulation speed is a mixed comparison unless an explicit transformation connects them. The six speed roles of Chapter 3 (Table 3.0) are kept separate in every ratio, and an observable is written as a dimensionless count or ratio: counts per light-crossing, a speed over $c$, a rate over a rate.

## 6.4 Three chains

![Figure 6.3: the mechanical, spectral and thermal chains, with the unit bridge of each and the measured namespace where they meet](../figures/ch06_fig3.svg)

*Figure 6.3. Diagram of the three chains of this section. Each chain reaches the stored constants through a unit bridge: the kilogram through the exact $h$, the electron-volt through $e$, the kelvin through $k_B$. The three meet in one edition of the constants of the measured namespace.*

**Mechanical.** Lengths enter from atomic spectroscopy ($a_0$), from IAU definitions (the astronomical unit, the solar radius) and from the stored $\ell_P$. Speeds of bound motion are kinematic. Mass is an output of Law IV (the exclusion volume, Chapter 12). The kilogram is a unit bridge fixed by the exact value of $h$ with the metre and the second. The measured masses $m_e$ and $m_p$ are the mass seat, and the nuclear masses are measured anchors.

**Spectral.** Wavelength, frequency and energy are tied by the unit bridges $\lambda=c/\nu$, $E=h\nu$ and, for electron-volts, by $e$. The hydrogen ladder measured as a frequency and as a wavenumber returns one relay speed; the derivelist treats that spectroscopic route as primary and draws the line at $c$ as a unit bridge. The redundancies among the stored constants are checks of the stored numbers (test T3):

| relation | stored values compared | relative difference |
| --- | --- | --- |
| $h=2\pi\hbar$ | `h`, `hbar` | $3.9\times10^{-16}$ |
| $r_e=\alpha\hbar/(m_ec)$ | `r_e` ($=\alpha^2a_0$), `alpha`, `hbar`, `m_e` | $5.2\times10^{-12}$ |
| $R_\infty=\alpha^2m_ec/(2h)$ | `R_inf` | $1.1\times10^{-11}$ |
| $\mathrm{Ry_{eV}}=hcR_\infty/e$ | `Ry_eV`, `R_inf`, `eV_to_J` | $3.8\times10^{-14}$ |
| $k_ee^2=\alpha\hbar c$ | `k_e_e2_codata`, `k_e_e2` | $7.8\times10^{-12}$ |
| $a_{\rm rad}=8\pi^5k_B^4/(15h^3c^3)$ | `a_rad` (computed from `k_B`, `h`, `c`) | $3.9\times10^{-16}$ |

Table 6.2. Redundancies of the stored constants, executed.

The first five agree to about $10^{-11}$, which is the signature of a single edition of the constants. The last agrees to rounding: the engine computes $a_{\rm rad}=7.565733\times10^{-16}$ J m$^{-3}$ K$^{-4}$ from the exact SI constants, so the radiation energy density, the content $\varepsilon$, the throughput $\Phi$ and $P_{\rm conv}$ carry full precision (Chapter 4).

**Thermal.** $T_{\rm CMB}=2.7255$ K is a measured mechanical boundary state, the present convergence state, and not a fitted parameter. The energy density $u_{\rm CMB}=a_{\rm rad}T^4=4.174801\times10^{-14}$ J m$^{-3}$ equals the Planck energy density

$$u=\frac{8\pi(k_BT)^4}{(hc)^3}\int_0^\infty\frac{x^3\,dx}{e^x-1}=\frac{8\pi^5(k_BT)^4}{15\,h^3c^3}, \tag{6.2}$$

obtained by quadrature of $\int_0^\infty x^3/(e^x-1)\,dx=\pi^4/15$ (validated to $2\times10^{-15}$, V3), to $2\times10^{-15}$ (T4). Three pressure-like quantities are kept distinct: the radiation pressure $u/3=1.391600\times10^{-14}$ Pa, the engine's convergence pressure $P_{\rm conv}=Nu=2.460833\times10^{48}$ Pa, and the resistance pressure $P_{\rm conv}/3$.

*Planck-spectrum comparison.* The measured blackbody spectrum is represented by the Planck form for this comparison. Integrating that spectral form gives a photon number density and mean photon energy through $\int_0^\infty x^2/(e^x-1)\,dx=2\zeta(3)=2.404113806319$ (quadrature, $2.6\times10^{-15}$, E2). These integrals compare the engine's thermal quantities with the measured spectrum; the spectral occupancy form is not used as a microscopic causal mechanism:

$$n_\gamma=\frac{2\zeta(3)}{\pi^2}\Big(\frac{k_BT}{\hbar c}\Big)^3,\qquad \langle E\rangle=\frac{u}{n_\gamma}=\frac{\pi^4}{30\,\zeta(3)}\,k_BT=2.701178\,k_BT. \tag{6.3}$$

At $T_{\rm CMB}$ the two routes to $n_\gamma$ (the closed form and $(8\pi/(hc)^3)(k_BT)^3$ times the quadrature) agree to $3.6\times10^{-15}$ and give $n_\gamma=4.107268\times10^{8}$ m$^{-3}=410.727$ cm$^{-3}$; with $k_BT=2.348654\times10^{-4}$ eV the mean photon energy is $1.016442\times10^{-22}$ J $=6.344133\times10^{-4}$ eV, and $\langle E\rangle/k_BT$ equals $\pi^4/(30\zeta(3))$ to $4.9\times10^{-16}$ (E3).

*Spectral conventions.* A temperature read from a spectrum depends on the spectral variable. The distribution $x^n/(e^x-1)$, with $n=3$ per unit frequency, $n=5$ per unit wavelength and $n=4$ per unit logarithmic interval (the same point for frequency and wavelength, since $d\nu/\nu=-d\lambda/\lambda$), has its maximum where $\frac{d}{dx}\frac{x^n}{e^x-1}=0$, that is where

$$(n-x)\,e^x=n. \tag{6.4}$$

The roots are $x_3=2.821439$, $x_4=3.920690$ and $x_5=4.965114$, in $x=h\nu/(k_BT)$ for $n=3$ and in $x=hc/(\lambda k_BT)$ for $n=5$ (validated roots, V1, E1; the maximisers found independently by golden-section search agree to $7\times10^{-9}$, T4, and $8.9\times10^{-9}$, E1).

| convention | $n$ | $x$ | characteristic wavelength at $T_{\rm CMB}$ | frequency |
| --- | --- | --- | --- | --- |
| per unit wavelength | 5 | 4.965114 | $\lambda_5=b/T=1.063207$ mm | |
| per logarithmic interval | 4 | 3.920690 | $\lambda_4=hc/(x_4k_BT)=1.346433$ mm | $2.226568\times10^{11}$ per SI second |
| per unit frequency | 3 | 2.821439 | $c/\nu_3=1.871012$ mm | $1.602301\times10^{11}$ per SI second |

Table 6.3. The three spectral conventions at $T=2.7255$ K, with $b=hc/(x_5k_B)=2.897771955\times10^{-3}$ m K (V3; frequencies are a unit bridge).

![Figure 6.4: the shapes x^n/(e^x-1) for n = 3, 4, 5 scaled to their maxima](../figures/ch06_fig4.svg)

*Figure 6.4. The shapes $x^n/(e^x-1)$ for $n=3,4,5$ scaled to their maxima (240 points, $x=0.05,\dots,12$). The maxima lie at the roots of (6.4), $x_3=2.821439$, $x_4=3.920690$ and $x_5=4.965114$, which the plot reproduces. One spectrum names three different peaks according to the spectral variable (Table 6.3).*

The wavelengths are in the fixed ratios $\lambda_4/\lambda_5=x_5/x_4=1.266388$ and $c/(\nu_3\lambda_5)=x_5/x_3=1.759781$ (T4, E1, to $10^{-16}$). The conversion $T_W=b/\lambda_{\rm peak}$ therefore names a convention, and a frequency maximum gives a different peak location for the same spectrum. A single energetic quantum does not define a bath temperature; a temperature fitted to a spectrum, one inferred from material populations and a branch-calibrated wavelength temperature are three records. The reference-calibrated radiation pressure $a_{\rm rad,ref}T_W^4/3$ is a conversion; if the radiation constant of a changing medium evolves, $a_{\rm rad}(p)$ remains visible in the expression (Chapter 44).

## 6.5 What the engine's measured namespace contains

The `measured` namespace holds 47 identifiers. Membership confers no derivational status; each entry's role is the engine's own statement and is recorded in `sources/MEASURED_CLASSIFICATION.md`, whose identifiers the instrument compared with the namespace (T5: the two sets are equal, 47 and 47).

| role | entries | count |
| --- | --- | --- |
| unit bridge | `c`, `h`, `k_B`, `e_charge`, `eV_to_J`, `MeV_to_J` | 6 |
| mass and action seat | `hbar`, `m_e`, `m_p` | 3 |
| geometric closure with a stored number | `l_P` | 1 |
| spectroscopic derivation | `alpha` | 1 |
| measured mechanical boundary | `T_CMB` | 1 |
| measured anchor | `a_0`, `R_p`, `m_n`, `m_d`, `m_t`, `m_He3`, `z_release`, `R_pun`, `AU`, `R_He`, `mu_P`, `mu_N`, `mu_D`, `mu_T`, `mu_He3`, `mu_alpha`, `Q_deuteron_fm2`, `B_alpha` | 18 |
| comparison datum | `R_inf`, `Ry_eV`, `a_rad` | 3 |
| derived inside the header | `alpha_inv`, `r_e`, `lambda_C_e`, `lambda_C_p`, `t_P`, `l_P3`, `T_release`, `k_e`, `B_deuteron`, `B_triton`, `B_helion` | 11 |
| retained legacy value | `T_rec`, `z_rec` | 2 |
| external input conditioning a law | `R_CMB` | 1 |

Table 6.4. Roles of the 47 entries of `measured`. Where the table names an identifier it quotes the engine; the unit bridge $e$ is the entry `e_charge`.

The acyclic basis the derivelist records is: $\ell_P$ (geometric closure), one mass seat $\{\hbar\equiv m_e\equiv m_p\}$, $\alpha$ (spectroscopic derivation), $a_0$ (measured), $T_{\rm CMB}$ (measured boundary state) and the unit bridges $c$, $k_B$, $e$; $R_p$ and $m_p$ are one fact, with a shared 0.02% discrepancy. Several entries carry a statement of status that this book repeats at each use:

* **`l_P`.** The relation $\ell_P=\sqrt{\mathrm{Om}_b\,\bar\lambda_p}$ (baryon koppa length and proton wake length $\bar\lambda_p=R_p/4$; Chapter 18) is geometric, and the stored number is the CODATA Planck length, whose definition carries $G$ numerically. The stored value carries label CALIBRATED(1) (`laws.hpp:111–119`). No symbol $G$ appears, and the number enters $N$, $P_{\rm conv}$ and the cell volume.
* **`R_CMB`.** Distance to the Clearing, from $H_0$ and a reference epoch. It conditions the Law I chain: the magnitudes of $N$, $\Phi$ and $P_{\rm conv}$ inherit it.
* **`T_rec`, `z_rec`.** Round values (3000 K, 1100) retained at their old values so that downstream tools do not change; the native pair is `z_release` $=1089$ (observed in the FIRAS frame) and `T_release` $=T_{\rm CMB}(1+z_{\rm release})=2970.8$ K, computed.
* **`mu_*`.** Magnetic moments in nuclear magnetons are recast to a native ratio before use (Chapter 24).

## 6.6 Uncertainty and traceability

For $y=f(q)$, first-order propagation gives $C_y=J\,C_q\,J^{\!\top}$, with the off-diagonal terms of correlated inputs kept. For a ratio $y=q_1/q_2$ the relative variance is $\sigma_y^2/y^2=\sigma_1^2/q_1^2+\sigma_2^2/q_2^2-2\rho\,\sigma_1\sigma_2/(q_1q_2)$, so when two displayed quantities come from one reading ($\rho\to1$) the ratio can have a far smaller uncertainty than either. Independent corroboration needs an independent measurement chain and not another arrangement of the same input. Every quantity in this book therefore carries a role, a reference state, dimensions, a covariance source and a chain: the roles of Table 6.4 are the first of these, and the full ledger with covariances is assembled in Chapter 62.

## 6.7 Input ledger

| quantity | role | label |
| --- | --- | --- |
| dimensions, ranks, null spaces, $\theta$, $N$ | Section 6.2 | DERIVED (exact rational); values COMPUTED from MEASURED-INPUT |
| redundancies of Table 6.2 | checks of stored numbers | COMPUTED |
| $u_{\rm CMB}$, Table 6.3, $n_\gamma$, $\langle E\rangle$ | thermal chain, Section 6.4 | COMPUTED from MEASURED-INPUT ($T_{\rm CMB}$, constants) |
| roots $x_3,x_4,x_5$, (6.2)–(6.4) | spectral conventions | DERIVED (exact forms); COMPUTED (roots) |
| roles of Table 6.4 | engine statements and derivelist | the engine's own labels, quoted |
| stored $\ell_P$ | cell edge | CALIBRATED(1) as a stored number (`laws.hpp:111–119`) |

## 6.8 The next horizon

* **The stored $\ell_P$.** Derive the number from the c-boundary per baryon and the proton wake without the Planck-length definition (FLM06), so that $N$, $P_{\rm conv}$ and the cell volume leave the CALIBRATED(1) tier.
* **The Clearing distance.** Obtain $R_{\rm CMB}$ from the Law I chain without the $H_0$ input (CONDENSA §7); the magnitudes of $N$, $\Phi$ and $P_{\rm conv}$ would then rest on the derivation.
* **The nuclear moments (Chapter 24).** Express the moments of `mu_*` as native ratios of the frozen nuclear geometry.
* **The one number of the seed.** Decide whether $\theta=1.9237\times10^{-32}$ is an input, an output of the cosmology, or related to $N$; the instrument shows it to be one of the two independent numbers of $S_2$.

## 6.9 Implementation and verification

```
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch06_state_dimensions_and_metrology -Promote
```

The instrument carries V0, V0r and V1–V3 (instrument validation on known answers: helpers, rational helpers, the Wien roots, the dimension algebra, the Planck integral and Wien constant), T1–T5 (the homogeneity of the relations, the dimension matrices, the redundancies, the thermal chain, the coverage of the classification) and E1–E3 (the logarithmic-interval peak, the photon-number integral, the photon number and mean energy). All 51 checks are met (`validation/ch06_output.txt`).

## 6.10 Exercises and answers

**Exercise 1.** Find the dimensionless product of $c$, $\hbar$, $\ell_P$ and $m_e$.

*Answer.* $\ell_Pm_ec/\hbar$: the dimension of $m_ec/\hbar$ is $\mathrm L^{-1}$, so multiplying by $\ell_P$ is dimensionless. Value $4.185462\times10^{-23}$, the ratio of $\ell_P$ to the reduced Compton wavelength.

**Exercise 2.** Show that $S_1$ has exactly one independent dimensionless number.

*Answer.* Five quantities, rank 4 (M, L, T and K are all used and independent), so $5-4=1$. Solving $Dw=0$ for $(\ell_P,c,\hbar,k_B,T)$ gives $w\propto(1,-1,-1,1,1)$ (Section 6.2).

**Exercise 3.** Show that the factor between the two peak wavelengths of a Planck spectrum is $x_\lambda/x_\nu$.

*Answer.* $\lambda_{\rm peak}=hc/(x_\lambda k_BT)$ and $c/\nu_{\rm peak}=hc/(x_\nu k_BT)$, so $c/(\nu_{\rm peak}\lambda_{\rm peak})=x_\lambda/x_\nu=4.965114/2.821439=1.759781$.

**Exercise 4.** Derive (6.4) and show that the peak per logarithmic interval is the same for frequency and wavelength.

*Answer.* $\frac{d}{dx}\frac{x^n}{e^x-1}=\frac{x^{n-1}\,[\,n(e^x-1)-xe^x\,]}{(e^x-1)^2}$ vanishes where $(n-x)e^x=n$. A logarithmic interval has $d\ln\nu=-d\ln\lambda$, so the energy per logarithmic interval is the same function in either variable and its maximum, $n=4$, $x_4=3.920690$, is one point of the spectrum.

**Exercise 5.** Why does one 160-GHz quantum not define a temperature of 2.73 K?

*Answer.* A temperature is a property of a distribution of quanta. One quantum has one energy; reading $T=h\nu/(x_\nu k_B)$ from it presumes a Planck distribution and a chosen spectral variable.

**Exercise 6.** A claimed relation reads $F=P_{\rm conv}R_p$. Show that the relation is dimensionally inconsistent.

*Answer.* $P_{\rm conv}$ is $\mathrm{M\,L^{-1}T^{-2}}$ and $R_p$ is $\mathrm L$, so the product is $\mathrm{M\,T^{-2}}$, not the $\mathrm{M\,L\,T^{-2}}$ of a force; the area $R_p^2$ is required.

**Exercise 7.** Evaluate the photon number density of a Planck distribution at $T=2.7255$ K.

*Answer.* $k_BT/(\hbar c)=1.1902\times10^3$ m$^{-1}$, whose cube is $1.686\times10^9$ m$^{-3}$; times $2\zeta(3)/\pi^2=0.24359$ gives $n_\gamma=4.107\times10^8$ m$^{-3}$, or $410.7$ cm$^{-3}$ (Section 6.4).

**Exercise 8.** Two ratios $y_1=q_1/q_3$ and $y_2=q_2/q_3$ share the reading $q_3$. Show that an uncorrelated treatment overstates the uncertainty of $y_1/y_2$.

*Answer.* $y_1/y_2=q_1/q_2$ does not contain $q_3$, so its relative variance is $\sigma_1^2/q_1^2+\sigma_2^2/q_2^2$. Treating $y_1$ and $y_2$ as independent adds $\sigma_3^2/q_3^2$ twice, an excess of $2\sigma_3^2/q_3^2$; the shared reading cancels in the correlated treatment.

## 6.11 Results and connections

Established in this chapter: the dimensions of the book; the criterion (6.1) for a unit-independent product and the Buckingham count for the engine's seed, with four sets worked out exactly; the homogeneity of the relations of Chapters 1–9; the single-edition consistency of the stored constants to $10^{-11}$; the thermal chain with the three peak conventions, the photon number density and the mean photon energy; and the roles of all 47 entries of the measured namespace.

Chapter 7 uses the dimensionless winding numbers. Chapter 12 reads the exclusion volume as the output that the mass seat measures. Chapter 44 returns to the thermal chain, and Chapter 62 assembles the covariance ledger.
