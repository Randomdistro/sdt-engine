# Chapter 4 — Throughput and Shell Cancellation

*Volume I — Ontology, Geometry and Admissible States.*
Edition of 18 November 2026. Notation: this chapter concerns throughput, not circulation, and uses none of the symbols $\mathrm{Om}$, $k$, $z$ of `NOTATION_LEDGER.md`. Executable companion: `examples/ch04_shell_cancellation.cpp`; output of record: `validation/ch04_output.txt` (23 checks, all met).

## 4.1 The physical question and the results

A point of the contact medium receives deformation content from every spation inside its causal domain. The domain holds of order $10^{62}$ shells. Three outcomes are possible in principle: the arriving content grows with the number of shells, with the square of that number, or with its cube; and in each case it can arrive with a net direction or without one.

Law I states that the content a point receives is $\Phi = N\varepsilon$, linear in the shell count, with no net direction at the centre of the domain. This chapter derives that statement from its premises, finds the size of the departures from it, and derives what an observer displaced from the centre of the domain receives instead. The arrival of content at a point, with its direction, is the input to the directional-convergence and occlusion chapters (Chapters 9–11); the resistance law (Chapter 12) uses its pressure form.

**Results of this chapter.**

1. Shell cancellation holds on the ray-length form: the content received per unit path length along any ray is $\kappa\varepsilon/\ell$, independent of distance, so that $\Phi=\kappa\,(\varepsilon/\ell)\langle L\rangle$ and, at the centre of the domain, $\Phi=\kappa N\varepsilon$ (Proposition 4.1, theorem T2).
2. The inverse-square dilution of a conserved relay is the unique exponent for which each shell contributes equally; every other kernel exponent gives a total that is not linear in $N$. In $n$ spatial dimensions the exponent is $n-1$ (Proposition 4.2).
3. The finite-shell corrections are exact and small. The $O(1)$ offset of the lattice shell sums is a pure number: $S_{\rm pt}(R)-R\to M/4=-0.709324$, with $M=-2.837297$ the Madelung constant of the simple cubic lattice, and $-0.594396$ for a sphere target (Proposition 4.3); the executed offsets at $R=256$ are $-0.711774$ and $-0.597157$.
4. An observer displaced a distance $s$ from the centre receives the net directional content $(\kappa\varepsilon/\ell)(s/3)$ toward the centre, exactly at every displacement, and the scalar content $\Phi(s)/\Phi(0)=\tfrac12+\tfrac{1-\epsilon^2}{2\epsilon}\operatorname{atanh}\epsilon$ with $\epsilon=s/R$, which falls to one half at the edge (Propositions 4.4 and 4.5). The resulting directional pressure gradient is $\kappa u_{\rm CMB}/(3\ell)=8.610029\times10^{20}$ Pa m$^{-1}$, independent of the domain radius.
5. Faithful relay to $\delta\le3.4\times10^{-64}$ per pass keeps $\Phi$ within 1 per cent of $N\varepsilon$; the accumulation rule $d\Phi/dN=\kappa\varepsilon$ holds while $N\delta\ll1$ (Proposition 4.6).
6. The engine's Law I quantities follow from these relations to $10^{-12}$: $u_{\rm CMB}=4.174801\times10^{-14}$ J m$^{-3}$, $N=5.894491\times10^{61}$, $\varepsilon=1.762647\times10^{-118}$ J, $\Phi=1.038991\times10^{-56}$ J, $P_{\rm conv}=2.460833\times10^{48}$ Pa (Example 4.1).

![Impression 4.1: nested shells around a solid centre, with more sources in the outer shells and each pushing less](../figures/ch04_imp1.svg)

*Impression 4.1. Artist's impression: schematic, not to scale, not data. Shell $d$ holds source populations in proportion to $d^2$, and each delivers in proportion to $1/d^2$, so every shell pushes on the centre by the same amount: the dots multiply outward while the arrows thin.*

![Figure 4.1: flowchart from the six premises to the content received at a point](../figures/ch04_fig1.svg)

*Figure 4.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

## 4.2 Premises

| id | premise | constitutional source |
| --- | --- | --- |
| P1 | The medium consists of contiguous cells of edge $\ell$ and volume $\ell^3$. Each cell holds deformation content $\varepsilon$ [J]. | R1, R3 |
| P2 | The content of every cell was released omnidirectionally. | R5 |
| P3 | Content moves by nearest-neighbour relay. A point receives the content of sources within $N$ relay passes, $N = R/\ell$, where $R$ is the radius of its causal domain. | R2, R4 |
| P4 | Relay is faithful: the content crossing successive spherical surfaces about a source is conserved, up to a per-pass loss fraction $\delta$ (Section 4.7). | Complete Laws §4, Lemma 1 |
| P5 | Euclidean three-dimensional geometry holds across the domain (the statistically isotropic average structure of Chapter 1, Section 1.5 consequence). | geometric |
| P6 | A target of cross-section $\sigma$ intercepts, from a source at distance $D$, the fraction of the source's content equal to the solid angle it subtends divided by $4\pi$. | geometric |
| P7 | The displaced target and the centre of the source ball are different points of one medium: all targets share a common ball of sources (used in Section 4.6). | engine: `convergence_floor` |

