# Chapter 7 — Persistence and Topology

*Volume I — Ontology, Geometry and Admissible States.*
Edition of 18 November 2026. Notation: this chapter uses none of the circulation-boundary symbols of `NOTATION_LEDGER.md`; $\varpi$ denotes the common angular rate of a winding mode. Executable companion: `examples/ch07_persistence_and_topology.cpp`; output of record: `validation/ch07_output.txt` (36 checks, all met).

## 7.1 The physical question and the results

A form that persists is a form that keeps its identity while the medium moves through it. Two kinds of statement can be made about persistence. A topological statement holds for every deformation that avoids a reconnection, and needs no dynamics. A dynamical statement says that a particular state returns to itself after a disturbance, and needs the response law. Law VI says which windings are the stable particles; this chapter separates what is proved by topology, what the engine states as an exact consequence of the movement budget, and what belongs to the dynamics.

**Results of this chapter.**

1. The Alexander polynomial of the torus knot $T(p,q)$ is $\Delta_{p,q}=(t^{pq}-1)(t-1)/\big[(t^p-1)(t^q-1)\big]$ (7.2). Evaluated in exact integer arithmetic it is $1$ for every unknot mode $(1,q)$, $t^2-t+1$ for the proton's trefoil $(2,3)$, and for all 34 coprime pairs $2\le p<q\le12$ it differs from 1, has degree $(p-1)(q-1)$, is palindromic and has odd $|\Delta(-1)|$. The proton mode is topologically distinct from the unknot; the electron mode is the unknot.
2. The movement budget closes exactly over all 144 modes $1\le p,q\le12$, and it has a kinematic reading (Proposition 7.1): the two circulations of a $(p,q)$ mode complete their windings at one common angular rate $\varpi=c/\big(a\sqrt{q(p+q)}\big)$, and the budget is divided equally among the $p+q$ windings, $v_T^2/p=v_P^2/q=c^2/(p+q)$. The electron mode has $v_T=v_P=0.707107\,c$ and the proton mode $v_T=0.632456\,c$, $v_P=0.774597\,c$, with aspect ratios $R/a=1$ and $1.224745$.
3. The smoothing rates of the torus are exact: $\omega^2_{m,n}=\varpi^2(p^2m^2+q^2n^2)$, so higher harmonics are damped in proportion to $m^2$ and $n^2$ and the smooth torus is the stable equilibrium with respect to corrugations.
4. The trefoil lies one crossing change from the unknot through the Hopf link, and the Conway polynomials of the two-strand torus links obey the recurrence $\nabla_{n+2}=\nabla_n+z\nabla_{n+1}$, which reproduces the cinquefoil $1+3z^2+z^4$.

![Impression 7.1: a closed solid tube with the topology of a trefoil, arrivals pushing on it from outside](../figures/ch07_imp1.svg)

*Impression 7.1. Artist's impression: schematic, not to scale, not data. A persistent form with the topology of the trefoil: a closed solid tube that cannot be undone without passing through itself. The arrivals push on the form from outside.*

![Figure 7.1: flowchart from a closed route to the stability and reconnection of a winding](../figures/ch07_fig1.svg)

*Figure 7.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

## 7.2 Closure of a route

A route closes when the phase matches after one circuit. For a coherent mode along a closed path of length $s_{\rm tot}$,

$$\oint k_{\rm path}\,ds=2\pi n,\qquad n\in\mathbb Z. \tag{7.1}$$

The condition constrains recurrence. It fixes neither the shape of the route nor the amplitude, the exclusion volume or the restoring response, and distinct windings can share one recurrence count while differing in contact geometry. Closure after one circuit up to a permitted symmetry, $X(\sigma+2\pi)=gX(\sigma)$ (Eq. 1.15), is the geometric statement, and Chapter 1 kept three questions apart: existence of a recurring configuration, its stability, and its rates. Topology answers a part of the first. Sections 7.5 and 7.6 supply the others.

## 7.3 Winding classes

Law VI identifies a stable particle with a winding on a torus. A $(p,q)$ mode winds $p$ times one way round the torus and $q$ times the other. The identification in the engine is the electron as the $(1,1)$ mode, the proton as the $(2,3)$ trefoil, and the neutrino as an open winding. The winding number $W$ of Law VI is the $q$ of the mode: the proton has $q=3$ and the electron $q=1$ (`law_VI::topology::proton_q`, `electron_q`, `laws.hpp:2531–2532`).

