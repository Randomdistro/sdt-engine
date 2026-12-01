# Chapter 23 — Binding and Stability

*Volume III — Persistent Structures and Nuclear Construction.*  
Edition of 18 November 2026. $B$ denotes binding energy in MeV, $E_{\rm contacts}$ a specified graph edge count, and $S_n,S_p$ neutron and proton separation energies.  
Executable companion: [`examples/ch23_binding_and_stability.cpp`](../examples/ch23_binding_and_stability.cpp). Output of record: [`validation/ch23_output.txt`](../validation/ch23_output.txt), 16 checks.

## 23.1 Binding as a mass difference

For a configuration with proton count $Z$, neutron count $N$, and nuclear mass $m(Z,N)$, the binding energy is

$$B(Z,N)=\big[Zm_p+Nm_n-m(Z,N)\big]c^2. \tag{23.1}$$

The stored mass-derived values are $B_d=2.224566342\ {\rm MeV}$, $B_t=8.481796625\ {\rm MeV}$ and $B_h=7.717989650\ {\rm MeV}$. The alpha value is computed the same way, from the CODATA 2022 alpha mass $6.6446573450\times10^{-27}$ kg: $B_\alpha=28.295611\ {\rm MeV}$, and the published alpha mass-energy $3727.3794118$ MeV gives the same value by a second route (test V1). Mass convention is part of the binding-energy ledger.

![Impression 23.1: a tight cluster of four solid forms with one form drawn off and the push arriving from outside](../figures/ch23_imp1.svg)

*Impression 23.1. Artist's impression: schematic, not to scale, not data. A tightly seated cluster of four solid forms (gold) and a single form (blue) removed from it; the push arriving from outside holds the cluster together.*

![Figure 23.1: flowchart from the mass difference to binding per contact, separation energy and radius](../figures/ch23_fig1.svg)

*Figure 23.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

## 23.2 Energy per contact across four configurations

The companion uses fixed contact graphs from Chapters 19 and 21: deuteron (1 edge), triton (2), helion (2) and alpha ring (4). The computed binding energy per graph edge is

| Species | Binding $B$ (MeV) | Contacts | $B/E_{\rm contacts}$ (MeV) | $B/A$ (MeV) |
|---|---:|---:|---:|---:|
| d | 2.2246 | 1 | 2.2246 | 1.1123 |
| t | 8.4818 | 2 | 4.2409 | 2.8273 |
| He-3 | 7.7180 | 2 | 3.8590 | 2.5727 |
| He-4 | 28.2956 | 4 | 7.0739 | 7.0739 |

Table 23.1. Binding values and registered graph counts.

![Figure 23.2: binding per nucleon for four species](../figures/ch23_fig2.svg)

*Figure 23.2. The binding per nucleon of Table 23.1 for the deuteron ($1.1123$), triton ($2.8273$), He-3 ($2.5727$) and He-4 ($7.0739$ MeV), from test T1.*

Across the four rows, $(\varepsilon_{\max}-\varepsilon_{\min})/\bar\varepsilon=1.114895$. The computed energy-per-edge values vary by configuration. A contact-energy model therefore requires additional state variables or a geometry-dependent contact functional to represent this set.

The energy added per contact along the displayed comparisons is $2.2246\ {\rm MeV}$ for d, $6.2572\ {\rm MeV}$ for t relative to d, and $10.2888\ {\rm MeV}$ per added contact for He-4 relative to He-3 (two added edges). These finite differences are configuration-specific comparisons; no single contact coefficient is fitted in the instrument.

## 23.3 Separation energies as finite differences

Neutron separation energy compares two independently specified nuclei:

$$S_n(Z,N)=E(Z,N-1)+E_n-E(Z,N)=B(Z,N)-B(Z,N-1). \tag{23.2}$$

![Figure 23.3: separation energy as a difference of binding energies](../figures/ch23_fig3.svg)

*Figure 23.3. Diagram of (23.2): removing one neutron from $(Z,N)$ leaves $(Z,N-1)$ and a free neutron, and the energy required is $B(Z,N)-B(Z,N-1)$. The executed values are $S_n(d)=2.224566$, $S_n(t)=6.257230$ and $S_n({}^4{\rm He})=20.577621$ MeV (test T2).*

