# Chapter 10 — Occlusion Geometry

*Volume II — Pressure Response, Inertia and Propagation.*
Edition of 18 November 2026. Notation: this chapter uses none of the circulation-boundary symbols of `NOTATION_LEDGER.md`. Executable companion: `examples/ch10_occlusion_geometry.cpp`; output of record: `validation/ch10_output.txt` (36 checks, all met). Graphics: `figures/ch10_*.svg`, drawn from `figures/data/` and `figures/specs/`.

## 10.1 The physical question and the results

Chapter 9 gave the force that a removed cap of directions exerts on a target: $\sigma_2 q\,\Omega_{\rm proj}$, with the shadow of body 1 treated as a cap about the axis. The target is not a point. A direction inside the cap blocks only the part of the target's cross-section that the shadow covers, and a direction just outside the cap can still block a sliver. This chapter derives the projected area and the solid-angle deficit with the overlap of a finite shadow and a finite target kept exactly, the union that replaces a sum when two shadows overlap, and the engine's discretisation of the geometry.

**Results of this chapter.**

1. The exact occlusion force of two spheres, with the overlap of shadow and target kept at every direction, equals the Law III form for every separation from contact outward and for spheres of any radii: $F=\tfrac\pi4U\,R_1^2R_2^2/r^2$ for $r\ge R_1+R_2$ (Proposition 10.1), confirmed in 20 cases to $2.9\times10^{-13}$. The result is symmetric in the two bodies, so Newton's third law holds for finite bodies.
2. For bodies of any shape the far-field force is $F=qA_1A_2/r^2$ with $A_i$ the projected areas along the axis, and for random orientations the mean projected area of a convex body is $S/4$ (Proposition 10.2). The orientation-mean coefficient is $US_1S_2/(64\pi r^2)$, which equals the sphere result for spheres; verified for a cube, a cylinder and a sphere to $6\times10^{-16}$.
3. The overlap of two caps of directions has the closed form (10.6), and the union replaces the sum when shadows overlap; the closed form was confirmed by two independent routes ($8.2\times10^{-8}$ and $1.5\times10^{-3}$).
4. The engine's seven-circle representation has exact geometry (weights summing to 1, tangent discs, coverage $7/9$) and a disc quadrature accurate to $6.3\times10^{-8}$ at $d=R$ and $10^{-11}$ from $d=2R$.

![Impression 10.1: two solid spheres in an isotropic arrival; the facing sides receive fewer arrivals](../figures/ch10_imp1.svg)

*Impression 10.1. Artist's impression: schematic, not to scale, not data. Each solid body is struck from every direction except those its neighbour removes; the unremoved arrivals push the two bodies toward one another.*

![Figure 10.1: flowchart from the shadow premise to the exact two-sphere force](../figures/ch10_fig1.svg)

*Figure 10.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

## 10.2 Premises

Premises P1–P8 are those of Chapters 4 and 9. One is added.

| id | premise | source |
| --- | --- | --- |
| P9 | A solid form blocks every ray whose line passes through its projected outline; nothing that meets the form passes it. The form is the hard, present, occluding concentration of Chapter 1, and its shadow on a plane perpendicular to the ray is its projected outline. | matter is substantive |

The response model of Chapter 9 (an absorbing or specular target) applies unchanged: the coefficients below are properties of the geometry under that model.

## 10.3 Projected area and solid angle of a sphere

A sphere of radius $R$ at distance $r\ge R$ casts, along each direction, a disc of radius $R$ in the plane perpendicular to the ray, and subtends the cap of half-angle $\sin\eta=R/r$ about its centre. The two measures of Chapter 9 are

$$\Omega_{\rm cap}=2\pi\Big(1-\sqrt{1-R^2/r^2}\Big),\qquad \Omega_{\rm proj}=\int_{\rm cap}\mu\,d\Omega=\frac{\pi R^2}{r^2}. \tag{10.1}$$

The first is the solid angle in the ordinary sense and the second is the cosine-weighted measure that enters the axial force. They agree to $x/4$, $x=R^2/r^2$, in the far field and differ by a factor 2 at contact (Chapter 9, Section 9.7).

## 10.4 Overlap of two discs

Two discs of radii $R_1$ and $R_2$ whose centres are a distance $d$ apart overlap in the area

