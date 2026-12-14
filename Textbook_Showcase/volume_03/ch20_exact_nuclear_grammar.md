# Chapter 20 — Exact Nuclear Grammar

*Volume III — Persistent Structures and Nuclear Construction.*  
Edition of 18 November 2026. $Z$ is proton count, $N$ neutron count, $A=Z+N$; $n_d$ and $n_t$ are deuteron and triton grammar counts.
Executable companion: [`examples/ch20_exact_nuclear_grammar.cpp`](../examples/ch20_exact_nuclear_grammar.cpp). Output of record: [`validation/ch20_output.txt`](../validation/ch20_output.txt), 25 checks.

## 20.1 Alpha-base grammar as an integer map

The nuclear grammar assigns an alpha base $(Z,A)=(2,4)$, a deuteron increment $(1,2)$ and a triton increment $(1,3)$. For nonnegative integer counts,

$$ (Z,A)=(2,4)+n_d(1,2)+n_t(1,3). \tag{20.1}$$

The coefficient matrix $M=\begin{pmatrix}1&1\\2&3\end{pmatrix}$ has determinant $1$. Therefore $M^{-1}=\begin{pmatrix}3&-1\\-2&1\end{pmatrix}$ is also integer-valued, and

$$n_d=3Z-A-2,\qquad n_t=A-2Z. \tag{20.2}$$

![Impression 20.1: a solid core of four with pairs and triples of solid forms seated around it](../figures/ch20_imp1.svg)

*Impression 20.1. Artist's impression: schematic, not to scale, not data. A core of four solid forms with pairs (blue) and triples (red) seated around it; the push arriving from outside keeps each cluster seated.*

![Figure 20.1: flowchart from the alpha-base map to the table and the rearrangement identities](../figures/ch20_fig1.svg)

*Figure 20.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

![Figure 20.2: composition of iron-56 as one alpha core plus deuterons and tritons](../figures/ch20_fig2.svg)

*Figure 20.2. Diagram of the alpha-base composition (20.1)–(20.2) for Fe-56, $(Z,A)=(26,56)$: one alpha core $(2,4)$, $n_d=20$ deuterons and $n_t=4$ tritons; the sums reproduce $Z=26$ and $A=56$.*

In neutron coordinates,

$$n_t=N-Z,\qquad n_d=2Z-2-N. \tag{20.3}$$

Nonnegative counts define the validity wedge

$$2Z\le A\le3Z-2\quad\Longleftrightarrow\quad Z\le N\le2Z-2. \tag{20.4}$$

![Figure 20.3: the alpha-valid wedge in the proton–neutron plane](../figures/ch20_fig3.svg)

*Figure 20.3. The wedge (20.4), $Z\le N\le2Z-2$, bounded by the lines $N=Z$ and $N=2Z-2$ ($Z=2,\dots,100$), with Fe-56, Pb-208 and U-238 marked; Fe-56 is $(n_d,n_t)=(20,4)$, Pb-208 is $(36,44)$ and U-238 is $(36,54)$.*

An independent Cramer's-rule implementation reproduces He-4 $(0,0)$, Li-6 $(1,0)$, Li-7 $(0,1)$, Be-9 $(1,1)$, B-10 $(3,0)$ and C-12 $(4,0)$. The companion checks the matrix inverse and tests the engine inversion in both directions: all 40,401 count pairs $0\le n_d,n_t\le200$ return to their original counts, and all 7,140 valid $(Z,A)$ points in the registered grid return to their original coordinates. The full 48,000-point grid gives zero wedge or count mismatches.

## 20.2 Helion base and light species

The alpha-base wedge excludes hydrogen-1, hydrogen-2 and helium-3. A helion base $(Z,A)=(2,3)$ gives the shifted grammar

$$n_t=A-2Z+1,\qquad n_d=3Z-A-3. \tag{20.5}$$

Helium-3 maps to $(0,0)$ under (20.5). Hydrogen-1 and hydrogen-2 remain outside both grammars. Across the full 48,000-point test grid, helion validity agrees exactly with $A-2Z+1\ge0$ and $3Z-A-3\ge0$. The base change supplies an integer representation domain; energetic binding and persistence require separate calculations.

## 20.3 Embedded isotope table

The engine stores 287 natural-isotope records as $(Z,A)$ pairs. The isotope calculation recomputes counts from those coordinates, then checks table ordering, validity and aggregates.

| Quantity | Recomputed value |
|---|---:|
| Records | 287 |
| Alpha-valid / alpha-invalid | 284 / 3 |
| Alpha-invalid records | H-1, H-2, He-3 |
| $\sum n_d$ | 7,658 |
| $\sum n_t$ | 5,228 |
| $\sum\lfloor n_t/2\rfloor$ | 2,560 |
| Odd-$A$ / odd-valence count among the 284 alpha-valid records | 108 |
| Odd-$A$ records among all natural-isotope records | 110 |
| $\sum(n_d+n_t)=\sum(Z-2)$ over valid records | 12,886 |

Table 20.1. Exact recomputation from the stored $(Z,A)$ list. Ordering is strictly increasing, with no duplicate pair. Helion grammar classifies H-1 and H-2 as invalid and He-3 as valid $(0,0)$.

Equation (20.4) makes the 284-record coverage an arithmetic property of the chart positions: the alpha-valid band is the neutron-count interval $Z\le N\le2Z-2$. Table coverage is a consistency result for the stored list and transform. Module counts alone are not independent evidence for a physical module structure, since (20.2) computes each count from $(Z,A)$.

## 20.4 Binary rearrangement identities

