# Chapter 5 — Six Operators and Six Laws

*Volume I — Ontology, Geometry and Admissible States.*
Edition of 18 November 2026. Notation: this chapter uses none of the circulation-boundary symbols of `NOTATION_LEDGER.md`. Executable companion: `examples/ch05_operator_law_map.py`; output of record: `validation/ch05_output.txt` (26 checks, all met).

## 5.1 The physical question and the results

The constitution (`Theory/00_Ruleset.md`) states six operators on a state, nine axioms and seventeen theorems. The engine (`laws.hpp`) is organised as six laws and carries eighteen theorems. A third text, the Complete Laws paper, numbers its theorems on its own plan. Six operators and six laws are the same count and not the same list. This chapter maps one onto the other, gives the cross-reference between the numbering of the three texts, and fixes how the rest of this book labels what it reports.

**Results of this chapter.**

1. The six operators (Table 5.1) are requirements on a state, and the six laws (Table 5.2) are executable constraints on the response; the correspondence is many-to-many and is tabulated (Table 5.3).
2. The engine's banner assigns the theorem ranges T1–T2, T3–T4, T5–T7, T10–T17 and T18 to Laws I, III, IV, V and VI, and none to Law II, as stated. The executed reading of the header found the banners at lines 242, 308, 452, 595, 880, 2377 and the namespaces at 248, 316, 457, 603, 895, 2395, each increasing in the order I to VI.
3. The isotropic arrival distribution has exact moments of every order (Proposition 5.1): $\langle\hat n_i\hat n_j\rangle=\delta_{ij}/3$, the fourth moment $(\delta\delta+\delta\delta+\delta\delta)/15$, and the closed form $(a-1)!!(b-1)!!(c-1)!!/(a+b+c+1)!!$ for monomials. The directional traction $\hat n\!\cdot\!\Pi\!\cdot\!\hat n$ of a face of response $\Pi$ has mean $\operatorname{tr}\Pi/3$ and variance $\tfrac{2}{15}|\Pi_{\rm dev}|^2$. These were reproduced by quadrature for 165 monomials to $1.1\times10^{-15}$ and for all 81 fourth-moment components to $7.5\times10^{-16}$.
4. The Law VI budget is exact for every $(p,q)$ mode: $v_T^2+v_P^2=c^2$, with $v_T=c\sqrt{p/(p+q)}$, $v_P=c\sqrt{q/(p+q)}$ and aspect ratio $R/a=\sqrt{q/p}$; the electron mode $(1,1)$ has $v_T=v_P=c/\sqrt2$ and the trefoil $(2,3)$ has $v_T/c=0.632456$, $v_P/c=0.774597$, $R/a=1.224745$.
5. A cross-reference table gives, for each statement, its number in the Ruleset, in the engine and in the Complete Laws paper (Table 5.4), with the citation rule of this book.
6. The evidence labels, the one-label rule, the downgrade trace and the two-axis audit are fixed for the chapters that follow (Section 5.6).

![Impression 5.1: a winding path on a solid torus, with the push arriving from outside](../figures/ch05_imp1.svg)

*Impression 5.1. Artist's impression: schematic, not to scale, not data. A persistent form as a path winding on a solid torus: twice the long way and three times round the tube, the trefoil mode $(2,3)$ of Law VI. The hidden part of the path passes behind the body and shows through the hole; the arrivals push on the form from outside.*

![Figure 5.1: flowchart from the operators of the Ruleset to the laws of the engine](../figures/ch05_fig1.svg)

*Figure 5.1. Flowchart of the chapter. Boxes name the premises (blue), the equations and tables (amber), the results (red) and the executed checks of the output of record (green).*

## 5.2 The six operators

The Ruleset's operators act on the state of the medium. Each is a requirement that a state description must support.

