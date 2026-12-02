# Chapter 37 — Stellar Structure

*Volume V — Bodies, Fields and Propagation.* Edition of 18 November 2026. $\varpi_b$ is the baryon koppa length, $\varpi_\odot$ the solar source length, and $N_b$ a baryon count. Executable companion: [`examples/ch37_stellar_structure.cpp`](../examples/ch37_stellar_structure.cpp). Output: [`validation/ch37_output.txt`](../validation/ch37_output.txt), 23 checks. The solar luminosity is an input anchor.

## 37.1 Pressure, transfer and luminosity

Convergence pressure is an energy-density scale. For $P_{\rm conv}=2.4608\times10^{48}$ Pa, surface integration $4\pi R_\odot^2P_{\rm conv}$ gives force $1.4967\times10^{67}$ N. Multiplication by $c$ yields a dimensional power scale of $4.4870\times10^{75}$ W, or $1.172\times10^{49}$ times the luminosity anchor $L_\odot=3.828\times10^{26}$ W. A luminosity equation therefore requires an explicit transfer rate, directional engagement and partition between outgoing transport and stored deformation.

A reduced shell ledger writes

$$\frac{dL}{dr}=4\pi r^2(s_{\rm processing}-s_{\rm storage}), \tag{37.1}$$

where both terms have units of power per volume. Composition evolution and pressure support must use a common state. The current calculation supplies no processing law connecting the convergence ledger to $L(r)$; the measured luminosity remains the anchor for dependent accounting.

## 37.2 Source-length hydrostatic structure

With $N_{\rm enc}(r)$ enclosed baryons,

$$g(r)=\frac{c^2\varpi_{\rm enc}(r)}{r^2},\qquad \varpi_{\rm enc}=N_{\rm enc}\varpi_b,\qquad \frac{dP}{dr}=-\rho g. \tag{37.2}$$

The structural coefficient is $G_{\rm eff}=c^2\varpi_b/m_p$. Since $\varpi_b$ uses the stored Planck length, the coefficient carries that length’s inherited measurement provenance. The executed identity is

$$\frac{G_{\rm eff}}{\ell_P^2c^3/\hbar}=\frac{R_{p,\rm lock}}{R_p}=\frac1{C_g}=0.999804659. \tag{37.3}$$

For the Sun, the processed ephemeris source parameter converts to the mass-derived $\varpi_\odot=GM_\odot/c^2=1476.625039$ m. This is distinct from the engine orbital convention $R_\odot/(686.30)^2=1477.046$ m used for the solar-depth and grazing-path calculations in Chapters 3 and 39. Dividing the mass-derived length by $\varpi_b$ gives $N_b=1.189030\times10^{57}$; the corresponding structural mass is $1.988798\times10^{30}$ kg. Both quantities inherit the source-length ledger.

## 37.3 Polytropic reference closure

To expose the stationary structure equations, take a parameterized polytropic equation of state $P=K\rho^{1+1/n}$. With $\rho=\rho_c\theta^n$ and dimensionless radius $\xi=r/a$, the Lane–Emden equation is

$$\theta''+\frac2\xi\theta'+\theta^n=0,\quad a^2=\frac{(n+1)K\rho_c^{1/n-1}}{4\pi G_{\rm eff}},\quad R=\xi_1a,\quad M=4\pi a^3\rho_cw_1, \tag{37.4}$$

where $w_1=-\xi_1^2\theta'(\xi_1)$. The numerical solver reproduces reference pairs $(\xi_1,w_1)$ for $n=0,1,1.5,3$: $(\sqrt6,2\sqrt6)$, $(\pi,\pi)$, $(3.653754,2.714055)$ and $(6.896849,2.018236)$ within the registered tolerances.

