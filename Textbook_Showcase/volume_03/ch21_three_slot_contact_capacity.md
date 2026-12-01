# Chapter 21 — Three-Slot Contact Capacity

*Volume III — Persistent Structures and Nuclear Construction.*  
Edition of 18 November 2026. $Z$ and $N$ count proton and neutron vertices. $E$ denotes contact edges. Sphere radius is normalized to 1, so touching distance is 2.  
Executable companion: [`examples/ch21_three_slot_contact_capacity.cpp`](../examples/ch21_three_slot_contact_capacity.cpp). Output of record: [`validation/ch21_output.txt`](../validation/ch21_output.txt), 23 checks.

## 21.1 Exact capacity of the contact graph

The engine contact rule permits edges only between unlike vertices, with at most three edges incident on each vertex. Let $G=(P\cup N,E)$ be a simple bipartite graph, with $|P|=Z$, $|N|=N$. Every graph obeys $|E|\le3Z$, $|E|\le3N$, and $|E|\le ZN$. These bounds are jointly tight:

$$E_{\max}(Z,N)=\min(3Z,3N,ZN). \tag{21.1}$$

To prove tightness, build a flow network with source-to-proton capacities 3, unit-capacity edges for every proton-neutron pair, and neutron-to-sink capacities 3. For a cut with $a$ protons and $b$ neutrons on the source side, capacity is

$$C(a,b)=3(Z-a)+a(N-b)+3b. \tag{21.2}$$

At fixed $a$, this expression is linear in $b$; at fixed $b$, linear in $a$. A minimum over the rectangle occurs at a corner. The four corner values are $3Z+3N$, $3Z$, $ZN$ and $3N$. The first cannot be smaller than either $3Z$ or $3N$. Thus the minimum cut equals (21.1). Integral capacities produce an integer flow, which directly defines a graph achieving maximum capacity.

The slot count $3\min(Z,N)$ agrees with (21.1) exactly when $\max(Z,N)\ge3$; below that the pair count $ZN$ binds. Over all 1,600 pairs with $1\le Z,N\le40$, the companion's max-flow value matches (21.1); every flow-readback graph has the specified edge count, degree at most three, and no repeated edge. The engine's `contact_capacity` returns (21.1) itself and matches the exact capacity at all 1,600 pairs (test T4).

The regime split is explicit after setting $s=\min(Z,N)$ and $\ell=\max(Z,N)$:

$$E_{\max}=s\min(3,\ell)=\begin{cases}s\ell,&\ell<3,\\3s,&\ell\ge3.\end{cases} \tag{21.3}$$

For $\ell\ge3$, the larger vertex class supplies at least three distinct partners to every vertex in the smaller class, so all $3s$ slots on the smaller side can be filled without violating uniqueness. For $\ell<3$, pair availability $s\ell$ is the active limit. The four exceptional pairs are exactly the complete bipartite graphs with both class sizes below three. The formula therefore separates a degree-limited regime from a simple-pair-limited regime.

![Impression 21.1: a central solid form with three neighbouring forms seated on its slots](../figures/ch21_imp1.svg)

*Impression 21.1. Artist's impression: schematic, not to scale, not data. A proton (blue) with three neutrons (gold) touching it, one on each of its three slots; the push arriving from outside keeps them seated.*

![Figure 21.1: flowchart from the contact graph to the capacity, the module ledger and the geometry](../figures/ch21_fig1.svg)

*Figure 21.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

## 21.2 Module contacts inside the capacity

The alpha ring has four internal contacts, each deuteron contributes one, and each triton contributes two. For the Chapter 20 grammar,

$$E_{\rm int}=4+n_d+2n_t
=4+(2Z-2-N)+2(N-Z)=N+2. \tag{21.4}$$

At every one of the 7,140 wedge points with $2\le Z\le120$, $E_{\rm int}$ equals $N+2$ and does not exceed the exact capacity. The remaining capacity is available for contacts between modules, subject to spatial realization.

| Nucleus | Capacity | Internal contacts | Slack | Free proton slots | Free neutron slots |
|---|---:|---:|---:|---:|---:|
| He-4 | 4 | 4 | 0 | 2 | 2 |
| C-12 | 18 | 8 | 10 | 10 | 10 |
| O-16 | 24 | 10 | 14 | 14 | 14 |
| Ca-40 | 60 | 22 | 38 | 38 | 38 |
| Fe-56 | 78 | 32 | 46 | 46 | 58 |
| Pb-208 | 246 | 128 | 118 | 118 | 250 |

Table 21.1. Capacity and grammar contact ledger for six nuclei.

![Figure 21.2: capacity and internal contacts against mass number for six nuclei](../figures/ch21_fig2.svg)

*Figure 21.2. The capacity and the internal contacts of Table 21.1 against mass number for He-4, C-12, O-16, Ca-40, Fe-56 and Pb-208 (test T2). The two coincide at He-4 and separate with growing slack.*

Across the 284 alpha-valid entries in the stored isotope list, slack ranges from 0 at He-4 alone to 132 at U-234; mean slack is 74.33. Slack counts potential additional contacts under the graph rule. The number and arrangement of realized contacts require a spatial configuration.

For a module with $Z_m$ protons, $N_m$ neutrons and $E_m$ internal contacts, total unoccupied degree slots are $3Z_m-E_m$ and $3N_m-E_m$. The alpha ring has two available proton slots and two available neutron slots. The ring already uses every unlike pair internally, so those slots only accept contacts with other modules. The deuteron gives $(2,2)$ available slots; the triton gives $(1,4)$.