| operator | statement | role |
| --- | --- | --- |
| (1) continuous throughput | $\Phi=N\varepsilon$ | the content the medium delivers at a point |
| (2) boundary event | $\varepsilon\to(\varepsilon_d,\varepsilon_t,\varepsilon_a)$ | the partition of arriving content at a boundary |
| (3) traction condition | $\tau=\varepsilon_d/\varepsilon=1/3$ | the share that reorganises a form |
| (4) wake formation | $\mathcal W$ = anisotropic residue of non-traction throughput; multipoles $\ell=1$ electric, $\ell=2$ magnetic, $\ell\ge3$ structure | what a moving or occluding form leaves behind |
| (5) propagation law | $\Delta\theta\propto\nabla\mathcal W$ | straight line, refraction, scattering, lensing as one mechanism |
| (6) persistence constraint | $v_T^2+v_P^2+v_C^2+v_t^2=c^2$ | the movement budget |

Table 5.1. The Ruleset's operators.

Operator (2) is stated on a declared accounting basis, so that stored deformation, transmitted transport and other channels are not counted twice: for an exhaustive energy partition the sum of the channel energies equals the incoming energy plus any released storage, and for momentum the directional signs enter as well (Chapter 15 sets up the ledger).

Operator (3) fixes a share, $1/3$, and its content is the second moment of the arrival. For a unit direction $\hat n$ distributed uniformly over the sphere,

$$\langle \hat n\otimes\hat n\rangle=\tfrac13 I,\qquad \Pi=\tfrac{\operatorname{tr}\Pi}{3}I+\Pi_{\rm dev}\ \text{in general}. \tag{5.1}$$

Rotational invariance forces the isotropic second moment to be proportional to the identity, and the trace fixes the constant. The deviatoric part $\Pi_{\rm dev}$ is what a directional projection $\hat m\cdot\Pi_{\rm dev}\cdot\hat m$ picks up (Chapter 9, Section 9.5). The statistics of that projection follow from the moments of the isotropic distribution.

*Proposition 5.1 (isotropic moments).* For $\hat n=(x,y,z)$ uniform on the unit sphere:

(a) $\langle x^{a}y^{b}z^{c}\rangle=0$ unless $a,b,c$ are all even, and then

$$\langle x^{a}y^{b}z^{c}\rangle=\frac{(a-1)!!\,(b-1)!!\,(c-1)!!}{(a+b+c+1)!!},\qquad(-1)!!=1; \tag{5.2}$$

(b) $\langle\hat n_i\hat n_j\rangle=\delta_{ij}/3$ and

$$\langle\hat n_i\hat n_j\hat n_k\hat n_l\rangle=\frac{\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk}}{15}; \tag{5.3}$$

(c) for a symmetric array $\Pi$ the directional traction $q(\hat n)=\hat n\cdot\Pi\cdot\hat n$ has

$$\langle q\rangle=\frac{\operatorname{tr}\Pi}{3},\qquad \operatorname{Var}q=\frac{2}{15}\,|\Pi_{\rm dev}|_F^2=\frac2{15}\Big(\operatorname{tr}\Pi^2-\frac{(\operatorname{tr}\Pi)^2}{3}\Big). \tag{5.4}$$

*Proof.* (a) Let $g$ be a standard Gaussian vector in three dimensions, $g=\rho\hat n$ with $\rho=|g|$ independent of $\hat n$. Then $\langle g_x^ag_y^bg_z^c\rangle=(a-1)!!(b-1)!!(c-1)!!$ for even $a,b,c$ and zero otherwise, while $\langle g_x^ag_y^bg_z^c\rangle=\langle\rho^{a+b+c}\rangle\langle x^ay^bz^c\rangle$ with $\langle\rho^{2m}\rangle=(2m+1)!!$ for three degrees of freedom; dividing gives (5.2). (b) From (5.2), $\langle x^2\rangle=1/3$, $\langle x^4\rangle=3/15$ and $\langle x^2y^2\rangle=1/15$, which are the values of $(\delta\delta+\delta\delta+\delta\delta)/15$ for the index patterns $xxxx$ and $xxyy$; rotational invariance fixes the remaining components. (c) $\langle q\rangle=\Pi_{ij}\langle\hat n_i\hat n_j\rangle=\operatorname{tr}\Pi/3$. By (5.3), $\langle q^2\rangle=\Pi_{ij}\Pi_{kl}\langle\hat n_i\hat n_j\hat n_k\hat n_l\rangle=\big[(\operatorname{tr}\Pi)^2+2\operatorname{tr}\Pi^2\big]/15$, and subtracting $\langle q\rangle^2=(\operatorname{tr}\Pi)^2/9$ gives (5.4). $\square$