A $(p,q)$ torus curve is a knot when $\gcd(p,q)=1$ and a nontrivial knot when also $\min(p,q)\ge2$. Its type is invariant under any deformation that does not cross the curve through itself. The Alexander polynomial of the torus knot is

$$\Delta_{p,q}(t)=\frac{(t^{pq}-1)(t-1)}{(t^{p}-1)(t^{q}-1)}, \tag{7.2}$$

defined up to a unit $\pm t^k$ and normalised here to a polynomial with nonzero constant term and positive leading coefficient. The instrument evaluated (7.2) in exact integer polynomial arithmetic, after the division routine and the formula had been checked on known results: $(t^2-1)/(t-1)=t+1$, a division with a remainder is reported as inexact, and the formula returns the tabulated trefoil $t^2-t+1$, cinquefoil $t^4-t^3+t^2-t+1$ and $T(3,4)$ polynomial $t^6-t^5+t^3-t+1$ (V1, V2).

| mode | polynomial $\Delta_{p,q}$ | class | genus | crossing number |
| --- | --- | --- | --- | --- |
| $(1,q)$, $q=1\ldots12$ (the electron $(1,1)$; the $(1,2)$ "$W=2$" mode) | $1$ | unknot | 0 | 0 |
| $(2,3)$ (the proton) | $t^2-t+1$ | trefoil $3_1$ | 1 | 3 |
| $(2,5)$ | $t^4-t^3+t^2-t+1$ | cinquefoil $5_1$ | 2 | 5 |
| $(3,4)$ | $t^6-t^5+t^3-t+1$ | knot $8_{19}$ | 3 | 8 |
| $(2,7)$ | $t^6-t^5+t^4-t^3+t^2-t+1$ | $7_1$ | 3 | 7 |

Table 7.1. Alexander polynomials with genus $g=(p-1)(q-1)/2$ and crossing number $\min\big(p(q-1),q(p-1)\big)$ (executed, tests T1, T2, V2, E2; the degree of $\Delta$ equals $2g$ in every row).

![Figure 7.2: Alexander polynomials of three torus knots against t](../figures/ch07_fig2.svg)

*Figure 7.2. The Alexander polynomials of Table 7.1 for the trefoil $(2,3)$, the cinquefoil $(2,5)$ and the knot $(3,4)$, evaluated on $t\in[-1.2,2]$ (161 points) from the exact integer coefficients of (7.2). All three equal $1$ at $t=1$ after normalisation and take the odd values $3$, $5$ and $3$ at $t=-1$.*

For all 34 coprime pairs $2\le p<q\le12$ the polynomial differs from 1, has degree $(p-1)(q-1)$ (twice the genus), has palindromic coefficients, equals 1 at $t=1$ after normalisation, and takes an odd value in absolute value at $t=-1$ (T3). For the proton's trefoil the genus is 1 and $|\Delta(-1)|=3$. Because $\Delta_{2,3}\neq1$ the $(2,3)$ mode is topologically distinct from the unknot, which is what the engine's classification claims. For torus knots the unknotting number equals the genus (the Milnor conjecture, a theorem of Kronheimer and Mrowka), so the trefoil is one crossing change from the unknot and the cinquefoil two.

A diagram of an unknot and a trefoil establishes a topological distinction, and the classification of PPT09 stands as a classification of windings.

## 7.4 Mode speeds from the movement budget

The engine gives the toroidal and poloidal speeds of a $(p,q)$ mode and its aspect ratio as

$$v_T=c\sqrt{\frac{p}{p+q}},\qquad v_P=c\sqrt{\frac{q}{p+q}},\qquad \frac Ra=\sqrt{\frac qp}, \tag{7.3}$$

so that $v_T^2+v_P^2=c^2$ for every mode (`topology::v_toroidal`, `v_poloidal`, `aspect_ratio`, `budget_residual`). The budget supplies one relation; the partition between the two speeds, $v_T^2:v_P^2=p:q$, is the mode lock of PPT01. The three relations of (7.3) have a kinematic reading.

*Proposition 7.1 (mode kinematics).* Let a $(p,q)$ mode circulate toroidally on the radius $R$ and poloidally on the radius $a$, completing its $p$ toroidal and $q$ poloidal windings at one common angular rate $\varpi$, so that $v_T=p\varpi R$ and $v_P=q\varpi a$. If the budget $v_T^2+v_P^2=c^2$ holds and the budget is divided equally among the $p+q$ windings, $v_T^2/p=v_P^2/q$, then

