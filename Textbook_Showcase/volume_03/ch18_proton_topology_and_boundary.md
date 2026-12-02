# Chapter 18 — Proton Lock Geometry and Boundary

*Volume III — Persistent Structures and Nuclear Construction.*  
Edition of 18 November 2026. Notation: $R_{p,\rm lock}$ is the lock length; $R_p$ is the stored electromagnetic-response radius; $\bar\lambda_p$ is the proton wake length; $\varpi_b$ is the baryon koppa length. $\mathrm{Om}=R/k^2$, $k=c/v$, and $z_{\rm depth}=\mathrm{Om}/r$; spectral $z$ remains separate.  
Executable companion: [`examples/ch18_proton_topology_and_boundary.cpp`](../examples/ch18_proton_topology_and_boundary.cpp). Output of record: [`validation/ch18_output.txt`](../validation/ch18_output.txt), 29 checks.

## 18.1 Geometry, scale and response

The proton lock construction has three distinct calculations. Close-packed void geometry supplies a coordination choice under the engine's price rule. The selected coordination enters an action-length scale. A wake closure and an interaction-volume identity connect that scale to other engine quantities. The calculation separates these definitions from the response problem: a lock geometry does not by itself supply a deformation spectrum, scattering law or stability lifetime.

For a sphere arrangement with sphere radius $R$, let $\rho R$ denote a void radius measured from the void centre to the nearest sphere surface. A regular tetrahedral void has four surrounding centres at alternate vertices of a cube whose edge is $\sqrt2R$. A regular octahedral void has six surrounding centres at octahedron vertices. Adjacent vertices are separated by $2R$ for touching spheres; opposite vertices are separated by $2\sqrt2R$. The void-centre-to-vertex distance is $\sqrt2R$. Thus

$$\rho_t=\sqrt{\frac32}-1=0.224744871392,\qquad
\rho_o=\sqrt2-1=0.414213562373. \tag{18.1}$$

The engine assigns the price $q\rho^3$ to a void with coordination $q$. Coordinate evaluation gives

$$P_t=4\rho_t^3=0.045407685,\qquad
P_o=6\rho_o^3=0.426406871,\qquad \frac{P_o}{P_t}=9.3906. \tag{18.2}$$

![Impression 18.1: four touching solid forms around a small gap with the push arriving outside](../figures/ch18_imp1.svg)

*Impression 18.1. Artist's impression: schematic, not to scale, not data. Four touching solid forms hold a small gap between them, seen in projection; the push arrives from outside and keeps them seated.*

![Figure 18.1: flowchart from void pricing to the lock length and the interaction volume](../figures/ch18_fig1.svg)

*Figure 18.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

![Figure 18.2: tetrahedral and octahedral voids between touching spheres](../figures/ch18_fig2.svg)

*Figure 18.2. Diagram of the two voids priced in (18.2). The tetrahedral void (four surrounding centres, shown in projection along a cube axis) has ratio $\rho_t=0.224745$; the octahedral void (six centres, four of them in the section shown) has $\rho_o=0.414214$. The lower price $4\rho_t^3$ selects coordination 4.*

| quantity | tetrahedral void | octahedral void | simple-cubic cell |
| --- | ---: | ---: | ---: |
| coordination $q$ | 4 | 6 | 8 |
| void ratio $\rho$ | $0.224745$ | $0.414214$ | $0.732051$ |
| price $q\rho^3$ | $0.045408$ | $0.426407$ | — |
| selected by the price rule | yes | no | not priced |

Table 18.1. Void geometry from the coordinate instrument (test T1 and V1). The price ratio is $P_o/P_t=9.3906$.

The smaller tetrahedral price selects $q=4$. The engine's proton trefoil winding is $W_{\rm proton}=3$, so the two separately defined integers satisfy $q=W_{\rm proton}+1=4$. Equality is a convergence of void pricing and winding count. The price law is an engine construction rule; the coordinate instrument checks the geometric values used by that rule.

The instrument independently computes centre-to-vertex distances from point coordinates. For a simple-cubic cell with eight unit-radius spheres at cube corners and edge length 2, the void ratio is $\sqrt3-1=0.732050807569$. For the tetrahedral and octahedral point sets, minimum pair distances equal the sphere diameter, and computed ratios and prices match the engine constants to the registered tolerance $10^{-14}$.

## 18.2 Directional moments

The four tetrahedral contact directions are the vectors $(\pm1,\pm1,\pm1)/\sqrt3$ whose sign product is positive. For a unit observation direction $\hat n$, define

