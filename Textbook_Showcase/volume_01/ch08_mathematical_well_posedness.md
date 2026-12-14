# Chapter 8 — Mathematical Well-Posedness

*Volume I — Ontology, Geometry and Admissible States.*
Edition of 18 November 2026. Notation: $\mathrm{Om}=R/k^2$ and $k=c/v$ as in the production default of `NOTATION_LEDGER.md`; they enter Section 8.5 only. Executable companion: `examples/ch08_mathematical_well_posedness.cpp`; output of record: `validation/ch08_output.txt` (101 checks, all met). The relay fraction $f$ of the reference model is a declared control parameter; no measured input enters.

## 8.1 The physical question and the results

A set of equilibrium formulas is not an evolution. Before a chapter of this book asks what a state does next, it must say what a state is, which states are admissible, what data fix a continuation, and when the continuation is unique. It must also say what a numerical statement does and does not establish: a solver that refuses a step has not found a singularity, a divergent parameter has not found an infinite motion, and a bounded output has not shown that the state is regular. This chapter states the admissible state space, the conditions for a well-posed evolution, a reference model of relay on a contact graph with its proved properties, and the numerical-admissibility points that the later chapters rely on.

**Results of this chapter.**

1. The admissible state space is defined by its equalities and inequalities (8.1), and a constraint that is not preserved by the evolution is not a constraint of the state.
2. Existence and uniqueness follow from local Lipschitz continuity; the one engine function with an infinite slope, the relay-lock fraction $\sqrt{r/b}$, has an exactly integrable engaged volume $\tfrac{8\pi}{7}b^3$.
3. A path across the polar axis of the chart has constant physical speed; only the label jumps, by $\pi$ in the azimuth, and the instrument carried a locus through the axis to $6.3\times10^{-16}$.
4. The conservative relay update $u'=Pu$, $P=I-f\mathcal L$, on a contact graph is a reference model with proved properties, each confirmed on six periodic graphs. Content is conserved exactly. Content stays nonnegative exactly when $f\,d_{\max}\le1$, and the update is then an $\ell^1$ contraction. The $\ell^2$ stability limit $2/\lambda_{\max}$ equals the positivity limit $1/d$ on the five bipartite graphs and is $1/8$ against $1/12$ on the face-centred graph. The slowest mode of a periodic chain relaxes at the exact rate $\mu_2=1-2f(1-\cos(2\pi/L))$, and the update converges to $u_t=Du_{xx}$ at second order, and at fourth order for $f=1/6$.
5. The accumulated displacement $\int_1^Tm^{-ab}dm$ has the closed form (8.7) and converges exactly when $ab>1$.
6. A step across the centre is represented without loss by the cancellation-free half-angle form, and a numerical floor or refusal at the centre is not a continuation.

![Impression 8.1: content spreading along a chain of solid spheres by exchange between neighbours, with its total unchanged](../figures/ch08_imp1.svg)

*Impression 8.1. Artist's impression: schematic, not to scale, not data. The same chain of solid spheres at three counts of the relay; the glow is the content, which passes between neighbours and spreads while its total stays the same.*

![Figure 8.1: flowchart from the state space to a numerically admissible evolution](../figures/ch08_fig1.svg)

*Figure 8.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

## 8.2 The admissible state space

Write the state as

$$X=(\text{geometry},\ \text{contact graph},\ \text{phase variables},\ \text{stored deformation},\ \text{relay response}). \tag{8.1}$$

The constraints $C(X)=0$ include contact compatibility (Chapter 1) and recurrence (Chapter 7). The inequalities include nonnegative durations, positive locus radii within a chart (Chapter 2), nonnegative occupied volumes and nonnegative content in every cell, and the movement budget $v_{\rm circ}^2+v^2=c^2$ (Chapter 13). Initial data must lie on the constraint manifold. Boundary data specify the incident relay, the outgoing conditions and any driving reservoir. A constraint that holds at one count and is not preserved by the evolution is not a constraint of the state.

## 8.3 Evolution, existence and uniqueness