$$\frac Ra=\sqrt{\frac qp},\qquad \varpi=\frac{c}{a\sqrt{q(p+q)}},\qquad v_T^2=\frac{p\,c^2}{p+q},\qquad v_P^2=\frac{q\,c^2}{p+q}, \tag{7.4}$$

which is (7.3). Conversely, (7.3) implies a common rate and an equal division.

*Proof.* The equal division reads $p\varpi^2R^2=q\varpi^2a^2$, that is $R^2/a^2=q/p$. The budget gives $\varpi^2(p^2R^2+q^2a^2)=c^2$, and $p^2R^2=pq\,a^2$, so $\varpi^2a^2\,q(p+q)=c^2$. Then $v_T^2=p^2\varpi^2R^2=pq\,\varpi^2a^2=pc^2/(p+q)$ and $v_P^2=q^2\varpi^2a^2=qc^2/(p+q)$. For the converse, $v_T/(pR)=c\sqrt{p/(p+q)}/(pR)$ and $v_P/(qa)=c\sqrt{q/(p+q)}/(qa)$ are equal when $R/a=\sqrt{q/p}$. $\square$

The mode lock is therefore the statement that each of the $p+q$ windings carries one share $c^2/(p+q)$ of the movement budget, and (7.3) has no free parameter once $(p,q)$ is given. Executed (tests T5, E3): over all 144 modes $1\le p,q\le12$ the budget discrepancy $(v_T^2+v_P^2)/c^2-1$ was at most $2.2\times10^{-16}$ and the engine's functions equalled the closed forms (7.3) exactly; $v_T/(pR)$ and $v_P/(qa)$ agreed to $4.4\times10^{-16}$ and both equalled $\varpi=c/(a\sqrt{q(p+q)})$ to $2.2\times10^{-16}$; and $v_T^2/p=v_P^2/q=c^2/(p+q)$ to $4.4\times10^{-16}$. The electron $(1,1)$ has $v_T=v_P=0.707107\,c$ and $\varpi a/c=0.707107$; the proton $(2,3)$ has $v_T=0.632456\,c$, $v_P=0.774597\,c$ and $\varpi a/c=1/\sqrt{15}=0.258199$. The aspect ratios $R/a$ are $1$ for the electron, a horn torus, and $1.224745$ for the proton, a ring torus.

## 7.5 Stability requires a constrained variation

The engine selects configurations by the Law IV test of minimum engaged resistance (FLM07, `law_IV`; Chapter 12). Write $\mathcal R[X]$ for the engaged-resistance functional of a candidate persistent state $X$. A stationary state satisfies $\delta\mathcal R[X_*]=0$ under admissible variations. Stability needs a nonnegative second variation on the constrained tangent space, with symmetry directions treated separately. Zero curvature can mean a free rotation, a marginal mode or an unresolved instability; positive curvature establishes a local restoring response, and the escape across a finite barrier in $\mathcal R$ is a separate question.

The engine states one local result. The restoring rate of a mode of the torus with harmonic numbers $(m,n)$ is

$$\omega^2_{m,n}=\Big(\frac{m\,v_T}{R}\Big)^2+\Big(\frac{n\,v_P}{a}\Big)^2=\varpi^2\big(p^2m^2+q^2n^2\big), \tag{7.5}$$

where the second form follows from Proposition 7.1 with $v_T/R=p\varpi$ and $v_P/a=q\varpi$. Higher harmonics are damped preferentially, in proportion to $n^2$ and $m^2$, and the smooth torus is the stable equilibrium (`confinement::harmonic_rate_sq`, `laws.hpp:2566`). For the proton's mode with $R/a=\sqrt{q/p}$ the ratios $\omega^2_{0,n}/\omega^2_{0,1}$ and $\omega^2_{m,0}/\omega^2_{1,0}$ equalled $n^2$ and $m^2$ to $2.2\times10^{-16}$ for $m,n=1\ldots6$, every $\omega^2_{m,n}$ with $(m,n)\ne(0,0)$ was positive, and $\omega^2_{0,0}=0$ (T6). The zero is the uniform mode, a symmetry direction. Over all 144 modes and $m,n\le6$ the engine's rates equalled $\varpi^2(p^2m^2+q^2n^2)$ to $8.9\times10^{-16}$ (E3).