The result states what the traction share $1/3$ is and what it leaves out. A face of isotropic response, $\Pi_{\rm dev}=0$, receives exactly $\operatorname{tr}\Pi/3$ from every direction and shows no scatter. A directional response has the same mean and a scatter fixed by its deviator, so a substitution of the share one third in a directional wake sets $\Pi_{\rm dev}$ to zero and removes the wake. The instrument evaluated (5.2) for all 165 monomials of degree at most 8 by Gauss–Legendre quadrature in $\mu=\cos\theta$ with 12 nodes and an equispaced rule in $\phi$ with 32 points, after validating the routine on $\langle1\rangle=1$, $\langle z^2\rangle=\tfrac13$ and $\langle x^4\rangle=\tfrac15$ (test V3), and found a worst difference of $1.1\times10^{-15}$ (E1; $\langle x^2\rangle=\tfrac13$, $\langle x^4\rangle=\tfrac15$, $\langle x^2y^2\rangle=\tfrac1{15}$, $\langle x^6\rangle=\tfrac17$, $\langle x^2y^2z^2\rangle=\tfrac1{105}$). The 81 components of (5.3) agreed to $7.5\times10^{-16}$ (E2). For $\Pi=\mathrm{diag}(2,1,0)$, with $\operatorname{tr}\Pi=3$, $\operatorname{tr}\Pi^2=5$ and $|\Pi_{\rm dev}|^2=2$, the quadrature gave mean $1.000000000000$ and variance $0.266666666667=\tfrac4{15}$; for $\Pi=\begin{pmatrix}2&1&0\\1&1&1\\0&1&3\end{pmatrix}$, with $\operatorname{tr}\Pi=6$, $\operatorname{tr}\Pi^2=18$ and $|\Pi_{\rm dev}|^2=6$, the mean is $2$ and the variance $0.8$, each equal to (5.4) (E3).

![Figure 5.2: monomial moments over the unit sphere, closed form and quadrature](../figures/ch05_fig2.svg)

*Figure 5.2. Two families of monomial moments over the unit sphere, $\langle z^{2n}\rangle=1/(2n+1)$ and $\langle x^{2n}y^{2}\rangle$, for $n=0,\dots,10$ (11 points each): the closed form (5.2) and a quadrature (48-point Gauss–Legendre in $\cos\theta$, 96 points in the azimuth) agree to $10^{-12}$, and the two curves coincide on the scale of the plot. The value $\langle x^2y^2\rangle=1/15$ of (5.3) is the $n=1$ point of the second family.*

## 5.3 The six laws

The engine's header states the laws and the theorem ranges they carry:

| law | engine namespace | banner | principal relation |
| --- | --- | --- | --- |
| I cosmological relay throughput | `law_I` | R1–R6; T1–T2 | $\Phi=N\varepsilon$, $P_{\rm conv}=\Phi/\ell_P^3$ (Chapter 4) |
| II release cascade | `law_II` | corollaries (no numbered theorem) | pressure domain $r=\sqrt{L/(4\pi F_{\rm CMB})}$, $F_{\rm CMB}=c\,u_{\rm CMB}/4$ |
| III convergent boundary pressure | `law_III` | T3–T4 | $F=\tfrac\pi4P_{\rm eff}R_1^2R_2^2/r^2$ (Chapter 11) |
| IV inertial mass | `law_IV` | T5–T7 | $m=\Phi V_{\rm disp}/(3\ell_P^3c^2)$; traction $\tau=1/3$ (Chapter 12) |
| V movement budget | `law_V` | M1–M3; T10–T17 | $v_{\rm circ}^2+v^2=c^2$ and its consequences (Chapter 13) |
| VI vortex topology quantisation | `law_VI` | T18 | the $(p,q)$ winding budget (5.5) |

