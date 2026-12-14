# Chapter 52 — Thermal and Radiation Puzzles

*Volume VII. Edition of 18 November 2026. Companion and output: [`ch52_thermal_and_radiation_puzzles.cpp`](../examples/ch52_thermal_and_radiation_puzzles.cpp), [`ch52_output.txt`](../validation/ch52_output.txt).* Mode geometry, occupancy and boundary response enter distinct terms.

## 52.1 Mode count and thermal occupancy

The instrument recovers $\int_0^\infty g(q)\,dq=3/(\pi\lambda^4)$ at $\lambda=1$ and the Planck integral $\int_0^\infty x^3/(e^x-1)\,dx=\pi^4/15$. The regularized energy correction follows the declared mode spectrum and cutoff. At large separation with fixed cutoff, the local exponent approaches 3 at $d/\lambda=100$.

The reference spectrum uses a nonnegative mode coordinate $q$, a smooth transparency length $\lambda$, and a mode price $a\hbar cq$. After integration over the two in-plane mode coordinates, its scalar density is

$$g(q)=\frac{e^{-\lambda q}}{2\pi}\left(\frac{q^2}{\lambda}+\frac{2q}{\lambda^2}+\frac{2}{\lambda^3}\right). \tag{52.1}$$

The exponential regularizes the large-$q$ tail, and direct integration gives $\int_0^\infty g(q)\,dq=3/(\pi\lambda^4)$. Plates spaced by $d$ admit normal modes at $q_n=n\pi/d$. The regularized difference between the discrete mode sum and the corresponding continuum integral, including two polarizations and half weight for the zero mode, is

$$E(x)=2d^3\left[\frac12g(0)+\sum_{n\ge1}g\!\left(\frac{n\pi}{d}\right)-\frac d\pi\int_0^\infty g(q)\,dq\right],\qquad x=\frac{\lambda}{d}. \tag{52.2}$$

Here $E(x)$ is dimensionless; energy per area is $a\hbar c E(x)/d^3$. The companion returns the unnormalised bracket with both polarizations, denoted $B(d,\lambda)=E(\lambda/d)/d^3$ in the following discussion. The sum and continuum term separately carry units of inverse volume, while their difference is the quantity evaluated by the reference model. The companion uses compensated summation because the two terms nearly cancel as $x\to0$.