$$M_j(\hat n)=\frac14\sum_{a=1}^4(\hat n_a\cdot\hat n)^j. \tag{18.3}$$

Direct summation gives

$$M_2=\frac13,\qquad M_4=\frac{1+4(n_x^2n_y^2+n_x^2n_z^2+n_y^2n_z^2)}9. \tag{18.4}$$

![Figure 18.3: fourth directional moment of the four channels from the axis to the body diagonal](../figures/ch18_fig3.svg)

*Figure 18.3. The moment $M_4$ of (18.4) along the direction $(1,t,t)$ from the $[100]$ axis ($1/9$) to the body diagonal $[111]$ ($7/27$), 21 points; the isotropic value is $1/5$ and the relative range is $0.7407$ (test T2).*

![Figure 18.4: void ratio against coordination for three sphere arrangements](../figures/ch18_fig4.svg)

*Figure 18.4. Void ratios of Table 18.1 against coordination: $0.224745$ (4), $0.414214$ (6), $0.732051$ (8).*

The second moment is direction independent. The fourth moment retains cubic anisotropy: $M_4=1/9$ on a coordinate axis and $M_4=7/27$ along a body diagonal. The spherical mean is $1/5$. For the mean, rotational symmetry gives $\langle n_i^2n_j^2\rangle=1/15$ for distinct axes; substitution in (18.4) yields $(1+4/5)/9=1/5$.

The companion checks 20,000 fixed-seed generated directions, the axis and diagonal values, and a 24-point Gauss–Legendre by 64-point azimuth quadrature. The generated directions are **SYNTHETIC numerical fixtures**. Maximum observed discrepancies for the second moment and fourth-moment expression are $2.78\times10^{-16}$ and $3.89\times10^{-16}$; the computed spherical mean is $0.2000000000000017$. These calculations establish properties of the four-vector set and its quadrature, not an observed proton anisotropy.

## 18.3 Action-length scale and stored radius

With four action relays, the lock length is

$$R_{p,\rm lock}=q\frac{\hbar}{m_pc}=4\frac{\hbar}{m_pc}
=8.412356402056\times10^{-16}\ {\rm m}=0.841235640\ {\rm fm}. \tag{18.5}$$

The instrument calculates and prints (18.5) before loading the stored radius. The stored value is $R_p=8.414000\times10^{-16}\ {\rm m}$. The comparison is retained as a ratio rather than forced to unity:

$$C_g=\frac{R_p}{R_{p,\rm lock}}=1.000195379019,\qquad
W_{\rm eff}=\frac{R_pm_pc}{\hbar}-1=3.000782. \tag{18.6}$$

The numerical difference corresponds to approximately $0.0195\%$ in the stored values. The lock length is an exclusion-envelope construction; the stored radius is an electromagnetic-response root-mean-square radius inferred spectroscopically. Operational equivalence requires an uncertainty and definition bridge. The stored entry supplies no uncertainty, so (18.6) is a comparison of recorded values, not an uncertainty-weighted agreement test.

The companion reports a look-elsewhere calculation for the offset $0.00078$ from the preselected integer 4: a uniform value has a $0.156\%$ chance of landing within that offset of the single integer and a $0.17\%$ chance of landing within the offset of any integer from 1 through 10. These are conditional calculations under a uniform distribution and the stated integer range; the probabilities do not replace an independently specified sampling model.

## 18.4 Wake closure and interaction volume

The engine defines the proton wake length as $\bar\lambda_p=R_p/4$. Its baryon koppa closure is

$$\ell_P^2=\varpi_b\bar\lambda_p,\qquad
\varpi_b=\frac{\ell_P^2}{R_p/4}=1.241873175671\times10^{-54}\ {\rm m}. \tag{18.7}$$

Substitution back into $\sqrt{\varpi_bR_p/4}$ returns the stored $\ell_P=1.616255\times10^{-35}\ {\rm m}$. The return is an inverse evaluation of the same closure inputs. Independent determination of $\ell_P$ requires an independent wake or koppa measurement chain. Replacing $R_p/4$ by the legacy Compton wake $\hbar/(m_pc)$ gives $1.242115812\times10^{-54}\ {\rm m}$; the ratio of engine closure to that value is $1/C_g=0.999804659146$.

The pair interaction volume uses a cylinder of cross-section $\pi R_{p,\rm lock}^2/4$ and length $r_e$:

$$V_{\rm int}=\frac{\pi}{4}R_{p,\rm lock}^2r_e
=1.566235\times10^{-45}\ {\rm m^3}. \tag{18.8}$$

