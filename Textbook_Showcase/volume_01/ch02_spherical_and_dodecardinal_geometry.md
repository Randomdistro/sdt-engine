# Chapter 2 — Spherical and Dodecardinal Geometry

*Volume I — Ontology, Geometry and Admissible States.*
Edition of 18 November 2026. Notation: $\mathrm{Om}=R/k^2$ and $k=c/v$ as in the production default of `NOTATION_LEDGER.md`; they enter Section 2.6 only. Executable companion: `examples/ch02_spherical_and_dodecardinal_geometry.cpp`; output of record: `validation/ch02_output.txt` (77 checks, all met).

## 2.1 The physical question and the results

A statement of SDT locates things: a body, a receiver, a shadow. The location is a fact about the medium. The coordinates that express it are a choice, and a choice can introduce structure the medium does not have: a pole, a seam in the azimuth, a centre where the chart fails. This chapter fixes the geometry in which the later chapters state positions and directions, and separates the quantities that belong to the geometry (separation, solid angle, chord) from those that belong to the chart (the pole, the seam).

The engine states every place as a radius and a direction, a direction as a place of radius 1, and a vector as a place whose radius is its magnitude (`sdt/sphere_frame.hpp`). Nothing in it takes a direction apart into components. The chapter derives the three primitives that carry all of its geometry, establishes their conditioning across the whole range of arguments, and develops the symmetric direction sets used in the packing and atomic chapters.

**Results of this chapter.**

1. Separation, chord and bearing follow from one five-part construction (2.3). The engine's separation is exact to the last digit from $10^{-10}$ rad to $10^{-2}$ rad, and within $2.22\times10^{-16}$ rad of the true angle at every tested distance from the antipode, $10^{-10}\ldots10^{-2}$ rad (Table 2.2).
2. Three independent routes to the solid angle of a spherical triangle agree to $2.0\times10^{-14}$ over 40 triangles; the finite-source cap $\Omega_{\rm cap}=2\pi(1-\cos\eta)$ carries the exact correction series to the point-source value $\pi a^2/d^2$ (2.6).
3. The two symmetric twelve-direction sets (the cuboctahedral set of the source definition and the icosahedral set) each divide the sphere into twelve cells of equal solid angle $\pi/3$, with Euler counts $(V,E,F)=(14,24,12)$ and $(20,30,12)$. Twelve $30^\circ$ contact caps cover the fraction $6(1-\sqrt3/2)=0.803848$ of the directions; the cuboctahedral caps are tangent.
4. The engine's seat arrangement for multi-electron closure has the pair-angle census $60^\circ\times6$, $90^\circ\times12$, $120^\circ\times6$, $180^\circ\times4$.
5. The circular branch is confined to $r\ge\mathrm{Om}$, and a divergent azimuthal rate at the pole carries no divergent motion.

![Impression 2.1: a central solid sphere with its twelve contact neighbours on the cuboctahedral directions, arrivals pushing inward](../figures/ch02_imp1.svg)

*Impression 2.1. Artist's impression: schematic, not to scale, not data. A central solid sphere with its twelve contact neighbours on the cuboctahedral directions; three neighbours on the near side are omitted so that the centre shows. Arrivals push inward from outside.*

![Figure 2.1: flowchart from a place on the sphere to the symmetric direction sets](../figures/ch02_fig1.svg)

*Figure 2.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

## 2.2 Conventions and premises

* **Locus.** A place is $(r,\theta,\phi)$ with $r>0$, $\theta\in[0,\pi]$ measured from the pole and $\phi\in(0,2\pi]$ about it. A whole turn is $2\pi$ and never $0$. A polar angle past $\pi$ is carried over the pole and the azimuth turned by $\pi$. The data type's domain is $r>0$ (test V2: radius $0$, $-1$, NaN and infinity each raise a domain error; $\phi=0$ is stored as $2\pi$; $\theta=\pi+0.3$ becomes $\pi-0.3$ with $\phi$ advanced by $\pi$). This is a property of the data type, not a statement about the medium (Section 2.6).
* **Bearing.** The heading of a great circle at a place: $0$ toward the pole, $+\pi/2$ toward increasing $\phi$.
* **Premise.** Euclidean three-dimensional geometry holds locally across the domain of interest. The consequence of Chapter 1, Section 1.5 identifies this geometry with the statistically isotropic average structure; the geometry of this chapter assumes it.

