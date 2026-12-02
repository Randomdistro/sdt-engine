# Chapter 34 — Noncircular Trajectories

*Volume V — Bodies, Fields and Propagation.* Edition of 18 November 2026. $\mu=c^2\varpi_{\rm tot}$ is the relative-orbit strength; $\varepsilon$ is energy per reduced mass; $L$ is angular momentum per reduced mass. The registered point-source fixture uses $\mu=1$. Executable companion: [`examples/ch34_noncircular_trajectories.cpp`](../examples/ch34_noncircular_trajectories.cpp). Output: [`validation/ch34_output.txt`](../validation/ch34_output.txt), 27 checks.

## 34.1 Central-source ledger

For relative acceleration $-\mu\hat r/r^2$, the central form conserves $L=r^2\dot\varphi$ and

$$\varepsilon=\frac12\left(\dot r^2+\frac{L^2}{r^2}\right)-\frac\mu r. \tag{34.1}$$

Solving for the radial component gives

$$\dot r^2=2\left(\varepsilon+\frac\mu r\right)-\frac{L^2}{r^2}. \tag{34.2}$$

For $\varepsilon<0$, define $a=-\mu/(2\varepsilon)$, $e=\sqrt{1+2\varepsilon L^2/\mu^2}$ and $p=L^2/\mu$. The zeros of (34.2) are $r_{p,a}=a(1\mp e)$. Binet’s equation in $u=1/r$ is $u''+u=\mu/L^2$, giving $u=(1+e\cos\varphi)/p$. The radial period is $2\pi\sqrt{a^3/\mu}$.

With apoapsis $r_a=1.51$ and $v_a=\sqrt{2/r_a-1}$, the companion gives $\varepsilon=-1/2$ and $e=0.51$. RK4 integrations at $a=1$ for $e=0.3,0.6,0.9$ ran three periods each. Turning-point, period, invariant and radial-equation errors stayed below $5.0\times10^{-13}$; the largest energy drift was $5.0\times10^{-13}$.

## 34.2 Apsidal response to a named departure

For radial acceleration $-\mu/r^2-\kappa/r^3$, Binet’s equation becomes

$$u''+\left(1-\frac\kappa{L^2}\right)u=\frac\mu{L^2}. \tag{34.3}$$

The radial angular frequency is $\sqrt{1-\kappa/L^2}$, so the apsidal advance per radial cycle is

$$\Delta\varphi=2\pi\left[\frac1{\sqrt{1-\kappa/L^2}}-1\right]\simeq\frac{\pi\kappa}{L^2}. \tag{34.4}$$

At $\kappa=0.002$, $L^2=0.910000$, RK4 gives $6.916001\times10^{-3}$ rad, matching the exact expression within $9.3\times10^{-12}$ relative. The sign follows the sign of $\kappa$ while $\kappa<L^2$. Equation (34.4) is a map from a specified response term to an observable angle.

## 34.3 Escape trajectory

For $\varepsilon>0$, the hyperbolic branch has $e>1$, periapsis $r_p=p/(1+e)$, and asymptotic deflection $2\arcsin(1/e)$. A synthetic trajectory with $e=1.41385996$, $p=1$ gives numerical periapsis 0.4142742392 against 0.4142742390 and deflection 1.57129633 rad against 1.57129658 rad. The angular difference is $2.5\times10^{-7}$ rad with the finite integration start at radius 2000.

## 34.4 Reference-model contract and input ledger

State: planar relative position and velocity. Governing equation: central point-source acceleration, optionally augmented by $-\kappa/r^3$. Solver: fixed-step RK4; conserved ledger: $L$ and $\varepsilon$ in the inverse-square case; checks: analytic turning points, period, Binet apsidal angle and hyperbolic asymptote. Numerical settings: three periodic cycles at 200,000 steps per period, and a finite-radius escaping trajectory. Domain: fixed-strength point source and the stated radial perturbation. Extended, moving or history-dependent sources require their own conservation ledger.

| Quantity | Provenance |
|---|---|
| Point-source parameters and initial states | CONSTRUCTION: SYNTHETIC, with $\mu=1$ |
| $\kappa$ | CONSTRUCTION: specified perturbation coefficient |
| Turning points, periods and asymptotic angles | DERIVED from (34.1)–(34.4) |
| Integrated discrepancies and drift | COMPUTED by Showcase companion |

## 34.5 The next horizon

- **K:** derive the actual source-response correction to inverse-square motion; replace imposed $\kappa$.
- **P:** extend the conserved ledger to retarded many-body sources; determine history-dependent invariants.
- **S:** compare the apsidal map with measured planetary trajectories using source and finite-size terms.
- **C:** connect the escape-trajectory asymptote to finite-duration source evolution.

## 34.6 Implementation and verification

Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch34_noncircular_trajectories -Promote`. The executed instrument met all 27 registered checks. Point-source trajectories and $\kappa$ fixtures print `[SYNTHETIC]`.

## 34.7 Exercises with answers

1. **How do turning points follow from (34.2)?** Set $\dot r=0$ and solve the resulting quadratic in $r$; the roots are $a(1\mp e)$.
2. **What determines apsidal advance?** The ratio $\kappa/L^2$ through (34.4).
3. **Give the hyperbolic periapsis.** $p/(1+e)$.
4. **What is the deflection for $e=\sqrt2$?** $\pi/2$.
5. **Which source assumption supports the energy and angular-momentum ledger?** A fixed-strength point source with central inverse-square response.

## 34.8 Results and connections

The conserved quantities turn an acceleration law into a radial equation, closed-orbit condition and asymptotic deflection. Chapter 35 adds retarded many-body occlusion, where source history modifies the relative route.