$$A_{\rm ov}(d)=\begin{cases}\pi\min(R_1,R_2)^2,&d\le|R_1-R_2|,\\[1mm]
R_1^2\alpha_1+R_2^2\alpha_2-\tfrac12\sqrt{(-d+R_1+R_2)(d+R_1-R_2)(d-R_1+R_2)(d+R_1+R_2)},&|R_1-R_2|<d<R_1+R_2,\\[1mm] 0,&d\ge R_1+R_2,\end{cases} \tag{10.2}$$

with $\cos\alpha_1=(d^2+R_1^2-R_2^2)/(2dR_1)$ and $\cos\alpha_2=(d^2+R_2^2-R_1^2)/(2dR_2)$. Known answers reproduced by the instrument (V1): two unit circles at $d=1$ give $2\pi/3-\sqrt3/2=1.2283696986$; $d=0$ gives $\pi$; $d\ge2$ gives $0$; a unit circle inside a circle of radius 2 gives $\pi$.

Integrating the overlap over every displacement of one disc relative to the other counts each pair of points once:

$$\int_{\mathbb R^2}A_{\rm ov}(|\vec x|)\,d^2x=A_1A_2=\pi R_1^2\cdot\pi R_2^2, \tag{10.3}$$

the convolution identity of two indicator functions; it holds for the projected outlines of any two shapes, with $A_i$ their areas.

![Figure 10.2: overlap area of two discs against centre separation](../figures/ch10_fig2.svg)

*Figure 10.2. The overlap area (10.2) for two unit discs and for radii 2 and 1, 121 points of the instrument (test G1). The overlap equals the area of the smaller disc until the centres are $|R_1-R_2|$ apart and vanishes at $R_1+R_2$; the marked value is the known answer of test V1.*

## 10.5 The exact occlusion force of two spheres

![Figure 10.3: the plane perpendicular to a ray, and the side view that fixes the projected separation u](../figures/ch10_fig3.svg)

*Figure 10.3. Diagram. Left: the projected outlines of body 1 (radius $R_1$) and the target (radius $R_2$) on the plane perpendicular to a ray; their centres are $u=r\sin\gamma$ apart and the shaded lens is $A_{\rm ov}(u)$ of (10.2), here $0.3813$ for $(R_1,R_2,u)=(1,0.6,1.1)$. Right: the ray $\hat n$ at angle $\gamma$ to the axis; $u$ is the distance of the centre of body 1 from the ray.*

Let the target be a sphere of radius $R_2$ at the origin and the shadowing body a sphere of radius $R_1$ at distance $r$ along the axis, $r\ge R_1+R_2$. A direction $\hat n$ at angle $\gamma$ to the axis carries the content $q\,d\Omega$ per unit area. Without body 1 the bundle of rays along $\hat n$ that strikes the target has the cross-section $\pi R_2^2$. With body 1 present, the part $A_{\rm ov}(r\sin\gamma)$ of that cross-section is blocked, because the projected centres are $r\sin\gamma$ apart (P9). Each removed element exerts the force $q\,d\Omega\,A_{\rm ov}$ along $-\hat n$ on an absorbing or specular sphere, and its axial component carries the factor $\cos\gamma$. With $d\Omega=2\pi\sin\gamma\,d\gamma$ and $u=r\sin\gamma$, so that $\cos\gamma\,d\gamma=du/r$,

$$F=q\int_0^{\gamma_{\max}}2\pi\sin\gamma\cos\gamma\,A_{\rm ov}(r\sin\gamma)\,d\gamma=\frac{2\pi q}{r^2}\int_0^{\min(R_1+R_2,\;r)}u\,A_{\rm ov}(u)\,du. \tag{10.4}$$

*Proposition 10.1.* For $r\ge R_1+R_2$ the upper limit of (10.4) is $R_1+R_2$, beyond which $A_{\rm ov}=0$, so the integral extends over the whole plane and by (10.3)

$$\boxed{\,F=\frac{q}{r^2}\,\pi R_1^2\cdot\pi R_2^2=\frac{\pi}{4}\,U\,\frac{R_1^2R_2^2}{r^2}\quad\text{for every }r\ge R_1+R_2,\,}\qquad q=\frac U{4\pi}. \tag{10.5}$$