*Numbering.* The Ruleset (`Theory/00_Ruleset.md`) numbers shell structure R4 and omnidirectional release R5, and lists shell cancellation as axiom R6 and as theorem T1. This chapter follows the Ruleset numbering and derives the shell identity from P1–P6, so R6 is the statement proved here and T1 is its proof. Chapter 5 sets out the numbering of the Laws.

## 4.3 The ray-length form

Let a target sit at a point and let $\hat n$ be a direction from it. Consider the cone of solid angle $d\Omega$ about $\hat n$, and let $L(\hat n)$ be the distance along $\hat n$ to the edge of the causal domain.

The sources between distance $D$ and $D + dD$ in the cone number

$$dN_{\rm src} = \rho\, D^2\, d\Omega\, dD, \qquad \rho = \ell^{-3}. \tag{4.1}$$

Each delivers the fraction of its content that the target intercepts. For a spherical target of radius $a$, $\sigma = \pi a^2$, the intercepted fraction is the cap fraction of (2.5)–(2.6),

$$f(D) = \tfrac12\left(1 - \sqrt{1 - a^2/D^2}\right) = \frac{\sigma}{4\pi D^2}\left[1 + \frac{a^2}{4D^2} + O\!\left(\frac{a^4}{D^4}\right)\right]. \tag{4.2}$$

In the far field only the leading term survives, and the product of (4.1) and (4.2) has no $D$ in it:

$$d\Phi = \varepsilon\, f\, dN_{\rm src} = \frac{\kappa\,\varepsilon}{4\pi\,\ell}\, d\Omega\, dD, \qquad \kappa \equiv \sigma\rho\ell = \frac{\sigma}{\ell^2}. \tag{4.3}$$

The growth of the source count as $D^2$ cancels the dilution of each source's content as $D^{-2}$. This is the shell cancellation. Integrating over $D$ from the target out to the edge of the domain, then over direction,

$$\boxed{\;\Phi = \frac{\kappa\,\varepsilon}{\ell}\,\langle L\rangle, \qquad \langle L \rangle = \frac{1}{4\pi}\oint L(\hat n)\, d\Omega.\;} \tag{4.4}$$

*Proposition 4.1 (shell cancellation, continuum form).* Under P1–P6 in the far field, the content received per unit path length along any ray is $\kappa\varepsilon/\ell$, independent of distance. The total content received is $\kappa\varepsilon/\ell$ times the direction-averaged ray length to the edge of the domain.

For a point at the centre of a ball of radius $R$, $L = R$ for every direction and

$$\Phi = \kappa\, N\, \varepsilon, \qquad N = R/\ell. \tag{4.5}$$

Law I takes $\kappa = 1$ (Section 4.9). Equation (4.5) with $\kappa = 1$ is theorem T2.

The net directional content is the first moment of the same representation:

$$\vec F = \frac{\kappa\,\varepsilon}{\ell}\,\langle L\,\hat n\rangle . \tag{4.6}$$

*Dimension check.* $\kappa$ and $L/\ell$ are dimensionless, so $\Phi$ and $|\vec F|$ carry the dimension of $\varepsilon$, joules. With $\varepsilon = u_{\rm CMB}\ell^3$, $P_{\rm conv} = \Phi/\ell^3$ has the dimension of energy density, pascals.

## 4.4 Shell counting and the kernel exponent

In lattice terms, label the shell at distance $d$ cells from the target. Its population is $4\pi d^2$ to leading order, and each member delivers $\kappa\varepsilon/(4\pi d^2)$, so

$$|S_d|\cdot \frac{\kappa\varepsilon}{4\pi d^2} = \kappa\,\varepsilon \quad\text{for every } d, \qquad \Phi = \sum_{d=1}^{N}\kappa\varepsilon = \kappa N\varepsilon. \tag{4.7}$$

The boundary-cell count $S = 4\pi N^2$ recorded in the engine is the shell population at $d = N$.

The inverse-square dilution is a consequence of P4 and P5: content conserved across spherical surfaces of area $4\pi D^2$ falls as $D^{-2}$. Its role shows when the exponent is varied. If a relay kernel fell as $D^{-q}$, the shell at distance $d$ would contribute in proportion to $d^{\,2-q}$ and

$$\Phi_q \;\propto\; \varepsilon \sum_{d=1}^{N} d^{\,2-q} \;\sim\; \frac{\varepsilon\, N^{\,3-q}}{3-q}. \tag{4.8}$$