The mass form follows by substituting (23.1): $S_n=[m(Z,N-1)+m_n-m(Z,N)]c^2$. The corresponding proton relation is $S_p(Z,N)=B(Z,N)-B(Z-1,N)$. Executed values are

| Difference | Value (MeV) |
|---|---:|
| $S_n$(d) | 2.224566 |
| $S_n$(t) = $B_t-B_d$ | 6.257230 |
| $S_n$(He-4) = $B_\alpha-B_h$ | 20.577621 |
| $S_p$(He-4) = $B_\alpha-B_t$ | 19.813814 |
| $S_p$(He-3) = $B_h-B_d$ | 5.493423 |

Table 23.2. Separation-energy differences from stored binding entries.

The mass forms of deuteron and triton neutron separation agree with binding differences to relative tolerances $10^{-12}$ and $10^{-9}$. The mirror identity is

$$B_t-B_h=(m_n-m_p)c^2-(m_t-m_h)c^2=0.763806975\ {\rm MeV}. \tag{23.3}$$

The instrument evaluates the two sides to relative difference $2.63\times10^{-13}$. A closure response calculation can use (23.2) only after supplying independently relaxed configuration energies.

## 23.4 Bulk radius scaling and operational radii

The engine bulk-radius law uses close-packing fraction $\eta=\pi/\sqrt{18}=0.74048049$:

$$R(A)=R_p\left(\frac A\eta\right)^{1/3}. \tag{23.4}$$

![Figure 23.4: bulk radius against mass number](../figures/ch23_fig4.svg)

*Figure 23.4. The bulk radius law (23.4) with the stored $R_p=0.8414$ fm and $\eta=\pi/\sqrt{18}$ for $A=1,\dots,204$ (30 points). At $A=4$ the law gives $1.4763$ fm, the contact diameter $2R_p$ gives $1.6828$ fm and the stored measured value is $1.6755$ fm (test T3).*

The scaling gives $R(8A)/R(A)=2$, and $R(1)=R_p\eta^{-1/3}=0.930032\ {\rm fm}$. At $A=4$, the computed bulk-law radius is $1.4763\ {\rm fm}$. The contact diameter $2R_p$ is $1.6828\ {\rm fm}$, while the stored measured helium radius is $1.6755\ {\rm fm}$. Ratios to the stored helium radius are $0.8811$ and $1.0044$, respectively.

The bulk law and contact diameter are different geometric definitions: one is an aggregate radius scale and the other a module contact length. A single frozen construction intended to explain both requires an explicit map from configuration geometry to each measurement convention.

## 23.5 Stability reference-model contract

Let $X$ denote admissible configuration coordinates and $E(X)$ the energy functional derived from one contact law. An equilibrium $X^*$ obeys the constrained first-variation condition. The constrained Hessian

$$H=\left.\frac{\partial^2E}{\partial X\,\partial X}\right|_{X^*} \tag{23.5}$$

on the tangent space of allowed perturbations gives local energy curvature after rigid zero modes are removed. With an effective inertia matrix $M_{\rm eff}$, the linear modes satisfy the generalized eigenproblem

$$H\mathbf u_a=\omega_a^2M_{\rm eff}\mathbf u_a. \tag{23.6}$$

Positive generalized eigenvalues give oscillatory linear modes in the stated conservative reference model; zero eigenvalues identify unconstrained directions after rigid modes are handled; negative eigenvalues give exponential local growth. A finite transition rate additionally requires an accessible barrier and a transition operator. The present companion evaluates mass differences, graph counts and the bulk radius law; no computed $E(X)$ or Hessian is part of the current instrument.

Mass differences also provide an exact reaction ledger. For a parent $P$ that separates into daughters $L,H$ and $\nu$ free neutrons, with $Z_P=Z_L+Z_H$ and $N_P=N_L+N_H+\nu$, define

$$Q_{P\to L+H+\nu n}=\big[m_P-m_L-m_H-\nu m_n\big]c^2=B_L+B_H-B_P. \tag{23.7}$$

