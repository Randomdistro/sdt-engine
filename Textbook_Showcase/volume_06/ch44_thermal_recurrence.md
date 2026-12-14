# Chapter 44 — Thermal Recurrence

*Volume VI — Sz, Pressure History and Coupled Ratios.* Edition of 18 November 2026. $b$ is the wavelength Wien constant; $a$ is the radiation constant; $x_\lambda,x_\nu$ are wavelength- and frequency-peak roots; $T_W=b/\lambda_{\rm peak}$; $T_u=(u/a)^{1/4}$; $T_n$ is the photon-number reading; $n$ is octave index. Executable companion: [`examples/ch44_thermal_recurrence.cpp`](../examples/ch44_thermal_recurrence.cpp). Output: [`validation/ch44_output.txt`](../validation/ch44_output.txt), 34 checks.

## 44.1 Three readings of a reference spectrum

For Planck spectral energy density $u_\nu=(8\pi h/c^3)\nu^3/(e^{h\nu/k_BT}-1)$, total energy and photon number give three readings:

$$T_W=\frac b{\lambda_{\rm peak}},\qquad T_u=\left(\frac ua\right)^{1/4},\qquad T_n=\frac{\hbar c}{k_B}\left(\frac{\pi^2n}{2\zeta(3)}\right)^{1/3}. \tag{44.1}$$

The dimensionless integrals are $\int_0^\infty x^3/(e^x-1)dx=\pi^4/15$ and $\int_0^\infty x^2/(e^x-1)dx=2\zeta(3)$. Peak roots are $x_\lambda=4.965114231744$ and $x_\nu=2.821439372122$, giving $b=hc/(k_Bx_\lambda)=2.897771955\times10^{-3}$ m K and $a=\pi^2k_B^4/(15\hbar^3c^3)=7.565733250\times10^{-16}$ J m$^{-3}$K$^{-4}$.

The engine computes both from the SI constants (`cosmology::wien_b`, `measured::a_rad`) and agrees with these values to $2\times10^{-16}$ and $1\times10^{-15}$ relative (test T1). An energy reading would inherit one quarter of any relative error in $a$, because $T_u\propto a^{-1/4}$; with the computed constant the reading of 2.7255 K returns 2.7255 K to $10^{-13}$.

For single Planck spectra at 2.7255 K and 3000 K, the three readings agree with the reference temperature to $10^{-8}$ or better. Wavelength and frequency maxima differ because spectral densities transform with a Jacobian:

$$\frac{\lambda_{\rm peak}\nu_{\rm peak}}c=\frac{x_\nu}{x_\lambda}=0.568252661. \tag{44.2}$$

Using the frequency peak as $\lambda=c/\nu_{\rm peak}$ and applying $b/\lambda$ therefore returns 0.568253 times the same spectrum’s temperature.

## 44.2 Spectral mixtures and shape

For two equal-energy Planck components at $T_1=2.7255$ K and $T_2=2T_1$, the component energies are each $4.174801\times10^{-14}$ J/m$^3$. The readings are $T_W=4.4938$ K, $T_u=3.2412$ K and $T_n=3.1199$ K, a spread of 1.374 K. The best single-Planck fit over temperature and amplitude gives $T=3.8544$ K with relative $L^2$ discrepancy 0.1623. The energy reading matches total integrated energy by definition; the fit discrepancy measures spectral-shape difference. For components only 1% apart, best-fit discrepancy falls to $3.47\times10^{-5}$.

## 44.3 Octaves

For $\lambda(n)=D2^{-n}$,

$$T_W(n)=\frac bD2^n,\qquad u(n+1)/u(n)=16,\qquad T_W(n+1)/T_W(n)=2. \tag{44.3}$$

Calibrating $D=760\,\mathrm{nm}\cdot2^{44}=1.3370\times10^7$ m places 760 nm at octave 44, with $T_W(44)=3812.86$ K. The CMB Wien peak for FIRAS $T_{\rm CMB}=2.7255$ K is 1.063207 mm: 10.4501 octaves above 760 nm and 10.0907 octaves above 975 nm. Earth diameter $1.2742\times10^7$ m gives $\log_2(D_{\rm Earth}/760\,\mathrm{nm})=43.9306$, or 0.0694 octave below 44 (length factor 0.9530). Octave ratios are algebraic; the reference origin 44 is calibrated.

## 44.4 Engine temperature map and ledger

The engine map $T(z)=T_{\rm CMB}(1+z)$ and inverse satisfy $z(T(1100))=1100$ and $T(1100)=3000.7755$ K. The stored Wien constant gives peak wavelength $965.750$ nm; the computed native constant gives 965.674 nm.

| Quantity | Provenance |
|---|---|
| $h,\hbar,c,k_B$ | MEASURED-INPUT: SI unit bridges |
| $T_{\rm CMB}=2.7255$ K | OBSERVED: FIRAS |
| $a,b$ and peak roots | DERIVED / COMPUTED from calibrated Planck reference form |
| Stored $a_{\rm rad}$ and Wien value | MEASURED-INPUT: rounded engine constants |
| 760-nm octave origin | CALIBRATED(1): integer 44 |
| Two-component mixture and 3000-K fixture | CONSTRUCTION: SYNTHETIC |

## 44.5 The next horizon

State: spectral energy density $u_\nu$ and derived moments $u,n$. Rule: calibrated Planck reference spectrum and spectral-variable peak definitions. Solver: log-frequency quadrature, peak-root calculation and least-squares single-Planck fit. Ledger: integrated energy, photon number, three temperature readings, fit discrepancy and octave ratios. Domain: reference spectrum; medium-dependent mode populations and thermometer transfer require an operator.

- **A:** derive mode populations and $T(S)$ from the contact mechanism; remove the calibrated spectral-form assumption.
- **P:** derive a thermalization and redistribution kernel for mixed radiation histories; predict shape as well as energy.
- **Z:** derive the medium-state dependence of $a$ and identify the octave origin from an independent physical reference.
- **A:** model thermometer coupling and relaxation; relate spectral readings to material equilibrium.

## 44.6 Implementation and verification

Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch44_thermal_recurrence -Promote`. The executed instrument met all 34 registered checks. The 3000-K spectrum and two-component mixture print `[SYNTHETIC]`.

## 44.7 Exercises with answers

1. **Why does $T_W=T$ for the wavelength Planck peak?** $\lambda_{\rm peak}=hc/(k_BTx_\lambda)=b/T$.
2. **Why does the frequency peak give a different reading?** The two spectral densities have different maxima after the frequency-to-wavelength Jacobian.
3. **What is the CMB-to-760-nm octave separation?** 10.4501.
4. **Why does the energy reading inherit one quarter of $a$’s relative error?** $T_u=(u/a)^{1/4}$.
5. **Why does energy matching leave a mixture shape discrepancy?** Integrated energy fixes one moment; the single Planck curve must also match the full frequency dependence.

## 44.8 Results and connections

The chapter separates spectral convention, integrated moments, mixture shape and octave calibration. Chapter 45 follows the pressure-origin interpretation of redshift and its path-dependent alternatives.
