# Chapter 19 — Neutron Conversion Ledger

*Volume III — Persistent Structures and Nuclear Construction.*  
Edition of 18 November 2026. Energies use the MeV rest-energy convention $c=1$ after the kg-to-MeV bridge. $Q$ is the free-conversion energy release; $E_e$ and $T_e$ denote total and kinetic electron energy.  
Executable companion: [`examples/ch19_neutron_and_conversion.cpp`](../examples/ch19_neutron_and_conversion.cpp). Output of record: [`validation/ch19_output.txt`](../validation/ch19_output.txt), 23 checks.

## 19.1 Free-conversion energy ledger

For an isolated complete region, a conversion ledger can be written

$$\Delta E_{\rm stored}+E_{\rm outgoing}=W_{\rm supplied},\qquad
\Delta\vec p_{\rm body}+\vec p_{\rm outgoing}+\Delta\vec p_{\rm medium}=0. \tag{19.1}$$

The free case sets $W_{\rm supplied}=0$ and takes the medium momentum term as zero for the isolated-region calculation. The reaction channel is $n\to p+e+\chi$, where $\chi$ labels the nonclosed-winding outgoing channel. The measured-mass unit bridge gives $m_nc^2=939.56542194\ {\rm MeV}$, $m_pc^2=938.27208943\ {\rm MeV}$ and $m_ec^2=0.51099895069\ {\rm MeV}$; the companion reproduces all three within relative error $10^{-8}$.

The available energy is

$$Q=(m_n-m_p-m_e)c^2=0.782333555\ {\rm MeV}. \tag{19.2}$$

In MeV rest-energy units, the maximum electron total energy occurs when the massless channel has zero energy and the proton recoils against the electron. Momentum conservation gives equal and opposite momenta. Combining $E_p=m_n-E_e$ with $E_p^2=m_p^2+E_e^2-m_e^2$ yields

$$E_e^{\max}=\frac{m_n^2+m_e^2-m_p^2}{2m_n}=1.292581313\ {\rm MeV},\qquad
T_e^{\max}=E_e^{\max}-m_e=0.781582363\ {\rm MeV}. \tag{19.3}$$

The proton recoil kinetic energy at the endpoint is $0.000751193\ {\rm MeV}$, and $T_e^{\max}+T_p=Q$ at printed precision. The endpoint is a kinematic boundary; energy and momentum conservation alone do not assign a probability density within the allowed region.

The companion draws 2,000,000 SYNTHETIC momentum-and-angle fixtures using a fixed generator, then solves the channel energy by bisection while enforcing recoil momentum. The fixture distribution is a coverage probe for the conservation constraints, not a decay-spectrum model. Of the draws, 1,817,439 have a nonnegative channel energy solution and 182,561 do not. The largest accepted electron energy is $1.292581117\ {\rm MeV}$, $2\times10^{-7}\ {\rm MeV}$ below the closed-form endpoint. The worst accepted energy discrepancy is $1.14\times10^{-13}\ {\rm MeV}$, below the registered $10^{-12}\ {\rm MeV}$ limit.

![Impression 19.1: a solid form leaving a ring of four with two lighter forms departing](../figures/ch19_imp1.svg)

*Impression 19.1. Artist's impression: schematic, not to scale, not data. One of four solid forms in a ring changes seat and sends out two lighter forms; the three that remain stay seated under the push arriving from outside.*

![Figure 19.1: flowchart from the conversion ledger to the contact graph of a converting neutron](../figures/ch19_fig1.svg)

*Figure 19.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

## 19.2 Endpoint sensitivity to a channel mass

The engine stores three convention values for the channel mass: $m_\chi=0.020$, $0.029$ and $0.060\ {\rm eV}/c^2$. For a nonzero channel mass, the endpoint configuration has proton and channel moving together, with combined invariant mass $m_p+m_\chi$. Substitution into (19.3) gives

$$E_e^{\max}(m_\chi)=\frac{m_n^2+m_e^2-(m_p+m_\chi)^2}{2m_n}c^2,\qquad
\Delta E_e^{\max}=-\frac{m_pm_\chi+m_\chi^2/2}{m_n}c^2. \tag{19.4}$$

![Figure 19.2: endpoint shift against channel mass](../figures/ch19_fig2.svg)

*Figure 19.2. The endpoint shift of (19.4) against the channel mass (15 points). The convention values $0.020$, $0.029$ and $0.060\ {\rm eV}/c^2$ give $-0.019972$, $-0.028960$ and $-0.059917\ {\rm eV}$ (test T2).*

The registered direct kinetic-energy solve obtains endpoint shifts $-0.019972$, $-0.028960$ and $-0.059917\ {\rm eV}$ for the three convention values. Relative to $Q$, shift magnitudes are $2.55\times10^{-8}$, $3.70\times10^{-8}$ and $7.66\times10^{-8}$. The worst relative difference between direct root and (19.4) is $5.94\times10^{-9}$ of the shift. The stored channel masses are convention inputs; endpoint sensitivity does not convert convention values into measurements.

## 19.3 Contact reconstruction as a graph problem

Represent protons and neutrons as the two vertex classes of a bipartite graph. A contact is an edge. Each vertex has degree at most three, and repeated contacts between the same pair are excluded. During an in-place neutron-to-proton conversion, all edges incident to the converting neutron disappear because the daughter proton cannot retain proton-proton contacts. Surviving edges remain. Re-formed contacts are the maximum additional edges in the daughter graph, subject to the degree cap and the existing edges.

For a complete bipartite graph with $Z$ proton vertices and $N$ neutron vertices, the maximum edge count under degree cap three is