The contact ledger has three scales: pair availability $ZN$, degree capacity $3Z$ and $3N$, and realized graph size. Equation (21.1) is the maximum over all simple bipartite graphs with the declared class sizes and degree cap. A fixed molecular or nuclear graph can fall below that maximum because of its chosen internal edges, module partition or spatial embedding. Graph slack is therefore an upper capacity for extra edges; a geometric realization adds distance and non-overlap constraints before any edge becomes a physical contact.

## 21.3 Geometry beyond graph degree

The geometric checker classifies frozen unit-radius coordinates as unlike contacts at distance 2, like contacts, or overlaps. All coordinates below are SYNTHETIC normalized fixtures. Pair-level known answers verify unlike touching, like touching and overlap classification.

| Configuration | Geometric result |
|---|---|
| Alpha square ring | 4 unlike contacts; no like contacts or overlaps; like-pair spacing $2\sqrt2=2.828427$ |
| Equal-sphere tetrahedron, 2 p and 2 n | 4 unlike and 2 like contacts |
| Bent n–p–n at $90^\circ$ | 2 unlike contacts; no like contact or overlap |
| Bent n–p–n at $60^\circ$ | The two neutrons touch |
| Bent n–p–n at $50^\circ$ | The two neutrons overlap |
| Four-neighbour star | 4 unlike contacts; no like contacts or overlaps; central degree 4; neighbour spacing 3.265986 |
| Twelve-neighbour icosahedral shell | 12 unlike centre contacts; no overlaps; central degree 12; shell spacing 2.102924 |

Table 21.2. Executed geometric classifications.

![Figure 21.3: a neutron-proton-neutron triple at three bend angles](../figures/ch21_fig3.svg)

*Figure 21.3. Diagram of the bent n–p–n rows of Table 21.2 for unit-radius solids: at $90^\circ$ the neutrons are $2\sqrt2$ apart, at $60^\circ$ they touch and at $50^\circ$ they overlap.*

![Figure 21.4: neutron separation against bend angle](../figures/ch21_fig4.svg)

*Figure 21.4. The neutron separation $4\sin(\theta/2)$ against the bend angle of the n–p–n triple (19 points, $30^\circ$ to $120^\circ$) with the contact distance $2$; the curves cross at $60^\circ$ (test T3).*

For the bent triton, neutron-neutron distance is $4\sin(\theta/2)$ when each neutron lies distance 2 from the central proton. Equality to 2 occurs at $\theta=60^\circ$. A wider bend leaves clearance; a smaller angle produces overlap. The alpha ring and tetrahedron show that equal contact counts or compactness alone do not classify a graph: pair type and coordinates matter.

The star gives four geometrically valid unlike contacts at one centre, while the icosahedral shell gives twelve. The three-slot limit therefore comes from the stated construction rule, not a general equal-sphere packing limit. Graph capacity, permitted rule and realized spatial geometry are separate objects.

## 21.4 Input ledger

| Quantity | Provenance | Role |
|---|---|---|
| Unlike-pair rule and degree cap 3 | Engine nuclear construction | Declared graph rule |
| Equation (21.1) | Flow/min-cut argument | Exact graph capacity |
| Equation (21.4) | Chapter 20 count map | Derived internal contacts |
| Isotope list and named nuclides | Engine stored entries | Input coordinates |
| Geometry coordinates and unit radii | Registered fixtures | SYNTHETIC normalized embeddings |
| Contact/slack values | Graph and geometry calculations | Computed |

## 21.5 The next horizon

1. Derive the three-slot rule from a contact traction or exclusion functional, or retain the cap explicitly as an independent construction postulate (K, P).
2. Optimize spatial embeddings for each admissible contact graph while preserving unlike contact, non-overlap and orientation constraints (K, N).
3. Determine the realized inter-module contacts for natural nuclei and compare predictions with independent separation-energy data (A, P).
4. Add orientation, loop-length and circulation constraints to the frozen-coordinate checker (N, C).
5. Couple the realized graph to a stiffness operator and compute zero modes and restoring spectra (K, P).

## 21.6 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch21_three_slot_contact_capacity -Promote
```

The instrument checks hand-solvable flows, geometric checker answers, 1,600 capacity graphs, 7,140 module compositions, six named nuclei, five geometric arrangements and the engine capacity domain. **All 23 checks met.** Geometric fixtures print `[SYNTHETIC]` in output.

## 21.7 Exercises and answers

**Exercise 1.** Evaluate (21.1) for $(Z,N)=(1,2)$ and $(3,3)$.  
*Answer.* The values are $\min(3,6,2)=2$ and $\min(9,9,9)=9$.

**Exercise 2.** Derive (21.4) from the Chapter 20 grammar.  
*Answer.* Substitute $n_d=2Z-2-N$ and $n_t=N-Z$ into $4+n_d+2n_t$; cancellation leaves $N+2$.

**Exercise 3.** Why can He-4 have two free proton slots at zero graph slack?  
*Answer.* The ring already contains all four distinct unlike pairs among its two protons and two neutrons. Remaining degree slots cannot create additional internal pairs; external modules are required.

**Exercise 4.** At what bend angle do triton neutrons touch?  
*Answer.* $4\sin(\theta/2)=2$ gives $\theta=60^\circ$.

**Exercise 5.** Does sphere packing imply the degree cap of three?  
*Answer.* No. The registered star and icosahedral shell geometries place four and twelve unlike neighbours, respectively, without overlap.

## 21.8 Results and connections

Chapter 20 provides integer module counts; Chapter 22 treats seating geometry, and Chapter 23 addresses stability. Equation (21.1) bounds possible contacts, while a spatial configuration and response operator determine realized contacts and restoring behaviour.