## 2.3 Separation and chord distance

Let $A=(r_1,\theta_1,\phi_1)$ and $B=(r_2,\theta_2,\phi_2)$ and let $\psi$ be the angle between their directions. The law of cosines on the unit sphere gives $\cos\psi=\cos\theta_1\cos\theta_2+\sin\theta_1\sin\theta_2\cos\Delta\phi$. Written with half-angles, using $\cos\psi=1-2\sin^2(\psi/2)$ and $\cos\Delta\theta=1-2\sin^2(\Delta\theta/2)$,

$$\sin^2\frac\psi2=\sin^2\frac{\Delta\theta}{2}+\sin\theta_1\sin\theta_2\,\sin^2\frac{\Delta\phi}{2}. \tag{2.1}$$

The straight distance between the two places follows from the triangle they make with the centre, $d^2=r_1^2+r_2^2-2r_1r_2\cos\psi$. Substituting the half-angle form and collecting the radial difference,

$$d^2=(r_2-r_1)^2+4r_1r_2\sin^2\frac\psi2. \tag{2.2}$$

Both terms are non-negative, so no cancellation occurs between nearly equal large squares of the radii.

**The five-part form.** Place $A$ on the $xz$-plane. Its radial unit vector is $\hat a=(\sin\theta_1,0,\cos\theta_1)$, and the unit vectors toward increasing $\theta$ and $\phi$ are $\hat e_\theta=(\cos\theta_1,0,-\sin\theta_1)$ and $\hat e_\phi=(0,1,0)$. The unit vector toward $B$ is $\hat b=(\sin\theta_2\cos\Delta\phi,\ \sin\theta_2\sin\Delta\phi,\ \cos\theta_2)$, with components

$$C=\hat b\cdot\hat a=\cos\theta_1\cos\theta_2+\sin\theta_1\sin\theta_2\cos\Delta\phi,\quad
F=-\hat b\cdot\hat e_\theta=\sin\theta_1\cos\theta_2-\cos\theta_1\sin\theta_2\cos\Delta\phi,\quad
S=\hat b\cdot\hat e_\phi=\sin\theta_2\sin\Delta\phi .$$

Since $\hat b$ is a unit vector, $C^2+F^2+S^2=1$, so $\sin\psi=\sqrt{S^2+F^2}$ and

$$\psi=\operatorname{atan2}\!\big(\sqrt{S^2+F^2},\,C\big). \tag{2.3}$$

The same $S$ and $F$ give the bearing of $B$ from $A$, $\operatorname{atan2}(S,F)$. For 200 random pairs of places the instrument found $C^2+F^2+S^2=1$ to $4.4\times10^{-16}$ and (2.3) equal to the engine's separation to $3.3\times10^{-16}$ rad (E5).

**Conditioning.** The three forms (arccos of $C$; the haversine form $2\arcsin\sqrt{h}$ with $h$ the right side of (2.1); the five-part form (2.3)) are the same function in exact arithmetic and have different conditioning in double precision. Let $u\approx1.1\times10^{-16}$ be the rounding unit and $\varepsilon=\pi-\psi$ the distance from the antipode. A rounding error $\delta C\sim u$ in $C$ becomes $\delta\psi=\delta C/\sin\psi$; a rounding error in $h$ becomes $\delta\psi=\delta h/\sqrt{h(1-h)}$; the five-part form carries the absolute error $u$ of its numerator $\sqrt{S^2+F^2}$ into $\psi$ directly. To leading order the relative errors are:

| form | $\psi\to0$ | $\psi\to\pi$ (relative to $\varepsilon$) |
|---|---|---|
| arccos of $C$ | $u/\psi^2$ | $u/\varepsilon^2$ |
| haversine | $u/2$ | $2u/\varepsilon^2$ |
| five-part | $u/\psi$ | $u/\varepsilon$ |

Table 2.1. Error laws of the three forms. The haversine form is accurate from $\psi=0$ up to about one radian and the five-part form from there to the antipode; the engine selects the haversine value below 1 rad and the five-part value from there up (`Locus::angular_distance`, `sphere_frame.hpp:59`).

The instrument built pairs whose true separation follows from the stored inputs without a higher-precision library: pairs on one meridian for small $\psi$ ($\psi=\theta_B-\theta_A$, exact), and pairs on opposite meridian half-planes for $\psi$ near $\pi$ ($\psi=\theta_A+\theta_B$, evaluated by an error-free sum against a two-part $\pi$).

