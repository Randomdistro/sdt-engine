# Chapter 40 — Compact Objects and Singularity Tests

*Volume V — Bodies, Fields and Propagation.* Edition of 18 November 2026. $\mathrm{Om}$ is source length, $z=\mathrm{Om}/r$, $c_{\rm far}=c\,e^{-2z}$, and $C=e^{-z}$ is the tick-rate ratio in the same closure. Executable companion: [`examples/ch40_compact_objects_and_singularity_tests.cpp`](../examples/ch40_compact_objects_and_singularity_tests.cpp). Output: [`validation/ch40_output.txt`](../validation/ch40_output.txt), 25 checks.

## 40.1 Circular boundary and a regular interior family

The circular branch $v=c\sqrt{\mathrm{Om}/r}$ reaches $v=c$ at $r=\mathrm{Om}$. Its formal value is $2c$ at $r=\mathrm{Om}/4$, marking the branch boundary rather than defining an interior route. The Showcase verifies the branch identity to $2.2\times10^{-16}$ relative.

A conditional spherical interior with enclosed source length $\varpi_{\rm enc}(r)=\varpi(r/R)^3$ has acceleration

$$g(r)=\frac{c^2\varpi_{\rm enc}(r)}{r^2}=\frac{c^2\varpi}{R^3}r=\omega^2r,\qquad \omega^2=\frac{c^2\varpi}{R^3}. \tag{40.1}$$

The acceleration is linear through the centre. RK4 integration over three periods gives period error $1.6\times10^{-12}$ and centre-speed error $9.2\times10^{-15}$; at $r=0.01R$, interior acceleration is $10^{-6}$ of the point-source value. Regularity follows from the assumed $r^3$ enclosed-source scaling; a density law must supply that scaling independently.

## 40.2 Remote-coordinate approach and local duration

For radial propagation $dr/dt=-c_{\rm far}$,

$$\dot r=-c\,e^{-2\mathrm{Om}/r}. \tag{40.2}$$

Integrating yields

$$ct=\Big[r'e^{2\mathrm{Om}/r'}-2\,\mathrm{Om}\,\mathrm{Ei}(2\,\mathrm{Om}/r')\Big]_{r}^{r_0},\qquad ct\sim\frac{r^2}{2\,\mathrm{Om}}\,e^{2\mathrm{Om}/r}\quad(r\to0), \tag{40.3}$$

with $\mathrm{Ei}$ the exponential integral. The time is finite for every $r>0$. The circular-branch boundary $r=\mathrm{Om}$ is passed at $e^{-2}c=0.1353\,c$.

The local duration uses $C=e^{-\mathrm{Om}/r}$, which is $0.3679$ at $r=\mathrm{Om}$:

$$c\tau=\int C\,c\,dt=\Big[r'e^{\mathrm{Om}/r'}-\mathrm{Om}\,\mathrm{Ei}(\mathrm{Om}/r')\Big]_{r}^{r_0}. \tag{40.4}$$

With $c=\mathrm{Om}=1$ and $r_0=1.5$, direct integration matches both antiderivatives within $2\times10^{-14}$ relative:

| $r/\mathrm{Om}$ | $ct/\mathrm{Om}$ | $c\tau/\mathrm{Om}$ |
|---:|---:|---:|
| 1 | 2.5782 | 1.1301 |
| 0.5 | 12.0215 | 3.2130 |
| 0.2 | 579.224 | 12.456 |
| 0.1 | $2.71479\times10^{6}$ | 291.536 |

Both durations grow exponentially in $\mathrm{Om}/r$, the local one with half the exponent, and diverge only at the centre of a point source. A source of finite radius $R$ has $z\le\mathrm{Om}/R$ at its surface and presents no divergence.

## 40.3 Angular-impulse scale

On the circular family, specific angular momentum is $h=c\sqrt{\mathrm{Om}r}$, hence $h=c\mathrm{Om}$ at the branch boundary. Stored source lengths give $4.4281\times10^{11}$ m$^2$/s for the Sun and $2.2893\times10^{22}$ m$^2$/s for the Milky Way baryonic total. A zero-angular-momentum axial continuation must route this difference through source circulation, medium deformation or outgoing transport. The numerical scale is a required ledger entry; a transfer operator supplies the mechanism.

## 40.4 Input ledger and model contract

State: circular and radial trajectories in the active strong-depth profile. Equations: (40.1)–(40.4). Interior solver: RK4 harmonic motion under uniform-density enclosed-source scaling. Boundary solver: Simpson integration in $\ln r$ and analytic integral checks. Ledgers: coordinate time, local duration and angular impulse. Domain: active profile and stated radial route; interior extension is conditional on its source distribution.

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

Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch40_compact_objects_and_singularity_tests -Promote`. The relative-depth integration met all 25 registered checks and reproduced the stated antiderivatives.

## 40.7 Exercises with answers

1. **Verify (40.3).** Use $d\,\mathrm{Ei}(2\mathrm{Om}/r)/dr=-e^{2\mathrm{Om}/r}/r$; the bracket differentiates to $e^{2\mathrm{Om}/r}$.
2. **Derive (40.4).** $C\,c\,dt=e^{-\mathrm{Om}/r}e^{2\mathrm{Om}/r}dr=e^{\mathrm{Om}/r}dr$, integrated as (40.3) with $2\mathrm{Om}$ replaced by $\mathrm{Om}$.
3. **What is centre speed in the uniform-density family?** $\omega R=c\sqrt{\varpi/R}$.
4. **How does coordinate time scale at late approach?** $ct\sim(r^2/2\mathrm{Om})\,e^{2\mathrm{Om}/r}$ as $r\to0$; it is finite at every $r>0$.
5. **What is the boundary angular-impulse scale?** $c\mathrm{Om}$.

## 40.8 Results and connections

The chapter separates a circular-branch boundary, a conditional regular interior and a coordinate time that is finite at every radius above zero. Volume VI develops state variables and coupled pressure-history relations beyond isolated trajectories.