*Proposition 4.2.* Only $q = 2$ gives a contribution that is constant per shell and a total linear in $N$. With $q = 1$ the total scales as $N^2/2\approx1.7\times10^{123}$ and with $q = 0$ as $N^3/3\approx6.8\times10^{184}$ in units of the first shell's contribution, for the engine's $N$. In $n$ spatial dimensions the shell population is $\Omega_{n-1}d^{\,n-1}$, with $\Omega_{n-1}=2\pi^{n/2}/\Gamma(n/2)$ the area of the unit sphere, and conservation across spherical surfaces gives $q=n-1$; the same construction therefore yields a total linear in $N$ in every dimension.

![Figure 4.2: total content of N shells for four kernel exponents on logarithmic axes](../figures/ch04_fig2.svg)

*Figure 4.2. The total content $\sum_{d\le N}d^{\,2-q}$ of (4.8), in units of the first shell, for $q=0,1,2,3$ at $N=1,2,4,\dots,256$ (9 points), computed by direct summation. The total is linear in $N$ only for $q=2$; for $q=1$ it follows $N(N+1)/2$ exactly and for $q=3$ the harmonic sum $\ln N+\gamma$.*

| $q$ | contribution of shell $d$ | total over $N$ shells | at $N=5.894491\times10^{61}$ |
|---|---|---|---|
| 0 | $d^{2}$ | $\sim N^3/3$ | $6.8\times10^{184}$ |
| 1 | $d$ | $N(N+1)/2$ | $1.7\times10^{123}$ |
| 2 | $1$ | $N$ | $5.9\times10^{61}$ |
| 3 | $d^{-1}$ | $\ln N+\gamma$ | $142.8$ |

Table 4.1. Comparison of the kernel exponents of (4.8). Only the inverse square, $q=2$, gives a contribution that is the same for every shell and a total that is linear in the shell count; the entries are DERIVED from (4.8) and evaluated at the engine's $N$.

*Correspondence.* Equal contribution from every shell is the counting structure of Olbers' argument for a static uniform source distribution. Here the sum terminates at $N$ because P3 limits the causal domain, so it is finite. The shared structure is recorded as convergent.

## 4.5 Finite-shell corrections

**Solid-angle expansion.** Equation (4.2) gives the relative correction of the exact spherical-target fraction to the far-field form as $+a^2/(4D^2)$. For a face-on disc target the correction is $-3a^2/(4D^2)$, since the disc subtends $2\pi\left(1-D/\sqrt{D^2+a^2}\right)=\pi a^2D^{-2}\left[1-3a^2/(4D^2)+\cdots\right]$. Taking $\sigma = \ell^2$, so $a^2 = \ell^2/\pi$, the executed values are:

| $d$ | exact / far-field $- 1$ | $a^2/(4D^2)$ |
| --- | --- | --- |
| 1 | $+0.0955$ | $+0.0796$ |
| 2 | $+0.0207$ | $+0.0199$ |
| 3 | $+0.0090$ | $+0.0088$ |
| 10 | $+0.000797$ | $+0.000796$ |
| 100 | $+0.000008$ | $+0.000008$ |

The corrections matter for the innermost shells only. Their sum over shells converges: with the leading term, $\sum_{d\ge1} a^2/(4d^2) = \pi/24 \approx 0.131$ in units of $\kappa\varepsilon$.

**Discrete shell population.** For cells at the points of the cubic lattice $\mathbb Z^3$ with Euclidean distance, the shell of width one centred on $d$ holds $\tfrac{4\pi}{3}\big[(d+\tfrac12)^3-(d-\tfrac12)^3\big]=4\pi d^2+\pi/3$ cells plus lattice-point fluctuations, which grow more slowly than $d^2$. The direct lattice sums $S(R) = \sum_{0<|p|\le R} f(|p|)$ for both kernels, with $f_{\rm pt}=1/(4\pi|p|^2)$ and $f_{\rm sph}=\tfrac12\left(1-\sqrt{1-a^2/|p|^2}\right)$, were evaluated in one pass at $R = 16$ to $256$ (Section 4.11). Their offset from the continuum value $R$ does not grow:

$$S_{\rm pt}(R) - R \approx -0.71, \qquad S_{\rm sph}(R) - R \approx -0.60, \qquad 16 \le R \le 256. \tag{4.9}$$

The offsets are exact numbers. The partial sums of the Epstein sum $Z(s)=\sum'_{p\in\mathbb Z^3}|p|^{-2s}$ at $s=1$ carry the linear term $4\pi R$ and a constant equal to the analytic continuation of $Z$, so that $S_{\rm pt}(R)=R+Z(1)/(4\pi)+o(1)$. The continuation follows from the theta-function representation of the cubic lattice, $\theta(t)=\big(\sum_ne^{-\pi tn^2}\big)^3$ with $\theta(1/t)=t^{3/2}\theta(t)$:

$$Z(s)=\frac{\pi^s}{\Gamma(s)}\Big[\frac1{s-\tfrac32}-\frac1s+\int_1^\infty\!\left(t^{s-1}+t^{1/2-s}\right)\left(\theta(t)-1\right)\,dt\Big], \tag{4.10}$$

and $Z(1)/\pi=Z(\tfrac12)$ by the functional equation, the Madelung–Wigner sum $M$ of the simple cubic lattice.

*Proposition 4.3 (lattice offsets).* For the simple cubic lattice with a sharp spherical boundary,

$$S_{\rm pt}(R)=R+\frac M4+o(1),\quad M=-2.837297479;\qquad S_{\rm sph}(R)=R+\frac M4+D+o(1),\quad D=\sum_{k\ge1}\frac{c_k\,Z(k+1)}{4\pi^{k+1}}=0.114928, \tag{4.11}$$

with $c_k=2\,\big|\tbinom{1/2}{k+1}\big|$, that is $c_1=\tfrac14$, $c_2=\tfrac18$, $c_3=\tfrac5{64}$, the coefficients of (2.6). The offsets are therefore $M/4=-0.709324$ and $M/4+D=-0.594396$.

*Derivation.* Write $f_{\rm sph}=f_{\rm pt}\left(1+\sum_kc_kx^k\right)$ with $x=a^2/|p|^2=1/(\pi|p|^2)$, so that the difference $f_{\rm sph}-f_{\rm pt}$ is the absolutely convergent series of Epstein sums $Z(k+1)$ in (4.11). The linear term of $S_{\rm pt}$ is the continuum integral $\int_0^R(4\pi r^2)(4\pi r^2)^{-1}dr=R$ and its constant is $Z(1)/(4\pi)$. $\square$

The instrument evaluated (4.10) after validating it on two known sums. The direct lattice sums over the ball $R=64$ are $\sum'|p|^{-12}=6.202149045$ and $\sum'|p|^{-6}=8.401908$; the representation (4.10) returned $Z(6)=6.202149045047$ (agreeing to $1.2\times10^{-13}$) and $Z(3)=8.401923975$ (the difference $1.9\times10^{-6}$ relative being the tail of the direct sum beyond $R=64$), test V3. It then gave $Z(1)=-8.913632918$, $M=Z(1)/\pi=-2.8372974795$ (E1), $Z(2)=16.532315960$ and $D=0.114928$ (E3). The executed offsets follow the predicted constants:

| $R$ | $S_{\rm pt}-R$ | $M/4$ | difference | $S_{\rm sph}-R$ |
| --- | --- | --- | --- | --- |
| 16 | $-0.734063$ | $-0.709324$ | $-0.0247$ | $-0.624117$ |
| 32 | $-0.724383$ | $-0.709324$ | $-0.0151$ | $-0.611943$ |
| 64 | $-0.712219$ | $-0.709324$ | $-0.0029$ | $-0.598535$ |
| 128 | $-0.717798$ | $-0.709324$ | $-0.0085$ | $-0.603492$ |
| 256 | $-0.711774$ | $-0.709324$ | $-0.0024$ | $-0.597157$ |

Table 4.2. Executed lattice offsets (tests T3, E2; the differences are the lattice-point fluctuations of the boundary, within $0.03$ at every $R$). The difference $S_{\rm sph}-S_{\rm pt}$ at $R=256$ is $0.114617$ against $D=0.114928$, short by $3.1\times10^{-4}$, the size of the tail $1/(4\pi R)=3.1\times10^{-4}$ (E3).

Hence $\Phi = \kappa\varepsilon\,[N + O(1)]$. The $O(1)$ constant is fixed by the lattice, the kernel and the boundary convention, and for the simple cubic lattice it is the pair of numbers above; the universal content of the result is the term linear in $N$. At $N = 5.9\times10^{61}$ the offset is a relative $10^{-62}$.

**The edge of the domain.** By (4.4), $\Phi$ is linear in the ray length. A taper of width $w$ at the edge changes $\langle L\rangle$ by $O(w)$, and an uncertainty $\delta R$ in the radius of the domain enters as $\delta\Phi/\Phi = \delta R/R$ with Jacobian $J = \kappa\varepsilon/\ell$. In the engine $R$ is the measured Clearing distance, so the uncertainty of $\Phi$ is the uncertainty of that measurement.

## 4.6 The displaced observer

Equation (4.6) is exact at the centre of the domain, where $L$ is constant and $\langle L\,\hat n\rangle = 0$. Under P7 displace the target a distance $s$ from the centre of a ball of radius $R$ along $\hat s$, and let $\theta$ be the angle between $\hat n$ and $\hat s$. Solving $|s\hat s + L\hat n|^2 = R^2$ gives

$$L(\theta) = -s\cos\theta + \sqrt{R^2 - s^2\sin^2\theta}. \tag{4.12}$$