Table 5.2. The Six-Law banner of `laws.hpp` (lines 8–13), with the principal relation of each law.

The header reports "9 axioms, 2 lemmas, 18 theorems". The executable check of this chapter found the banner ranges exactly as stated: Law I T1–T2, Law III T3–T4, Law IV T5–T7, Law V T10–T17, Law VI T18, none for Law II (criterion C2); the six banners and the six `law_*` namespaces occur in the order I to VI (C3, banners at lines 242, 308, 452, 595, 880, 2377; namespaces at 248, 316, 457, 603, 895, 2395). The numbers 8 and 9 lie outside every banner range and are carried in `law_III` and `coulomb_identity` (C5). T18 occurs in the header (C4) and `depth_closure::clock_rate` is defined (C6).

Law II has no numbered theorem; it supplies the reference quantities of the release cascade, the solar luminosity as a measured anchor and the pressure domain $r=\sqrt{L/(4\pi F_{\rm CMB})}$ computed from it, with `pressure_domain(L)` a function conditional on $L$. The winding classifier of Law VI distinguishes topology.

**Law VI, the winding budget.** A $(p,q)$ torus mode divides the movement budget between a toroidal and a poloidal circulation,

$$v_T=c\sqrt{\frac p{p+q}},\qquad v_P=c\sqrt{\frac q{p+q}},\qquad \frac Ra=\sqrt{\frac qp},\qquad \frac{v_T^2+v_P^2}{c^2}=\frac p{p+q}+\frac q{p+q}=1 \tag{5.5}$$

(`law_VI::topology::v_toroidal`, `v_poloidal`, `aspect_ratio`, `budget_residual`). The identity holds exactly in rational arithmetic for all 64 pairs $1\le p,q\le8$ (E4). The electron mode $(1,1)$ has $v_T/c=v_P/c=0.707107$ and $R/a=1$; the trefoil $(2,3)$ has $v_T/c=\sqrt{2/5}=0.632456$, $v_P/c=\sqrt{3/5}=0.774597$ and $R/a=\sqrt{3/2}=1.224745$. The budget (5.5) is the Law V statement (T10) applied mode by mode, so Law VI inherits its closure from Law V without a further parameter.

![Figure 5.3: toroidal and poloidal speeds against the share of the winding on the long way](../figures/ch05_fig3.svg)

*Figure 5.3. The toroidal and poloidal speeds of (5.5) against the share $p/(p+q)$ of the winding on the long way (99 points). The two speeds trade off along a quarter circle, and $(v_T^2+v_P^2)/c^2$ is $1$ at every point. The electron mode $(1,1)$ sits at the crossing, $0.707107\,c$ each; the trefoil $(2,3)$ sits at $p/(p+q)=0.4$.*

![Figure 5.4: the budget as a right triangle with legs v_T and v_P, beside the torus it describes](../figures/ch05_fig4.svg)

*Figure 5.4. Diagram of (5.5) for the trefoil mode $(p,q)=(2,3)$. The legs of the right triangle are $v_T=0.632456\,c$ and $v_P=0.774597\,c$ and its hypotenuse is $c$. The torus, in top view, has major radius $R$ and tube radius $a$ with $R/a=\sqrt{q/p}=1.224745$.*

## 5.4 The map

An operator is a requirement on the state, and a law is an executable constraint on the response. The correspondence is many-to-many.

