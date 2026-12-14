# Chapter 24 — Spin, Parity and Nuclear Multipole Structure

*Volume III — Persistent Structures and Nuclear Construction.*  
Edition of 18 November 2026. A weighted point set is centred at its weighted centroid. $I_l$ is normalized rank-$l$ multipole content; $Q_{ij}=\sum_iw_i(3r_{i}r_{j}-r^2\delta_{ij})$ is the traceless second-moment tensor.  
Executable companion: [`examples/ch24_spin_parity_and_nuclear_moments.cpp`](../examples/ch24_spin_parity_and_nuclear_moments.cpp). Output of record: [`validation/ch24_output.txt`](../validation/ch24_output.txt), 25 checks.

## 24.1 Rotation-invariant multipole content

For centred weighted points $\{(w_i,\vec r_i)\}$, define

$$I_l=\frac{\sum_{i,j}w_iw_jr_i^lr_j^lP_l(\cos\gamma_{ij})}
{\left(\sum_iw_ir_i^l\right)^2}, \tag{24.1}$$

where $\gamma_{ij}$ is the angle between the two radius vectors and $P_l$ is the Legendre polynomial. For unit directions $\hat r_i$, define $q_{lm}=\sum_iw_ir_i^lY_{lm}(\hat r_i)$. The spherical-harmonic addition theorem gives

$$\sum_{i,j}w_iw_jr_i^lr_j^lP_l(\hat r_i\cdot\hat r_j)=\frac{4\pi}{2l+1}\sum_{m=-l}^{l}|q_{lm}|^2. \tag{24.2}$$

Under a spatial rotation, the $2l+1$ components $q_{lm}$ mix by a unitary matrix, preserving their squared norm. Equation (24.2) therefore proves rotation invariance, nonnegativity and the zero criterion: $I_l=0$ exactly when every component of rank $l$ vanishes. The denominator makes $I_l$ dimensionless. Rank 1 measures dipole content; rank 2 corresponds to the traceless second moment; odd ranks vanish for inversion-symmetric point sets.

The rank-two invariant has a direct tensor representation. Let $Q_{ab}=\sum_iw_i(3r_{ia}r_{ib}-r_i^2\delta_{ab})$ and $S_2=\sum_iw_ir_i^2$. Contracting two point contributions gives $Q^{(i)}:Q^{(j)}=6w_iw_jr_i^2r_j^2P_2(\cos\gamma_{ij})$. Summing all pairs yields

$$I_2=\frac{Q:Q}{6S_2^2}. \tag{24.3}$$

![Impression 24.1: a symmetric ring of solid forms seen from several orientations](../figures/ch24_imp1.svg)

*Impression 24.1. Artist's impression: schematic, not to scale, not data. One ring of four solid forms shown at three orientations, from face-on to nearly edge-on; the push arriving from outside is the same from every direction.*

![Figure 24.1: flowchart from rotation-invariant multipoles to symmetry, cancellation and inversion](../figures/ch24_fig1.svg)

*Figure 24.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

![Figure 24.2: first nonzero multipole rank of four symmetric solids](../figures/ch24_fig2.svg)

*Figure 24.2. Diagram of the symmetry rule behind Table 24.1: the first rank with content is 3 for the tetrahedron, 4 for the cube and the octahedron and 6 for the icosahedron (test T1).*

The tensor norm is invariant under $Q\mapsto RQR^T$, matching the rank-two case of (24.2). A laboratory tensor retains orientation, while $I_2$ retains magnitude without orientation; both observables distinguish a rotated configuration from a different intrinsic shape.

The known-answer instrument returns $Q=\operatorname{diag}(-2,-2,4)$ for unit weights at $(0,0,\pm1)$, zero rank-1 content for an equal-weight pair about its centroid, and $P_2,P_3,P_4=(1,1,1)$ at cosine 1 and $(-1/2,0,3/8)$ at cosine 0.

## 24.2 Symmetry and the first nonzero rank

The following equal-weight vertex configurations are SYNTHETIC point-set fixtures. Entries below are normalized rank contents; numerical output reports three significant digits.

| Point set | $I_1$ | $I_2$ | $I_3$ | $I_4$ | $I_5$ | $I_6$ |
|---|---:|---:|---:|---:|---:|---:|
| Tetrahedron | 0 | 0 | 0.556 | 0.259 | 0 | 0.395 |
| Cube | 0 | 0 | 0 | 0.259 | 0 | 0.395 |
| Octahedron | 0 | 0 | 0 | 0.583 | 0 | 0.125 |
| Icosahedron | 0 | 0 | 0 | 0 | 0 | 0.440 |

Table 24.1. Multipole content through rank 6. A displayed zero means magnitude at most $10^{-12}$ under the registered normalization; a displayed positive entry exceeds $10^{-6}$.

![Figure 24.3: multipole content of four symmetric solids by rank](../figures/ch24_fig3.svg)

*Figure 24.3. The invariant content $I_l$ for $l=1,\dots,6$ of the four solids of Table 24.1 (test T1); values at most $10^{-12}$ are drawn as zero.*

The tetrahedron and cube have zero rank-2 content while retaining rank-4 content. The tetrahedron also has rank-3 content because inversion symmetry is absent. The icosahedron has zero content through rank 5 and first nonzero content at rank 6. A vanishing second moment therefore constrains one rank and does not determine the full geometry.

## 24.3 Cancellation and module configurations

An additional SYNTHETIC weighted set combines two axial points at $(0,0,\pm1.5)$ with weight 1 and four ring points at $(\pm s,0,0),(0,\pm s,0)$ with weight $1/2$, where $s^2=4.5$. The axial and ring contributions to the traceless second moment cancel because $w_ah^2=w_rs^2=2.25$. The calculated contents are $I_2=-1.949\times10^{-17}$, $I_3=0$ and $I_4=0.600$. Rank-four structure remains after rank-two cancellation.