For $n=3$ scaled to the stored solar radius and structural mass, mean density is $1.4101\times10^3$ kg/m$^3$, central density $7.6400\times10^4$ kg/m$^3$ and central pressure $1.2451\times10^{16}$ Pa. Hydrostatic identity (37.2) holds at $r/R=0.3,0.6,0.9$ to $2.2\times10^{-16}$ relative. Scaling gives $P_c(2R)/P_c(R)=1/16$ and $P_c(2M)/P_c(M)=4$. These central values belong to the chosen closure; $n$ is a model parameter, not a measured solar interior state.

## 37.4 Reference domain and energy-chain accounting

The reference pressure-domain radius is

$$r_{\rm domain}=\sqrt{\frac{L_\odot}{4\pi F_{\rm CMB}}},\qquad F_{\rm CMB}=\frac{cu_{\rm CMB}}4. \tag{37.5}$$

The independent evaluation is $F_{\rm CMB}=3.1289\times10^{-6}$ W/m$^2$ and $r_{\rm domain}=3.12020\times10^{15}$ m, or 20857.3 AU. The stored three-significant-digit radius differs by $6.5\times10^{-5}$ relative. Equation (37.5) is conditional on $L_\odot$.

Given chain energy 26.7 MeV and two emitted neutrinos per chain, the library definitions give chain rate $8.9485\times10^{37}$ s$^{-1}$, neutrino rate $1.7897\times10^{38}$ s$^{-1}$ and 1-AU flux $6.3638\times10^{14}$ m$^{-2}$s$^{-1}$. These are accounting consequences of $L_\odot$ and chain energy. The measured luminosity is not derived from the core by this calculation.

## 37.5 Input ledger and model contract

Structure state: radial density and pressure under the polytropic closure. Evolution: Lane–Emden ODE with source-length hydrostatic scaling. Ledger: enclosed source length, pressure gradient, central scaling, luminosity-shell terms and emitted chain accounting. Validation: known Lane–Emden solutions, hydrostatic identity and exact mass/radius powers. Sensitivity: central values vary with polytropic index and constitutive law. Domain: stationary spherical closure; no transport or reaction-rate evolution is included.

| Quantity | Provenance |
|---|---|
| $L_\odot$ | MEASURED-INPUT: luminosity anchor |
| Solar source parameter | OBSERVED: processed ephemeris |
| $\varpi_b$, $G_{\rm eff}$ and $N_b$ | COMPUTED from stored lengths; inherited Planck-length calibration |
| Lane–Emden constants | DERIVED known-answer values; numerically checked |
| $n=3$ interior values | COMPUTED under CONSTRUCTION polytropic closure |
| Chain rate and flux | COMPUTED accounting on luminosity anchor |

## 37.6 The next horizon

- **S:** derive the processing and storage terms in (37.1) from one contact-network operator; remove the luminosity anchor.
- **S:** couple composition, transport and perturbation response to the same stellar state; determine stability and evolution.
- **N:** compare independently derived source-length counts against stellar source data; separate inherited length calibration.
- **S:** compare predicted spectra and fluxes with measured outputs by channel and energy; replace anchored chain accounting.

## 37.7 Implementation and verification

Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch37_stellar_structure -Promote`. The executed instrument met all 23 registered checks. The $n=3$ interior row is tagged `[SYNTHETIC]`.

## 37.8 Exercises with answers

1. **What dimension follows from pressure times area?** Force, since Pa·m$^2$ = N.
2. **Evaluate (37.5) in AU.** $3.12020\times10^{15}$ m divided by the astronomical unit gives 20857.3 AU.
3. **How does the source-length acceleration enter hydrostatic balance?** $dP/dr=-\rho c^2\varpi_{\rm enc}/r^2$.
4. **What fixes the polytropic central pressure?** The selected index, equation of state and scaled mass and radius.
5. **Which inputs determine the chain rate in this chapter?** The luminosity anchor and 26.7-MeV chain energy.

## 37.9 Results and connections

The source-length law supplies the radial acceleration coefficient and the polytrope supplies a reference stationary structure. A stellar processing operator must connect that structure to an absolute luminosity and measured channel fluxes. Chapter 38 carries the source environment into galactic scales.