The Law III form carries no finite-body correction down to contact, for spheres of any radii. The cosine weight, the partial coverage of the target's cross-section by directions outside the point-source cap, and the loss of coverage by directions inside it cancel exactly. The result is symmetric in the two bodies, so the force on body 1 from the shadow of body 2 is equal and opposite: Newton's third law holds for finite bodies as it does for points.

*Executed (tests T3, E2).* Quadrature of (10.4), split at the breakpoints $|R_1-R_2|$ and $R_1+R_2$, for the pairs $(R_1,R_2)=(1,1),(1,0.2),(3,1),(1,3)$ and $r/(R_1+R_2)=1,\,1.05,\,2,\,10,\,100$ gave $F/(q\pi^2R_1^2R_2^2/r^2)=1$ in all twenty cases, the worst deviation being $2.9\times10^{-13}$ (the quadrature is valid to that level). The exchange $R_1\leftrightarrow R_2$ left the force unchanged to $4.4\times10^{-16}$ in nine cases.

| bodies | $r/(R_1+R_2)$ | $F/F_{\rm LawIII}$ |
| --- | --- | --- |
| $(1,1)$ | 1 (contact) | $1.000000000000$ |
| $(1,1)$ | 10 | $1.000000000000$ |
| $(1,0.2)$ | 1 | $1.000000000000$ |
| $(1,0.2)$ | 10 | $1.000000000000$ |
| $(3,1)$ | 1 | $1.000000000000$ |
| $(3,1)$ | 10 | $1.000000000000$ |
| $(1,3)$ | 1 | $1.000000000000$ |
| $(1,3)$ | 10 | $1.000000000000$ |

Table 10.1. The finite-body force relative to the Law III form, executed. The domain of (10.5) is $r\ge R_1+R_2$: the bodies do not overlap.

![Figure 10.4: cumulative fraction of the axial force against the shadow-plane radius](../figures/ch10_fig4.svg)

*Figure 10.4. How (10.5) arises. The fraction $C(u)=2\pi\int_0^u u'A_{\rm ov}(u')\,du'\big/\pi^2R_1^2R_2^2$ of the axial force accumulated within shadow-plane radius $u$, for three radius pairs (91 points, test G2). Every pair reaches $C=1$ at $u=R_1+R_2$ (worst deviation $2.9\times10^{-13}$ beyond it), which is the radial form of (10.3); for $r\ge R_1+R_2$ the whole accumulation lies inside the plane that the geometry provides.*

*Relation to Chapter 9.* The argument of Chapter 9 took the shadow as a cap about the axis as seen from the centre of the target and treated every direction inside it as blocking the whole cross-section. That is exact for a target of negligible size at every $r\ge R_1$. For a finite sphere the partial coverage matters direction by direction, and Proposition 10.1 shows that the two effects cancel in the total: (9.10) holds for a finite target for every $r\ge R_1+R_2$.

**Bodies of any shape.** The identity (10.3) holds for any two outlines, and it fixes the far field. For two bodies whose centres are far apart compared with their sizes, the directions that matter lie within a small angle of the axis, the weight $\cos\gamma\to1$, and the shadow and the target are their projections along the axis. Then

$$F\;\simeq\;\frac{q}{r^2}\,A_1(\hat z)\,A_2(\hat z)\qquad(r\gg R_1,R_2), \tag{10.7}$$

with $A_i(\hat z)$ the area of body $i$ projected along the axis and $q=U/4\pi$ as before. For two spheres $A_i=\pi R_i^2$ and (10.7) is exact for every $r\ge R_1+R_2$. For a non-spherical form the force depends on its orientation through $A_i(\hat z)$, and the finite-distance correction is the direction-resolved overlap of (10.4) taken without the spherical reduction.

*Proposition 10.2 (orientation mean).* For a convex body of surface area $S$ the projected area along a direction $\hat n$ is $A(\hat n)=\tfrac12\oint|\hat n\cdot\hat m|\,dS$, where $\hat m$ is the outward normal, and its mean over directions is

$$\langle A\rangle=\tfrac12\,S\,\langle|\mu|\rangle=\frac S4. \tag{10.8}$$

For independent random orientations of the two bodies the far-field force averages to $\langle F\rangle=q\,\tfrac{S_1}{4}\tfrac{S_2}{4}/r^2=US_1S_2/(64\pi r^2)$, which for spheres ($S=4\pi R^2$) is $\tfrac\pi4U\,R_1^2R_2^2/r^2$.