| separation | arccos form | haversine | engine `angular_distance` |
|---|---|---|---|
| $\delta=10^{-2}$ | $1.4\times10^{-13}$ | exact | exact |
| $10^{-4}$ | $2.6\times10^{-9}$ | exact | exact |
| $10^{-6}$ | $1.8\times10^{-4}$ | exact | exact |
| $10^{-8}$ | $1.0$ | exact | exact |
| $10^{-10}$ | $1.0$ | exact | exact |
| $\pi-\varepsilon$, $\varepsilon=10^{-2}$ | $1.1\times10^{-13}$ | $6.7\times10^{-14}$ | $2.2\times10^{-14}$ |
| $10^{-4}$ | $2.6\times10^{-9}$ | $2.9\times10^{-9}$ | $2.2\times10^{-12}$ |
| $10^{-6}$ | $4.4\times10^{-5}$ | $4.4\times10^{-5}$ | $2.2\times10^{-10}$ |
| $10^{-8}$ | $1.0$ | $2.0$ | $2.2\times10^{-8}$ |
| $10^{-10}$ | $1.0$ | $1.0$ | $2.2\times10^{-6}$ |

Table 2.2. Relative error of the separation (small $\delta$ rows) or of $\varepsilon=\pi-\psi$ (near-antipodal rows), executed (tests T1, T2). "Exact" means zero to the last digit; a relative error of $1.0$ means no correct digit.

![Figure 2.2: relative error of three separation forms against the distance from the antipode](../figures/ch02_fig2.svg)

*Figure 2.2. Relative error in $\varepsilon=\pi-\psi$ of the three separation forms against the distance from the antipode (5 rows, test T2; the values are the executed lines of the output of record). The arccos and haversine errors grow as $u/\varepsilon^2$ and $2u/\varepsilon^2$ (Table 2.1) until no digit is left; the engine's value follows $2.22\times10^{-16}/\varepsilon$, below the registered budget $50u/\varepsilon$ at every row.*

The measured values lie within the leading-order laws of Table 2.1: at $\varepsilon=10^{-4}$ the arccos and haversine forms give $2.6\times10^{-9}$ and $2.9\times10^{-9}$ against $u/\varepsilon^2=1.1\times10^{-8}$ and $2u/\varepsilon^2=2.2\times10^{-8}$, and from $\varepsilon=10^{-8}$ both have lost every digit, as the laws give a relative error of order one. The engine's column is $2.22\times10^{-16}/\varepsilon$ at every row, inside the registered budget $50u/\varepsilon$ ($5.5\times10^{-13}$ at the first row, $5.5\times10^{-5}$ at the last). Its absolute error in $\psi$ is $2.220\times10^{-16}$ rad at all five rows, half the spacing $4.44\times10^{-16}$ of double-precision numbers in $[2,4)$ (E1): near the antipode the accuracy of the separation is that of the representation of the returned angle, and no smaller error is available in double precision.

The same care applies to the chord. For two places of radius $6.371\times10^6$ m separated by a nominal $10^{-9}$ rad (the stored polar angles $1$ and $1+10^{-9}$ differ by $1.00000008\times10^{-9}$ rad), (2.2) gives $6.371000527\times10^{-3}$ m, which the engine's `distance_to` reproduces to the last digit (test T3).

## 2.4 Triangles and solid angle

Three directions enclose a spherical triangle. On the unit sphere its area, the solid angle $\Omega$ it subtends, equals its spherical excess:

$$\Omega=A+B+C-\pi. \tag{2.4}$$

Given only the sides $a,b,c$, with $s=(a+b+c)/2$, L'Huilier's formula gives $\tan(\Omega/4)=\sqrt{\tan\tfrac s2\tan\tfrac{s-a}2\tan\tfrac{s-b}2\tan\tfrac{s-c}2}$. Given only the three unit vectors, the Van Oosterom–Strackee form gives $\tan(\Omega/2)=|\hat a\cdot(\hat b\times\hat c)|/(1+\hat a\cdot\hat b+\hat b\cdot\hat c+\hat c\cdot\hat a)$.

