# Chapter 28 — Emission, Absorption and Linewidth

*Volume IV — Atomic Recurrence, Spectra and Material Organisation.*  
Edition of 18 November 2026. $\Gamma$ is the power-line FWHM in angular-frequency units; $A(t)$ is a causal response amplitude.  
Executable companion: [`examples/ch28_emission_absorption_and_linewidth.cpp`](../examples/ch28_emission_absorption_and_linewidth.cpp). Output of record: [`validation/ch28_output.txt`](../validation/ch28_output.txt), 24 checks.

## 28.1 Causal response and line width

An event ledger separates stored-energy change, emitted energy, recoil and medium reorganisation:

$$E_i-E_f=E_{\rm out}+T_{\rm recoil}+E_{\rm medium}. \tag{28.1}$$

A linear causal response vanishes before excitation. For the SYNTHETIC exponential kernel

$$A(t)=\theta(t)e^{-\Gamma t/2}e^{-i\omega_0t}, \tag{28.2}$$

the Fourier response is

$$\hat A(\omega)=\frac1{\Gamma/2-i(\omega-\omega_0)},\qquad
|\hat A|^2=\frac1{(\Gamma/2)^2+(\omega-\omega_0)^2}. \tag{28.3}$$

At half maximum, $|\omega-\omega_0|=\Gamma/2$, so full width is $\Gamma$. Numerical integration over $0\le t\le60$ at $\Gamma=1$ reproduces (28.3) with worst absolute error $1.92\times10^{-13}$; bisection returns half-width $0.5$.

The model contract is state $A(t)$, exponential damping rate $\Gamma/2$, and a declared frequency $\omega_0$. Its width result is exact for this kernel. A physical atomic line requires the response poles and damping to be calculated from the transition operator and outgoing modes.

## 28.2 Independent broadening profiles

Convolution represents independent broadening processes in the chosen measured variable. For Lorentzian profiles, Fourier transforms are exponentials, so widths add:

$$\Gamma_{\rm conv}=\Gamma_1+\Gamma_2. \tag{28.4}$$

For Gaussian profiles, variances add:

$$\sigma_{\rm conv}^2=\sigma_1^2+\sigma_2^2. \tag{28.5}$$

The SYNTHETIC Lorentzian test uses widths 1 and 2 and obtains the width-3 profile at $x=0,1,3$ with worst relative error $1.25\times10^{-11}$. Gaussian standard deviations 1 and 2 reproduce $\sqrt5$ with error $2.44\times10^{-15}$. Intrinsic $\sigma=1$ observed through detector $\sigma_d=0.5$ gives $\sigma_{\rm obs}=\sqrt{1.25}=1.118034$.

A Lorentzian convolved with a Gaussian gives a Voigt profile. For Lorentzian FWHM $\Gamma=1$ and Gaussian FWHM $f_G=1$, numerical FWHM is $1.63760$. The approximation

$$f_V\approx0.5346\Gamma+\sqrt{0.2166\Gamma^2+f_G^2} \tag{28.6}$$

also gives $1.63760$, with relative difference $3.42\times10^{-7}$. Detector response belongs in the forward model before intrinsic width is inferred. Correlated broadening mechanisms require a joint distribution rather than an independent convolution.

## 28.3 Route geometry and harmonic content

The SYNTHETIC central-route reference model evolves $\mathbf r=(x,y)$ and velocity under the inverse-square acceleration

$$\ddot{\mathbf r}=-\frac{\mathbf r}{r^3},\qquad \mu=1. \tag{28.7}$$

For semi-major axis $a=1$, period is $2\pi$. A circular route has $x(t)=a\cos\omega t$ and only the fundamental. An eccentric Kepler route has Fourier coordinate amplitudes

$$|x_n|=\frac an\left|J_{n-1}(ne)-J_{n+1}(ne)\right|. \tag{28.8}$$

The Bessel functions are evaluated using

$$J_n(x)=\frac1\pi\int_0^\pi\cos(n\tau-x\sin\tau)\,d\tau. \tag{28.9}$$

Known-answer values include $J_0(0)=1$, $J_1(0)=0$, the $J_0$ zero near $2.404826$, and $J_1(1)=0.4400505857$. RK4 route integration uses 4,096 Fourier samples per period and eight substeps per sample. For eccentricity $e=0.51$, maximum relative discrepancy between (28.8) and the first three computed harmonics is $4.24\times10^{-14}$; ratios are $|x_2/x_1|=0.235443$ and $|x_3/x_1|=0.083634$.