An evolution $dX/dm=F(X)$, with $m$ a count of a declared oscillator, requires more than a list of equilibria. Under local Lipschitz continuity of $F$ in a finite-dimensional chart, a solution exists locally and is unique (Picard–Lindelöf). Without it the solution can fail to be unique even when it exists. The standard example is

$$\frac{dq}{dm}=\sqrt{|q|},\qquad q(0)=0, \tag{8.2}$$

which has the solutions $q=0$ and $q=m^2/4$ from the same data. The engine contains a function of this kind. The relay-lock fraction of Law IV is $f_{\rm lock}=\sqrt{r/b}$ for $r<b$ (`law_IV::relay_lock_fraction`, `laws.hpp:641`): it is continuous at $r=0$ with an infinite slope. Existence holds there (Peano), and the engaged volume obtained by integrating it is exact,

$$V_{\rm eng}=\int_0^b4\pi r^2\sqrt{\frac rb}\,dr=\frac{8\pi}{7}\,b^3, \tag{8.3}$$

because the integrand is integrable. An evolution in which $f_{\rm lock}$ enters the response at $r=0$ takes its continuation from the selection rule of the contact response (Section 8.8).

Near a chart transition the field $F$ must transform consistently. At a contact creation or a change of topology (Chapter 7) smooth evolution is replaced by an event rule, which gives a unique admissible continuation or states its branching law.

**A path across the polar axis (test T3).** The chart of Chapter 2 is singular on the polar axis, where every azimuth names one place. A straight path $P_k=(-1+0.1k,\,0,\,0.5)$ with $k=0\ldots20$ crosses the axis at $k=10$. The instrument advanced a locus along $+x$ by the engine's `step_locus` in 20 steps. Consecutive loci were $0.1$ apart to $9.7\times10^{-17}$, each locus lay within $6.3\times10^{-16}$ of the Cartesian reference, the polar angle at the crossing was $1.7\times10^{-16}$ (and $0.197396$ on either side), and the azimuth changed from $\pi$ to $2\pi$, a jump of $\pi$, between $k=9$ and $k=11$. The physical speed is constant across the crossing; only the label changes. The state is the place; the chart is an expression of it.

## 8.4 A reference model: conservative relay on a contact graph

The relay update of Chapter 3 passes content from a cell to its neighbours. Its simplest member, with every cell passing the fraction $f$ of its content to each neighbour, is a complete evolution on any contact graph and carries the well-posedness properties that this chapter asks of an evolution.

**Definition.** Let $G$ be a finite graph with adjacency $A$, degrees $d_i$ and Laplacian $\mathcal L=\mathrm{Deg}-A$. The content of the cells is $u\in\mathbb R^{V}$, and one relay interval updates it by

$$u'=Pu,\qquad P=I-f\mathcal L,\qquad u_i'=(1-fd_i)\,u_i+f\sum_{j\sim i}u_j. \tag{8.4}$$

The admissible set is the cone $u\ge0$. For the chain $d=2$ and (8.4) reads $u_i'=(1-2f)u_i+f(u_{i-1}+u_{i+1})$. The contact graphs of the book are the periodic chain, square and simple cubic lattices, the diamond network of coordination 4 (the diamond-limit corner-sharing network of Chapter 1), and the body-centred and face-centred neighbour graphs of Chapter 1, Table 1.2.

*Proposition 8.1 (conservation, positivity, $\ell^1$ contraction).* (a) $\mathbf 1^{\!\top}P=\mathbf 1^{\!\top}$, so $\sum_iu_i$ is conserved for every $f$. (b) $P\ge0$ entrywise if and only if $f\,d_{\max}\le1$. (c) If $f\,d_{\max}\le1$ the cone $u\ge0$ is invariant and $\|Pw\|_1\le\|w\|_1$ for every $w$. If $f\,d_{\max}>1$, $\|P\|_1=2f\,d_{\max}-1>1$, and a start on a single cell of maximal degree makes that cell negative at the first step.

