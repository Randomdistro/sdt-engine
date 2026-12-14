# Chapter 22 — Interstitial Seating and Packing

*Volume III — Persistent Structures and Nuclear Construction.*  
Edition of 18 November 2026. $F(n)$ is a bipartite tier capacity; $B(n)$ is a triton-shell vertex count; $R(n)$ is a deuteron-link count. Stored closure values are comparison inputs.  
Executable companion: [`examples/ch22_interstitial_seating_and_packing.cpp`](../examples/ch22_interstitial_seating_and_packing.cpp). Output of record: [`validation/ch22_output.txt`](../validation/ch22_output.txt), 23 checks.

## 22.1 Tier geometry and capacity arithmetic

Each tier has two unlike layers, one proton and one neutron. A triangular layer of order $n$ contains points $(i,j)$ with $i,j\ge0$ and $i+j\le n$. Summing rows gives

$$L(n)=\sum_{i=0}^{n}(n-i+1)=\frac{(n+1)(n+2)}2. \tag{22.1}$$

The doubled capacity, triton-shell count and deuteron-link remainder are

$$F(n)=2L(n)=(n+1)(n+2),\qquad B(n)=2(n+1),\qquad R(n)=n(n+1). \tag{22.2}$$

![Impression 22.1: triangular layers of solid spheres stacked in tiers with the push arriving outside](../figures/ch22_imp1.svg)

*Impression 22.1. Artist's impression: schematic, not to scale, not data. One triangular tier of ten touching solid forms in rows of one to four; the push arriving from outside keeps the tier seated.*

![Figure 22.1: flowchart from the tier law to the closure schedule, the polyhedral test and parity](../figures/ch22_fig1.svg)

*Figure 22.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

![Figure 22.2: tier, shell and link capacities against tier index](../figures/ch22_fig2.svg)

*Figure 22.2. The capacities of (22.2) for $n=0,\dots,8$: $F(n)=(n+1)(n+2)$, $B(n)=2(n+1)$ and $R(n)=n(n+1)$, with $B(n)+R(n)=F(n)$ for every $n$ (test T1, $0\le n\le40$).*

Algebra gives $B(n)+R(n)=F(n)$. Exhaustive enumeration for $0\le n\le40$ reproduces all three engine formulas. Initial layer counts are $1,3,6,10,15,21$ at $n=0,\ldots,5$.

## 22.2 Closure schedule and onset family

The species-pure schedule starts with deuteron tiers $F(0)+F(1)+F(2)=20$. From onset $n=3$, triton shells and link remainders add successive increments:

$$20+B(3)=28,\quad 28+R(3)+B(4)=50,\quad
50+R(4)+B(5)=82, \tag{22.3}$$
$$82+R(5)+B(6)=126,\quad126+R(6)+B(7)=184. \tag{22.4}$$

![Figure 22.3: closure ladder built from tier steps](../figures/ch22_fig3.svg)

*Figure 22.3. Diagram of the schedule (22.3)–(22.4): the species-pure sums $2,8,20,28,40,50,70,82,112,126,168,184$ and the steps $F(1),F(2),B(3),R(3),B(4),R(4),B(5),R(5),B(6),R(6),B(7)$ that join them; the closures are $2,8,20,28,50,82,126,184$ (test T2).*

The stored closure comparison list is $2,8,20,28,50,82,126$. The independently assembled schedule agrees at every listed entry. The value 184 is a forward evaluation of the formulas. It is not part of the stored comparison list.

The engine’s synchrony-pricing rule uses lock coordination $q=4$ and places onset at $n=q-1=3$. The recorded resistance-unit changes for $n=0,\ldots,8$ are $3,2,1,-1,-2,-3,-4,-5,-6$, with a sign change between tiers 2 and 3 (the value is $q-1-n$ for $n<q-1$ and $q-2-n$ for $n\ge q-1$, so 0 is skipped). This pricing law is a construction premise; the companion checks its arithmetic and its relation to $q$.

An independently defined onset family was evaluated at $n_0=1,\ldots,6$:

| Onset $n_0$ | First seven closure values |
|---:|---|
| 1 | 2, 6, 14, 28, 50, 82, 126 |
| 2 | 2, 8, 14, 28, 50, 82, 126 |
| 3 | 2, 8, 20, 28, 50, 82, 126 |
| 4 | 2, 8, 20, 40, 50, 82, 126 |
| 5 | 2, 8, 20, 40, 70, 82, 126 |
| 6 | 2, 8, 20, 40, 70, 112, 126 |

Table 22.1. The $n_0=3$ schedule uniquely reproduces the stored seven-value list within the tested family. This comparison establishes arithmetic agreement for a declared candidate family. A contact-dynamical derivation of synchrony pricing remains a separate mechanism.

![Figure 22.4: change in resistance against tier index](../figures/ch22_fig4.svg)

*Figure 22.4. The change in resistance units for $n=0,\dots,8$ (test T3): $3,2,1,-1,-2,-3,-4,-5,-6$. It is positive for $n\le2$ and negative from $n=3=q-1$, which selects the onset $n_0=3$ of Table 22.1.*

The species-pure sub-shell sums are $2,8,20,28,40,50,70,82,112,126,168,184$. The eleven increments are $F(1),F(2),B(3),R(3),B(4),R(4),B(5),R(5),B(6),R(6),B(7)$.

## 22.3 Polyhedral consistency of shell links

If $B(n)$ vertices and $R(n)$ links form a convex polyhedral shell, Euler’s formula gives $F=2-V+E$; a minimum of three edges per face gives $E\le3V-6$. Substituting (22.2) requires

$$n(n+1)\le6n,\qquad n\le5. \tag{22.5}$$

The edge inequality follows directly from incidence counting. Every edge belongs to two face boundaries, so the sum of face degrees is $2E$. A convex polyhedron has at least three edges per face, hence $3F\le2E$. Euler's identity gives $F=E-V+2$. Combining the inequalities yields $3(E-V+2)\le2E$, or $E\le3V-6$. For the tier family, $V=2(n+1)$ and $E=n(n+1)$; substitution factors as $n(n-5)\le0$. Nonnegative integer tiers therefore satisfy the convex-shell edge inequality through $n=5$.

The face sequence in Table 22.2 uses Euler's count $F=2-V+E$. The edge-test column instead uses the proposed link count $R=E$ against the maximum $3V-6$. These two derived quantities can coincide numerically while retaining different definitions; the $n=7$ row gives $F=42$ and $3V-6=42$, while the proposed link count is 56.

| $n$ | Vertices $V=B$ | Links $R=E$ | Faces $F$ | Edge limit $3V-6$ | Test $R\le3V-6$ |
|---:|---:|---:|---:|---:|---|
| 3 | 8 | 12 | 6 | 18 | 12 $\le$ 18 |
| 4 | 10 | 20 | 12 | 24 | 20 $\le$ 24 |
| 5 | 12 | 30 | 20 | 30 | 30 $\le$ 30 |
| 6 | 14 | 42 | 30 | 36 | 42 $>$ 36 |
| 7 | 16 | 56 | 42 | 42 | 56 $>$ 42 |
| 8 | 18 | 72 | 56 | 48 | 72 $>$ 48 |

Table 22.2. Euler face counts and the convex-polyhedron edge test for the shell/link count family. The test compares the proposed link count $R=E$ with $3V-6$. At $n=6$, 42 links exceed the 36-edge limit for 14 vertices; at $n=7$, 56 links exceed the 42-edge limit for 16 vertices. The equality $F=3V-6=42$ at $n=7$ is a numerical coincidence between face count and edge limit; $F$ does not enter the test.

![Figure 22.5: shell link count against the convex-polyhedron edge limit](../figures/ch22_fig5.svg)

*Figure 22.5. The link count $R(n)$ and the limit $3V-6$ of Table 22.2 for $n=3,\dots,8$ (test T4). The two meet at $n=5$ ($30$ and $30$) and $R$ exceeds the limit from $n=6$ ($42>36$).*

The asymptotic mismatch is also visible in the ratio

