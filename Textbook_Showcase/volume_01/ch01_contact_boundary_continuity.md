# Chapter 1 — Contact-Boundary Continuity

*Volume I — Ontology, Geometry and Admissible States.*
Edition of 18 November 2026. Notation: this chapter uses none of the circulation-boundary symbols ($\mathrm{Om}$, $k$, $z$) of `NOTATION_LEDGER.md`. Executable companion: `examples/ch01_contact_boundary_continuity.cpp`; output of record: `validation/ch01_output.txt` (75 checks, all met).

## 1.1 The physical question and the results

Spatial Displacement Theory starts from a medium of contiguous spations and asks three things of it. What can change at a contact? What persists? What can be measured? This chapter fixes the starting statements, separates the posited from the derived, derives what the geometry of a gap-free contact network forces, and keeps apart three volumes that the engine's notation can blur.

The representation matters at the first step. A graph represents neighbourhood contact without asserting that space consists of abstract vertices. A pressure function describes a collective response without making a field a primitive. A spherical chart gives a locus without fixing a physical centre. Where this book writes an index $i$ for a spation or a function for a density, the index and the function are bookkeeping; the physical coupling is the contact boundary.

**Results of this chapter.**

1. Of the nine constitutional statements (R1–R6, M1–M3), seven are the posits from which the Six Laws are built; R6 (shell cancellation) is derived in Chapter 4 and M3 (the movement budget) is developed in Chapter 13. The inverse-square form of the interaction, the factor $1/3$ of isotropic stress, the Lorentz factor and mass follow without further posits (Table 1.1).
2. A causal limit, $|x_i-x_j|\le \ell\,d_G(i,j)$, holds on every contact graph (Proposition 1.1), and the minimal descriptor that separates compression from shear is the symmetric second-rank array, which splits into a one-component trace and a five-component deviator (Section 1.3).
3. The geometry of a gap-free network is exact and parameter-free. The tetrahedral dihedral angle is $\arccos(1/3)=70.528779^\circ$; five tetrahedra about an edge leave the deficit $\Delta=7.356103^\circ$; twelve touching spheres leave the icosahedral gap $g=0.102924$ radii; face-stacked tetrahedra form the Boerdijk–Coxeter helix with twist $\arccos(-2/3)=131.810315^\circ$; the diamond-limit corner-sharing network packs at $\pi\sqrt3/16=0.340087$ (Section 1.4). Each value is reproduced by a second route to better than $4.3\times10^{-15}$.
4. The anisotropy factor of nearest-neighbour relay on a regular lattice equals the circumradius-to-inradius ratio of its neighbour polytope: $\sqrt3$, $\sqrt2$, $\sqrt3$ for the simple, face-centred and body-centred cubic lattices (Proposition 1.3). The statistically isotropic network and its Euclidean average geometry follow in the consequence of Section 1.5.
5. Envelope, exclusion and engaged volumes are distinct quantities, and their executed cell counts are tabulated; the exclusion volumes of the proton and the electron stand in the ratio $m_p/m_e=1836.152673$ (Section 1.7).

![Impression 1.1: solid spations in contact, with a route of contacts highlighted and arrivals pushing on one boundary](../figures/ch01_imp1.svg)

*Impression 1.1. Artist's impression: schematic, not to scale, not data. Solid spations touch their neighbours; a change passes along a route of contacts, one hop per contact, and the arrivals push on the boundary of the medium.*

![Figure 1.1: flowchart from the posited statements to the consequences of the contact network](../figures/ch01_fig1.svg)

*Figure 1.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

## 1.2 Premises and their status

The constitution (`Theory/00_Ruleset.md`) lists nine axioms. Table 1.1 sets each beside the chapter that derives what follows from it.

| id | statement | status | where used |
|---|---|---|---|
| R1 | Space is a gap-free, contact-only relay medium | posited | all chapters |
| R2 | Transmission is nearest-neighbour only, at $c=\ell_P/t_P$ | posited | Ch 3, 14 |
| R3 | Every spation carries deformation content $\varepsilon$ | posited | Ch 4 |
| R4 | The lattice has $N=R_{\rm CMB}/\ell_P$ radial shells | posited (measured $R_{\rm CMB}$) | Ch 4 |
| R5 | At the Clearing all content was released isotropically | posited | Ch 4, 9 |
| R6 | Convergent arrival from shell $i$ preserves $\Phi=N\varepsilon$ | posited in the Ruleset; **derived** in Ch 4 from premises P1–P6 | Ch 4 |
| M1 | Matter is a persistent displacement of spations | posited | Ch 7, 12, 17 |
| M2 | Displaced spations circulate at $v_{\rm circ}\le c$ | posited | Ch 13 |
| M3 | $v_{\rm circ}^2+v^2=c^2$ | posited in the Ruleset; the budget is developed in Ch 13 | Ch 13 |