![Figure 4.3: an observer displaced from the centre of a ball, with a short ray, a long ray and the net push toward the centre](../figures/ch04_fig3.svg)

*Figure 4.3. Diagram of (4.12) and (4.13). An observer displaced by $s$ from the centre of a ball of radius $R$ has rays of length $R-s$ on the near side and $R+s$ through the centre; the side with the longer rays delivers more, and the net directional content points to the centre. $\theta$ is measured from $\hat s$.*

*Proposition 4.4 (directional content).* The component of (4.6) along $\hat s$ is $\langle L\cos\theta\rangle$. The square-root term is even under $\theta \to \pi - \theta$ while $\cos\theta$ is odd, so it integrates to zero against $\cos\theta$; the remaining term gives $-s\langle\cos^2\theta\rangle = -s/3$. Therefore, for every $0\le s<R$,

$$\boxed{\;\vec F = -\frac{\kappa\,\varepsilon}{\ell}\,\frac{s}{3}\,\hat s .\;} \tag{4.13}$$

The net directional content is $(\kappa\varepsilon/\ell)(s/3)$, exact in the continuum far-field form, and it points toward the centre of the ball: more content arrives from the side with the longer ray. The coefficient comes from $\langle n_in_j\rangle = \delta_{ij}/3$. The instrument confirmed the first moment $\langle L\cos\theta\rangle/R=-s/(3R)$ at $s/R=0.9$ to $1.9\times10^{-16}$ (E4).

*Proposition 4.5 (scalar content).* With $\epsilon=s/R$, the direction-averaged ray length is

$$\frac{\langle L\rangle}{R}=\frac12+\frac{1-\epsilon^2}{2\epsilon}\operatorname{atanh}\epsilon=1-\sum_{j=1}^{\infty}\frac{\epsilon^{2j}}{4j^2-1},\qquad \frac{\Phi(s)}{\Phi(0)}=\frac{\langle L\rangle}{R}. \tag{4.14}$$

*Proof.* The term $-s\cos\theta$ averages to zero, and $\langle L\rangle=\tfrac12\int_{-1}^{1}\sqrt{R^2-s^2+s^2\mu^2}\,d\mu=\int_0^1\!\sqrt{A+s^2\mu^2}\,d\mu$ with $\mu=\cos\theta$ and $A=R^2-s^2$. The antiderivative $\tfrac\mu2\sqrt{A+s^2\mu^2}+\tfrac{A}{2s}\operatorname{asinh}(s\mu/\sqrt A)$ evaluated at $\mu=1$ gives $\tfrac R2+\tfrac{R^2-s^2}{2s}\operatorname{asinh}\!\big(s/\sqrt{R^2-s^2}\big)$, and $\operatorname{asinh}\big(\epsilon/\sqrt{1-\epsilon^2}\big)=\operatorname{atanh}\epsilon$. The series follows from $\operatorname{atanh}\epsilon=\sum_j\epsilon^{2j+1}/(2j+1)$ and $\tfrac1{2j+1}-\tfrac1{2j-1}=-\tfrac{2}{4j^2-1}$. $\square$

Equation (4.14) holds at every displacement inside the domain. Its leading terms are

$$\Phi(s)=\frac{\kappa\varepsilon}{\ell}\,R\left[1 - \frac{s^2}{3R^2} - \frac{s^4}{15R^4}-\frac{s^6}{35R^6}-\cdots\right], \qquad \frac{|\vec F|}{\Phi} = \frac{s}{3R}\ \ (s\ll R), \tag{4.15}$$

and since $\sum_{j\ge1}1/(4j^2-1)=\tfrac12$ the content at the edge of the domain ($\epsilon\to1$) is exactly one half of the central value. The instrument evaluated (4.14) against Gauss–Legendre quadrature of (4.12) in $\mu$ to $5.1\times10^{-16}$ at $\epsilon=0.1,0.5,0.9$, the series with $j\le12$ at $\epsilon=0.5$ to $3.1\times10^{-11}$, and the edge value at $\epsilon=1-10^{-12}$ to $1.4\times10^{-11}$ (E4, E5):

| $\epsilon=s/R$ | $\Phi(s)/\Phi(0)$ | $1-\epsilon^2/3-\epsilon^4/15$ |
| --- | --- | --- |
| 0.1 | 0.996659971 | 0.996660000 |
| 0.25 | 0.978899022 | |
| 0.5 | 0.911979608 | 0.912500000 |
| 0.9 | 0.655400946 | 0.686260000 |
| $\to1$ | $\to\tfrac12$ | |

Table 4.3. Scalar content of a displaced observer (executed).

![Figure 4.4: scalar content of a displaced observer against the displacement, exact and two-term form](../figures/ch04_fig4.svg)