An amended convergence probe integrates one full eccentric period with RK4 at 128, 256 and 512 steps. Full-state return errors are $8.294881\times10^{-5}$, $4.067595\times10^{-6}$ and $2.197693\times10^{-7}$; observed order is 4.34997 over the first halving pair. At 512 steps, relative energy and angular-momentum drifts are $1.01\times10^{-8}$ and $1.51\times10^{-9}$. The step-halving check supports fourth-order convergence over the tested range; the Fourier route uses a finer sampling grid than the convergence probe.

| Reference-model element | Specification |
|---|---|
| State | $(x,y,v_x,v_y)$ |
| Governing equation | Equation (28.7) |
| Initial condition | Apoapsis $r=1+e$, speed $\sqrt{2/(1+e)-1}$ |
| Conservation ledger | $E=|v|^2/2-1/r$; $L=xv_y-yv_x$ |
| Integrator | Classical RK4; Fourier run uses 32,768 substeps per period |
| Known answer | Circular fundamental; Bessel harmonics for eccentric route |
| Domain | Point-source planar inverse-square central route |

## 28.4 Recoil energy

For initial and final atomic rest masses $M_i$ and $M_f$, with transition energy $\Delta E=(M_i-M_f)c^2$, two-body momentum conservation gives photon energy $E_\gamma$ and recoil kinetic energy

$$E_\gamma=\Delta E\left(1-\frac{\Delta E}{2M_ic^2}\right),\qquad
T_{\rm recoil}=\frac{\Delta E^2}{2M_ic^2}. \tag{28.10}$$

A numerically stable recoil evaluation is

$$T_{\rm recoil}=\frac{E_\gamma^2}{\sqrt{M_f^2c^4+E_\gamma^2}+M_fc^2}. \tag{28.11}$$

For hydrogen $1\to2$, the stored level-energy difference is $10.198715\ {\rm eV}$. Equation (28.11) gives recoil $5.5398\times10^{-8}\ {\rm eV}$, ratio $T_{\rm recoil}/\Delta E=5.432\times10^{-9}$. The stable expression agrees with (28.10) to relative difference $1.14\times10^{-16}$, and $E_\gamma+T_{\rm recoil}=\Delta E$ at printed precision.

## 28.5 Input ledger

| Quantity | Provenance | Role |
|---|---|---|
| $\Gamma$, profile widths and detector response | Declared settings | SYNTHETIC broadening fixtures |
| $e=0.51$, $a=1$, $\mu=1$ and orbit state | Declared route | SYNTHETIC central-force fixture |
| Equations (28.3)–(28.6) | Response and convolution algebra | DERIVED and numerically checked |
| Fourier amplitudes | Equation (28.8), RK4 route | COMPUTED |
| $\Delta E,M_i,M_f$ | Engine level and mass entries | COMPUTED from stored constants |
| Recoil (28.10)–(28.11) | Event ledger | Derived and computed |

## 28.6 The next horizon

1. Derive the atomic response kernel poles and damping from the same transition operator that supplies the coupling strength (A, K).
2. Extend route harmonics to the finite-size circulation geometry and compute angular emission amplitudes (A, P).
3. Fit measured profiles through the detector-convolved forward model, separating intrinsic, environmental and instrumental contributions (A, S).
4. Add medium recoil and reorganisation to (28.1) using a momentum-conserving region model (P, Z).
5. Derive transition strengths and rates from the outgoing-mode density and overlap integral (A, K).

## 28.7 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch28_emission_absorption_and_linewidth -Promote
```

The instrument checks Bessel known answers, causal width, convolution rules, route harmonics, RK4 order and invariants, and photon recoil. **All 24 checks met.** Response, broadening and route fixtures print `[SYNTHETIC]`.

## 28.8 Exercises and answers

**Exercise 1.** Derive the transform in (28.3).  
*Answer.* Integrate $e^{-\Gamma t/2}e^{i(\omega-\omega_0)t}$ from zero to infinity to obtain the reciprocal denominator.

**Exercise 2.** Why is the FWHM equal to $\Gamma$?  
*Answer.* Half maximum occurs at offsets $\pm\Gamma/2$; full width is their difference.

**Exercise 3.** Derive (28.5).  
*Answer.* Independent Gaussian variances add under convolution, giving $\sigma_1^2+\sigma_2^2$.

**Exercise 4.** Why does the eccentric route have higher harmonics?  
*Answer.* The inverse-square orbit coordinate is non-sinusoidal for $e\ne0$; its Fourier coefficients are given by (28.8).

**Exercise 5.** Estimate recoil for $\Delta E=10.2$ eV and $M_ic^2=938.8$ MeV.  
*Answer.* $T\approx10.2^2/(2\times938.8\times10^6)=5.54\times10^{-8}$ eV.

## 28.9 Results and connections

Chapter 26 supplies the transition-energy ledger; Chapter 27 provides correction scales. Chapter 29 applies interaction and occlusion rules across many-electron occupancy. Width and harmonic structure add response information beyond line energy.