*Proof.* (a) Column $j$ of $P$ sums to $(1-fd_j)+d_jf=1$. (b) The off-diagonal entries equal $f\ge0$ and the diagonal entries are $1-fd_i$. (c) With $P\ge0$, $\|Pw\|_1\le\sum_j|w_j|\sum_iP_{ij}=\|w\|_1$. In general $\|P\|_1=\max_j\big(|1-fd_j|+fd_j\big)$, which is $1$ for $fd_j\le1$ and $2fd_j-1$ otherwise; for $f>1/d_{\max}$ the diagonal entry $1-fd_{\max}$ is negative. $\square$

The proposition says that nonnegative content, exact conservation and continuous dependence on the data, in the sense that a perturbation of the data never grows in $\ell^1$, hold together exactly when $f\le1/d_{\max}$. The one-dimensional case reproduces the sharp threshold $f=\tfrac12$:

| $f$ | 201 cells, 50 steps (double precision): minimum content | maximum content | exact rational, 25 cells, 8 steps |
| --- | --- | --- | --- |
| $\tfrac14$ | $0$ | $0.07958924$ | total $=1$, minimum $\ge0$ |
| $\tfrac12$ | $0$ | $0.1122752$ | total $=1$, minimum $\ge0$ |
| $0.55$ (double), $\tfrac35$ (exact) | $-5.28\times10^{2}$ | $5.34\times10^{2}$ | total $=1$, minimum $<0$ |
| $\tfrac34$ | $-7.2\times10^{13}$ | $7.3\times10^{13}$ | total $=1$, minimum $<0$ |
| $1$ | $-4.9\times10^{22}$ | $4.9\times10^{22}$ | total $=1$, minimum $<0$ |

Table 8.1. One-dimensional relay update on either side of $f=\tfrac12$ (test T1; delta initial state).

![Figure 8.2: the largest content after 50 steps of the relay update against the relay fraction f](../figures/ch08_fig2.svg)

*Figure 8.2. The largest content $\max_i|u_i|$ after 50 steps of the update (8.4) from a delta start on the 201-cell chain, for $f=0.05,\dots,0.75$ (71 points, double precision). Below $f=\tfrac12=1/d_{\max}$ the content stays below $0.12$ and nonnegative; above it the amplitude grows geometrically. The values at $f=\tfrac14$, $\tfrac12$ and $0.55$ are those of Table 8.1.*

Above the threshold the update still conserves content exactly, as the rational column shows, and the content oscillates with geometrically growing amplitude: a floating-point sum of the oscillating values is not a measure of conservation once the amplitude outruns the resolution of the sum, and a conservation defect read in floating point calls for an exact or reservoir ledger and a resolution study. The threshold $f=\tfrac12$ is sharp: the update with $f=0.55$ is negative after the first step.

*Proposition 8.2 (spectral stability).* The eigenvalues of $P$ are $1-f\lambda_k$ with $\lambda_k$ the eigenvalues of $\mathcal L$, $0=\lambda_1\le\dots\le\lambda_{\max}$, so $\|Pw\|_2\le\|w\|_2$ for all $w$ exactly when $f\lambda_{\max}\le2$. For a bipartite $d$-regular graph $\lambda_{\max}=2d$, attained by the staggered vector, so the $\ell^2$ threshold $2/\lambda_{\max}$ equals the positivity threshold $1/d$. For the face-centred graph the Laplacian symbol is

$$\lambda(\kappa)=12-4\big(\cos\kappa_x\cos\kappa_y+\cos\kappa_y\cos\kappa_z+\cos\kappa_z\cos\kappa_x\big),\qquad\lambda_{\max}=16, \tag{8.5}$$

(the bracket has minimum $-1$, for instance at $\kappa=(\pi,0,0)$), so that the update is $\ell^2$-stable up to $f=1/8$ while it is nonnegative only up to $f=1/12$.