Table 1.1. Axioms of the Ruleset.

What follows from these, and is not posited separately, includes the inverse-square form of the interaction (Chapters 9–11), the factor $1/3$ of the isotropic stress (Chapter 9), the Lorentz factor (Law V, Chapter 13) and mass as an output (Law IV, Chapter 12). Anything assumed beyond Table 1.1 is stated where it enters. Chapter 4 assumes Euclidean geometry across the causal domain (its premise P5); Section 1.5 shows that this is a property of the medium's average structure and not of nearest-neighbour relay as such.

## 1.3 The contact description

Let the contact network admit the graph representation

$$\mathcal G=(\mathcal V,\mathcal E),\qquad i\sim j\iff (i,j)\in\mathcal E. \tag{1.1}$$

Let $\xi_i$ be a declared local deformation descriptor. A proposed update has the local form

$$\mathcal D\xi_i=\mathcal R_i\big(\xi_i,\{\xi_j: j\sim i\};\mathcal B\big), \tag{1.2}$$

with $\mathcal B$ the boundary conditions and $\mathcal D$ the change over a declared number of relay intervals. Equation (1.2) states locality. The operator $\mathcal R$ is supplied by a closed dynamical model (Chapters 14 and 16).

*Duration* in this book is an oscillator count. A detector adjacent to arriving material contacts the leading edge at one place and finishes when the material leaves at another; the order of the two contacts is the direction, and the number of cycles of a chosen oscillator between them is the duration. A relay interval is the cycle of the relay oscillator. With this count, nearest-neighbour transmission through a path of graph distance $d_G(i,j)$ gives the causal limit

$$m_{\rm arrive}-m_{\rm depart}\ \ge\ d_G(i,j), \tag{1.3}$$

where $m$ counts relay intervals. The bound holds when no shorter contact path exists and no pre-existing correlated response is counted as a transmitted influence; correlation and controllable communication receive separate operational definitions in Chapter 51.

*Proposition 1.1 (causal reach).* Let the contact graph be embedded in Euclidean space with $|x_i-x_j|\le\ell$ for every edge $i\sim j$. Then for any two sites

$$|x_i-x_j|\ \le\ \ell\,d_G(i,j), \tag{1.4}$$

and after $n$ relay intervals the region influenced by a site lies within Euclidean distance $n\ell$ of it. The relay speed has the ceiling $\ell/\tau$, with $\tau$ the relay interval; the constitutional value is $c=\ell_P/t_P$.

*Proof.* Take a shortest path $i=p_0\sim p_1\sim\dots\sim p_d=j$ with $d=d_G(i,j)$ edges. The triangle inequality gives $|x_i-x_j|\le\sum_{s=1}^{d}|x_{p_{s-1}}-x_{p_s}|\le d\,\ell$. By (1.3), influence from $i$ reaches only the sites with $d_G(i,j)\le n$ after $n$ intervals, and (1.4) bounds their Euclidean distance by $n\ell$. $\square$

**Descriptor sufficiency.** A scalar $\xi_i$ cannot distinguish isotropic compression from shear. The stress states $\mathrm{diag}(1,1,1)$ and $\mathrm{diag}(2,1,0)$ have the same trace, 3, and different deviators. A symmetric second-rank array $\xi$ splits uniquely into an isotropic part and a deviator,

$$\xi=\tfrac13(\operatorname{tr}\xi)\,\mathbb 1+s,\qquad s=\xi-\tfrac13(\operatorname{tr}\xi)\,\mathbb 1,\quad \operatorname{tr}s=0, \tag{1.5}$$

and the rotation-invariant content of $\xi$ is carried by three invariants,

$$I_1=\operatorname{tr}\xi,\qquad J_2=\tfrac12\operatorname{tr}s^2=\tfrac12|s|_F^2,\qquad J_3=\det s. \tag{1.6}$$