![Figure 7.3: smoothing rates of the (2,3) torus against the toroidal harmonic number](../figures/ch07_fig3.svg)

*Figure 7.3. The smoothing rate squared of (7.5), $\omega^2_{m,n}/\varpi^2=p^2m^2+q^2n^2$, for the trefoil mode $(p,q)=(2,3)$, against the toroidal harmonic number $m$ for $n=0,1,2$ (7 points each). Every mode other than the uniform one $(0,0)$ has a positive rate, and the rate grows as $m^2$ and $n^2$: higher harmonics are damped faster.*

This is a statement about smoothing, about the decay of corrugations of a given torus, and it holds for every winding class. It is the first of three results a lifetime calculation needs: the barrier in $\mathcal R$, the distribution of the disturbances that cross it, and the attempt rate are the other two (Section 7.8), and a deterministic instability would instead follow from the spectrum of the linearised evolution operator.

## 7.6 Reconnection and conservation

A change of knot class needs a local event in which the curve passes through itself. For the trefoil and the unknot the event is a single crossing change, and the skein relation relates the three curves at a crossing:

$$\nabla_+(z)-\nabla_-(z)=z\,\nabla_0(z),\qquad z=t^{1/2}-t^{-1/2}. \tag{7.6}$$

For the trefoil as $L_+$, the unknot as $L_-$ and the Hopf link as $L_0$, with Conway polynomials $1+z^2$, $1$ and $z$, the relation reads $z^2=z\cdot z$. The instrument confirmed at $t=0.5,\,2,\,3.7$ that $1+z^2$ equals $\Delta_{2,3}(t)/t$ to $4.4\times10^{-16}$ and that (7.6) holds to $2.2\times10^{-16}$ (T4). The trefoil therefore lies one crossing change from the unknot, and the change passes through a link of two components.

![Figure 7.4: the trefoil, the Hopf link and the unknot as the three members of a skein triad](../figures/ch07_fig4.svg)

*Figure 7.4. Diagram of the skein relation (7.6). The trefoil $L_+$, the Hopf link $L_0$ and the unknot $L_-$ differ at one crossing; their Conway polynomials $1+z^2$, $z$ and $1$ satisfy $(1+z^2)-1=z\cdot z$. The over-strand is continuous at every crossing.*

The skein relation generates the two-strand torus links. Changing one crossing of $T(2,n+2)$ gives $T(2,n)$ and smoothing it gives $T(2,n+1)$, so

$$\nabla_{n+2}=\nabla_n+z\,\nabla_{n+1},\qquad \nabla_1=1,\ \nabla_2=z, \tag{7.7}$$

which gives $\nabla_3=1+z^2$, $\nabla_4=2z+z^3$ and $\nabla_5=1+3z^2+z^4$. For odd $n$, $\nabla_n=\Delta_{2,n}(t)\,t^{-(n-1)/2}$. The instrument evaluated the recurrence for $n=3,5,7$ at $t=0.5,2,3.7$ against the exact polynomials to $5.0\times10^{-16}$ and the closed form of $\nabla_5$ to $1.6\times10^{-16}$ (E1).

A reconnection in a contact network accounts for the circulation, the linear impulse and the angular content of the outgoing network. A change in winding conserves them when the outgoing relay disturbance or the circulation of the medium carries the difference. A determining calculation couples the contact deformation, the topology change and the outgoing flux in one evolution, with no lifetime coefficient added afterwards (Chapter 15).

## 7.7 Input ledger

| quantity | role | label |
| --- | --- | --- |
| Alexander polynomials, genus, crossing numbers, determinants | Table 7.1 and T3 | DERIVED (exact) |
| skein check, Conway recurrence | (7.6), (7.7) | DERIVED (exact) |
| mode speeds (7.3) given the lock | engine formulas | DERIVED given the lock premise |
| kinematic reading, $\varpi$, (7.4), (7.5) | Proposition 7.1 | DERIVED (exact) |
| assignment electron $(1,1)$, proton $(2,3)$, neutrino open winding | Law VI | posited |
| the lock $v_T^2:v_P^2=p:q$ | PPT01 | posited |

## 7.8 The next horizon