The engine pressure is

$$P_{\rm eff}=\frac{4\alpha\hbar c}{\pi R_{p,\rm lock}^2r_e^2}
=5.227252\times10^{31}\ {\rm Pa}. \tag{18.9}$$

Using the stored-constant identity $\alpha\hbar c=m_ec^2r_e$ gives $P_{\rm eff}=m_ec^2/V_{\rm int}$. The companion obtains $P_{\rm eff}V_{\rm int}/(m_ec^2)=1.000000000005$ and the Coulomb identity ratio $1.000000000005$, each within the registered $10^{-9}$ tolerance. The two forms share the same inputs and constitute one identity chain.

## 18.5 Input and model ledger

| Quantity | Provenance | Role |
|---|---|---|
| $m_p,m_e,\hbar,\alpha,R_p,r_e,\ell_P$ | Engine measured/calibrated entries | Inputs; stored $R_p$ has no uncertainty metadata |
| $c$ | Engine relay-speed scale | Unit bridge |
| $\rho_t,\rho_o$ and prices | Coordinate construction | Derived geometry under the engine price rule |
| Four-channel moments | Direction set and analytic sums | Derived; direction fixtures are SYNTHETIC |
| $R_{p,\rm lock},C_g,W_{\rm eff}$ | Equations (18.5)–(18.6) | Computed |
| $\varpi_b,V_{\rm int},P_{\rm eff}$ | Engine closure definitions | Computed; closure identities retain shared-input status |

## 18.6 The next horizon

1. Derive the contact price $q\rho^3$ from an explicit traction and displacement functional, including the admissible variation class (K, P).
2. Define an operational map from the exclusion envelope to the spectroscopic response radius, then propagate both measurement uncertainties into $C_g$ (A, P).
3. Derive a finite-body proton response operator from contact geometry, cross-section and relay redistribution; calculate its linear spectrum and conservation balance (K, P).
4. Specify a measurement protocol for the rank-four directional fingerprint and predict detector-level angular coefficients (A, S).
5. Construct a wake measurement independent of stored $\ell_P$ and use the result to identify $\varpi_b$ without inverse substitution (A, P).

## 18.7 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch18_proton_topology_and_boundary -Promote
```

The companion covers V0–V1 and T1–T5: helper answers, three coordinate geometries, channel moments, pre-comparison length calculation, wake closure, and interaction-volume identities. The registered execution produced **29 checks; all criteria met**. Generated direction fixtures are marked `[SYNTHETIC]` in instrument output.

## 18.8 Exercises and answers

**Exercise 1.** Derive the tetrahedral void ratio.  
*Answer.* Alternate vertices of a cube form a tetrahedron with edge $a\sqrt2$. Touching unit spheres require $a\sqrt2=2R$, so the cube-centre-to-vertex distance is $a\sqrt3/2=R\sqrt{3/2}$. Subtracting $R$ and dividing by $R$ gives $\rho_t=\sqrt{3/2}-1$.

**Exercise 2.** Derive the spherical mean of (18.4).  
*Answer.* Each distinct pair has $\langle n_i^2n_j^2\rangle=1/15$. The three pair terms sum to $1/5$, hence $\langle M_4\rangle=(1+4/5)/9=1/5$.

**Exercise 3.** Show the relation between $C_g$ and $W_{\rm eff}$.  
*Answer.* Equation (18.5) gives $R_{p,\rm lock}=4\hbar/(m_pc)$. Therefore $W_{\rm eff}+1=R_pm_pc/\hbar=4C_g$.

**Exercise 4.** Why does the engine-to-legacy koppa ratio equal $1/C_g$?  
*Answer.* Numerators both equal $\ell_P^2$. Denominators are $R_p/4$ and $\hbar/(m_pc)=R_{p,\rm lock}/4$, so the quotient is $R_{p,\rm lock}/R_p=1/C_g$.

**Exercise 5.** Why are equations (18.9) and $P_{\rm eff}=m_ec^2/V_{\rm int}$ one result?  
*Answer.* Substitution of $\alpha\hbar c=m_ec^2r_e$ transforms (18.9) algebraically into the second form. Both use the same stored inputs.

## 18.9 Results and connections

Chapter 11 defines the universal interaction pressure; Chapter 17 separates route, boundary and interaction lengths. Chapter 19 applies nuclear construction to neutron and conversion channels. The present lock calculation supplies a geometry and scale; stability and measured-response operators remain separate derivations.