$$C_{\max}(Z,N)=\min(3Z,3N,ZN). \tag{19.5}$$

The three terms are upper bounds from total proton slots, total neutron slots and the number of distinct possible pairs. A source-left-right-sink flow network realizes each possible contact as a unit-capacity middle edge and gives each vertex capacity three. For a cut with $a$ proton vertices on the source side and $b$ neutron vertices on the source side, cut capacity is $3(Z-a)+a(N-b)+3b$. Minimising over integer $0\le a\le Z$, $0\le b\le N$ yields the minimum in (19.5); integral capacities guarantee an integer maximum flow. The companion compares the max-flow result against (19.5) for every $1\le Z,N\le12$.

| Parent graph | Contacts lost | Survivors | Daughter maximum | Re-formed |
|---|---:|---:|---:|---:|
| Free neutron | 0 | 0 | 0 | 0 |
| Deuteron, p–n | 1 | 0 | 0 | 0 |
| Triton chain, n–p–n | 1 | 1 | 2 | 1 |
| Alpha ring, p–n–p–n | 2 | 2 | 3 | 1 |

Table 19.1. Registered graph fixtures for converting one neutron.

![Figure 19.3: contact graph of the alpha ring before and after one neutron converts](../figures/ch19_fig3.svg)

*Figure 19.3. Diagram of the last row of Table 19.1: the alpha ring $p$–$n$–$p$–$n$ has four contacts; when one neutron converts, the two contacts it carried are lost, two survive, the daughter can hold up to three, and one is re-formed.*

![Figure 19.4: exact contact maximum and engine capacity for two neutrons](../figures/ch19_fig4.svg)

*Figure 19.4. The exact maximum (19.5) and the slot count $3\min(Z,N)$ at $N=2$ for $Z=1,\dots,8$: they coincide once $\max(Z,N)\ge3$ and differ at $Z=1$ and $Z=2$ ($2$ against $3$, $4$ against $6$), where the pairs, not the slots, bound the count.*

The engine helper `contact_capacity(Z,N)` returns the exact maximum (19.5), $\min(3\min(Z,N),\,ZN)$: the slot count $3\min(Z,N)$ whenever $\max(Z,N)\ge3$, and the pair count $ZN$ for the four smaller pairs $(1,1),(1,2),(2,1),(2,2)$, whose maxima are $1,2,2,4$. It equals (19.5) at every $1\le Z,N\le12$ (test T4).

## 19.4 Input and model ledger

| Quantity | Provenance | Role |
|---|---|---|
| $m_n,m_p,m_e$ | Engine measured entries | MeV unit-bridge inputs |
| $c$ and electronvolt-to-MeV conversion | Engine constants | Unit bridge |
| $m_\chi=0.020,0.029,0.060\ {\rm eV}/c^2$ | Engine convention values | Sensitivity fixtures, not measurements |
| Momentum and angle draws | Fixed-seed generator | SYNTHETIC coverage fixtures |
| $Q,E_e^{\max},T_e^{\max}$ and endpoint shifts | Equations (19.2)–(19.4) | Computed |
| Contact degree cap and edge rule | Engine nuclear contact model | Construction rules |
| Max-flow capacities and Table 19.1 | Explicit graph fixtures | Computed exact integers |

## 19.5 The next horizon

1. Derive a transition operator and phase-space density for the nonclosed-winding channel, then predict the electron spectrum without fitting the fixture sampler (K, A).
2. Extend the contact graph to a spatially embedded contact model with energy and momentum assigned to removed and re-formed edges (K, P).
3. Derive a conversion barrier and daughter-state population from the same contact law, then calculate a rate before comparison with measured lifetimes (K, A).
4. Replace the isolated-region momentum assumption with an explicit medium-recoil term and close the complete momentum ledger (P, N).
5. Generalise max-flow contact reconstruction to arbitrary occupancy and local edge constraints, retaining a proof of the capacity domain (N, C).

## 19.6 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch19_neutron_and_conversion -Promote
```

The registered execution covers V0–V2 and T1–T4: helper values, mass conversion, capacity enumeration, a synthetic kinematic coverage probe, channel-mass sensitivity, four conversion graphs and the engine capacity domain. **All 23 checks met.**

## 19.7 Exercises and answers

**Exercise 1.** Verify the free energy release from the three rest energies.  
*Answer.* The displayed rest energies subtract to $0.782333559\ {\rm MeV}$ at their shown precision. The full stored constants give the registered $0.782333555\ {\rm MeV}$.

**Exercise 2.** Derive (19.3).  
*Answer.* At the endpoint $m_n=E_e+E_p$ and $p_p^2=p_e^2=E_e^2-m_e^2$. Hence $(m_n-E_e)^2=m_p^2+E_e^2-m_e^2$. Solving the resulting linear equation in $E_e$ gives (19.3).

**Exercise 3.** Derive (19.4) by finite differencing the invariant mass.  
*Answer.* Expand $(m_p+m_\chi)^2-m_p^2=2m_pm_\chi+m_\chi^2$. Division by $-2m_n$ gives the shift.

**Exercise 4.** Why can four re-formed contacts be impossible in the alpha-ring fixture?  
*Answer.* Conversion removes two edges and leaves two survivors. The daughter graph has degree-three and unique-pair constraints; max-flow adds one edge, so the daughter maximum is three rather than four.

## 19.8 Results and connections

Chapter 15 supplies momentum and energy accounting for interacting bodies. Chapter 18 separates lock geometry from response. Chapter 20 gives exact nuclear contact grammar; equation (19.5) supplies a capacity limit for that construction.