The array has six independent components: three principal values (equivalently $I_1$, $J_2$, $J_3$) and three angles that orient the principal axes. For $\mathrm{diag}(1,1,1)$ the deviator is zero; for $\mathrm{diag}(2,1,0)$ it is $\mathrm{diag}(1,0,-1)$ with $|s|_F=\sqrt2$ (E6). Under rotations the six-dimensional space of symmetric arrays decomposes into the trace (dimension 1) and the deviator (dimension 5). A linear response that is invariant under rotation is therefore fixed by two coefficients, one for each irreducible part (Schur's lemma); a general linear response between symmetric arrays carries up to 36, or 21 when reciprocal. The symmetric array $\xi$ is the working descriptor of the book; its constitutive content is developed in Chapters 14, 16 and 43.

## 1.4 What the network geometry forces

The contact network of a gap-free medium cannot be a regular tetrahedral stacking. The engine records the facts in `sdt/lattice_structure.hpp` as class GEOMETRY, with no physics input. The instrument of this chapter reproduces each by a second route, from explicit vertex coordinates in place of the header's closed forms.

**Tetrahedron.** Take the vertices $(1,1,1)$, $(1,-1,-1)$, $(-1,1,-1)$, $(-1,-1,1)$. The face opposite a vertex $v$ has outward normal $-v/\sqrt3$, and two such normals satisfy $n_a\!\cdot n_b=(v_a\!\cdot v_b)/3=-1/3$. The interior dihedral angle is the supplement of the angle between outward normals,

$$\delta=\pi-\arccos\!\big(-\tfrac13\big)=\arccos\tfrac13=70.528779^\circ, \tag{1.7}$$

and its supplement, the tetrahedral bond angle, is $\arccos(-1/3)=109.471221^\circ$. The routine that computed these from outward face normals was first run on the cube, the octahedron and the icosahedron, with the known dihedral angles $90^\circ$, $\arccos(-1/3)=109.4712206^\circ$ and $\arccos(-\sqrt5/3)=138.1896851^\circ$, and returned them to $10^{-9}$ (test V1). Applied to the tetrahedron it agrees with `lattice_structure::dihedral_rad` and `bond_angle_rad` to $2.2\times10^{-16}$ rad (T1).

**Five about an edge.** Five regular tetrahedra about a common edge subtend $5\delta=352.644^\circ$, short of a full turn by

$$\Delta=2\pi-5\delta=0.128388\ \text{rad}=7.356103^\circ. \tag{1.8}$$

Regular tetrahedra therefore cannot tile Euclidean three-space (T2, within $8.9\times10^{-16}$ rad of `five_edge_deficit_rad`). The medium cannot be a stacking of rigid regular tetrahedra that share faces.

![Figure 1.2: five tetrahedra about a shared edge, drawn edge-on as wedges of the dihedral angle, leave a gap](../figures/ch01_fig2.svg)

*Figure 1.2. Diagram of the deficit (1.8). Looking along the shared edge, each regular tetrahedron appears as a wedge of the dihedral angle $\delta=\arccos(1/3)=70.528779^\circ$. Five wedges fill $352.643897^\circ$ and the remaining $7.356103^\circ$ is the gap $\Delta$. The angles are drawn to scale (tests T1, T2).*

**Face stacking.** Stacking tetrahedra face to face makes every four consecutive vertices $P_k,\dots,P_{k+3}$ a regular tetrahedron of edge $a$, so that $|P_k-P_{k+j}|=a$ for $j=1,2,3$. For vertices on a helix, $P_k=(\rho\cos k\vartheta,\ \rho\sin k\vartheta,\ kh)$, the squared separation is

$$d_j^2=|P_k-P_{k+j}|^2=2\rho^2\,(1-\cos j\vartheta)+j^2h^2. \tag{1.9}$$

The conditions $d_1=d_2=d_3=a$ are satisfied by

$$\rho=\frac{3\sqrt3}{10}\,a,\qquad h=\frac{a}{\sqrt{10}},\qquad \cos\vartheta=-\frac23, \tag{1.10}$$

as substitution shows. With $\cos2\vartheta=-1/9$ and $\cos3\vartheta=22/27$, equation (1.9) gives $d_1^2=\tfrac{9}{10}a^2+\tfrac1{10}a^2$, $d_2^2=\tfrac35a^2+\tfrac25a^2$ and $d_3^2=\tfrac1{10}a^2+\tfrac9{10}a^2$, each equal to $a^2$. With $\cos4\vartheta=-79/81$, $d_4^2=\tfrac{8}{3}a^2$: the fifth vertex lies at $\sqrt{8/3}\,a=1.632993\,a$ and is not an edge neighbour. The instrument evaluated (1.9) in closed form and in coordinates (E1, T4): $d_{1,2,3}^2=1$ and $d_4^2=8/3$ to $4.4\times10^{-16}$, the three constants (1.10) equal `bc_radius_over_a`, `bc_rise_over_a` and `bc_twist_rad` to $2.2\times10^{-16}$, and the coordinate construction gave $|P_k-P_{k+j}|=a$ to $4.2\times10^{-15}$ over $k=0\ldots40$. The twist is $131.810315^\circ$ and the rise $0.316228\,a$ per step at radius $0.519615\,a$ from the axis.

Because $\cos\vartheta=-2/3$ is rational and not one of $0,\pm\tfrac12,\pm1$, Niven's theorem gives that $\vartheta/\pi$ is irrational: the helix never closes. The helix is the channel geometry of the network, not its bulk (CONDENSA §0).

![Figure 1.3: chord lengths along the face-stacked chain for j = 1 to 12](../figures/ch01_fig3.svg)

*Figure 1.3. Chord lengths $|P_k-P_{k+j}|/a$ of the face-stacked chain, equation (1.9) with the constants (1.10), at $j=1,\dots,12$ (12 points). The first three equal $a$ exactly and the fourth is $\sqrt{8/3}\,a=1.632993\,a$, the values the instrument checks in E1; beyond $j=4$ the chain winds outward along the helix and the chords grow.*

**Twelve about one.** Twelve unit spheres touching a central unit sphere, placed on an icosahedron, have their centres at distance 2 from the centre. A regular icosahedron of circumradius $R$ has edge $R/\sin(2\pi/5)$, so the neighbours on the shell are separated by $2/\sin(2\pi/5)=2.102924$, which exceeds the sphere diameter 2 by

$$g=\frac{2}{\sin(2\pi/5)}-2=\frac{8}{\sqrt{10+2\sqrt5}}-2=0.102924\ \text{sphere radii}. \tag{1.11}$$

An exhaustive search over the 66 pairs of centres returned the same separation (T3), and the two closed forms of (1.11) agree with each other and with `icosa_shell_gap_over_r` to the last printed digit (E2). The twelve spheres do not close into a rigid shell. Equations (1.8) and (1.11) are two expressions of one frustration: local tetrahedral order cannot extend through Euclidean space without a deficit.

**Corner sharing.** Corner-sharing tetrahedra join at a vertex, the inter-tetrahedral angle at the hinge is free, and the network absorbs the deficit by flexing while each tetrahedron stays rigid. In a statistically isotropic corner-sharing network each tetrahedron joins four others through its four vertices, so a tetrahedron centre has coordination 4. The diamond-cubic lattice is the periodic limit of the centres. In the diamond-limit node model, a conventional cell of edge $L$ holds 8 nodes at nearest-neighbour distance $\sqrt3L/4$; spheres of half that radius fill the fraction

$$\varphi=\frac{8\cdot\frac{4\pi}{3}\left(\frac{\sqrt3L}{8}\right)^3}{L^3}=\frac{\pi\sqrt3}{16}=0.340087,\qquad 1-\varphi=0.659913. \tag{1.12}$$

The instrument confirmed 8 atoms and 4 neighbours (V3), and the closed form (1.12) equals both its computed packing and `packing_fraction_diamond` (T5, E3).

*Status.* The numbers in this section are DERIVED, exact, and independent of any measured input. The identification of the physical medium with the corner-sharing network is the working identification of CONDENSA §7; the coordination 4 equals $W+1$ for the trefoil winding $W=3$ of Law VI, and the engine records the two together.

## 1.5 Relay reach on regular lattices: isotropy is a property of the medium

Equation (1.3) holds on any network. What it gives for the *shape* of the region reached after $n$ relay intervals depends on the network. On a regular lattice with neighbour vectors $\{v_a\}$ let $P$ be the polytope spanned by the unit neighbour directions $v_a/|v_a|$, and define its support function

$$h_P(\hat u)=\max_a\ \frac{v_a\cdot\hat u}{|v_a|}, \tag{1.13}$$

the distance from the origin to the supporting plane of $P$ with normal $\hat u$, in units of one hop length.

*Proposition 1.2 (reach per hop).* After $n$ hops the farthest projection of the reached region along a unit direction $\hat u$ is exactly $n\,h_P(\hat u)$.

*Proof.* A path of $n$ hops with steps $v_{a_1},\dots,v_{a_n}$ has projection $\sum_s v_{a_s}\!\cdot\hat u/|v_{a_s}|\le n\,h_P(\hat u)$, since each term is at most the maximum. Taking all $n$ steps equal to the maximising neighbour attains equality. $\square$

The instrument computed the reach by breadth-first search to $n=6$ on three lattices after the search reproduced the coordination sequences $4n^2+2$, $10n^2+2$ and $6n^2+2$ for $n=1\ldots6$ (V2). The search equals $n\,h_P$ to the last digit in all nine directions (T7).

*Proposition 1.3 (anisotropy factor).* The ratio of the largest to the smallest reach per hop is the circumradius-to-inradius ratio of $P$,

$$\mathcal A=\frac{\max_{\hat u}h_P}{\min_{\hat u}h_P}=\frac{R_{\rm circ}}{r_{\rm in}}=\frac1{r_{\rm in}}, \tag{1.14}$$

where $R_{\rm circ}=1$ because the vertices are unit vectors and $r_{\rm in}$ is the least distance from the origin to a facet plane of $P$.

*Proof.* The maximum of $h_P$ over $\hat u$ is attained along a vertex and equals the vertex length, 1. A ball of radius $r$ about the origin lies inside $P$ exactly when $h_P(\hat u)\ge r$ for all $\hat u$, so $\min_{\hat u}h_P$ is the radius of the largest such ball, the distance to the nearest facet plane. $\square$

| lattice | neighbour polytope | facets | reach per hop along $[100]$ | $[110]$ | $[111]$ | $r_{\rm in}$ | $\mathcal A$ |
|---|---|---|---|---|---|---|---|
| simple cubic | octahedron | 8 | 1.000000 | 0.707107 | 0.577350 | 0.577350 | $\sqrt3=1.732051$ |
| face-centred cubic | cuboctahedron | 14 | 0.707107 | 1.000000 | 0.816497 | 0.707107 | $\sqrt2=1.414214$ |
| body-centred cubic | cube | 6 | 0.577350 | 0.816497 | 1.000000 | 0.577350 | $\sqrt3=1.732051$ |

Table 1.2. Reach per hop and anisotropy factor (executed; $n=6$ breadth-first search equals $n\,h_P$; facet planes enumerated from vertex triples after the routine reproduced the six facets at distance $1/2$ of the cube and the four facets at distance $1/3$ of the unit-circumradius tetrahedron, V4; tests T7, E4, E5).

On the simple cubic lattice the hop distance is $|x|+|y|+|z|$ for every cell within hop radius 6, with no cell missed (T8); the reached region is an octahedron.

![Figure 1.4: reach per hop in the (001) plane for three lattices](../figures/ch01_fig4.svg)

*Figure 1.4. Reach per hop $h_P(\hat u)$ of (1.13) for unit directions $\hat u=(\cos\theta,\sin\theta,0)$, $\theta=0^\circ,\dots,90^\circ$ (91 angles), from the neighbour sets of the three cubic lattices. The curves meet Table 1.2 at $[100]$ ($\theta=0$) and $[110]$ ($\theta=45^\circ$); the simple cubic curve has a cusp at $[110]$ where two facets of its octahedral polytope meet.*

| lattice | coordination | packing fraction | value | anisotropy $\mathcal A$ | status |
|---|---:|---|---:|---|---|
| simple cubic | 6 | $\pi/6$ | 0.523599 | $\sqrt3=1.732051$ | DERIVED, exact |
| body-centred cubic | 8 | $\pi\sqrt3/8$ | 0.680175 | $\sqrt3=1.732051$ | DERIVED, exact |
| face-centred cubic | 12 | $\pi\sqrt2/6$ | 0.740480 | $\sqrt2=1.414214$ | DERIVED, exact |
| diamond-limit node model | 4 | $\pi\sqrt3/16$ | 0.340087 | not tabulated | DERIVED, exact; executed (T5, E3) |

Table 1.3. Comparison of the lattices of this section. The anisotropies are those of Table 1.2. The packing fractions of the three Bravais lattices are the standard closed forms and agree with the textbook values; the diamond-limit value (1.12) is the executed one. The diamond-limit nodes alternate between two tetrahedral neighbour sets, so the single-polytope factor of Table 1.2 does not apply to them. The low packing fraction of the corner-sharing network is the void of Section 1.9.

*Consequence.* Under R2 on a regular lattice the relay front is anisotropic by an order-one factor, $\sqrt2$ or $\sqrt3$, set by the neighbour polytope. The isotropic Euclidean geometry assumed in Chapter 4 (premise P5) and the direction-averaged ray length of its Eq. (4.4) therefore describe the statistically isotropic average structure of the medium, which the corner-sharing network of Section 1.4 supplies, and not the geometry of a regular lattice with nearest-neighbour hops. The measured isotropy of the propagation speed is far finer than the order-one anisotropy of Table 1.2, which is the observation that selects the network of Section 1.4 as the average structure of the medium.

## 1.6 Persistent form

A persistent structure is a contact configuration that keeps a recognisable boundary and a recurring pattern. Let $X(\sigma)$ be a family of configurations labelled by a phase $\sigma$. Persistence requires closure after a complete turn, up to an admitted symmetry:

$$X(\sigma+2\pi)=g\,X(\sigma),\qquad g\in\mathcal H. \tag{1.15}$$

Three questions stay separate: whether a recurring configuration exists; whether it is stable under disturbance; and at what rates it forms and decays. A geometric construction answers the first. For a closed configuration of a flow $\dot X=F(X)$, a perturbation obeys $\delta\dot X=DF(X(\sigma))\,\delta X$ and returns after one turn through the monodromy matrix

$$M=\mathcal T\exp\!\int_0^{2\pi}DF\big(X(\sigma)\big)\,d\sigma, \tag{1.16}$$

whose eigenvalues, the Floquet multipliers $\mu_i$, decide the second: the configuration is linearly stable when $|\mu_i|\le1$ for every $i$ and every multiplier of modulus 1 is semisimple, with the direction along the flow carrying $\mu=1$. Chapters 7, 8 and 17 apply this to the constructed configurations. Axioms M1–M3 add that the displaced spations circulate at a speed $v_{\rm circ}\le c$ and that the total speed is $c$.

## 1.7 Three volumes

An envelope, an exclusion volume and an engaged volume are three different quantities, and each equation of the book names the one it uses.

* The **boundary (envelope) volume** is the volume inside the radius that casts the shadow, $V_{\rm env}=\tfrac{4\pi}{3}R^3$. For the proton $R_p=8.414\times10^{-16}$ m. It is occupied by a hard, present, occluding concentration of material, and it sets the shadow of Chapters 10 and 11.
* The **exclusion volume** $V_{\rm disp}$ is the volume of the Law IV relation

$$mc^2=\frac{P_{\rm conv}\,V_{\rm disp}}{3},\qquad P_{\rm conv}=\frac{\Phi}{\ell_P^3},\qquad V_{\rm disp}=\frac{3mc^2\ell_P^3}{\Phi}, \tag{1.17}$$

which is the engine's $m=\Phi V_{\rm disp}/(3\ell_P^3c^2)$ (`law_IV::mass_from_V_disp`, `laws.hpp:619`). Its dimension is checked: $\Phi$ is an energy, $V_{\rm disp}/\ell_P^3$ is a number, and the right-hand side is an energy. At a common $\Phi$ the volume is proportional to the mass, so

$$\frac{V_{\rm disp,p}}{V_{\rm disp,e}}=\frac{m_p}{m_e},\qquad R_{\rm excl}=\Big(\frac{3V_{\rm disp}}{4\pi}\Big)^{1/3}. \tag{1.18}$$

* The **engaged volume** $V_{\rm eng}$ of the resistance law (`resistance_from_engaged_volume`, `laws.hpp:672`) is the part of a structure engaged in a particular response. It is the subject of Chapter 12.

| quantity | value | label | engine reference |
|---|---|---|---|
| cell volume $\ell_P^3$ | $4.222111\times10^{-105}$ m³ | MEASURED-INPUT (stored $\ell_P$) | `measured::l_P3`, 160 |
| proton boundary volume $\tfrac{4\pi}{3}R_p^3$ | $2.495147\times10^{-45}$ m³ $=5.9097\times10^{59}$ cells | COMPUTED | `measured::R_p` |
| proton exclusion volume $V_{\rm disp,p}$ | $1.832645\times10^{-58}$ m³ $=4.3406\times10^{46}$ cells | COMPUTED | `law_IV::V_disp_p`, 834 |
| boundary / exclusion volume (proton) | $1.3615\times10^{13}$ | COMPUTED | |
| electron exclusion volume $V_{\rm disp,e}$ | $9.980898\times10^{-62}$ m³ $=2.3640\times10^{43}$ cells | COMPUTED | `law_IV::V_disp_e`, 830 |
| $R_{\rm excl,p}$, $R_{\rm excl,e}$ | $3.523681\times10^{-20}$ m, $2.877577\times10^{-21}$ m | COMPUTED | 842, 838 |
| $V_{\rm disp,p}/V_{\rm disp,e}$ | $1836.152673=m_p/m_e$ | CONSTRUCTION | |
| radial shells to the Clearing $N=R_{\rm CMB}/\ell_P$ | $5.894491\times10^{61}$ | COMPUTED | `law_I::N`, 264 |

Table 1.4. Executed volumes and cell counts (test T6).

Relation (1.17) is satisfied to $2\times10^{-16}$ when $V_{\rm disp,p}$ is obtained from $m_p$ and substituted back. Both sides share one input, so the relation carries the label CONSTRUCTION: it defines $V_{\rm disp}$ from the mass and is applied consistently. The identity $\rho_{\rm eff,e}c^2=P_{\rm conv}/3$ (`law_IV::P_cf_e`, 851) is the same relation read for the electron, agreeing to $10^{-16}$, with the same label.

The engine's `ParticleRadii` data pair each particle's exclusion radius with its boundary radius and Compton wavelength; the three lengths have distinct roles. The length $r_e=\alpha^2a_0$ listed beside the electron is hydrogen's c-boundary; $\mathrm{Om}=v^2r/c^2$ is the proton–electron system boundary and follows the same expression used for planetary systems (Chapter 33; Chapter 46). Chapter 12, Section 12.3, maps the electron displacement volume to its exclusion radius through (12.4); Chapter 17, Section 17.1, gives the hydrogen circulation route and boundary. For the proton, $R_{\rm excl,p}=3.52\times10^{-20}$ m, $R_p=8.41\times10^{-16}$ m and $\lambda_{C,p}=1.32\times10^{-15}$ m.

## 1.8 Input ledger

| quantity | role | label |
|---|---|---|
| tetrahedron dihedral, deficit, kissing gap, helix twist and rise, diamond packing | network geometry | DERIVED (exact); reproduced by a second route |
| lattice reach ratios $\sqrt3,\sqrt2,\sqrt3$ and facet counts | relay front | COMPUTED (exact) |
| $\ell_P$ | cell edge | CALIBRATED(1) as a stored number: the engine stores the CODATA Planck length, whose definition carries $G$ numerically (`laws.hpp:111–119`); the geometric closure of $\ell_P$ is FLM06 |
| $m_p$, $m_e$ | rest masses | MEASURED-INPUT (CODATA) |
| $R_p$ | proton boundary radius | MEASURED-INPUT (muonic hydrogen, 2019) |
| $T_{\rm CMB}$, $R_{\rm CMB}$ | set $\varepsilon$ and $N$ | MEASURED-INPUT (FIRAS; measured Clearing distance) |
| cell counts, $V_{\rm disp}$, $R_{\rm excl}$ | volumes of Table 1.4 | COMPUTED, carrying the measured inputs above |

## 1.9 The next horizon

* **Dispersion of the isotropic network.** Compute the dynamical matrix of the corner-sharing hinge network on periodic approximants of increasing size and extract the long-wavelength phase speed in many directions. The target is isotropy at the measured level, which confirms the identification of CONDENSA §7 and supplies the dispersion relation that Chapters 3 and 14 take as an input.
* **Independent exclusion volume (task K).** Obtain $V_{\rm disp}$ from the contact geometry and dynamics without the target mass. Relation (1.17) then becomes a prediction of $m_p/m_e$ in place of a definition.
* **Coordination and winding (task P).** Derive the coordination 4 of the network from the winding $W=3$ of Law VI, so that $W+1=4$ is a consequence.
* **Void fraction.** Connect the diamond-limit void fraction $0.66$ to the gap-free premise R1 through the interstitial occupation of Chapter 22.

## 1.10 Implementation and verification

```
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch01_contact_boundary_continuity -Promote
```

The instrument carries V0–V4 (instrument validation on known answers: helpers, the dihedral routine on three known solids, coordination sequences, the diamond cell, the facet routine on the cube and the tetrahedron), T1–T8 (the results of Sections 1.4, 1.5 and 1.7) and E1–E6 (the closed forms of (1.5)–(1.12) and (1.14)). All 75 checks are met (`validation/ch01_output.txt`). T6 shows that the chapter's volume relations and the engine's are the same expressions; its magnitudes carry the measured inputs listed in Section 1.8 and Table 1.4.

## 1.11 Exercises and answers

**Exercise 1.** Show that a scalar descriptor cannot separate $\mathrm{diag}(1,1,1)$ from $\mathrm{diag}(2,1,0)$, and give the least additional information that does.

*Answer.* Both have trace 3. Subtracting the isotropic part leaves the zero array and $\mathrm{diag}(1,0,-1)$, whose magnitude is $\sqrt2$. A symmetric $3\times3$ array carries six numbers: the trace, the two further principal values that fix the deviator (its magnitude $\sqrt{2J_2}$ and $J_3$) and three angles that orient the principal axes. Adding the deviator to the trace separates the two states.

**Exercise 2.** Obtain the dihedral angle of the regular tetrahedron from the vertices $(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$ and the deficit (1.8).

*Answer.* The face opposite vertex $v$ has outward normal $-v/\sqrt3$. For the faces opposite $(-1,1,-1)$ and $(-1,-1,1)$ the normals' dot product is $(-1,1,-1)\cdot(-1,-1,1)/3=-1/3$, so the normals subtend $\arccos(-1/3)=109.47^\circ$ and the dihedral angle is $\pi-109.47^\circ=\arccos(1/3)=70.53^\circ$. Then $2\pi-5(1.230959)=0.128388$ rad.

**Exercise 3.** Find the electron's cell count from the proton's.

*Answer.* $V_{\rm disp}\propto m$ at fixed $\Phi$, so $N_e=N_p\,m_e/m_p=4.3406\times10^{46}/1836.15=2.364\times10^{43}$, matching Table 1.4.

**Exercise 4.** Show that on the simple cubic lattice the relay front after $n$ hops is an octahedron and find the ratio of its reach along $[100]$ to that along $[111]$.

*Answer.* A walk of unit axis steps reaches $(x,y,z)$ in at least $|x|+|y|+|z|$ steps, with equality for monotone walks. The cells reached in at most $n$ hops satisfy $|x|+|y|+|z|\le n$, an octahedron. Along $[100]$ the reach is $n$; along $[111]$ the face $x+y+z=n$ is met at $x=y=z=n/3$, at distance $n/\sqrt3$. The ratio is $\sqrt3$.

**Exercise 5.** The face-centred cubic neighbour set is the twelve vectors $(\pm1,\pm1,0)$ and permutations. Obtain the ratio of the largest to the smallest reach per hop.

*Answer.* Along $[110]$ the neighbour $(1,1,0)/\sqrt2$ gives 1. Along $[100]$ the best neighbour projection is $1/\sqrt2$. The polytope's square facets lie at distance $1/\sqrt2$ from the origin and its triangular facets at $2/\sqrt6=0.8165$, so $r_{\rm in}=1/\sqrt2$ and $\mathcal A=\sqrt2$ by (1.14); along $[111]$ the value is $2/\sqrt6$, between the two.

**Exercise 6.** Using (1.9) and (1.10), show that $d_4=\sqrt{8/3}\,a$ for the Boerdijk–Coxeter helix.

*Answer.* $\cos4\vartheta=2\cos^22\vartheta-1=2/81-1=-79/81$, so $d_4^2=2\cdot\tfrac{27}{100}a^2\big(1+\tfrac{79}{81}\big)+16\cdot\tfrac1{10}a^2=\tfrac{16}{15}a^2+\tfrac{8}{5}a^2=\tfrac83a^2$.

**Exercise 7.** Show that the support function of the octahedron $\mathrm{conv}(\pm e_x,\pm e_y,\pm e_z)$ is $\max_i|u_i|$ and that its minimum over unit directions is $1/\sqrt3$.

*Answer.* The vertices are $\pm e_i$, so $h(\hat u)=\max_i|u_i|$. Under $\sum u_i^2=1$ the maximum component is least when all three are equal, $|u_i|=1/\sqrt3$.

## 1.12 Results and connections

Established in this chapter: the status of each axiom in the constitution and what is derived from it; the causal limit (1.4) and the symmetric-array descriptor with its trace–deviator decomposition; the exact network geometry forced by gap-free contact (the tetrahedral deficit $7.356^\circ$, the icosahedral gap $0.102924$ radii, the Boerdijk–Coxeter helix and the diamond-limit packing $0.340087$), each reproduced by a second route; the anisotropy factor of nearest-neighbour relay as the circumradius-to-inradius ratio of the neighbour polytope, which identifies the isotropic geometry of Chapter 4 with a statistically isotropic network; and the separation of boundary, exclusion and engaged volumes with their executed cell counts.

Chapter 2 sets the spherical geometry in which loci and directions are stated. Chapter 3 gives the relay kinematics behind (1.3). Chapter 7 takes up persistence and topology, and Chapter 12 the engaged volume.