The three routes were first validated on triangles with known answers (tests V1, V3). The octant triangle (the pole and two equator points a quarter turn apart) has three sides and three angles equal to $\pi/2$ and area $\pi/2$ sr; the engine's separations and bearings returned each to $1.4\times10^{-16}$ or better. The triangle of the pole and two equator points $2\pi/3$ apart has area $2\pi/3$, equal to the angle at the pole; the bearing route agreed to $2\times10^{-16}$. Applied to 40 pseudo-random triangles (minimum area 0.05 sr, longest side below 3 rad; 42 triples drawn), the excess from the engine's bearings agreed with the Cartesian reference to $1.3\times10^{-15}$ at worst and L'Huilier from the engine's sides to $2.0\times10^{-14}$ (T4). The engine's pair `relative_locus`, `step_locus` recovered the target to $3.1\times10^{-15}$ over 200 random pairs of places (T5).

**The finite-source cap.** For a circular cap of half-angle $\eta$ the band decomposition $d\Omega=d\mu\,d\phi$, $\mu=\cos\theta$, gives

$$\Omega_{\rm cap}=\int_0^{2\pi}\!\!d\phi\int_{\cos\eta}^{1}\!d\mu=2\pi(1-\cos\eta). \tag{2.5}$$

A sphere of radius $a$ seen from a centre distance $d>a$ has $\sin\eta=a/d$, so with $x=a^2/d^2$

$$\Omega_{\rm cap}=2\pi\Big(1-\sqrt{1-x}\Big)=\pi x\Big(1+\frac x4+\frac{x^2}{8}+\frac{5x^3}{64}+\cdots\Big). \tag{2.6}$$

The series follows from $\sqrt{1-x}=1-\tfrac x2-\tfrac{x^2}8-\tfrac{x^3}{16}-\tfrac{5x^4}{128}-\cdots$, and its leading term $\pi a^2/d^2$ is the point-source value. The engine's `law_III::solid_angle_cap` equals the closed form in (2.6), evaluated without cancellation, to $2.6\times10^{-16}$ at $a/d=1/2$, $2.2\times10^{-15}$ at $1/10$ and exactly at $3/4$ (E3):

| $a/d$ | $\Omega_{\rm cap}$ (sr) | $\pi a^2/d^2$ (sr) | ratio |
|---|---|---|---|
| 0.1 | 0.031494862 | 0.031415927 | 1.002513 |
| 0.5 | 0.841787214 | 0.785398163 | 1.071797 |
| 0.75 | 2.127248866 | 1.767145868 | 1.203777 |

Table 2.3. Finite-source cap against the point-source value (executed, E3).

![Figure 2.3: finite-source cap relative to the point-source value against a/d](../figures/ch02_fig3.svg)

*Figure 2.3. The finite-source cap relative to the point-source value, $\Omega_{\rm cap}/(\pi a^2/d^2)$, from the closed form (2.6) at $a/d=0.01,\dots,0.97$ (97 points), with the four-term series. The marked values are those of Table 2.3 (E3). The series follows the closed form to about $a/d=0.5$ and departs as the next term $7x^4/128$ grows.*

At $a/d=1/10$ the four terms of (2.6) give $0.031494861506$ against the exact $0.031494861523$, a relative difference of $5.5\times10^{-10}$, the size of the next term $7x^4/128$. The finite-source form precedes any inverse-square approximation (Chapters 9 and 10). Overlapping occulted regions need a union measure, since adding two caps' areas counts the overlap twice.

## 2.5 Dodecardinal sets

**The source definition.** A Helix-side header (`hsml_cpp/core/dodecardinal_frame.hpp`) defines the term as "the 1+12 cuboctahedral geometry: 12 cardinal direction points equidistant around 1 center point", the Vector Equilibrium. The engine's seat arrangement for multi-electron closure (APS14, `laws.hpp:1565`) is described separately below.

**Definition.** The *dodecardinal set* is the set of twelve directions $(\pm1,\pm1,0)/\sqrt2$ and their permutations: the vertices of a cuboctahedron, which are also the nearest-neighbour directions of a face-centred cubic arrangement.

*Proposition 2.1.* Each direction of the dodecardinal set has four others at $60^\circ$, two at $90^\circ$, four at $120^\circ$ and one antipode at $180^\circ$ (cosines $\tfrac12,0,-\tfrac12,-1$).