*Figure 4.4. The scalar content $\Phi(s)/\Phi(0)$ of (4.14) against $\epsilon=s/R$ (100 points), with the two-term form of Table 4.3. The marked values are those of the table; the content falls to exactly one half at the edge of the domain.*

Two quantities therefore fall away from the centre: the scalar content $\Phi(s)$, at the rate (4.15), and the net directional content (4.13), a vector that points to the centre. The directional pressure gradient used by Chapters 11 and 12 is the latter per unit displacement and cell volume, $|\nabla P|=|\vec F|/(s\,\ell^3)$:

$$|\nabla P| = \frac{P_{\rm conv}}{3R}=\frac{\kappa\,u_{\rm CMB}}{3\ell}, \tag{4.16}$$

Since $P_{\rm conv}=\kappa u_{\rm CMB}R/\ell$, the gradient is independent of $R$. The factor $1/3$ here and the factor $1/3$ in the traction condition $\Pi_{ij}=(P_{\rm conv}/3)\delta_{ij}$ (T7) are the same object: the second moment $\langle n_i n_j\rangle$ of the isotropic direction distribution. The engine's convergence-floor pressure-gradient implementation (`laws.hpp:731`, `convergence_floor::pressure_gradient`) evaluates (4.16) on the common-ball premise P7.

## 4.7 Fidelity

If each relay pass retains the fraction $\tau = 1-\delta$ of the content, the shell at distance $d$ contributes $\kappa\varepsilon\,\tau^d$, and

$$\Phi_\delta=\kappa\varepsilon\,\frac{\tau(1-\tau^N)}{1-\tau}\;\approx\;\kappa N\varepsilon\left(1-\frac{N\delta}{2}\right),\qquad N\delta\ll1. \tag{4.17}$$

*Proposition 4.6.* The first-order form departs from (4.5) by relative size $N\delta/2$. For the engine's $N=5.894\times10^{61}$, the premise of faithful relay is quantitative:

$$\delta \ll 1.7\times10^{-62}\ \text{per pass}, \qquad \delta \le 3.4\times10^{-64}\ \text{for a departure below 1\%}. \tag{4.18}$$

For $\delta>0$, the sum saturates at $\Phi_\infty=\kappa\varepsilon\,\tau/\delta$, however large $N$ becomes. The accumulation rule $d\Phi/dN=\kappa\varepsilon$ (theorem T2: each additional shell brought into the domain adds $\varepsilon$) holds while $N\delta\ll1$.

## 4.8 Worked examples and executed values

All figures below are from `validation/ch04_output.txt` (source: `examples/ch04_shell_cancellation.cpp`).

**Example 4.1 — the engine's Law-I quantities.**

| quantity | value | engine reference | inputs |
| --- | --- | --- | --- |
| $u_{\rm CMB}=aT_{\rm CMB}^4$ | $4.174801\times10^{-14}$ J m$^{-3}$ | `law_I::u_CMB` | $T_{\rm CMB}=2.7255$ K (FIRAS), $a=8\pi^5k_B^4/(15h^3c^3)=7.565733\times10^{-16}$ |
| $N = R_{\rm CMB}/\ell_P$ | $5.894491\times10^{61}$ | `law_I::N` | $R_{\rm CMB} = 9.527\times10^{26}$ m, $\ell_P = 1.616255\times10^{-35}$ m |
| $\varepsilon = u_{\rm CMB}\ell_P^3$ | $1.762647\times10^{-118}$ J | `law_I::epsilon` | as above |
| $\Phi = N\varepsilon$ | $1.038991\times10^{-56}$ J | `law_I::Phi` | as above |
| $P_{\rm conv} = \Phi/\ell_P^3 = N u_{\rm CMB}$ | $2.460833\times10^{48}$ Pa | `law_I::P_conv` | as above |
| $\lvert\nabla P\rvert=P_{\rm conv}/(3R_{\rm CMB})$ | $8.610029\times10^{20}$ Pa m$^{-1}$ | `convergence_floor::pressure_gradient` | as above |

The engine's closed forms and equations (4.5) and (4.16) agree to $10^{-12}$ relative (test T6). That test establishes that the chapter and the engine state the same expression; the magnitudes carry the measured inputs in the last column.

**Example 4.2 — lattice shell sums (tests V1, V2, T3).** The instrument reproduced the lattice-point counts $7,33,123,257,515,4169$ for $R=1,2,3,4,5,10$ and the simple-cubic sums $\sum'|p|^{-6}=8.40191$ and $\sum'|p|^{-12}=6.20215$ before applying them to the shell sums. Table 4.2 reports the offsets from $R$; adding each radius gives $S_{\rm pt}(R)=15.2659,31.2756,63.2878,127.2822,255.2882$ and $S_{\rm sph}(R)=15.3759,31.3881,63.4015,127.3965,255.4028$ at $R=16,32,64,128,256$. The preregistered criterion $|S-R|\le1$ was met at every $R$.