Substitution of (23.1) proves the equality: proton rest-mass terms cancel, and the daughter neutron count differs from the parent by exactly $\nu$. Positive $Q$ denotes a decrease in total rest-mass ledger for the declared products. The relation connects the Chapter 20 count-rearrangement identity to an energy comparison, while reaction accessibility and product probabilities still require a transition operator.

If the input mass vector is $\mathbf m=(m_p,m_n,m(Z,N))$ with covariance $C_m$, equation (23.1) has coefficient vector $\mathbf a=(Z,N,-1)$ and first-order mass uncertainty

$$u_B^2=c^4\mathbf a^TC_m\mathbf a. \tag{23.8}$$

The covariance terms matter because a shared calibration can enter multiple masses. For the bulk radius (23.4), logarithmic differentiation gives $d\ln R=d\ln R_p+\tfrac13d\ln A-\tfrac13d\ln\eta$. Integer $A$ contributes no continuous measurement uncertainty, leaving the radius scale and packing fraction as the propagated inputs. The current tables give central values; an uncertainty-weighted comparison requires the covariance metadata named by these formulas.

| Model element | Specification |
|---|---|
| State | Isotope identity $(Z,N)$ plus a specified contact graph |
| Binding observable | Equation (23.1), stored nuclear masses |
| Graph input | Fixed contact counts 1, 2, 2, 4 |
| Closure | No contact-derived energy functional in this calculation |
| Known answers | Mass-form separation energies and mirror identity |
| Numerical method | Direct algebra on stored values; no time discretization |
| Domain | Four light species for per-edge comparison; listed radii and mass differences |

## 23.6 Input ledger

| Quantity | Provenance | Role |
|---|---|---|
| $m_p,m_n,m_d,m_t,m_h$ | Engine measured entries | Mass-derived binding inputs |
| $B_d,B_t,B_h$ | Equation (23.1) | COMPUTED from stored nuclear masses |
| $B_\alpha=28.295611$ MeV | Equation (23.1) with the CODATA 2022 alpha mass | COMPUTED from stored nuclear masses |
| Contact counts | Chapters 19 and 21 | DERIVED from explicit graphs |
| $S_n,S_p$ and mirror identity | Equations (23.2)–(23.3) | Computed differences |
| $R_p,R_{\rm He}$ | Engine measured entries | Radius comparison inputs |
| $\eta$ and $R(A)$ | Engine bulk-radius rule | Computed scaling |

## 23.7 The next horizon

1. Derive a contact energy functional $E(X)$ with orientation, compression and circulation state variables (K, P).
2. Calculate constrained Hessians and remove rigid modes to predict local stiffness spectra from the same configurations (K, P).
3. Relax each daughter independently and predict separation-energy differences from the derived functional (A, P).
4. Map a single frozen geometry to both aggregate radii and contact-seat lengths using their separate measurement operators (A, S).
5. Derive barriers and transition operators from the contact dynamics to compute conversion rates and lifetimes (K, Z).

## 23.8 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch23_binding_and_stability -Promote
```

The instrument checks helper answers, mass-derived binding entries, the per-contact spread, separation-energy identities, mirror relation, close-packing fraction and radius scaling. **All 16 checks met.**

## 23.9 Exercises and answers

**Exercise 1.** Compute deuteron binding from (23.1).  
*Answer.* $(m_p+m_n-m_d)c^2=2.224566342\ {\rm MeV}$ from the stored masses.

**Exercise 2.** Why is $S_n$(t) equal to $B_t-B_d$?  
*Answer.* Removing one neutron from the triton leaves the deuteron; equation (23.2) gives the binding difference.

**Exercise 3.** Derive (23.3).  
*Answer.* Subtract the nuclear-mass expressions for triton and helion binding; proton terms cancel to leave the neutron-proton mass difference minus the triton-helion mass difference.

**Exercise 4.** Why does (23.4) give $R(8A)/R(A)=2$?  
*Answer.* The ratio is $(8A/A)^{1/3}=8^{1/3}=2$.

## 23.10 Results and connections

Chapter 21 supplies contact capacity and explicit geometry; Chapter 22 supplies candidate seating closures. Chapter 24 asks whether one frozen configuration can predict spin, parity and moments. Equation (23.5) identifies the energy response needed to connect construction to stability.