*Proof.* Take $v=(1,1,0)/\sqrt2$. Then $(1,0,\pm1)/\sqrt2$ and $(0,1,\pm1)/\sqrt2$ have dot product $\tfrac12$ with $v$ (four vectors at $60^\circ$); $(1,-1,0)/\sqrt2$ and $(-1,1,0)/\sqrt2$ have dot product $0$ (two at $90^\circ$); $(-1,0,\pm1)/\sqrt2$ and $(0,-1,\pm1)/\sqrt2$ have dot product $-\tfrac12$ (four at $120^\circ$); and $(-1,-1,0)/\sqrt2=-v$. The symmetry group of the set acts transitively on the twelve directions, so every direction has the same census. $\square$

**The contact shell as a cover of directions.** Twelve unit spheres touching a central unit sphere have centres at distance 2, so $\sin\eta=1/2$ and each subtends a cap of half-angle $\eta=30^\circ$, $\Omega_{\rm cap}=2\pi(1-\sqrt3/2)=0.84179$ sr (`law_III::solid_angle_cap(1,2)`, Table 2.3). For the dodecardinal set the nearest separation is exactly $60^\circ$, so neighbouring caps are tangent: the shell spheres touch, four others each, and the arrangement is rigid. The twelve caps do not overlap and cover

$$\frac{12\,\Omega_{\rm cap}}{4\pi}=6\Big(1-\frac{\sqrt3}{2}\Big)=0.803848 \tag{2.7}$$

of the sphere of directions. The remaining $0.196152$ ($2.465$ sr) lies in fourteen holes: eight triangular holes centred on $(\pm1,\pm1,\pm1)/\sqrt3$, each $\arccos(2/\sqrt6)=35.2644^\circ$ from three vertices ($5.2644^\circ$ beyond the caps), and six square holes centred on the axes, each $45^\circ$ from four vertices ($15^\circ$ beyond the caps). Executed (test T8): every direction showed exactly the multiplicities 4, 2, 4, 1 and no other angle; the worst deviation of any pair angle from $60^\circ$, $90^\circ$ or $120^\circ$ was $4.4\times10^{-16}$ rad; the minimum separation equalled $\pi/3$ to the last digit; the coverage equalled (2.7) to the last digit; and the hole counts were 8 and 6 with hole-to-vertex angles within $6.7\times10^{-16}$ rad of the closed forms.

![Figure 2.4: tangent caps on two great circles of the sphere of directions](../figures/ch02_fig4.svg)

*Figure 2.4. Diagram of the cover (2.7) on two great circles of the sphere of directions. Perpendicular to $[111]$ the circle passes through six vertices $60^\circ$ apart, and the $30^\circ$ caps are tangent and close it. Perpendicular to $[001]$ it passes through four vertices $90^\circ$ apart, leaving gaps of $30^\circ$ centred on the square holes, $45^\circ$ from the four nearest vertices and $15^\circ$ beyond the caps (test T8). Angles are drawn to scale.*

**The icosahedral set.** The twelve vertex directions of a regular icosahedron are the other symmetric twelve (Chapter 1, the twelve-around-one shell). Each has five neighbours at $\arccos(1/\sqrt5)=63.4349488^\circ$, five at $116.5650512^\circ$ and one antipode. The nearest separation exceeds $60^\circ$, so the $30^\circ$ caps do not touch and the shell leaves the gap (1.11) of Chapter 1; the covered fraction is the same (2.7), now in twenty triangular holes, each centred $\arccos\sqrt{(5+2\sqrt5)/15}=37.3774^\circ$ from its three vertices ($7.3774^\circ$ beyond the caps). Executed (test T6): the multiplicities 5, 5, 1 for every vertex, the neighbour angle to $1.3\times10^{-15}$ rad, the face-centre angle $0.6523581397844$ rad to $3.4\times10^{-16}$ and the coverage to the last digit.

*Proposition 2.2 (equal cells and Euler counts).* Each of the two sets divides the sphere of directions into twelve cells of equal solid angle $\pi/3=1.047198$ sr, the set of points nearer to one direction than to any other. The cuboctahedral cells are spherical rhombi meeting at 14 vertices (the eight three-fold and six four-fold holes), the icosahedral cells are spherical pentagons meeting at 20 three-fold vertices, and the edge counts are $E=V+F-2=24$ and $30$.

*Proof.* The symmetry groups (the octahedral group of order 48 and the icosahedral group of order 120) act transitively on the twelve directions, so the cells are congruent, each $4\pi/12=\pi/3$. The edges of the cell tiling are the pairs of nearest neighbours: $12\cdot4/2=24$ for the cuboctahedral set and $12\cdot5/2=30$ for the icosahedral set. Euler's relation $V-E+F=2$ with $F=12$ then gives $V=14$ and $V=20$, which are the hole counts $8+6$ and $20$ of the tests. $\square$

