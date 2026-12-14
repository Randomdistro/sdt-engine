# Chapter 58 — Spherical Numerical Mechanics

*Volume VIII. Edition of 18 November 2026. Companion and output: [`ch58_spherical_numerical_mechanics.cpp`](../examples/ch58_spherical_numerical_mechanics.cpp), [`ch58_output.txt`](../validation/ch58_output.txt).* Stable spherical computation requires coordinate-aware differences, angle unwrapping and robust inverse trigonometry.

## 58.1 Small and near-antipodal angles

For two directions with angular separation $\psi$, chord distance is $d=2r\sin(\psi/2)$. At $\psi\simeq10^{-9}$, a naive cosine subtraction rounds $1-\cos\psi$ to zero; the chord and engine distance preserve $1.000000083\times10^{-9}$. Near antipodal separation $\pi-\psi=10^{-7}$, the engine route reproduces $1.000000003\times10^{-7}$ while the tested haversine subtraction has 1.157% relative error.

For loci of radii $r_1,r_2$, stable distance follows from the radial difference and angular chord:

$$d^2=(r_2-r_1)^2+4r_1r_2\sin^2\!\left(\frac{\psi}{2}\right). \tag{58.1}$$

Both terms are nonnegative. Expanding the sine recovers the law of cosines, $d^2=r_1^2+r_2^2-2r_1r_2\cos\psi$, while avoiding subtraction of nearly equal squared radii at small $\psi$. For equal unit radii and a stored separation of $1.000000083\times10^{-9}$ rad, the cosine form returns zero because its angular correction is below double-precision resolution; equation (58.1) returns the chord directly. The same expression handles unequal radii without a separate cancellation-prone branch.

The angular separation uses two conditioned forms. Define

$$h=\sin^2\!\left(\frac{\theta_2-\theta_1}{2}\right)+\sin\theta_1\sin\theta_2\sin^2\!\left(\frac{\phi_2-\phi_1}{2}\right),\qquad \psi_h=2\sin^{-1}\sqrt{h}. \tag{58.2}$$

The haversine form is well conditioned near coincidence. Near antipodal directions, $h$ approaches one and the derivative of $\sin^{-1}\sqrt h$ grows; the small angular complement is then represented by a difference from $\pi$ and loses precision. The engine switches at $\psi_h=1$ rad to a five-part $\operatorname{atan2}$ form:

$$s=\sin(\phi_2-\phi_1)\sin\theta_2,\quad f=\sin\theta_1\cos\theta_2-\cos\theta_1\sin\theta_2\cos(\phi_2-\phi_1),\quad c_p=\cos\theta_1\cos\theta_2+\sin\theta_1\sin\theta_2\cos(\phi_2-\phi_1),$$

$$\psi=\operatorname{atan2}\!\left(\sqrt{s^2+f^2},c_p\right). \tag{58.3}$$

The numerator retains the sine magnitude while the denominator retains the signed cosine, so the angular complement remains represented near $\pi$. At stored complement $1.000000003\times10^{-7}$ rad, this route returns the complement at recorded precision; the tested haversine value has 1.157% relative error. The switching rule uses the accurate branch over the region in which each representation is best conditioned.

Near the pole, an `acos` route returns zero for a true polar angle $10^{-9}$; an `atan2` construction preserves the angle. Across an azimuth branch cut, raw adjacent steps reach 6.2632 rad; angle unwrapping reduces the maximum step to 0.0200 rad. At radius $10^7$ m, one ULP of azimuth near 1.2345 corresponds to $2.2204\times10^{-9}$ m transversely.

The floating-point coordinate has finite resolution. At $r=10^7$ m and $\varphi=1.2345$, adjacent representable azimuth values differ by $2.2204\times10^{-16}$ rad, equivalent to $2.2204\times10^{-9}$ m on the transverse arc. A requested shift of 0.4 ULP rounds to the same stored locus. For a 1 mm step represented by $\Delta\varphi=10^{-10}$ rad, the 200-angle sweep over $[1,2)$ has relative step error $8.274\times10^{-8}$ because the increment is quantized on the same azimuth grid. Tolerance design must compare against representable inputs, not an idealized decimal request.

Near a pole, the direct inverse-cosine formula $\theta=\cos^{-1}(z/r)$ loses the transverse deviation when $z/r$ rounds to one. The two-argument form $\theta=\operatorname{atan2}(\sqrt{x^2+y^2},z)$ keeps the small transverse magnitude as an explicit numerator. At $(x,y,z)=(10^{-9},0,1)$, the former gives zero while the latter returns $10^{-9}$ rad. The accurate conversion path is therefore part of the geometry contract, not a cosmetic implementation detail.

