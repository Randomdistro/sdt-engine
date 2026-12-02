# Chapter 32 — Condensed Phases and Materials

*Volume IV — Atomic Recurrence, Spectra and Material Organisation.* Edition of 18 November 2026. $C_{ij}$ are cubic stiffness constants in Voigt notation; $G_V,G_R,G_H$ are Voigt, Reuss and Hill shear moduli; $\alpha_{\rm th}$ is thermal diffusivity. Executable companion: [`examples/ch32_condensed_phases_and_materials.cpp`](../examples/ch32_condensed_phases_and_materials.cpp). Output: [`validation/ch32_output.txt`](../validation/ch32_output.txt), 20 checks.

## 32.1 Cubic elastic response

Linear response is $\delta\sigma=C:\delta\varepsilon$. Cubic symmetry leaves three independent constants $C_{11},C_{12},C_{44}$. The $6\times6$ Voigt matrix separates into a $3\times3$ normal-strain block, with eigenvalues $C_{11}+2C_{12}$ and $C_{11}-C_{12}$ (twice), and a threefold shear block with eigenvalue $C_{44}$. Positive definiteness therefore requires

$$C_{11}>|C_{12}|,\qquad C_{11}+2C_{12}>0,\qquad C_{44}>0. \tag{32.1}$$

For direction $\hat n$, wave speeds follow from the Christoffel matrix $\Gamma_{ik}=C_{ijkl}n_jn_l$. Positive elastic energy makes $\Gamma$ positive definite. The Showcase checked 20,000 synthetic triples; 7,870 satisfied (32.1). Every stable case had positive sampled Christoffel eigenvalues across 50 directions. The isotropic reference $(C_{11},C_{12},C_{44})=(3,1,1)$ gives $A=2C_{44}/(C_{11}-C_{12})=1$.

Let $d=C_{11}-C_{12}$. The shear averages are

$$G_V=\frac{d+3C_{44}}5,\qquad G_R=\frac{5dC_{44}}{4C_{44}+3d},\qquad G_H=\frac{G_V+G_R}2. \tag{32.2}$$

For positive $d,C_{44}$, $G_V-G_R=3(d-2C_{44})^2/[5(4C_{44}+3d)]\ge0$. Equality holds at $A=1$. The synthetic sweep reached $(G_V-G_R)/G_H=1.9996$, showing that a scalar average can conceal anisotropic spread comparable to its own scale. In 200 isotropic cases the maximum spread was $4.44\times10^{-16}$.

## 32.2 Coexistence and thermal propagation

Along coexistence, $g_1(T,P)=g_2(T,P)$. Differentiation using $dg=-s\,dT+v\,dP$ gives

$$\frac{dP}{dT}=\frac{\Delta s}{\Delta v}=\frac{L}{T\Delta v},\qquad L=T\Delta s. \tag{32.3}$$

The Showcase used two synthetic quadratic Gibbs functions and solved the coexistence pressure at 20 temperatures. Endpoint values were $P_c=-0.219691$ at $T=0.9$ and $P_c=0.283864$ at $T=1.1$. Numerical slope versus $\Delta s/\Delta v$ had worst relative difference $9.08\times10^{-9}$.

For periodic surface forcing of a conducting half-space, $\partial_tT=\alpha_{\rm th}\partial_x^2T$ gives the steady response

$$T(x,t)=e^{-x/\delta}\cos(\omega t-x/\delta),\qquad \delta=\sqrt{\frac{2\alpha_{\rm th}}\omega},\qquad \alpha_{\rm th}=\frac{k_{\rm th}}{\rho c_p}. \tag{32.4}$$

With $\alpha_{\rm th}=1,\omega=2$, so $\delta=1$, the Crank–Nicolson solution gave amplitudes 0.367762 and 0.135309 at $x=\delta,2\delta$, against $e^{-1}=0.367879$ and $e^{-2}=0.135335$. Phase lags were 1.00046 and 1.99962 rad.

## 32.3 Reference-model contract and input ledger

Elastic state: cubic constants and propagation direction. Thermal state: grid temperature and periodic boundary forcing. Phase state: two Gibbs functions. Solvers: Voigt Cholesky, Christoffel eigenvalues, Newton coexistence root, and Crank–Nicolson heat stepping. Ledgers: elastic positivity, phase entropy/volume jumps, and thermal amplitude/phase. Sensitivity: elastic anisotropy controls $G_V-G_R$; diffusivity and forcing frequency set $\delta$; entropy and volume jumps set coexistence slope. Validation uses isotropic constants, exact slope identity, and analytic half-space response.

| Quantity | Provenance |
|---|---|
| Elastic triples, Gibbs functions and thermal grid | CONSTRUCTION: SYNTHETIC parameter sets |
| Cubic stability and moduli | DERIVED: tensor algebra |
| Coexistence and thermal outputs | COMPUTED: Showcase companion |
| Engine material aggregation | Engine source/far-field relations from `materials.hpp` |

## 32.4 Material closure

The materials module aggregates volume, baryon density, total koppa length, its density, and far and surface acceleration. A normalized helical wake kernel uses the canonical $r^{-3}$ exponent; unit surface normalization is a visualization convention. A constitutive extension must connect material composition and contact geometry to elastic, thermal and optical response with one shared evolving state. Dilute transport ratios from Chapter 16 remain in the dilute collision-kernel domain.

## 32.5 The next horizon

- **K:** derive stiffness and thermal response from contact geometry and wake constraints; remove independent material coefficients.
- **Z:** define an order variable and energy ledger across a phase transition; remove sector-specific transition parameters.
- **K:** close dense transport with internal modes and contact correlations; extend the dilute transport domain.
- **P:** compute nucleation, yielding and fracture routes from barriers and mode populations; derive rates.
- **A:** compare one predicted material transition against measured modulus, latent heat and diffusivity together.

## 32.6 Implementation and verification

Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch32_condensed_phases_and_materials -Promote`. The executed instrument met all 20 registered checks. Generated stiffness, phase and thermal parameters print `[SYNTHETIC]`.

## 32.7 Exercises with answers

1. **List cubic stability eigenvalues.** $C_{11}+2C_{12}$, twice $C_{11}-C_{12}$, and three times $C_{44}$.
2. **When do the Voigt and Reuss shear averages coincide?** At $2C_{44}=d$, or Zener ratio $A=1$.
3. **Derive the coexistence slope.** Set $dg_1=dg_2$ with $dg=-s\,dT+v\,dP$.
4. **What controls thermal penetration depth?** $\sqrt{2\alpha_{\rm th}/\omega}$.
5. **Why does a dense-phase transport estimate need new closure?** Dense contact correlations and internal modes change the constitutive response.

## 32.8 Results and connections

The chapter links stability, anisotropy, coexistence and thermal penetration through explicit response equations. Volume V applies the source and shadow mechanics to orbital and solar-system scales.