*Proof.* Each patch $dS$ projects to the area $|\hat n\cdot\hat m|\,dS$, and every point of the shadow is covered twice by a convex surface (once entering, once leaving), which gives the factor $\tfrac12$. The mean of $|\mu|=|\cos\theta|$ over the sphere is $\tfrac12$. $\square$

The instrument evaluated the sphere average of the projected area with composite Gauss–Legendre quadrature split at the kinks of the integrands (E1): the unit cube, $A=|n_x|+|n_y|+|n_z|$, gave $1.500000000000=S/4$ with $S=6$; the cylinder $a=1$, $h=2$, $A=\pi|\cos\theta|+4\sin\theta$, gave $4.712388980385=3\pi/2=S/4$ with $S=6\pi$; and the sphere of radius 1 gave $\pi$; all to $6\times10^{-16}$. The same theorem fixes the interception cross-section of a cubic cell of edge $\ell$ (Chapter 4, Section 4.10): the projected area $\ell^2(|n_x|+|n_y|+|n_z|)$ lies between $\ell^2$ (face-on) and $\sqrt3\,\ell^2=1.732051\,\ell^2$ (corner-on), since $|n|_2\le|n|_1\le\sqrt3\,|n|_2$, and its orientation mean is $3\ell^2/2$.

## 10.6 Overlapping shadows

When two bodies shadow one target in nearby directions, their shadows overlap and the removed directions are the union, not the sum. Two caps of half-angles $a$ and $b$ whose axes subtend $\delta$ overlap in the solid angle

$$\Omega_\cap=2\pi-2\cos a\,\arccos\frac{\cos b-\cos a\cos\delta}{\sin a\sin\delta}-2\cos b\,\arccos\frac{\cos a-\cos b\cos\delta}{\sin b\sin\delta}-2\arccos\frac{\cos\delta-\cos a\cos b}{\sin a\sin b} \tag{10.6}$$

for $|a-b|<\delta<a+b$, equal to the smaller cap for $\delta\le|a-b|$ and to zero for $\delta\ge a+b$. The union is $\Omega_\cup=\Omega_1+\Omega_2-\Omega_\cap$.

The closed form was checked on known answers (V2): coincident caps return the cap area, nested caps the smaller cap, tangent caps zero, and two hemispheres whose axes subtend $90^\circ$, $60^\circ$ and $180^\circ$ return $\pi$, $4\pi/3$ and $0$. It was then compared with two independent routes for eight configurations. Integration of the azimuthal width of one cap inside the other over the polar angle agreed to $8.2\times10^{-8}$ in the worst case, and a $3000\times6000$ equal-area grid count agreed to $1.5\times10^{-3}$ for three configurations (test T1).

| axes separated by | $\Omega_\cap$ (sr) | $\Omega_\cup$ (sr) | sum of independent shadows overstates $\Omega_\cup$ by |
| --- | --- | --- | --- |
| $0^\circ$ (nested) | $8.6109\times10^{-3}$ | $2.3909\times10^{-2}$ | $36.0\%$ |
| $4^\circ$ | $5.5515\times10^{-3}$ | $2.6969\times10^{-2}$ | $20.6\%$ |
| $7^\circ$ | $7.6756\times10^{-4}$ | $3.1753\times10^{-2}$ | $2.4\%$ |
| $8^\circ$ (tangent) | $0$ | $3.2520\times10^{-2}$ | $0$ |
| $9^\circ$ | $0$ | $3.2520\times10^{-2}$ | $0$ |

Table 10.2. Caps of half-angle $5^\circ$ and $3^\circ$ (test T2). The bounds $\max(\Omega_1,\Omega_2)\le\Omega_\cup\le\Omega_1+\Omega_2$ held in every case with strict inequality on the right exactly for $\delta<8^\circ$.

A third body between two others therefore does not subtract its full shadow twice, and the interaction of a pair is changed by a third body by the overlap of the shadows on the receiver, not by their sum (Chapter 35).

## 10.7 The engine's discretisation

The engine represents each body in the many-body routines by seven circular channels (`sdt/occlusion.hpp`; the spherical form is `occlusion_sphere.hpp`): a central disc and a ring of six, each of radius $R/3$, weighted $1/9$ for the central channel and $4/27$ for each ring channel.