The instrument built the six graphs as periodic boxes (chain of 64 cells, $16\times16$ square, $8^3$ simple cubic, and the diamond, body-centred and face-centred graphs on a box of side 8, with 64, 128 and 256 vertices), validated its graph builder and its power iteration on the chain, the square and the simple cubic graph against the known $\lambda_{\max}=4,8,12$ (V4), and then computed $\lambda_{\max}$ of each by power iteration (E1):

| graph | vertices | degree $d$ | $\lambda_{\max}$ | positivity limit $1/d$ | $\ell^2$ limit $2/\lambda_{\max}$ |
| --- | --- | --- | --- | --- | --- |
| chain | 64 | 2 | 4 | 0.500000 | 0.500000 |
| square | 256 | 4 | 8 | 0.250000 | 0.250000 |
| simple cubic | 512 | 6 | 12 | 0.166667 | 0.166667 |
| diamond (coordination 4) | 64 | 4 | 8 | 0.250000 | 0.250000 |
| body-centred | 128 | 8 | 16 | 0.125000 | 0.125000 |
| face-centred | 256 | 12 | 16 | 0.083333 | 0.125000 |

Table 8.2. Thresholds of the reference model (executed; $\lambda_{\max}$ to $10^{-8}$ of the exact values).

Conservation and positivity were then tested directly. At $f=0.999/d$ every graph kept its content nonnegative at every one of 200 steps from a single-cell start, with total content $1$ to $1.1\times10^{-14}$ at worst; at $f=1.2/d$ the cell that held the content was at $1-1.2=-0.2$ after one step (E2). On the simple cubic graph $\|P\delta\|_1=\max(1,2fd-1)$ held to $2.2\times10^{-16}$ at $fd=0.5,1,1.5,2,3$ (values $1,1,2,3,5$), and over 1000 random signed vectors and 20 steps at $f=1/d$ and $0.5/d$ the largest $\ell^1$ ratio was $0.5711$, never above 1 (E3). The $\ell^2$ limit was tested by norm growth after 400 steps from a random state:

| graph | ratio at $f=0.95\,(2/\lambda_{\max})$ | ratio at $f=1.05\,(2/\lambda_{\max})$ |
| --- | --- | --- |
| chain | $6.2\times10^{-2}$ | $1.0\times10^{15}$ |
| square | $2.9\times10^{-2}$ | $2.7\times10^{15}$ |
| simple cubic | $6.6\times10^{-2}$ | $9.0\times10^{14}$ |
| diamond | $2.2\times10^{-1}$ | $6.3\times10^{15}$ |
| body-centred | $8.0\times10^{-2}$ | $1.5\times10^{15}$ |
| face-centred | $4.0\times10^{-2}$ | $9.5\times10^{15}$ |

Table 8.3. Norm ratio $\|u_{400}\|_2/\|u_0\|_2$ on either side of the spectral limit (executed, test E4).

On the face-centred graph at $f=1.25/12=0.104167$, between $1/12$ and $1/8$, the content at the starting cell was $1-12f=-0.25$ after one step while the norm ratio after 400 steps was $4.0\times10^{-2}$: stable and not positivity-preserving. For content the admissible limit is therefore $1/d_{\max}$ on every graph.

*Proposition 8.3 (relaxation).* On a connected graph $P^mu$ tends to the uniform state (for a regular graph) at the rate $\mu_2=\max_{k\ge2}|1-f\lambda_k|$. For the periodic chain of $L$ cells and $f\le\tfrac12$, the slowest mode $\cos(2\pi i/L)$ is an exact eigenvector with

$$\mu_2=1-2f\Big(1-\cos\frac{2\pi}L\Big)\simeq1-f\Big(\frac{2\pi}L\Big)^2, \tag{8.6}$$

so the relaxation takes about $L^2/(4\pi^2f)$ intervals. For $L=32$ and $f=\tfrac14$, $\mu_2=0.990392640202$ and the slowest mode after 200 steps equalled $\mu_2^{200}\cos(2\pi i/L)=0.145038\cos(2\pi i/L)$ to $3.9\times10^{-16}$ (E5).