The instrument counted the nearest-neighbour pairs (24 and 30), the mutually adjacent triples (8 and 20) and the square holes (6), and Euler's relation held for both sets (E2). On an equal-area grid of $2000\times4000$ cells in $(\mu,\phi)$, each cell assigned to the direction of greatest dot product, the twelve cells of the cuboctahedral set measured $1.047162\ldots1.047215$ sr and those of the icosahedral set $1.047178\ldots1.047212$ sr, within $3.4\times10^{-5}$ and $1.9\times10^{-5}$ of $\pi/3$ (E4). The grid assignment was first validated on two antipodal directions (each $2\pi$ sr, exact) and on the six axes (each $2\pi/3$ sr to $2.8\times10^{-5}$), test V5.

Both sets cover the same fraction of directions, because both are non-overlapping arrangements of the same twelve caps, each cap lying in its own cell and filling $\Omega_{\rm cap}/(\pi/3)=0.803848$ of it. They differ in contact and in symmetry. The cuboctahedral set touches and is the direction set of the face-centred cubic arrangement, whose relay front is anisotropic by $\sqrt2$ (Chapter 1, Table 1.2). The icosahedral set leaves the gap (1.11) of Chapter 1 and is the direction set from which an isotropic, space-occupying network is built (CONDENSA).

| | cuboctahedral (dodecardinal) set | icosahedral set |
|---|---|---|
| directions | $(\pm1,\pm1,0)/\sqrt2$ and permutations | the 12 vertices of the regular icosahedron |
| nearest separation | $60^\circ$ exactly | $63.4349488^\circ$ |
| neighbours of one direction | 4 at $60^\circ$, 2 at $90^\circ$, 4 at $120^\circ$, 1 at $180^\circ$ | 5 at $63.4349^\circ$, 5 at $116.5651^\circ$, 1 at $180^\circ$ |
| $30^\circ$ caps | tangent; rigid shell | do not touch; gap (1.11) |
| fraction of directions covered | 0.803848 | 0.803848 |
| holes | 14: 8 triangular ($35.2644^\circ$), 6 square ($45^\circ$) | 20 triangular ($37.3774^\circ$) |
| cells of equal solid angle $\pi/3$ | spherical rhombi | spherical pentagons |
| edges of the cell tiling $E$ | 24 | 30 |
| relay front (Chapter 1) | anisotropic by $\sqrt2$ (face-centred cubic) | direction set of the isotropic network |
| executed in | T8, E2, E4 | T6, E2, E4 |

Table 2.4. Comparison of the two symmetric twelve-direction sets, with the executed values of the tests named in the last row.

**The engine's seat arrangement.** For ten electrons `atomic::dodecardinal::make_seats` returns ten seats on eight distinct directions: the two poles, each used by two shells, and a ring of six at $60^\circ$ spacing offset by $\pi/6$. The pairwise angles among the eight distinct directions are $60^\circ$ (6 pairs), $90^\circ$ (12), $120^\circ$ (6) and $180^\circ$ (4: the pole pair and three ring antipodes), and none other (test T7). These are the separations that the resistance table of that header prices (`laws.hpp:1565–1575`); Chapter 29 takes up what they do.

## 2.6 The axis, physical azimuthal motion and the circular branch

The line element is $d\ell^2=dr^2+r^2d\theta^2+r^2\sin^2\theta\,d\phi^2$, so the speed with respect to a declared oscillator count $m$ is

$$v^2=\dot r^2+r^2\dot\theta^2+r^2\sin^2\theta\,\dot\phi^2,\qquad v_\phi=\rho\,\dot\phi,\quad \rho=r\sin\theta. \tag{2.8}$$

The coordinate angle $\phi$ is not a displacement; $\rho\dot\phi$ is. At the pole every azimuth is the same place, and a change of $\phi$ at $\rho=0$ moves nothing. A divergent angular rate does not imply a divergent motion. If $\dot\phi\sim\rho^{-p}$ as $\rho\to0$, then

$$|v_\phi|\sim\rho^{1-p}, \tag{2.9}$$

which tends to zero for $p<1$, to a finite limit for $p=1$ and to infinity for $p>1$. The exponent classifies a geometric limit.