$$\frac{R(n)}{3V(n)-6}=\frac{n(n+1)}{6n}=\frac{n+1}{6},\qquad n>0. \tag{22.6}$$

The proposed link count grows quadratically while the convex-shell edge ceiling grows linearly. The ratio reaches one at $n=5$ and exceeds one for every integer tier above five. This identifies the structural consequence of extending the formulas: either the link family ceases to be the edge set of a convex polyhedron, the vertex interpretation changes, or additional incidence structure is required. The formulas themselves remain well-defined arithmetic counts across the full computed range.

At equality, $E=3V-6$ and Euler's formula gives $F=2V-4$. The incidence inequality $3F\le2E$ then also reaches equality, so every face has exactly three edges. The $n=5$ shell-count candidate therefore saturates the convex-polyhedron edge limit and must be a triangulated sphere if the vertex and link interpretations hold. This is a stronger structural implication than edge-count feasibility alone; a geometric realization must satisfy the corresponding triangular face incidence.

## 22.4 Triton parity as a coordinate rule

The engine parity flag is computed over the full grid $1\le Z\le120$, $1\le A\le400$. Since $n_t=N-Z$, odd $Z$ and even $n_t$ are equivalent to odd $N$ and odd $Z$. The engine condition also requires $N\ge Z$. The computed condition is therefore

$$Z\text{ odd},\quad N\text{ odd},\quad N\ge Z. \tag{22.7}$$

The embedded isotope list contains nine entries satisfying (22.7): H-2, Li-6, B-10, N-14, K-40, V-50, La-138, Lu-176 and Ta-180. This is the same parity classification expressed through $n_t$; count equivalence does not provide an independent physical mechanism for an unpaired triton seat.

## 22.5 Input ledger

| Quantity | Provenance | Role |
|---|---|---|
| Equations (22.1)–(22.2) | Triangular lattice and engine formulas | Exact tier arithmetic |
| Stored closure list | Engine `magic_numbers` | Comparison input |
| Equation (22.3) and forward 184 | Tier schedule | Computed construction sequence |
| $q=4$ and onset pricing | Engine rule | Construction premise, checked arithmetically |
| Euler inequality | Convex polyhedron geometry | Necessary shell condition |
| Parity set | Engine grid and isotope list | Exact coordinate classification |

## 22.6 The next horizon

1. Derive the synchrony-pricing law from contact dynamics without fitting the stored closure list (K, P).
2. Construct a non-polyhedral contact topology for tiers beyond $n=5$, or revise the geometric meaning of $R(n)$ while preserving tested arithmetic (K, N).
3. Derive a closure response that includes deformable circulation and compare predicted radii with independent isotope measurements (K, A).
4. Use a held-out closure or isotope observable to distinguish the bipartite seating model from shared counting formulas (A, S).
5. Compute species-specific occupancy and lifetimes from an explicit state and transition operator (K, P).

## 22.7 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch22_interstitial_seating_and_packing -Promote
```

The instrument checks lattice enumeration, tier formulas, closure sums, six onset schedules, Euler consistency for $n=3,\ldots,8$, and parity across the registered grid. **All 23 checks met.**

## 22.8 Exercises and answers

**Exercise 1.** Verify $F(3)=B(3)+R(3)$.  
*Answer.* $20=8+12$.

**Exercise 2.** Compute the closure 126.  
*Answer.* $82+R(5)+B(6)=82+30+14=126$.

**Exercise 3.** What replaces 28 for onset $n_0=4$?  
*Answer.* The schedule first adds $F(3)=20$, yielding closure 40; the next triton-shell increment gives 50.

**Exercise 4.** At what $n$ does (22.5) first fail?  
*Answer.* $n(n+1)\le6n$ holds through $n=5$ and first fails at $n=6$.

**Exercise 5.** Why does even $n_t$ with odd $Z$ imply odd $N$?  
*Answer.* $N=n_t+Z$ is the sum of an even and odd integer.

## 22.9 Results and connections

Chapter 21 gives graph capacity and geometric checks. Chapter 23 addresses stability, while Chapter 24 treats nuclear moments. The schedule supplies candidate tier counts; closure dynamics and later observables require separate operators.