Executed (test T4): the weights sum to $1$; the ring centres lie at $2R/3$ from the centre and adjacent ring centres are $2R/3$ apart, so the seven discs are tangent to one another; the outermost point of the ring discs reaches $R$; and the seven discs cover $7/9=0.7778$ of the projected area $\pi R^2$. The weights are normalised to the whole outline, so the ring channels carry $4/3$ of their own area to represent the gaps. A disc is integrated by a fixed rule of 6 Gauss–Legendre radial and 16 azimuthal nodes; its weights sum to $\pi R^2$ to $8.5\times10^{-16}$. For the apparent solid angle of a face-on disc, `disc_solid_angle` against the exact `axial_disc_solid_angle` $=2\pi(1-d/\sqrt{d^2+R^2})$ gave relative errors

| $d/R$ | 0.5 | 1 | 2 | 5 | 10 | 100 |
| --- | --- | --- | --- | --- | --- | --- |
| relative error | $1.2\times10^{-5}$ | $6.3\times10^{-8}$ | $1.2\times10^{-11}$ | $6\times10^{-15}$ | $4\times10^{-15}$ | $7.7\times10^{-13}$ |

Table 10.3. Accuracy of the engine's disc quadrature (below $10^{-3}$ for $d\ge R$).

| $d/R$ | exact axial form $2\pi(1-d/\sqrt{d^2+R^2})$ (sr) | engine quadrature, 6 × 16 nodes (sr) | relative difference | label |
| ---: | ---: | ---: | ---: | --- |
| 0.5 | 3.473259414763 | 3.473218992211 | $1.16\times10^{-5}$ | DERIVED / COMPUTED |
| 1 | 1.840302369021 | 1.840302485228 | $6.31\times10^{-8}$ | DERIVED / COMPUTED |
| 2 | 0.6633335223470 | 0.6633335223552 | $1.23\times10^{-11}$ | DERIVED / COMPUTED |
| 5 | 0.1220152131742 | 0.1220152131742 | $6.0\times10^{-15}$ | DERIVED / COMPUTED |
| 10 | 0.03118225355492 | 0.03118225355492 | $4.2\times10^{-15}$ | DERIVED / COMPUTED |
| 100 | $3.141357053772\times10^{-4}$ | $3.141357053774\times10^{-4}$ | $7.7\times10^{-13}$ | DERIVED / COMPUTED |

Table 10.4. Comparison: the apparent solid angle of a face-on disc by the exact closed form and by the engine's fixed quadrature (test T4). The quadrature is the engine's representation of every body in many-body sums; the closed form is the geometry of Section 10.3.

How the seven-channel approximation compares with the exact sphere–sphere geometry of Section 10.5 in a force calculation is the subject of Chapter 35.

## 10.8 Input ledger

| quantity | role | label |
| --- | --- | --- |
| (10.1)–(10.8), Propositions 10.1–10.2 | overlap geometry, exact sphere force, far field, orientation mean | DERIVED (exact) |
| Tables 10.1–10.3 and the executed agreements | quadrature results | COMPUTED |

All executed values of this chapter are DERIVED (exact geometry) or COMPUTED by quadrature; no measured input enters.

## 10.9 The next horizon

* **Other responses (Chapter 9, Section 9.11).** Proposition 10.1 is stated for an absorbing or specular target. The operator-level account of the response fixes the coefficient for a diffusely scattering target (Chapter 9, Proposition 9.3), and the same overlap integral then carries over.
* **Many bodies (Chapter 35).** The pair result extends through the union measure of Section 10.6: a third body changes a pair's interaction by the overlap of the shadows on the receiver.
* **Non-spherical forms (Chapters 18 and 30).** The far field (10.7) and the orientation mean (10.8) take the proton's trefoil and nuclei through their projected and surface areas; the direction-resolved overlap beyond leading order is the natural next calculation.
* **The seven-circle model.** Derive its weights from the exact sphere geometry and set a force calculation beside Proposition 10.1 (Chapter 35).
* **Atomic and nuclear separations (Chapter 18).** The boundary radii $R_p$ and $r_e$ lie many orders of magnitude inside the separations of interest, so (10.5) applies there without a contact correction.

## 10.10 Implementation and verification

```
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch10_occlusion_geometry -Promote
```