For the circular branch of the shared law (Chapter 33), with a fixed source $\mathrm{Om}=R/k^2$, the orbital speed at reach $r$ is $v_{\rm orb}(r)=c\sqrt{\mathrm{Om}/r}$ and the angular rate along the orbit is

$$\dot\beta=\frac{v_{\rm orb}}{r}=c\sqrt{\mathrm{Om}}\;r^{-3/2}. \tag{2.10}$$

As $r\to0$ the product $r\dot\beta=c\sqrt{\mathrm{Om}/r}$ still diverges, so setting $r=0$ in the circular expression does not turn it into a slowly turning axial path. The requirement $v_{\rm orb}\le c$ confines the branch to

$$r\ge\mathrm{Om}. \tag{2.11}$$

Inside $\mathrm{Om}$ the circular branch gives way to a different trajectory class with its own response law, the one governed by the premise that increasing phase loading arrests movement before a physical infinity develops (Chapter 53). A smooth passage through the centre has finite speed there, even though a centre-based direction is undefined at the instant of crossing: the incoming and outgoing radial directions are antipodal, and a jump in the direction label is not a jump in velocity. A numerical representation of an exact crossing uses a chart centred elsewhere or an event representation, because the `Locus` type has the domain $r>0$ (V2).

## 2.7 Shell measures