*Proposition 8.4 (continuum limit and order).* On the chain with $\ell$ the cell edge, $\tau$ the interval and $\tau=f\ell^2/D$, the update (8.4) is the explicit scheme for $u_t=Du_{xx}$ with truncation error $D\ell^2\big(\tfrac f2-\tfrac1{12}\big)u_{xxxx}+O(\ell^4)$. The scheme is second order for $f\ne\tfrac16$ and fourth order at $f=\tfrac16$, and the same coefficient holds along each axis of a hypercubic lattice.

*Proof.* Expanding in $\tau$ and $\ell$, $(u(m+1)-u(m))/\tau=u_t+\tfrac\tau2u_{tt}+\cdots$ and $\big(u_{i+1}-2u_i+u_{i-1}\big)/\ell^2=u_{xx}+\tfrac{\ell^2}{12}u_{xxxx}+\cdots$. With $u_t=Du_{xx}$ one has $u_{tt}=D^2u_{xxxx}$, so the difference of the two sides is $\tfrac{\tau}{2}D^2u_{xxxx}-D\tfrac{\ell^2}{12}u_{xxxx}=D\ell^2\big(\tfrac f2-\tfrac1{12}\big)u_{xxxx}$. $\square$

The instrument evolved an initial Gaussian of standard deviation $0.25$ to $T=0.25$ with $D=1$ on the periodic domain $[-6,6)$ at $n=8,16,32,64,128$ cells per unit length, evaluating (8.4) in the flux form $u_i+f(u_{i-1}-2u_i+u_{i+1})$ so that the content is conserved independent of the rounding of $f$, and measured the max-norm error against the exact Gaussian of variance $0.0625+0.5$ (E6):

| $n$ | error, $f=\tfrac14$ | order | error, $f=\tfrac16$ | order |
| --- | --- | --- | --- | --- |
| 8 | $8.069\times10^{-4}$ | | $5.032\times10^{-6}$ | |
| 16 | $2.043\times10^{-4}$ | 1.981 | $3.161\times10^{-7}$ | 3.992 |
| 32 | $5.125\times10^{-5}$ | 1.995 | $1.978\times10^{-8}$ | 3.998 |
| 64 | $1.282\times10^{-5}$ | 1.999 | $1.237\times10^{-9}$ | 4.000 |
| 128 | $3.206\times10^{-6}$ | 2.000 | $7.732\times10^{-11}$ | 4.000 |

Table 8.4. Convergence of the relay update to the diffusion equation (executed; the orders are $\log_2(e_n/e_{2n})$; the content is conserved to $1.1\times10^{-15}$ at every resolution).

![Figure 8.3: max-norm error against resolution for f = 1/4 and f = 1/6](../figures/ch08_fig3.svg)

*Figure 8.3. The max-norm errors of Table 8.4 against the number of cells per unit length $n$ on logarithmic axes (5 points per curve, parsed from the output of record). The scheme at $f=\tfrac14$ falls with slope $-2$ (observed order $2.000$) and at $f=\tfrac16$ with slope $-4$ (observed order $4.000$), as the truncation error of Proposition 8.4 requires.*

On the simple cubic graph the fourth-order fraction $f=\tfrac16$ coincides with the positivity limit $1/d$, so that the diagonal of $P$ vanishes; on the chain and the square it lies inside the admissible range. The model passes from the discrete contact graph to a continuum evolution at a known order, which is the step that Chapter 16 takes for relays with reversal.

## 8.5 Arrest and divergent parameters

Suppose a configuration coordinate $q$ obeys $dq/dm=\mu(\chi)F(q,\chi)$ with a phase loading $\chi\to\infty$ (the arrest premise of Chapters 33 and 53). If the mobility falls as $\mu\sim\chi^{-p}$ and the drive grows as $F\sim\chi^{m_F}$, then $\dot q\sim\chi^{m_F-p}$: the motion tends to zero only for $p>m_F$, is constant for $p=m_F$ and diverges for $p<m_F$. A vanishing instantaneous speed does not establish a finite accumulated displacement. For $\chi\sim m^a$ and $|\dot q|\sim\chi^{-b}$ the remaining displacement from a count $1$ to $T$ is