* **The mode lock.** Show why the budget is divided equally per winding, equivalently $R/a=\sqrt{q/p}$. The determining calculation solves the coupled mode equations on the lattice and finds the discrete set of self-consistent $(R/a,\alpha)$ (`Theory/03_Open_Problems.md`, problem 1); Proposition 7.1 states the target precisely.
* **The stability spectrum of the winding classes.** Show that $W=1$ and $W=3$ are the stable windings and find the lifetime of $W=2$. The route is a lattice reconnection calculation that supplies the resistance curve $\mathcal R$, the barrier, the distribution of crossing disturbances and the dissipation law (open problem 2; tasks P and K). The smoothing rates (7.5) supply the restoring part for every class.
* **The outgoing ledger of a reconnection (Chapter 15).** Model the outgoing channels so that circulation, impulse and angular content are accounted for in the evolution of a winding change.

## 7.9 Implementation and verification

```
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch07_persistence_and_topology -Promote
```

The instrument carries V1–V2 (instrument validation: the polynomial division and the formula on known results), T1–T6 (unknot modes, the proton mode, the structure of $\Delta_{p,q}$, the crossing change, the budget over 144 modes, the smoothing rates) and E1–E3 (the Conway recurrence, the genus and crossing numbers, the mode kinematics). All 36 checks are met (`validation/ch07_output.txt`).

## 7.10 Exercises and answers

**Exercise 1.** Obtain $\Delta_{2,7}$ and the genus of $T(2,7)$.

*Answer.* $\Delta_{2,7}=t^6-t^5+t^4-t^3+t^2-t+1$ (for $T(2,q)$, $q$ odd, the coefficients alternate). The degree 6 equals $(p-1)(q-1)$, so the genus is 3.

**Exercise 2.** Show that $T(1,q)$ is the unknot by (7.2).

*Answer.* $(t^q-1)(t-1)/((t-1)(t^q-1))=1$.

**Exercise 3.** Find the determinant $|\Delta(-1)|$ of the trefoil and of the cinquefoil.

*Answer.* $t^2-t+1$ at $t=-1$ is $3$; $t^4-t^3+t^2-t+1$ at $t=-1$ is $5$. Both are odd.

**Exercise 4.** For the proton mode find $v_T/v_P$ and check the budget.

*Answer.* $\sqrt{p/q}=\sqrt{2/3}=0.816497$. With $v_T^2=\tfrac25c^2$ and $v_P^2=\tfrac35c^2$ the sum is $c^2$.

**Exercise 5.** Why does $\omega^2_{0,0}=0$ in (7.5) not imply instability?

*Answer.* The $(0,0)$ mode is the uniform one: a rigid rotation or translation of the whole torus along a symmetry direction. A symmetry direction has zero curvature by construction and is excluded from the stability test, which uses the constrained tangent space.

**Exercise 6.** Verify (7.6) at $t=4$ for the trefoil, the unknot and the Hopf link.

*Answer.* $z=2-\tfrac12=\tfrac32$. $\nabla_+=1+z^2=3.25$, $\nabla_-=1$, $\nabla_0=z=1.5$. Then $3.25-1=2.25=z\cdot z=1.5\times1.5$.

**Exercise 7.** Use (7.7) to obtain $\nabla_6$ and $\nabla_7$.

*Answer.* $\nabla_6=\nabla_4+z\nabla_5=(2z+z^3)+z(1+3z^2+z^4)=3z+4z^3+z^5$ and $\nabla_7=\nabla_5+z\nabla_6=1+3z^2+z^4+3z^2+4z^4+z^6=1+6z^2+5z^4+z^6$.

**Exercise 8.** Find $\varpi$ for the trefoil mode in units of $c/a$ and the ratio of its two fundamental smoothing rates.

*Answer.* $\varpi a/c=1/\sqrt{q(p+q)}=1/\sqrt{15}=0.258199$. By (7.5), $\omega_{1,0}/\omega_{0,1}=p/q=2/3$: the toroidal fundamental is slower than the poloidal one by the ratio of the winding numbers.

## 7.11 Results and connections

Established in this chapter: the exact Alexander polynomials of the engine's winding modes, with genus and crossing numbers, and the unknot, trefoil and cinquefoil classification; the exact closure of the movement budget over all $(p,q)$ modes and its kinematic reading as one common angular rate with the budget divided equally among the windings; the smoothing rates of the torus in the closed form $\varpi^2(p^2m^2+q^2n^2)$; and the crossing-change relation and the Conway recurrence that connect knot classes.

Chapter 8 sets out the well-posedness of an evolution on these states. Chapter 17 builds the electron's $(1,1)$ circulation and Chapter 18 the proton's trefoil, with its boundary radius. Chapter 19 treats conversion between winding classes.