The volume between radii $r_1<r_2$ is $\tfrac{4\pi}{3}(r_2^3-r_1^3)$. On a sphere of directions, $d\Omega=d\mu\,d\phi$ with $\mu=\cos\theta$, so bands of equal solid angle are bands of equal $\mu$ (Archimedes' hat-box property); (2.5) is its simplest use, and the equal-area grid of E4 is built on it. The quadratures of Chapter 9 integrate in $\mu$ for this reason. The number of cells at relay distance $d$ from a point is $4\pi d^2$ to leading order (Chapter 4), and on a regular lattice it differs from this by lattice-dependent terms (Chapter 1).

## 2.8 Input ledger

| quantity | role | label |
|---|---|---|
| separation, chord, bearing, (2.1)–(2.3) | geometric primitives | DERIVED (exact) |
| error laws of Table 2.1 | conditioning of the three forms | DERIVED (leading order) |
| Tables 2.1 and 2.3, $2.22\times10^{-16}$ rad, 40-triangle and 200-pair agreements | executed accuracy | COMPUTED |
| cap (2.5)–(2.7), pair-angle censuses, cell areas, Euler counts | direction-set geometry | DERIVED (exact) and COMPUTED |

No measured input enters this chapter. The coverage (2.7) uses `law_III::solid_angle_cap`, a geometric function of the engine.

## 2.9 The next horizon

* **Contact-direction statistics of the isotropic network.** Compute the distribution of nearest-neighbour directions in the periodic approximants of the corner-sharing hinge network (Chapter 1, Section 1.9) and compare it with the twelve-direction sets of Section 2.5, to fix which holes of the cell tiling act as interstitial sites (Chapter 22).
* **Trajectory class inside $\mathrm{Om}$ (task B).** Derive the response law of the centre-crossing class from the arrest premise, so that the continuation of a path through $r<\mathrm{Om}$ is a calculation (Chapter 53).

## 2.10 Implementation and verification

```
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch02_spherical_and_dodecardinal_geometry -Promote
```

The instrument carries V0–V3 and V5 (instrument validation on known answers: helpers, the octant triangle, the locus domain, the Van Oosterom–Strackee and pole triangles, the grid assignment), T1–T8 (the results of Sections 2.3–2.5) and E1–E5 (the half-ulp accuracy, the Euler counts, the cap series, the equal cells and the five-part components). All 77 checks are met (`validation/ch02_output.txt`).

## 2.11 Exercises and answers

**Exercise 1.** Derive (2.2) by the triangle law and by the half-angle identity, and give the limit for equal directions.

*Answer.* The triangle with the centre has sides $r_1$, $r_2$ and angle $\psi$ between them: $d^2=r_1^2+r_2^2-2r_1r_2\cos\psi$. Writing $\cos\psi=1-2\sin^2(\psi/2)$ gives $r_1^2+r_2^2-2r_1r_2+4r_1r_2\sin^2(\psi/2)=(r_2-r_1)^2+4r_1r_2\sin^2(\psi/2)$. For $\psi=0$, $d=|r_2-r_1|$.

**Exercise 2.** Classify the azimuthal speed in (2.9) for $p=\tfrac12,1,\tfrac32$.

*Answer.* $\rho^{1/2}\to0$; $\rho^0=$ constant; $\rho^{-1/2}\to\infty$.

**Exercise 3.** Explain why $r\to0$ in (2.10) differs from a centre-crossing trajectory.

*Answer.* The circular branch imposes a continually turning path set by a source law, with $r\dot\beta\propto r^{-1/2}$. An axial passage is a different path class whose response law is supplied by the arrest premise; the circular expression carries no information about it.

**Exercise 4.** Show $S^2+F^2=\sin^2\psi$.

*Answer.* $\hat a$, $\hat e_\theta$, $\hat e_\phi$ are orthonormal, so the unit vector $\hat b$ has $C^2+F^2+S^2=1$ with $C=\cos\psi$.

**Exercise 5.** Find the solid angle of the cap of a touching sphere in the contact shell, the covered fraction of the twelve, and the angle from a square-hole centre to its nearest vertices in the dodecardinal set.

*Answer.* $\sin\eta=1/2$, $\Omega=2\pi(1-\cos30^\circ)=0.84179$ sr; twelve give $10.1015$ sr of $4\pi=12.5664$, a fraction $0.803848$ covered and $0.196152$ open. A square-hole centre is an axis, say $(1,0,0)$; its nearest vertices $(1,\pm1,0)/\sqrt2$ and $(1,0,\pm1)/\sqrt2$ have cosine $1/\sqrt2$, so $45^\circ$, which is $15^\circ$ beyond the $30^\circ$ caps.

**Exercise 6.** Show that the relative error of $\psi$ from $\arccos(C)$ is of order $u/\psi^2$ for small $\psi$.

*Answer.* $C=1-\psi^2/2$, $dC/d\psi=-\sin\psi\approx-\psi$. A rounding error $u$ in $C$ gives $\delta\psi\approx u/\psi$, and $\delta\psi/\psi\approx u/\psi^2$. At $\psi=10^{-8}$ and $u=1.1\times10^{-16}$ this is $1.1$.

**Exercise 7.** Show that the twelve cells of either dodecardinal set have solid angle $\pi/3$ and that Euler's relation fixes the hole counts.

*Answer.* The symmetry group acts transitively on the twelve directions, so the cells are congruent, each $4\pi/12=\pi/3$. The cell tiling has $F=12$ faces and, since each direction has four (cuboctahedral) or five (icosahedral) nearest neighbours, $E=12\cdot4/2=24$ or $12\cdot5/2=30$ edges. Then $V=2+E-F=14$ or $20$, equal to $8+6$ and to the twenty triangular holes.

**Exercise 8.** Expand $\Omega_{\rm cap}=2\pi(1-\sqrt{1-x})$ for $x=a^2/d^2\ll1$ and evaluate it at $a/d=1/10$.

*Answer.* With $\sqrt{1-x}=1-\tfrac x2-\tfrac{x^2}{8}-\tfrac{x^3}{16}-\cdots$, $\Omega_{\rm cap}=\pi x\big(1+\tfrac x4+\tfrac{x^2}8+\tfrac{5x^3}{64}+\cdots\big)$. At $x=0.01$ the bracket is $1.002512578$ and $\Omega_{\rm cap}=0.0314159265\times1.002512578=0.0314948615$ sr, the value of Table 2.3.

## 2.12 Results and connections

Established in this chapter: the three geometric primitives of the engine (separation, chord, bearing) from their derivations; the error laws of three equivalent forms and the engine's accuracy for separations from $10^{-10}$ rad to within $10^{-10}$ rad of the antipode, with executed error tables; the validated equivalence of three routes to a triangle's solid angle; the finite-source cap with its series to the point-source value; the dodecardinal set of the source (the cuboctahedral 1+12 directions), its pair angles, its tangent contact caps, the uncovered fraction $0.196152$ in fourteen holes and its twelve equal cells, with the icosahedral comparator and the dual tilings of both; and the engine's seat arrangement with its pair angles.

Chapter 3 gives the relay kinematics that attaches durations to the geometry. Chapter 10 builds the union of occulted regions on the cap of (2.5). Chapter 29 uses the seat directions of Section 2.5. Chapter 58 returns to conditioning, including the poles.