As $x$ approaches zero, the Euler–Maclaurin expansion of the half-weighted sum has leading correction proportional to $g'''(0)$. Differentiating equation (52.1) yields $g'(0)=0$ and $g'''(0)=-1/\pi$. With spacing $h=\pi/d$, the leading difference is $h^3g'''(0)/720$ per polarization. Including the two polarizations gives

$$\frac{\Delta E}{A}\longrightarrow-\frac{a\pi^2\hbar c}{360d^3},\qquad P=-\frac{\partial(\Delta E/A)}{\partial d}=-\frac{a\pi^2\hbar c}{120d^4}. \tag{52.3}$$

The exponent and coefficient per unit $a$ follow from the declared mode spectrum and smooth-cutoff limit. The amplitude remains explicit: setting $a=1/2$ recovers the ideal-plate comparison coefficient; the calculation itself does not select that value. The Chapter 52 mode sum and cutoff therefore provide a specified geometry-to-scaling derivation while leaving the microscopic mode price as an input to be derived from contact response.

For $x=0.08,0.06,0.04,0.03$, the normalized energies $E(x)$ approach $E_0=-\pi^2/360$. A polynomial extrapolation in $x^2$ gives $-2.741556817\times10^{-2}$ against $-2.741556778\times10^{-2}$, relative difference $1.4\times10^{-8}$. The leading fractional correction is $E/E_0-1\simeq-1.409x^2$; halving $x$ reduces the correction by a factor near four. This measured convergence order supports the even-power expansion used in the small-cutoff comparison.

At $T_{\rm CMB}=2.7255$ K, radiation energy density is $4.174801\times10^{-14}$ J m$^{-3}$, giving pressure $u/3=1.391600\times10^{-14}$ Pa. At separation $1\ \mu$m, this is $1.0704\times10^{-11}$ of the ideal-plate pressure $\pi^2\hbar c/(240d^4)$. Equality occurs at $d_*=5.52863\times10^{-4}$ m. Thermal pressure depends on temperature; the ideal-plate term carries the $d^{-4}$ dependence.

The thermal energy-density calculation uses $x=\hbar\omega/(k_BT)$ and the integral

$$\int_0^\infty\frac{x^3}{e^x-1}\,dx=\frac{\pi^4}{15},\qquad u=a_{\rm rad}T^4,\qquad P_{\rm iso}=\frac{u}{3}. \tag{52.4}$$

The integral is retained as a normalization comparison for the thermal occupation law; the boundary calculation above obtains its separation dependence from mode geometry and cutoff. The distinction is consequential: changing temperature changes the spatially uniform radiation pressure, while changing $d$ changes the ideal-plate term as $d^{-4}$. At $1\ \mu$m, the thermal pressure is roughly eleven orders of magnitude smaller than the ideal-plate comparison value. Equality at $d_*$ follows by equating the two magnitudes and solving

$$d_*^4=\frac{\pi^2\hbar c}{80u}. \tag{52.5}$$

The crossing length is therefore an algebraic comparison scale; material-specific transition behavior depends on the material cutoff. A material cutoff modifies the mode calculation near $d\sim\lambda$ and must be included when comparing a measured force with either limiting expression.

## 52.2 Finite transparency length and cross-separation prediction

Holding $\lambda$ fixed while changing $d$ moves the calculation through distinct dimensionless regimes. At $d/\lambda=100$, the local magnitude exponent $-d\ln|B|/d\ln d$ is 2.999718, close to the cutoff-free value 3. At $d/\lambda=0.1$, the unnormalised sum $B$ is positive and tends to $g(0)=1/(\pi\lambda^3)$ as $d/\lambda\to0$; the dimensionless function tends to $(d/\lambda)^3/\pi$. The sign changes at $d/\lambda=0.81402$. At the crossing, the logarithmic derivative of the magnitude is undefined because the energy difference vanishes; the exponent should only be quoted on intervals that do not include the zero.

The cutoff changes both amplitude and local power law around its own length scale. The transition region requires the finite-cutoff pressure function rather than a single inverse-fourth-power approximation. A one-parameter fit can be made predictive after freezing the fitted length: setting the energy at $d=1$ to 0.99 of its cutoff-free magnitude gives $\lambda/d=0.084402$. With the same absolute $\lambda$ at $d=2$, the calculated deficit is $2.508\times10^{-3}$ against the leading estimate $0.01/4=2.5\times10^{-3}$. The second separation tests the $1/d^2$ leading deficit with the cutoff fixed.

This procedure cleanly separates calibration from prediction. One separation fixes the effective transparency length under the selected spectrum; a second checks the implied scaling. A broader program would compare the same material-derived $\lambda$ across separation, temperature and surface composition, with one mode-price amplitude carried across all measurements. Independent fit parameters at every separation would remove the cross-domain prediction.

Write the dimensionless regularized energy as $E(x)$ with $x=\lambda/d$. At fixed cutoff length, the local separation exponent is

$$n_E=-\frac{d\ln|d^{-3}E(\lambda/d)|}{d\ln d}=3+x\frac{E'(x)}{E(x)}. \tag{52.6}$$

The derivative term vanishes in the small-$x$ limit where $E$ approaches a constant, recovering the cubic energy scaling. Near a zero of $E$, the logarithmic exponent becomes singular even though the energy itself remains finite and crosses sign; local power-law fits should therefore be performed on sign-consistent intervals away from the root. At large $x$, the cutoff-dependent derivative controls both amplitude and apparent exponent.

Differentiating the energy with respect to separation gives the associated pressure function,

$$P(d)=a\hbar c\,d^{-4}\left[3E(x)+xE'(x)\right]. \tag{52.7}$$

The energy and pressure share the same cutoff function but involve different combinations of that function and its derivative. A force measurement therefore constrains the slope of the energy curve as well as its value. In the cutoff-free limit $E\to-\pi^2/360$, equation (52.7) becomes $P\to-a\pi^2\hbar c/(120d^4)$, consistent with (52.3). With $a=1/2$, the comparison coefficient becomes $-\pi^2\hbar c/(240d^4)$.

The logarithmic sensitivity to the cutoff follows directly from $x=\lambda/d$:

$$\frac{\partial\ln|\Delta E/A|}{\partial\ln\lambda}=x\frac{E'(x)}{E(x)},\qquad \frac{\partial\ln|\Delta E/A|}{\partial\ln d}=-n_E. \tag{52.8}$$

These sensitivities quantify how a fitted transparency length propagates into predictions at a second separation. Near the energy zero the logarithmic form is ill-conditioned, while the ordinary derivative remains finite and is the appropriate fitting quantity. The reference model can thus be fitted in the signed energy domain and assessed with pressure as an independent derivative observable.

## 52.3 Reference model contract

The calculation declares a mode density, occupancy law, cutoff, and separation domain. Synthetic cutoff settings are parameters of a reference model, not material measurements. The energy and pressure expressions follow by integrating the declared spectrum.

## 52.4 Input ledger

| Quantity | Provenance | Label |
|---|---|---|
| $\hbar,c,k_B,T_{\rm CMB}$ | CODATA/FIRAS | MEASURED-INPUT |
| Mode integrals and pressure ratios | Companion | DERIVED / COMPUTED |
| Cutoff | Reference-model setting | CONSTRUCTION |

## The next horizon

- Derive boundary response and material transparency from contact mechanics (K), then compute calibrated surface response (A).

**Implementation.** The executed instrument met all 21 registered checks. Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch52_thermal_and_radiation_puzzles -Promote`.

**Exercises.** (1) Why can a temperature-only pressure not reproduce a $d^{-4}$ law? (2) Evaluate the Planck integral by changing variable $x=\hbar\omega/k_BT$.

## Results and connections

Chapter 53 expresses collapse through state-space evolution and transition rates, carrying the mode and boundary distinctions into a dynamical setting.