| operator | law carrying it | principal engine symbols | chapters of this book |
| --- | --- | --- | --- |
| (1) throughput | I | `law_I::N`, `epsilon`, `Phi`, `P_conv` | 4, 9 |
| (2) boundary event | II, with the partition share in IV | `law_II` pressure-domain quantities; `law_IV::resistance_from_engaged_volume` | 12, 15 |
| (3) traction | IV (T7), with the arrival moments in III | `law_IV::convergence_floor::angular_gradient_fraction`, `pressure_gradient` | 9, 12 |
| (4) wake | III (the sign of the force), VI (wake geometry) | `law_III::F_occlusion`, `law_VI` winding | 11, 17–19 |
| (5) propagation | III with the depth block | `depth_closure::shapiro_delay`, bending relations | 14, 39 |
| (6) persistence | V, with VI for the winding speeds | `law_V::v_circ`, `law_VI::topology::budget_residual` | 7, 13, 17 |

Table 5.3. Operators against laws.

Operator number and law number are separate identifiers: the coincidence of six and six does not make operator (3) Law III. The engine's traction share is the named constant `angular_gradient_fraction` $=1/3$, the $\langle n_in_j\rangle$ of (5.1), and `pressure_gradient` multiplies it by $P_{\rm conv}$ and divides by the boundary radius (Chapter 4, Eq. 4.16).

## 5.5 Theorem numbering across the three texts

Three texts number the theorems. Table 5.4 gives the number of each statement in each text.