**Example 4.3 — displaced observer (test T4).** Lattice units, $\kappa=\varepsilon=\ell=1$:

| $R$ | $s$ | $F_x$ | $\lvert F\rvert$ | $s/3$ | relative difference |
| --- | --- | --- | --- | --- | --- |
| 64 | 4 | $-1.33333$ | 1.33333 | 1.33333 | $1.0\times10^{-6}$ |
| 96 | 8 | $-2.66667$ | 2.66667 | 2.66667 | $6.5\times10^{-7}$ |
| 96 | 24 | $-8.00005$ | 8.00005 | 8.00000 | $6.1\times10^{-6}$ |

The transverse components were below $10^{-15}$. The criterion was agreement within 2% with negative sign for $F_x$; both conditions were met. The case $s/R=1/4$, where scalar content is $\Phi(s)/\Phi(0)=0.978899$, lies outside the small-displacement regime, and (4.13) holds there exactly.

**Example 4.4 — fidelity (test T5).** For $(N,\delta)=(10^3,10^{-4})$, the direct sum is $951.575897308$ against the first-order value $950$; for $(N,\delta)=(10^5,10^{-7})$, the direct sum is $99501.657508664$ against $99500$. Closed form and direct sum agree to the last printed digit in both cases.

## 4.9 Input ledger

| quantity | role | label |
| --- | --- | --- |
| $\ell_P$ | cell edge | CALIBRATED (1): stored CODATA Planck length, whose definition carries $G$ numerically (`laws.hpp:111–119`); the kappa–wake closure of $\ell_P$ is FLM06 |
| $T_{\rm CMB}$ | sets $u_{\rm CMB}$ and so $\varepsilon$ | MEASURED-INPUT (FIRAS), 2.7255 K |
| $a$ | radiation constant | unit bridge, $8\pi^5k_B^4/(15h^3c^3)=7.565733\times10^{-16}$ J m$^{-3}$ K$^{-4}$ from the SI constants |
| $R_{\rm CMB}$ | sets $N$ | MEASURED-INPUT (measured clearing distance, `measured::R_CMB`); the magnitudes of $N$, $\Phi$ and $P_{\rm conv}$ inherit it (`laws.hpp:282–283`) |
| $\kappa$ | interception constant, $\sigma/\ell^2$ | CONSTRUCTION: set to 1 by the engine's definition $\varepsilon = u_{\rm CMB}\ell^3$ |
| $\delta$ | per-pass relay loss | DERIVED bound (4.18) from premise P4 and $N$ |
| Relations (4.4)–(4.6), (4.11), (4.13)–(4.18) | derived from P1–P6; P7 for Section 4.6 | DERIVED, exact |
| $M$, $D$, $Z(s)$, Tables 4.1–4.2 | lattice and displaced-observer values | COMPUTED |
| numbers of Example 4.1 | engine magnitudes | COMPUTED, carrying the measured inputs above |

## 4.10 The next horizon

* **The interception constant $\kappa$ (task K).** The value $\kappa=1$ means the interception cross-section equals $\ell^2$. A cubic cell presents between $\ell^2$ (face-on) and $\sqrt3\,\ell^2$ (corner-on), with orientation average $\tfrac32\ell^2$. Deriving $\kappa$ from cell geometry and relay mechanics fixes the transfer function $P_{\rm eff}/P_{\rm conv}$ and every downstream quantity; the exponent and linear dependence on $N$ are independent of $\kappa$.
* **The domain structure.** Directional gradient (4.16) rests on common-ball premise P7. Relay mechanics must decide between a common source ball and a ball carried by each target; derivation belongs with the contact-response operator in task K.
* **Relay fidelity (Chapter 14).** Derive from the relay response of the contact medium whether per-pass loss satisfies (4.18).
* **The medium lattice.** Compute offsets in (4.11) for the statistically isotropic network of Chapter 1, in place of the simple-cubic lattice, once Chapter 1 §1.9 fixes its geometry through the dispersion calculation.

## 4.11 Implementation and verification

Build and run:

```
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch04_shell_cancellation -Promote
```

The instrument carries V0–V3 instrument validation on known answers: helpers, lattice-point counts, simple-cubic sums, and the theta representation; T3–T6 validate shell sums, the displaced observer on the lattice, fidelity, and engine Law-I values; E1–E5 validate the Madelung constant, two offsets, displaced-observer closed form, and edge value. All 23 checks are met (`validation/ch04_output.txt`).

## 4.12 Exercises and answers

**Exercise 1.** A relay kernel falls as $D^{-1}$. Show that $\Phi \propto N^2$ and evaluate it for the engine's $N$ in units of $\varepsilon$.

*Answer.* By (4.8), with $q=1$, the shell at $d$ contributes in proportion to $d^{2-1}=d$. The sum over $d=1,\ldots,N$ is $N(N+1)/2\approx N^2/2\approx1.7\times10^{123}$ in units of the first shell's contribution.