The module geometries of Chapters 19 and 21, evaluated with equal point weights, give:

| Configuration | $I_1$ | $I_2$ | $I_3$ | $I_4$ |
|---|---:|---:|---:|---:|
| Alpha ring, square side 2 | 0 | 0.250 | 0 | 0.688 |
| Two-sphere pair, distance 2 | 0 | 1.000 | 0 | 1.000 |
| Bent triton, $90^\circ$ | 0 | 0.4375 | 0.4539 | 0.3403 |

Table 24.2. Rank content for three module point sets. Intrinsic rank-two content depends on orientation; the bent triton also has odd-rank content.

![Figure 24.4: multipole content of four module point sets by rank](../figures/ch24_fig4.svg)

*Figure 24.4. The invariant content $I_l$ for $l=1,\dots,6$ of the accidental set, the alpha ring, the pair and the bent triton (test T2). The alpha ring has $I_3=0$ and the bent triton carries odd ranks.*

## 24.4 Orientation average of a traceless tensor

Let $Q$ be the intrinsic traceless tensor of a fixed configuration and let $R$ range over orientations. The rotation average $\langle RQR^T\rangle$ must be invariant under every rotation. The only rotation-invariant rank-two tensor is proportional to the identity; the trace constraint makes that multiple zero. Thus

$$\left\langle RQR^T\right\rangle=0. \tag{24.4}$$

Euler-angle quadrature uses eight uniform points in each azimuth and a four-point Gauss–Legendre rule in $\cos\beta$. The quadrature returns orientation-averaged components at relative magnitudes $1.32\times10^{-16}$ for the alpha ring, $6.57\times10^{-17}$ for the pair and $3.07\times10^{-17}$ for the bent triton. Each configuration has a nonzero intrinsic tensor and a zero rotational average. A rank-two average alone therefore cannot recover an intrinsic shape without an orientation or state-population model.

## 24.5 Inversion symmetry of labelled configurations

For a frozen configuration, geometric inversion symmetry requires every point $(w,\vec r,\mathrm{kind})$ to have a matching point $(w,-\vec r,\mathrm{kind})$ about the weighted centre. The registered results are:

| Labelled configuration | Inversion classification |
|---|---|
| Alpha ring | Invariant |
| Two-sphere p–n pair | Not invariant; inversion exchanges kinds |
| Bent n–p–n triton at $90^\circ$ | Not invariant |
| Linear n–p–n triton | Invariant |
| Twelve-neutron icosahedral shell about a proton | Invariant |

Table 24.3. Exact classifications of SYNTHETIC labelled point sets.

Geometric inversion is one input to a parity calculation. A full parity assignment also needs the transformation of internal circulation phase and the observable operator; a point set carries spatial labels and coordinates only.

## 24.6 Reference-model contract and input ledger

| Element | Specification |
|---|---|
| State | Finite weighted, labelled point set in three dimensions |
| Centre | Weighted centroid |
| Observable | Invariants $I_l$ and traceless tensor $Q$ |
| Orientation law | Uniform rotation average over SO(3) |
| Known answers | Two-point tensor, Legendre values, solid symmetry ranks |
| Numerical method | Pair sums and fixed Euler quadrature; no time integration |
| Domain | Chosen point sets and weights; no measured labels loaded |

| Quantity | Provenance | Role |
|---|---|---|
| Point coordinates and weights | Registered constructions | SYNTHETIC geometric fixtures |
| Legendre polynomials and addition theorem | Closed forms | DERIVED |
| Tables 24.1–24.3 | Instrument output | COMPUTED for stated fixtures |
| Spin, parity and moment labels | Not part of the tested input | Require independently sourced labels and prediction rules |

## 24.7 The next horizon

1. Add internal circulation phase and derive its inversion transformation alongside labelled geometry (K, A).
2. Derive response weights from the same contact law that determines the point geometry (K, P).
3. Define state-population and orientation distributions, then map intrinsic multipoles to laboratory moments (A, Z).
4. Build a frozen configuration before loading measured spin, parity and moment labels; evaluate against held-out observables (A, S).
5. Derive native moment ratios from engine interaction scales and compare with spectroscopy under matched conventions (A, P).

## 24.8 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch24_spin_parity_and_nuclear_moments -Promote
```

The instrument checks rank-zero known answers, symmetric solids, cancellation, module configurations, rotational averages and inversion labels. **All 25 checks met.** Every geometry is tagged `[SYNTHETIC]` in instrument output.

## 24.9 Exercises and answers

**Exercise 1.** Find the traceless tensor for unit points at $(0,0,\pm1)$.  
*Answer.* The $x$ and $y$ entries are each $-2$; the $z$ entry is $4$. The tensor is $\operatorname{diag}(-2,-2,4)$.

**Exercise 2.** Why can the cube have $I_2=0$ and $I_4>0$?  
*Answer.* Cubic symmetry removes the traceless second-rank tensor. Rank-four invariants remain compatible with cubic symmetry and the executed value is $0.259$.

**Exercise 3.** Why does a centrosymmetric set have odd $I_l=0$?  
*Answer.* Inversion pairs each point with its negative; odd-rank contributions change sign and cancel pairwise.

**Exercise 4.** What does (24.4) imply for a laboratory average?  
*Answer.* Uniform orientation averaging removes every traceless intrinsic rank-two tensor from the average, regardless of intrinsic magnitude.

## 24.10 Results and connections

Chapter 23 identifies the energy operator needed for stability. The next volume moves from nuclear contact geometry to atomic recurrence and spectral response. Multipole structure supplies geometric descriptors; state populations and response weights complete the map to measured moments.