| statement | Ruleset | engine | Complete Laws paper |
| --- | --- | --- | --- |
| shell cancellation | T1 | Law I, T1 | Theorem 1 |
| convergent throughput $\Phi=N\varepsilon$ | T2 | Law I, T2 | Theorem 2 |
| isotropy of arrival | not numbered | not numbered | Theorem 3 (Corollaries 3.1 Newton's first law, 3.2 scalar compression) |
| occlusion force | T3 | Law III, T3 | Theorem 4 (Corollaries 4.1 Newton's third law, 4.2 inverse-square law) |
| force unification | T4 | Law III, T4 | in the corollaries of Theorem 4 |
| inertial mass | T5 | Law IV, T5 | Theorem 5 |
| equivalence of inertial and gravitational mass | T6 | Law IV (stated, no number) | Theorem 6 |
| traction $\tau=1/3$ | T7 | Law IV, T7 | (Theorem 7 is the speed limit $c$, with Corollary 7.1 relativistic mass) |
| interaction-radius relation $\sqrt{R_pr_e}$ | T8 | carried in `law_III`, outside the banners | (Theorem 8 is a per-shell epoch relation) |
| Coulomb identity $k_ee^2=\alpha\hbar c$ | T9 | `coulomb_identity`, outside the banners | (Theorem 9 concerns a luminous body) |
| movement budget … c-boundary | T10–T17 | Law V, T10–T17 | Theorems 10–17 |
| vortex topology quantisation | | Law VI, T18 | |

Table 5.4. Theorem numbering in the three texts (the executed reading of the Ruleset table, the engine banner and the Complete Laws headings; theorem ids T1–T17 of the Ruleset and the Complete Laws headings are printed in `validation/ch05_output.txt`).

The book cites each statement by name and, where it names a theorem number, by the Ruleset number, which the engine's banner follows; a Complete Laws passage is cited as "Complete Laws, Theorem $n$". The engine carries T18 for Law VI, and the Ruleset's table runs to T17. The tokens T8 and T16 that the scan finds at lines 2180–2181 of `laws.hpp` are labels of triton shells (T8, T10, T12, T14, T16 in the nuclear closure sequence), and a theorem number is a reference only inside the law that carries it: the counts for T11 to T15 lie in `law_V` (lines 921–946). T6 and T9 have no token in the file: the equivalence of inertial and gravitational mass is stated in prose, and the Coulomb identity is carried by `coulomb_identity`.

The axioms carry the same cross-reference: the Ruleset numbers shell structure R4, omnidirectional release R5 and shell cancellation R6, and Section 4 of the Complete Laws cites isotropic release as R4 and fidelity as R5 (Chapter 4 follows the Ruleset).

## 5.6 Closure versus implementation

An implemented expression can be an adopted law, a deduction, a metrological conversion or a measured anchor. The labels of this book keep these apart and are fixed here for the chapters that follow.

| label | meaning |
| --- | --- |
| MEASURED-INPUT | a value that enters from outside the framework (CODATA, IAU, FIRAS, a catalogue entry) |
| DERIVED | follows from the axioms and the laws with no input beyond the measured seed |
| COMPUTED | a deterministic calculation from the laws that may carry measured inputs |
| CALIBRATED($n$) | $n$ parameters set by a measured value; each is named |
| OBSERVED | validated against measurement, mechanism established |
| PENDING | mechanism identified, computation incomplete |
| CONSTRUCTION | true by construction: both sides computed from one input; shown for consistency and never counted as evidence |

Table 5.5. Labels used in this book.

Two further rules govern their use. A number carries exactly one label. A label of CONSTRUCTION, shared-input or CALIBRATED is applied only after the contaminating input has been named in one line: the quantity, the chain by which it was measured, and where it enters (the downgrade trace). Agreement with a formula of another framework is recorded as convergent and is never the content of that line; the direction of derivation is fixed, and a quantity that the Six Laws output (a gravitational constant, a Planck-form expression, a Lorentz factor) is never an input to them. Where a statement matches a known result the book gives provenance and discrimination separately: provenance says where the derivation started, and discrimination says whether the shared number can tell the frameworks apart.

The two-axis audit of `Theory/05_Provenance_and_Correspondence.md` supplies the crosswalk. The labels DERIVED, COMPUTED, CALIBRATED, OBSERVED and PENDING map onto its provenance axis (SDT-first, calibrated, unresolved) with correspondence recorded separately; the classes A to F are a projection of the two axes. A formula earns class C, convergent with a known result, only when no field of its derivation depends on the known value it later matches (the circularity assertion): delete the correspondence check and a class C number is unchanged, whereas deleting it from a class E number removes the number.

## 5.7 Input ledger

This chapter reports no physical measurement; its executed values are structural readings of three texts and exact identities.

| quantity | role | label |
| --- | --- | --- |
| banner ranges, banner and namespace lines, token counts | structure of the engine header and the Ruleset | COMPUTED (text reading) |
| (5.1)–(5.4) and the executed moment checks | isotropic moments and directional traction | DERIVED (exact); COMPUTED (quadrature) |
| (5.5), $v_T/c$, $v_P/c$, $R/a$ | Law VI winding budget | DERIVED (exact) |
| Tables 5.4 and 5.5 | cross-reference and labels | stated definitions |

## 5.8 The next horizon

* **One theorem register for the three texts.** Adopt a single numbering for the statements that the Ruleset and the Complete Laws paper number differently (T7–T9) and add the T18 row, so that the cross-reference of Table 5.4 reduces to identity. This is a canon decision for the author: the Ruleset and the engine change only on approval.
* **The boundary-event partition (task K).** Implement the partition $\varepsilon\to(\varepsilon_d,\varepsilon_t,\varepsilon_a)$ as a routine on the declared accounting basis of Section 5.2; Chapter 15 sets up the ledger it feeds.
* **The wake multipoles (tasks P and K).** Derive the assignment $\ell=1$ electric, $\ell=2$ magnetic, $\ell\ge3$ structure from the wake geometry of Chapters 17–19, so that operator (4) is carried by one derivation across Laws III and VI.

## 5.9 Implementation and verification

```
bash Textbook_Showcase/tools/sb_py_run.sh ch05_operator_law_map promote
```

(from Git Bash). The instrument carries V1–V3 (instrument validation: the token scanner, the range parser, the sphere-average routine on known answers), C1–C6 (the structure of the Ruleset, the banner ranges, the order of banners and namespaces, T18, the placement of T8 and T9, the depth-closure rate) and E1–E4 (the monomial moments, the fourth-moment tensor, the directional traction statistics, the Law VI budget). All 26 checks are met (`validation/ch05_output.txt`).

## 5.10 Exercises and answers

**Exercise 1.** Show $\langle\hat n\otimes\hat n\rangle=\tfrac13I$.

*Answer.* The average is a rotation-invariant symmetric tensor, so it is $A\,I$. Its trace is $\langle\hat n\cdot\hat n\rangle=1$, so $3A=1$.

**Exercise 2.** Which operators would an exact solution of Law VI alone leave unconstrained?

*Answer.* Law VI classifies windings and carries the circulation speeds, so it constrains operator (6) and part of (4). Operators (1), (2), (3) and (5) are carried by Laws I to IV and the depth block.

**Exercise 3.** Classify the koppa definition $\mathrm{Om}=v^2R/c^2$ and the engine's $P_{\rm eff}$ by the two-axis spine.

*Answer.* The koppa definition is a posited definition (provenance SDT-first, correspondence internal), class A in the spine, with the second label carrying the correspondence to the circular-motion identity. $P_{\rm eff}$ is class C in the engine (`laws.hpp:465–476`): it is built from $\alpha$, $\hbar$, $c$, the lock boundary $4\hbar/(m_pc)$ and $r_e=\alpha^2a_0$, with the measured $R_p$, $k_e$ and $e$ absent from the forward form; `P_eff_from_volume` is a rewriting of the same identity (Chapter 11).

**Exercise 4.** A result $y=f(x)$ matches a known value. How does the delete-test separate a class C number from a class E number?

*Answer.* Remove the correspondence check. If $y$ is computed from the derivation alone and is unchanged, it is class C. If $y$ was obtained by setting a parameter to match the known value, removing the check removes the means of obtaining $y$.

**Exercise 5.** Why does the scan of this chapter not count references to T6?

*Answer.* The engine states the equivalence of inertial and gravitational mass in prose ("both measure the same $V_{\rm disp}$") without writing the number, so a token scan finds none. The banner range for Law IV (T5–T7) is the reference.

**Exercise 6.** Use (5.2) to find $\langle x^2y^2z^2\rangle$ and $\langle x^6\rangle$.

*Answer.* $\langle x^2y^2z^2\rangle=1\cdot1\cdot1/7!!=1/105$, and $\langle x^6\rangle=5!!/7!!=15/105=1/7$.

**Exercise 7.** A face has response $\Pi=\mathrm{diag}(3,0,0)$. Find the mean and variance of its directional traction under isotropic arrival.

*Answer.* $\operatorname{tr}\Pi=3$ and $\operatorname{tr}\Pi^2=9$, so the mean is $1$ and, by (5.4), the variance is $\tfrac2{15}(9-3)=\tfrac45$. Directly, $q=3\hat n_x^2$ has $\langle q\rangle=1$ and $\langle q^2\rangle=9\langle x^4\rangle=\tfrac95$, so the variance is $\tfrac95-1=\tfrac45$.

**Exercise 8.** Show that the budget (5.5) closes for every $(p,q)$ and find $v_T$ and $v_P$ for the $(1,2)$ mode.

*Answer.* $v_T^2+v_P^2=c^2\,[p+q]/(p+q)=c^2$. For $(1,2)$, $v_T=c/\sqrt3=0.577350\,c$ and $v_P=c\sqrt{2/3}=0.816497\,c$, with $R/a=\sqrt2$.

## 5.11 Results and connections

Established in this chapter: the six operators and their roles; the six laws, their banner ranges read from the engine and their principal relations; the many-to-many map between operators and laws; the exact moments of the isotropic arrival and the statistics of the directional traction that give the share $1/3$ its content; the exact Law VI winding budget; the cross-reference of the theorem numbering of three texts; and the labels used in the rest of the book.

Chapter 6 fixes the measurement chains and dimensions that the labels refer to. Chapter 9 uses (5.1)–(5.4) for the directional traction, Chapter 12 returns to operator (3), Chapter 15 to operator (2) and Chapters 17–19 to Law VI.
