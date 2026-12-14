# Chapter 30 — Atomic–Nuclear Correspondence

*Volume IV — Atomic Recurrence, Spectra and Material Organisation.* Edition of 18 November 2026. $I_l$ denotes rank-$l$ angular content; $s_r,s_\nu$ denote length and frequency scale factors; $R$ denotes a rotation. Executable companion: [`examples/ch30_atomic_nuclear_correspondence.cpp`](../examples/ch30_atomic_nuclear_correspondence.cpp). Output: [`validation/ch30_output.txt`](../validation/ch30_output.txt), 14 checks.

## 30.1 Correspondence as a constrained map

A geometric correspondence has the form

$$A_{\rm atom}=F(X_{\rm nucleus},X_{\rm electronic},S),\qquad r_{\rm atom}=s_r r_{\rm nucleus},\quad f_{\rm atom}=s_\nu f_{\rm nucleus},\quad \hat n_{\rm atom}=R\hat n_{\rm nucleus}. \tag{30.1}$$

The evidential content depends on the number of independent freedoms. A separate factor for every observable can reproduce any positive magnitude list. One scale, one rotation and one translation impose a constrained geometric prediction. The experiment in this chapter measures that distinction, then compares symmetry moments of fixed atomic seats and fixed nuclear direction sets.

## 30.2 Similarity freedom

For centered point sets $P_i,Q_i\in\mathbb R^3$, the fitted similarity minimizes

$$\epsilon^2=\frac{\sum_i\lVert Q_i-sRP_i\rVert^2}{\sum_i\lVert Q_i-\bar Q\rVert^2},\qquad s=\frac{\sum_i(Q_i-\bar Q)\cdot R(P_i-\bar P)}{\sum_i\lVert P_i-\bar P\rVert^2}. \tag{30.2}$$

The rotation is obtained from the dominant eigenvector of Horn’s symmetric quaternion matrix. Translation follows from the centroids. For positive lists $a_i,b_i$, one global factor has least-squares value $s=(\sum_i a_i b_i)/(\sum_i a_i^2)$; independent factors $s_i=b_i/a_i$ force zero discrepancy by construction.

The exact mirror fixture uses 12 points, scale 2.7, a fixed rotation and translation. The fit returns relative discrepancy $1.52\times10^{-15}$ and scale error $8.22\times10^{-16}$. For 500 fixed-seed independent 12-point set pairs, the median best-fit discrepancy is 0.926, minimum 0.707, and fraction within 5% is 0.00%. For synthetic positive magnitude vectors, global-factor median discrepancies for lengths 3, 6 and 12 are 0.675, 0.825 and 0.855. Per-observable factors give exactly zero discrepancy.

**Proposition 30.1.** A fit with one factor per observable has no discrepancy degrees of freedom in a positive scalar list.

*Proof.* Set $s_i=b_i/a_i$ independently. Then $s_i a_i=b_i$ term by term. No shared structural constraint remains. ∎

## 30.3 Symmetry-rank test

For a centered, equally weighted direction set $\{\hat n_i\}$, Chapter 24’s rank content $I_l$ measures its order-$l$ angular component. Cubic and icosahedral symmetry remove low-rank components. The Showcase calculation gives $I_1=I_2=I_3=0$ to numerical precision for cube vertices T8, icosahedron vertices T12 and cuboctahedron face normals T14. The first listed higher components are:

| Set | $I_4$ | $I_6$ |
|---|---:|---:|
| T8 cube | 0.2593 | 0.3951 |
| T12 icosahedron | $<10^{-16}$ | 0.4400 |
| T14 cuboctahedron | 0.001323 | 0.2608 |

The engine’s atomic seat directions produce the following rank-2 sequence:

| Electron seats $N_e$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $I_2$ | 1.000 | 1.000 | 1.000 | 0.5833 | 0.3094 | 0.1276 | 0.07785 | 0.04234 | 0.01000 |

The two-seat geometry is collinear, so every pair has $P_2(\cos\gamma)=1$ and $I_2=1$. Every tested atomic seat count retains positive rank-2 content, while each nuclear set has zero rank-2 content. Direct seat-set mirroring therefore lacks rank-2 agreement. This statement concerns equal-weight directions; shell radii and response weights define additional observables.

For a closed configuration with zero total impulse, orientation averaging sends any traceless tensor contribution to zero. A zero observed tensor alone therefore carries no intrinsic-shape information. A sharper correspondence would predict a nonzero rank component with its scale, orientation and species dependence fixed before comparison.

## 30.4 Scale candidates and isotope leverage

Stored geometric lengths give $a_0/R_p\approx6.29\times10^4$ and $r_e/R_p\approx3.349$. These ratios are candidate scales, not fitted correspondence factors. The reduced-mass route of Chapter 25 gives the Balmer-$\alpha$ hydrogen–deuterium wavelength difference 0.17858 nm from stored masses. Nuclear-structure contributions require a seated configuration per isotope and a prior map from nuclear geometry to electronic response.

## 30.5 Input ledger

| Quantity | Provenance |
|---|---|
| Engine atomic seat directions | CONSTRUCTION: `dodecardinal::make_seats` |
| T8, T12 and T14 direction sets | CONSTRUCTION: exact solid geometry |
| Random point sets and positive magnitude vectors | CONSTRUCTION: fixed-seed synthetic fixtures |
| Similarity discrepancies and $I_l$ values | COMPUTED: Showcase companion |
| $a_0/R_p$, $r_e/R_p$ | COMPUTED: stored lengths |
| Balmer-$\alpha$ isotope shift | DERIVED: stored transition and mass inputs |

## 30.6 The next horizon

- **A:** derive an atomic response map from seated nuclear geometry; remove free scale factors.
- **N:** generate isotope-specific nuclear seats and compute moment changes; resolve occupancy ambiguity.
- **A:** predict one global length and frequency map across several observables; constrain per-observable freedom.
- **K:** include radii and response weights in the moment comparison; extend the equal-direction calculation.

## 30.7 Implementation and verification

Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch30_atomic_nuclear_correspondence -Promote`. The run recorded 14/14 checks, including exact-similarity recovery, the fixed-seed freedom census and rank-content classification. Random numerical fixtures print `[SYNTHETIC]`.

## 30.8 Exercises with answers

1. **Why does one factor per observable erase scalar-list discrepancy?** Set $s_i=b_i/a_i$ for each positive pair.
2. **What constrains a geometric similarity fit?** One scale, one rotation and a translation shared across the complete point set.
3. **What is $I_2$ for the collinear two-seat fixture?** One, because every pair has $P_2(1)=1$.
4. **Which tested direction sets have zero $I_2$?** T8, T12 and T14, by their registered symmetries.
5. **What must an isotope test specify before loading labels?** Seats per isotope, one predicted map and the observables.

## 30.9 Results and connections

The constrained-fit experiment quantifies how model freedom controls correspondence evidence. The symmetry test supplies a rank-resolved comparison for future nuclear-to-atomic maps. Chapter 31 turns to molecular bonding, where corresponding observables are equilibrium geometry, dissociation and reaction pathways.