Azimuth is periodic. If a trajectory crosses the branch cut, wrapped values can have a near-$2\pi$ jump even when physical direction changes smoothly. Unwrapping selects adjacent representatives that minimize the angular step. For the registered sequence, this reduces the apparent maximum jump from 6.2632 rad to 0.0200 rad. The operation preserves the underlying direction while choosing a continuous coordinate lift along the sampled path.

## 58.2 A regular chart through a centre crossing

A path through the origin cannot be represented as a positive-radius spherical locus at the instant of crossing. A shifted origin gives a regular chart over a finite transit. Let the path direction be $\hat a$, the transverse offset be $\mathbf b$ with $\mathbf b\cdot\hat a=0$ and $|\mathbf b|>0$, and choose the polar axis $\hat p$ perpendicular to both. The relative position is

$$\mathbf r(t)=t\hat a+\mathbf b,\qquad r(t)=\sqrt{t^2+|\mathbf b|^2}\ge|\mathbf b|,\qquad \hat p\cdot\mathbf r(t)=0. \tag{58.4}$$

The radius is bounded away from zero and the polar angle remains $\pi/2$ throughout the transit. For $|\mathbf b|=1000$ m and $t\in[-10^5,10^5]$ m, the 2001-point construction preserves the polar angle at $\pi/2$ and minimum radius 1000 m. The path azimuth still requires a continuous representative across its branch cut. The construction is a chart choice for a finite path; global spherical coordinates retain a pole and a periodic longitude seam.

## 58.3 Conditioning scales and coordinate error

The law-of-cosines form computes $1-\cos\psi$ through subtraction of nearby values. For small $\psi$,

$$1-\cos\psi=\frac{\psi^2}{2}+O(\psi^4). \tag{58.5}$$

If each cosine evaluation carries absolute error on the scale of machine precision $\epsilon$, the relative uncertainty in the small difference scales as $O(\epsilon/\psi^2)$. The transition from resolved angular correction to rounding-dominated subtraction occurs near $\psi=O(\sqrt\epsilon)$. Equation (58.1) evaluates the equivalent chord through $\sin(\psi/2)$, whose small-angle relative error remains order $\epsilon$ until input representation itself limits the angle.

At the antipode, set $\delta=\pi-\psi$. The haversine variable satisfies $h=1-\delta^2/4+O(\delta^4)$, so the small complement is encoded as the difference $1-h$. Its relative precision again degrades on the scale $\epsilon/\delta^2$. The numerator of (58.3), by contrast, is proportional to $\sin\delta$ near the antipode, and the signed denominator preserves the opposite-direction branch. The two formulae therefore store the small quantity in different ways: the haversine stores a squared complement, while the atan2 route stores a first-order sine component.

The same conditioning principle applies at a pole. In $\theta=\cos^{-1}(z/r)$, a tiny transverse displacement changes $z/r$ only at second order. In $\theta=\operatorname{atan2}(\sqrt{x^2+y^2},z)$, the transverse displacement appears directly in the numerator at first order. For a path of radius $r$ and small angular step $\Delta\varphi$, transverse displacement is $r\Delta\varphi+O(\Delta\varphi^3)$. If $\Delta\varphi$ is below half the local floating-point spacing in the stored angle, the requested step rounds to zero before geometric evaluation. Input quantization and formula conditioning therefore form two separate error floors.

Angle unwrapping is a lift from the circle to a continuous real-valued coordinate along an ordered sequence. Given wrapped samples $\varphi_i\in(-\pi,\pi]$, choose integers $k_i$ so $\tilde\varphi_i=\varphi_i+2\pi k_i$ minimizes successive absolute increments subject to the sampled path changing by less than $\pi$ per step. This condition makes the local representative unique. If a true step exceeds $\pi$, phase unwrapping alone cannot infer the winding count; denser sampling or an independent angular-rate constraint is required. The registered 0.0200-rad maximum step lies inside the unique local branch, so the reduced jump reflects coordinate representation rather than path reversal.

## 58.4 Input ledger

| Quantity | Provenance | Label |
|---|---|---|
| Floating-point unit roundoff | Representation | COMPUTED |
| Geometric fixtures | Declared cases | CONSTRUCTION |
| Distance comparisons | Companion | COMPUTED |

## The next horizon

- Propagate coordinate error bounds through trajectories (Z) and contact geometry (K).

**Implementation.** The executed instrument met all 26 registered checks. Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch58_spherical_numerical_mechanics -Promote`.

**Exercises.** (1) Expand $2\sin(\psi/2)$ for small $\psi$. (2) Why use `atan2` near a pole? It preserves the numerator's small transverse component.

## Results and connections

Chapter 59 extends numerical stability into session contracts, deterministic continuation and checkpoint state.