The instrument carries V1–V2 (instrument validation on known answers: the planar and spherical lens), T1–T4 (the spherical lens against two independent routes, the union of two shadows, the finite-body force, the engine's quadrature and seven-circle geometry), E1–E2 (the Cauchy mean projected area, the symmetry of the force) and G1–G2 (the data of Figures 10.2 and 10.4). All 36 checks are met (`validation/ch10_output.txt`). Figures 10.2 and 10.4 are drawn by `tools/sb_figs.py` from `figures/data/ch10_fig2.csv` and `ch10_fig4.csv`; Figure 10.1 by `tools/sb_diagram.py`; Figure 10.3 and Impression 10.1 by `figures/impressions_src/ch10_fig3_and_imp1.py`.

## 10.11 Exercises and answers

**Exercise 1.** Find the overlap of two unit discs whose centres are one radius apart.

*Answer.* $\alpha_1=\alpha_2=\arccos\tfrac12=\pi/3$. $A=2\cdot\pi/3-\tfrac12\sqrt{1\cdot1\cdot1\cdot3}=2\pi/3-\sqrt3/2=1.22837$.

**Exercise 2.** Prove (10.3).

*Answer.* Write $A_{\rm ov}(\vec x)=\int 1_{D_1}(\vec y)\,1_{D_2}(\vec y-\vec x)\,d^2y$. Integrating over $\vec x$ and exchanging the order, $\int d^2y\,1_{D_1}(\vec y)\int d^2x\,1_{D_2}(\vec y-\vec x)=A_1A_2$.

**Exercise 3.** Use Proposition 10.1 to find $F$ for two equal spheres of radius $R$ at contact, in units of $q\pi^2R^2$.

*Answer.* $r=2R$: $F=q\pi^2R^4/(4R^2)=q\pi^2R^2/4$, one quarter of $q\pi^2R^2$.

**Exercise 4.** For caps of $5^\circ$ and $3^\circ$ whose axes subtend $4^\circ$, by what percentage does the sum of independent shadows overstate the union?

*Answer.* $(3.2520-2.6969)\times10^{-2}/(2.6969\times10^{-2})=20.6\%$ (Table 10.2).

**Exercise 5.** Show that the seven tangent discs of radius $R/3$ cover $7/9$ of the outline.

*Answer.* Seven discs of area $\pi R^2/9$ each total $7\pi R^2/9$, the fraction $7/9=0.7778$ of $\pi R^2$.

**Exercise 6.** Prove (10.8) for a convex body and evaluate it for the unit cube.

*Answer.* A convex surface covers each point of its shadow twice, so $A(\hat n)=\tfrac12\oint|\hat n\cdot\hat m|\,dS$; the mean of $|\cos\theta|$ over directions is $\tfrac12$, so $\langle A\rangle=S/4$. For the unit cube $S=6$ and $\langle A\rangle=3/2$, between the face-on value 1 and the corner-on value $\sqrt3=1.732$.

**Exercise 7.** Find the orientation-mean coefficient $\langle F\rangle r^2/U$ for two unit cubes and compare it with two spheres of the same surface area.

*Answer.* $S_1S_2/(64\pi)=36/(64\pi)=0.17905$. Spheres with $S=6$ have $R^2=6/(4\pi)=0.47746$, and $\tfrac\pi4R^4=\tfrac\pi4(0.47746)^2=0.17905$: equal, as (10.8) states.

**Exercise 8.** Why does the integral of (10.4) change character for $r<R_1+R_2$?

*Answer.* The upper limit $u=r\sin\gamma\le r$ truncates the plane integral of (10.3) at $u=r$, which for $r<R_1+R_2$ lies inside the support of $A_{\rm ov}$. The bodies would then overlap, which the model excludes.

## 10.12 Results and connections

Established in this chapter: the overlap of two discs and the convolution identity; the exact occlusion force of two spheres in the parallel-ray model, equal to the Law III form for every separation from contact outward and symmetric in the two bodies; the far-field force of bodies of any shape in terms of their projected areas and its orientation mean $US_1S_2/(64\pi r^2)$; the closed form for the overlap and union of two caps of directions, with independent confirmation; and the geometry and accuracy of the engine's seven-circle representation.

Chapter 11 sets (10.5) against the engine's Law III with $P_{\rm eff}$. Chapter 35 uses the union measure and the seven-circle model for many bodies. Chapter 18 returns to the shape of the proton.