$$I(T)=\int_1^{T}m^{-ab}\,dm=\begin{cases}\dfrac{T^{1-ab}-1}{1-ab},&ab\ne1,\\[2mm] \ln T,&ab=1,\end{cases} \tag{8.7}$$

which converges as $T\to\infty$ only for $ab>1$, to $1/(ab-1)$.

| $ab$ | $I(10^2)$ | $I(10^4)$ | $I(10^6)$ | $I(10^8)$ |
| --- | --- | --- | --- | --- |
| 0.5 | 18.0 | 198.0 | 1998.0 | 19998.0 |
| 1 | 4.6052 | 9.2103 | 13.8155 | 18.4207 |
| 2 | 0.990000 | 0.999900 | 0.999999 | 0.99999999 |

Table 8.5. Accumulated displacement, executed (test T2; the quadrature in $\ln m$ agreed with (8.7) to $2.1\times10^{-15}$ over the twelve cases).

Three results are kept apart: the instantaneous motion vanishes; the accumulated displacement is finite; and the stress, content and energy balance stay bounded. None entails the others. The circular orbital branch $v_{\rm orb}=c\sqrt{\mathrm{Om}/r}$ holds for $r\ge\mathrm{Om}$ (Chapter 2, Eq. 2.11), and a centre-crossing trajectory is a different path class. A physical arrest proof bounds the stored content and the signal response, or justifies a terminal boundary (Chapter 53).

## 8.6 Numerical admissibility: refusal is not a singularity

A solver that refuses at a collision or at the c-boundary has found no accepted continuation under its contract. It has not found a physical singularity, and it has not proved a physical arrest. The same holds for a replaced denominator. The engine's `Locus` has the domain $r>0$ (Chapter 2), and `step_locus` applies a floor of $0.5\times10^{-12}$ to a result with $r\le10^{-12}$: at $d=1$ exactly the returned radius is the floor $5.0\times10^{-13}$ where the exact radius is $0$ (test T4). A floor of this kind is an implementation choice and not a continuation through the centre (Chapter 58).

The step across the centre has an exact representation. For a place at radius $r_0$ advanced by $d$ along a direction at angle $\psi$ to the radial direction, the new radius is

$$r^2=(r_0-d)^2+4r_0d\cos^2\frac\psi2=r_0^2+d^2+2r_0d\cos\psi, \tag{8.8}$$

![Figure 8.4: a place advanced across the centre, with the two algebraic forms of the new radius](../figures/ch08_fig4.svg)

*Figure 8.4. Diagram of (8.8). A place at radius $r_0$ is advanced by $d$ along a direction at angle $\psi$ to the radial direction; the new radius $r$ has two equal algebraic forms. For the antipodal direction the half-angle form gives $|r_0-d|$ exactly, while the law-of-cosines form subtracts nearly equal terms and loses every digit once the end point is within $10^{-8}$ of the centre (Table 8.6).*

the two forms being equal. For the antipodal direction, $\cos^2(\psi/2)=|\hat n_0+\hat u|^2/4$ is computed from the vector sum of the two unit vectors and is exactly zero, so the half-angle form returns $r=|r_0-d|$ with no cancellation, while the law-of-cosines form subtracts nearly equal terms. The instrument took $r_0=1$ and $d=1\mp\rho$ for $\rho=10^{-2},\ldots,10^{-12}$ on both sides of the centre (E7):

| $\rho$ | half-angle form, relative error | law-of-cosines form, relative error | budget $8u/\rho^2$ |
| --- | --- | --- | --- |
| $10^{-2}$ | $0$ | $2.3\times10^{-12}$, $1.2\times10^{-12}$ | $8.9\times10^{-12}$ |
| $10^{-4}$ | $0$ | $2.5\times10^{-8}$ | $8.9\times10^{-8}$ |
| $10^{-6}$ | $0$ | $2.9\times10^{-4}$, $1.8\times10^{-4}$ | $8.9\times10^{-4}$ |
| $10^{-8}$ and smaller | $0$ | $1.0$ | $\ge8.9$ |

