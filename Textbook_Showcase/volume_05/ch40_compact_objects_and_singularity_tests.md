# Chapter 40 — Compact Objects and Singularity Tests

*Volume V — Bodies, Fields and Propagation.* Edition of 18 November 2026. $\mathrm{Om}$ is source length, $\delta=r-\mathrm{Om}$, $z=\mathrm{Om}/r$, $c_{\rm far}=c(1-z)^2$, and $C=1-z$ is the tick-rate ratio in the same closure. Executable companion: [`examples/ch40_compact_objects_and_singularity_tests.cpp`](../examples/ch40_compact_objects_and_singularity_tests.cpp). Output: [`validation/ch40_output.txt`](../validation/ch40_output.txt), 18 checks.

## 40.1 Circular boundary and a regular interior family

The circular branch $v=c\sqrt{\mathrm{Om}/r}$ reaches $v=c$ at $r=\mathrm{Om}$. Its formal value is $2c$ at $r=\mathrm{Om}/4$, marking the branch boundary rather than defining an interior route. The Showcase verifies the branch identity to $2.2\times10^{-16}$ relative.

A conditional spherical interior with enclosed source length $\varpi_{\rm enc}(r)=\varpi(r/R)^3$ has acceleration

$$g(r)=\frac{c^2\varpi_{\rm enc}(r)}{r^2}=\frac{c^2\varpi}{R^3}r=\omega^2r,\qquad \omega^2=\frac{c^2\varpi}{R^3}. \tag{40.1}$$

The acceleration is linear through the centre. RK4 integration over three periods gives period error $1.6\times10^{-12}$ and centre-speed error $9.2\times10^{-15}$; at $r=0.01R$, interior acceleration is $10^{-6}$ of the point-source value. Regularity follows from the assumed $r^3$ enclosed-source scaling; a density law must supply that scaling independently.

## 40.2 Remote-coordinate approach and local duration

For radial propagation $dr/dt=-c_{\rm far}$, substituting $r=\mathrm{Om}+\delta$ gives

$$\dot\delta=-c\frac{\delta^2}{(\mathrm{Om}+\delta)^2}. \tag{40.2}$$

Integrating yields

$$ct=\left[r+2\mathrm{Om}\ln\delta-\frac{\mathrm{Om}^2}{\delta}\right]_{r}^{r_0},\qquad \delta\sim\frac{\mathrm{Om}^2}{ct}\quad(t\to\infty). \tag{40.3}$$

The boundary is approached asymptotically under the stated radial profile. With $c=\mathrm{Om}=1$, RK4 reaches $\delta=10^{-3}$ at $ct/\mathrm{Om}=1010.928216$, matching (40.3) within $2.2\times10^{-10}$ relative. The late-time product $\delta ct/\mathrm{Om}^2$ at $ct/\mathrm{Om}=10^2,10^3,10^4$ is 1.06592, 1.01100, 1.00155.

The local duration uses $C=\delta/(\mathrm{Om}+\delta)$:

$$\tau=\int C\,dt=-\frac{\mathrm{Om}\ln\delta+\delta}{c}+\mathrm{constant}. \tag{40.4}$$

The accumulated local duration to $\delta=10^{-3}\mathrm{Om}$ is $6.713608\,\mathrm{Om}/c$, with relative integral error $1.1\times10^{-9}$. The coordinate time grows as $1/\delta$; the local duration grows logarithmically, adding $\mathrm{Om}\ln 10/c$ per decade in $\delta$.

## 40.3 Angular-impulse scale

On the circular family, specific angular momentum is $h=c\sqrt{\mathrm{Om}r}$, hence $h=c\mathrm{Om}$ at the branch boundary. Stored source lengths give $4.4281\times10^{11}$ m$^2$/s for the Sun and $2.2893\times10^{22}$ m$^2$/s for the Milky Way baryonic total. A zero-angular-momentum axial continuation must route this difference through source circulation, medium deformation or outgoing transport. The numerical scale is a required ledger entry; a transfer operator supplies the mechanism.

## 40.4 Input ledger and model contract

State: circular and radial trajectories in the active strong-depth profile. Equations: (40.1)–(40.4). Interior solver: RK4 harmonic motion under uniform-density enclosed-source scaling. Boundary solver: RK4 with step $h=\min(10^{-4}/\delta,0.05)$ and analytic integral checks. Ledgers: coordinate time, local duration and angular impulse. Domain: active profile and stated radial route; interior extension is conditional on its source distribution.

| Quantity | Provenance |
|---|---|
| $c_{\rm far}$ and tick ratio | CONSTRUCTION: active engine closure profile |
| $r^3$ enclosed-source law and initial state | CONSTRUCTION: SYNTHETIC interior reference |
| Coordinate and local-duration integrals | DERIVED: exact antiderivatives |
| Integrated values and angular-impulse scales | COMPUTED from stored source lengths |
| Compact-object observations | Forward comparison task |

## 40.5 The next horizon

- **K:** derive an interior contact and stress law from the source geometry; replace the assumed enclosed-source profile.
- **P:** derive angular-impulse exchange into source circulation or outgoing transport; close the boundary ledger.
- **K:** solve the alternative strong-depth profile with the same coordinate and local-duration observables; quantify branch dependence.
- **C:** compare a predicted compact-object signal with measured propagation or boundary observables.

## 40.6 Implementation and verification

Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch40_compact_objects_and_singularity_tests -Promote`. The relative-depth integration met all 18 registered checks and reproduced the stated antiderivatives.

## 40.7 Exercises with answers

1. **Verify (40.3).** Differentiate the bracket to obtain $r^2/(r-\mathrm{Om})^2$.
2. **Derive (40.4).** Substitute (40.2) into $Cdt$ and integrate $-(\mathrm{Om}+\delta)d\delta/(c\delta)$ as the trajectory approaches decreasing $\delta$.
3. **What is centre speed in the uniform-density family?** $\omega R=c\sqrt{\varpi/R}$.
4. **How does coordinate time scale at late approach?** $t\sim\mathrm{Om}^2/(c\delta)$.
5. **What is the boundary angular-impulse scale?** $c\mathrm{Om}$.

## 40.8 Results and connections

The chapter separates a circular-branch boundary, a conditional regular interior and a coordinate-time asymptote. Volume VI develops state variables and coupled pressure-history relations beyond isolated trajectories.