For $P\to L+H+\nu n$, with $Z_P=Z_L+Z_H$ and $A_P=A_L+A_H+\nu$, linearity of (20.2) yields

$$\Delta D=(n_{d,L}+n_{d,H})-n_{d,P}=\nu-2,\qquad
\Delta T=(n_{t,L}+n_{t,H})-n_{t,P}=-\nu. \tag{20.6}$$

![Figure 20.4: splits enumerated by the number of tritons moved](../figures/ch20_fig4.svg)

*Figure 20.4. The $19{,}427{,}330$ binary splits enumerated in test T4, by the number $\nu$ of tritons moved between daughters ($\nu=0,\dots,6$); for every split $\Delta D=\nu-2$ and $\Delta T=-\nu$.*

For $^{236}$U $\to\,^{94}$Sr $+\,^{140}$Xe $+2n$, the count ledgers are $(38,52)\to(18,18)+(20,32)$, so $\Delta D=0$ and $\Delta T=-2$.

The instrument enumerates every alpha-wedge parent with $3\le Z_P\le92$, each admissible light daughter with $3\le Z_L\le Z_P-3$, emitted neutron count $\nu=0,\ldots,6$, and heavy daughter still inside the wedge. All 19,427,330 splits satisfy (20.6). The counts by $\nu=0,\ldots,6$ are 2,786,146; 2,786,146; 2,786,146; 2,782,318; 2,774,662; 2,763,352; and 2,748,560. The engine class label is determined by $\nu$: clean for 2, mixed for 3, adjacent for 4, and other for remaining enumerated values. The identity classifies arithmetic changes for a specified split; split probability and reaction mechanism require further operators.

## 20.5 Coordinate relabelling and independent observables

Using (20.3), the map from $(Z,N)$ to counts is

$$\begin{pmatrix}n_d\\n_t\end{pmatrix}
=\begin{pmatrix}2&-1\\-1&1\end{pmatrix}
\begin{pmatrix}Z\\N\end{pmatrix}
-\begin{pmatrix}2\\0\end{pmatrix}. \tag{20.7}$$

The determinant is $1$, and the inverse is $Z=2+n_d+n_t$, $N=2+n_d+2n_t$. Consequently, engine overlays expressed as grammar counts have direct coordinate forms: triton load $N-Z$, deuteron load $2Z-2-N$, row coordinate $Z-2$, column coordinate $5Z-2A-2=n_d-n_t$, golden boundary $2A=5Z-2$, and odd-valence flag $(N-Z)\bmod2$. The companion verifies each identity at all 7,139 wedge points with $3\le Z\le120$.

This coordinate equivalence locates the evidence boundary. A correlation between module counts and any function of $(Z,N)$ is also a correlation between that function and $(Z,N)$. Independent support for the physical module construction must use additional observables: a realizable contact graph, exclusion-compatible geometry, relaxed energy, or one frozen configuration that predicts multiple measurements. The integer grammar specifies candidate occupancy counts; subsequent chapters address construction and response.

## 20.6 Input ledger

| Quantity | Provenance | Role |
|---|---|---|
| Equations (20.1)–(20.5) | Integer composition rules | Exact map and validity domains |
| 287 $(Z,A)$ pairs | Engine `natural_basis` | Stored isotope list |
| Table 20.1 aggregates | Raw-pair recomputation | Computed consistency totals |
| Equation (20.6) and split classes | Integer identities | Derived for specified split |
| Equation (20.7) and overlay values | Unimodular coordinate map | Exact relabelling |

## 20.7 The next horizon

1. Build explicit contact graphs for each grammar count and prove slot feasibility for every occupancy (K, N).
2. Map each graph to an exclusion-compatible three-dimensional geometry and calculate its boundary response (K, P).
3. Derive relaxed energy and compare module counts against independent mass and separation-energy observables (A, P).
4. Use one frozen contact configuration to predict multiple independent observables, with held-out checks against isotope data (A, S).
5. Derive fission selection weights from a transition operator beyond the identity in (20.6) (K, A).

## 20.8 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch20_exact_nuclear_grammar -Promote
```

The exact-integer instrument covers the independent compositions, both grammars, the isotope-list aggregates, binary identities, and coordinate overlays. **All 25 checks met**, including exhaustive checks over the registered grids and split set.

## 20.9 Exercises and answers

**Exercise 1.** Decompose $^{208}$Pb.  
*Answer.* With $Z=82$, $A=208$: $n_t=208-164=44$ and $n_d=246-208-2=36$. The inverse gives $Z=2+36+44=82$ and $A=4+72+132=208$.

**Exercise 2.** Derive wedge (20.4).  
*Answer.* $n_t=A-2Z\ge0$ gives $A\ge2Z$; $n_d=3Z-A-2\ge0$ gives $A\le3Z-2$. Replacing $A$ by $Z+N$ gives the neutron-coordinate interval.

**Exercise 3.** Derive both changes in (20.6).  
*Answer.* Substitute daughter sums into (20.2). Proton counts cancel; mass-number balance gives $A_L+A_H-A_P=-\nu$. Hence $\Delta D=\nu-2$ and $\Delta T=-\nu$.

**Exercise 4.** Why does a unique integer decomposition not establish physical modules?  
*Answer.* Uniqueness follows from determinant one and the nonnegative-coordinate wedge. The transform contains no contact geometry, energy or independent measurement.

## 20.10 Results and connections

Chapter 19 defines conversion contact accounting. Chapter 21 tests three-slot contact capacity; Chapters 22–24 carry the grammar into packing, stability and nuclear moments. The exact grammar supplies their integer input space.