Table 8.6. The step across the centre in two algebraic forms (executed; "short of" and "past" the centre where two values are given; $u=1.11\times10^{-16}$).

The half-angle form is exact to the last digit in all twelve cases, and the law-of-cosines form follows its error budget $8u/\rho^2$, $\delta r/r\approx2u/\rho^2$ in the leading estimate, losing every digit for $\rho\le10^{-8}$. The cancellation-free form is the one to use at the centre, and it is the form the engine's `sphere::step_locus` evaluates, with the angle to the reversed step taken from the conditioned separation: a step that passes $10^{-8}$ past the centre returns its radius to the precision of its input.

Convergence of a numerical evolution is reported for step size, angular integration and history interpolation separately (Chapter 60), with conservation defects measured against a reservoir ledger and a resolution study.

## 8.7 Input ledger

| quantity | role | label |
| --- | --- | --- |
| Propositions 8.1–8.4, (8.3), (8.5)–(8.8) | exact statements | DERIVED (exact) |
| Tables 8.1–8.4, 8.6 | reference-model and conditioning runs | COMPUTED (declared parameters $f$, graph sizes) |
| relay fraction $f$, graph sizes, $D$, $T$, initial width | control parameters of the reference model | CONSTRUCTION (synthetic, declared in the output) |
| Table 8.5 | accumulated displacement | DERIVED (exact) and COMPUTED |

No measured input enters this chapter.

## 8.8 The next horizon

* **The relay-response part of the state.** The reference model (8.4) is the scalar nearest-neighbour member of the relay response. The general member acts on the symmetric deformation descriptor of Chapter 1, Section 1.3, through the contact-response operator of tasks K and the dispersion calculation of Chapter 14; Proposition 8.1 states the properties it is required to keep.
* **Existence and uniqueness for the engine's evolution.** State a uniqueness theorem for evolutions in which the relay-lock fraction enters the response at $r=0$, from a selection rule of the contact response (maximal solution or regularised fraction), with (8.3) unchanged.
* **Event rules.** Give contact creation and change of winding class a unique continuation or a stated branching law (Chapters 7 and 15).
* **Arrest exponents.** Assign the exponents $p$, $m_F$, $a$ and $b$ of (8.7) from the contact constitutive law (Chapter 53).

## 8.9 Implementation and verification

```
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch08_mathematical_well_posedness -Promote
```

The instrument carries V1–V4 (instrument validation on known answers: the one-step update, the log-variable quadrature, `step_locus` on a known path, the graph builder and power iteration), T1–T4 (the one-dimensional update in double precision and in exact rational arithmetic, the accumulated displacement, the path across the polar axis, the floor) and E1–E7 (the thresholds on six graphs, positivity and conservation, the $\ell^1$ norm, $\ell^2$ stability, relaxation, convergence to the diffusion equation, the centre step). All 101 checks are met (`validation/ch08_output.txt`).

## 8.10 Exercises and answers

**Exercise 1.** Show that (8.2) has the two solutions stated.

*Answer.* For $q=0$ both sides are zero. For $q=m^2/4$, $\dot q=m/2$ and $\sqrt{q}=m/2$. Both satisfy $q(0)=0$.

**Exercise 2.** For which $f$ does (8.4) on the chain keep every coefficient nonnegative?

*Answer.* $1-2f\ge0$ and $f\ge0$ give $0\le f\le\tfrac12$; on a graph of maximal degree $d_{\max}$ the limit is $1/d_{\max}$.

**Exercise 3.** For $\dot q\sim\chi^{-3}\chi^{2}$ and $\chi\sim m^{2}$, does the displacement from count 1 to $T$ converge?

*Answer.* $\dot q\sim\chi^{-1}\sim m^{-2}$, so $ab=2\cdot1=2>1$ with $b=1$, $a=2$, and $I(\infty)=1/(ab-1)=1$. It converges.