**Exercise 2.** Find the per-pass loss $\delta$ for which $\Phi$ departs from $N\varepsilon$ by 1 %.

*Answer.* From (4.17), $N\delta/2=0.01$, so $\delta=0.02/N=3.4\times10^{-64}$.

**Exercise 3.** Sources occupy only the shell $R_1 \le D \le R_2$ about the target. Find $\Phi$.

*Answer.* Replace $L$ by $R_2-R_1$ in (4.4): $\Phi=\kappa\varepsilon(R_2-R_1)/\ell$. Here $\Phi$ counts occupied shells along each ray.

**Exercise 4.** Expand $\langle\sqrt{R^2-s^2\sin^2\theta}\rangle$ for $s\ll R$ and recover the first correction of (4.15).

*Answer.* Expand $\sqrt{R^2-s^2\sin^2\theta}\approx R[1-s^2\sin^2\theta/(2R^2)]$. Since $\langle\sin^2\theta\rangle=2/3$, the average is $R[1-s^2/(3R^2)]$. The $-s\cos\theta$ term averages to zero.

**Exercise 5.** Show $\langle n_in_j\rangle = \delta_{ij}/3$.

*Answer.* Isotropy forces $\langle n_in_j\rangle = A\,\delta_{ij}$. Its trace is $\langle n_in_i\rangle = 1$, so $3A = 1$.

**Exercise 6.** Use (4.16) to show $|\nabla P|=\kappa u_{\rm CMB}/(3\ell_P)$ and evaluate it.

*Answer.* $P_{\rm conv}=\kappa N u_{\rm CMB}=\kappa u_{\rm CMB}R/\ell$, so $P_{\rm conv}/(3R)=\kappa u_{\rm CMB}/(3\ell)$. With executed values, $4.174801\times10^{-14}/(3\times1.616255\times10^{-35})=8.610\times10^{20}$ Pa m$^{-1}$, matching Example 4.1.

**Exercise 7.** Show that the series of (4.14) sums to $\tfrac12$ at $\epsilon=1$ and that first moment (4.13) is exact.

*Answer.* $\sum_{j\ge1}(4j^2-1)^{-1}=\tfrac12\sum_{j\ge1}[(2j-1)^{-1}-(2j+1)^{-1}]=\tfrac12$ by telescoping, so $\langle L\rangle/R\to1-\tfrac12=\tfrac12$. For the first moment, $\langle L\cos\theta\rangle=-s\langle\cos^2\theta\rangle+\langle\cos\theta\sqrt{R^2-s^2\sin^2\theta}\rangle$. The second average is odd in $\cos\theta$ and vanishes, while $\langle\cos^2\theta\rangle=1/3$ at every $s$.

**Exercise 8.** Obtain $|\vec F|/\Phi$ to second order in $s/R$ from (4.13) and (4.15), and compare with leading value $s/(3R)$.

*Answer.* $|\vec F|=\tfrac{s}{3}\kappa\varepsilon/\ell$ and $\Phi=\kappa\varepsilon R\ell^{-1}[1-s^2/(3R^2)]$, so $|\vec F|/\Phi=\frac{s}{3R}[1+\frac{s^2}{3R^2}+\cdots]$. The leading value $s/(3R)$ has relative correction $s^2/(3R^2)$.

**Exercise 9.** The constant $M/4$ in (4.11) gives the offset of the point-kernel sum. Use it with $N=R/\ell$ to estimate the relative offset for the engine's $N$, and state why the offset is irrelevant to the linear term.

*Answer.* $|M|/(4N)=0.709/(5.894\times10^{61})=1.2\times10^{-62}$. The offset is fixed independently of $R$, so it enters $\Phi$ as a relative correction of order $1/N$ and leaves the linear term $\kappa N\varepsilon$ unchanged.

## 4.13 Results and connections

Established in this chapter from P1–P6: shell identity (4.3); $\Phi=\kappa N\varepsilon$ with corrections of order $1/N$ at faithful relay; offset constants $M/4$ and $M/4+D$ for the simple-cubic lattice; the unique role of the inverse-square exponent and its $n$-dimensional form $q=n-1$; relay-fidelity requirement (4.18); and displaced-observer results: exact directional content (4.13), exact scalar content (4.14) with its series and edge value of one half, and pressure gradient (4.16), each confirmed by direct summation or quadrature. Magnitudes of $N$, $\varepsilon$, $\Phi$ and $P_{\rm conv}$ carry measured inputs $R_{\rm CMB}$ and $T_{\rm CMB}$, with stored $\ell_P$.

Chapters 9–11 take direction-resolved forms (4.4) and (4.6) as inputs for directional convergence, the occlusion integral and Law III; Chapter 12 combines (4.16) with engaged volume for the resistance law; Chapter 48 treats dependence of $N$ on relay count.