**Exercise 4.** Estimate the relative error in $r$ of the law-of-cosines step at a true radius $\rho$.

*Answer.* $r^2$ is a sum of terms of size 1 with rounding error $\sim4u$. The error in $r^2$ is $\sim4u$, so $\delta r\approx2u/\rho$ and $\delta r/r\approx2u/\rho^2$, consistent with the observed errors ($1.8\times10^{-4}$ at $\rho=10^{-6}$ against $2u/\rho^2=2.2\times10^{-4}$).

**Exercise 5.** Why is the engine's floor $0.5\times10^{-12}$ not a continuation through the centre?

*Answer.* A continuation through the centre gives a direction on the far side and a radius growing from zero. The floor returns a fixed radius with the label of the input, without information about the far-side continuation, and for $\rho<10^{-12}$ its relative error in the radius is unbounded (the exact radius reaches $0$ at $\rho=0$ while the floor returns $5\times10^{-13}$).

**Exercise 6.** Show that $\|P\|_1=2fd-1$ for a $d$-regular graph with $fd>1$ and evaluate it for $f=0.75$ on the chain.

*Answer.* The absolute column sum is $|1-fd|+fd=(fd-1)+fd=2fd-1$. For the chain $d=2$, $f=0.75$ gives $2\times1.5-1=2$: a single cell of content 1 spreads over $\ell^1$ norm 2 in one step (Table 8.1).

**Exercise 7.** Derive the face-centred Laplacian symbol (8.5) and show $\lambda_{\max}=16$.

*Answer.* The twelve neighbour vectors $(\pm1,\pm1,0)$ and permutations give $\sum_\delta\cos(\kappa\cdot\delta)=2\big[\cos(\kappa_x+\kappa_y)+\cos(\kappa_x-\kappa_y)\big]+\dots=4(\cos\kappa_x\cos\kappa_y+\cos\kappa_y\cos\kappa_z+\cos\kappa_z\cos\kappa_x)$, and $\lambda=12-$ this. With $a=\cos\kappa_x$, $b=\cos\kappa_y$, $c=\cos\kappa_z$ in $[-1,1]$ the sum $ab+bc+ca$ has minimum $-1$ (at $(1,-1,-1)$), so $\lambda_{\max}=12+4=16$ and the $\ell^2$ limit is $2/16=1/8$.

**Exercise 8.** Obtain the relaxation count of (8.6) for $L=32$ and $f=\tfrac14$.

*Answer.* $-1/\ln\mu_2=1/0.0096539=103.6$ intervals, against $L^2/(4\pi^2f)=1024/9.870=103.8$.

**Exercise 9.** Verify the truncation coefficient of Proposition 8.4 at $f=\tfrac14$ and $f=\tfrac16$.

*Answer.* $\tfrac f2-\tfrac1{12}=\tfrac18-\tfrac1{12}=\tfrac1{24}$ at $f=\tfrac14$, so the error is $\tfrac{D\ell^2}{24}u_{xxxx}$ and second order; at $f=\tfrac16$ it is $\tfrac1{12}-\tfrac1{12}=0$, leaving the next order in $\ell$ (Table 8.4).

## 8.11 Results and connections

Established in this chapter: the admissible state space and its inequalities; the uniqueness theorem, the engine's one non-Lipschitz function and its exact engaged volume; the reference model of conservative relay on a contact graph, with exact conservation, the sharp positivity threshold $1/d_{\max}$, the $\ell^1$ contraction, the spectral threshold (equal to the positivity limit on bipartite graphs, $1/8$ against $1/12$ on the face-centred graph), the exact relaxation rate and the measured second- and fourth-order convergence to the diffusion equation; the criteria for arrest and finite accumulated displacement, executed; the invariance of physical speed across a chart singularity; and the exact representation of the step across the centre.

Chapter 13 gives the movement budget as a constraint. Chapter 14 takes the relay chain with reversal as the next member of the model. Chapter 53 uses (8.7) to ask for the regularity proof. Chapters 58 and 60 return to conditioning and convergence.
