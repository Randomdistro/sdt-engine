# Chapter 3 — Relay Kinematics

*Volume I — Ontology, Geometry and Admissible States.*
Edition of 18 November 2026. Notation: $\mathrm{Om}=R/k^2$ is the circular c-boundary length, $k=c/v$ the speed ratio, $z=\mathrm{Om}/r$ the geometric depth and $z_{\rm spec}$ the spectral shift, as in the production default of `NOTATION_LEDGER.md`. Executable companion: `examples/ch03_relay_kinematics.cpp`; output of record: `validation/ch03_output.txt` (40 checks, all met).

## 3.1 The physical question and the results

Chapter 1 gave the causal limit (1.3) in relay intervals and Chapter 2 gave the geometry. This chapter attaches counts to the geometry. How many relay intervals lie in a body, an orbit, a path? What do "speed" and "duration" mean when no clock is assumed? And how is a count made at one place compared with a count made at another?

**Results of this chapter.**

1. Duration is an oscillator count, and the relay itself is the oscillator the framework supplies: $c_{\rm relay}=P_l/P_t$ (3.1). Six speed roles are kept apart and each is tied to what fixes it (Table 3.0).
2. Hop counts run from $5.21\times10^{19}$ for the proton boundary to $N=5.894491\times10^{61}$ for the causal domain (Table 3.1). A circular state of reach $r$ makes $n_{\rm orb}=2\pi k\,r/\ell_P$ relay intervals per orbit (3.2): $2.819070\times10^{27}$ for the hydrogen ground state and $5.853651\times10^{50}$ for the Earth about the Sun, with the two routes to the count agreeing to $2.8\times10^{-16}$.
3. The far-frame relay speed factorises exactly into a closure factor and an oscillator-rate factor, $c_{\rm far}=c_\infty e^{-2z}$ (3.5), to the last digit for $z=0,0.1,\ldots,0.9$; the inverse $z=-\tfrac12\ln(c_{\rm far}/c_\infty)$ is reproduced to $1.6\times10^{-16}$.
4. The spectral shift is the exponential of the depth difference, $1+z_{\rm spec}=e^{z_e-z_o}$, so depth differences add and shifts multiply; the first-order form $z_e-z_o$ differs from it by $\tfrac12(z_e-z_o)^2+\cdots$ (3.6), verified in five cases.
5. The relay-speed deficit is the series $\tfrac1c\sum_{k\ge1}(2z)^k/k!$ (3.7). Its first-order term gives the logarithmic delay of a grazing ray, $1.236551\times10^{-4}$ SI seconds one way for the Earth–Mars geometry; the second- and third-order terms follow in closed form (3.9), and $D_1+D_2+D_3$ reproduces the exact integral to $6.8\times10^{-10}$ of $D_2$.

![Impression 3.1: a row of solid spations whose hop length shrinks toward a solid body](../figures/ch03_imp1.svg)

*Impression 3.1. Artist's impression: schematic, not to scale, not data. Hop length $\ell e^{-z}$ shortens toward a solid body, where the depth $z$ is larger; the relay passes one contact per count of the local oscillator, and the arrivals push toward the body.*

![Figure 3.1: flowchart from a count of contacts to the delay of a grazing signal](../figures/ch03_fig1.svg)

*Figure 3.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

## 3.2 Duration is an oscillator count

A detector adjacent to moving material contacts the leading edge at one place and finishes when the material leaves at another. The order of the contacts is the direction, fixed by the movement itself. The *duration* between the contacts is the number of cycles of a chosen oscillator in between. The rate of that oscillator against another is what is called time. A quartz crystal counts its vibrations per cycle of a driving voltage; the second is a count of the vibrations of a caesium transition. Nothing in this book needs a clock that is more than an oscillator, and ticks, layers and sweeps are counts of passes of a rule.

The oscillator the framework supplies is the relay itself. A relay interval is one pass of content from a cell to its neighbour. Its length is the cell edge $P_l=\ell_P$ and its duration is one count of the relay oscillator, $P_t$. The declared relay hop gives

$$c_{\rm relay}=\frac{P_l}{P_t}, \tag{3.1}$$

a length over a count of the oscillator that defines the hop. In the engine the constants are fixed by $c=\ell_P/t_P$ (axiom R2). Observables in this book are written as dimensionless ratios: counts per light-crossing, a speed over $c$, a rate over a rate. SI seconds appear only as a unit bridge, and are named as such.

## 3.3 Six speeds and one unit

Equality of different "speeds of light" is shown, not assumed. This book keeps six roles apart and gives each its own symbol when more than one is in play.

| role | definition | what fixes it |
|---|---|---|
| local relay speed | hop length over one local relay interval, $P_l/P_t$ | the local cell edge and local relay oscillator |
| phase speed | $\omega/\kappa$ for a wave branch $\omega(\kappa)$ | the medium's dispersion relation |
| group speed | $d\omega/d\kappa$ for a narrow packet on a differentiable branch | the same relation |
| front (signal) speed | the earliest controllable response across a path | the limit (1.3): at most one hop per relay interval |
| far-frame coordinate speed | path length over a count of a remote reference oscillator, $c_{\rm far}$ | the local closure and local oscillator rate along the path (Section 3.7) |
| present SI conversion | $c=299\,792\,458$ m/s | an exact unit bridge between two oscillators' counts |

Table 3.0. The speed roles. Cosmological boundary conditions carry an additional role identifier (Chapter 47).

For uniform nearest-neighbour relay with no back-scatter a pulse advances one hop per interval. Content passed from cell $i-1$ to cell $i$ in each interval obeys $u_i(m+1)=u_{i-1}(m)$, a plane wave $u_i(m)=e^{i(\kappa i\ell-\omega m\tau)}$ satisfies $e^{-i\omega\tau}=e^{-i\kappa\ell}$, and so $\omega=\kappa\ell/\tau=c\kappa$ on the principal branch: the local relay, phase, group and front speeds all equal the hop speed. They separate once the medium carries a dispersion relation, which Chapter 14 develops from reversal at each contact. A phase convention supplies no response law.

## 3.4 Counts: how many relay intervals

For a length $\Lambda$ in a uniform medium, the number of relay intervals light needs to cross it is $\Lambda/\ell_P$. Table 3.1 gives the counts that the later chapters use.

| length | hops $\Lambda/\ell_P$ |
|---|---|
| proton boundary $R_p$ | $5.2059\times10^{19}$ |
| hydrogen c-boundary $r_e=\alpha^2a_0$ | $1.7435\times10^{20}$ |
| Bohr radius $a_0$ | $3.2741\times10^{24}$ |
| one metre | $6.1871\times10^{34}$ |
| Earth radius | $3.9418\times10^{41}$ |
| Sun radius | $4.3044\times10^{43}$ |
| one astronomical unit | $9.2558\times10^{45}$ |
| $R_{\rm CMB}$ | $5.8945\times10^{61}=N$ |

Table 3.1. Hop counts, executed (labels: COMPUTED from MEASURED-INPUT lengths and the stored $\ell_P$; $N$ equals `law_I::N`, test T5).

The relay rate in SI is $c/\ell_P=1.854859\times10^{43}$ per SI second, a relay interval $5.391246\times10^{-44}$ SI seconds. These two numbers are unit bridges between the caesium oscillator and the relay oscillator; they enter no ratio in the book.

## 3.5 Recurrence counts

For a circular path of reach $r$, denote orbital speed by $v_{\rm orb}$. The period and rate are $P_{\rm orb}=2\pi r/v_{\rm orb}$ and $\omega=v_{\rm orb}/r$, both with respect to a declared oscillator. In counts of the relay oscillator the number of relay intervals in one orbit is

$$n_{\rm orb}=\frac{P_{\rm orb}\,c}{\ell_P}=2\pi\,k\,\frac{r}{\ell_P}, \tag{3.2}$$

and the angle swept during one light-crossing of the reach is $\omega\,(r/c)=v/c=1/k$ radians. The second form of (3.2) uses only the ratio $k$ and the hop count of the reach.

| state | $k=c/v$ | relay intervals per orbit | rad per light-crossing of $r$ |
|---|---|---|---|
| hydrogen ground state ($r=a_0$, $v=\alpha c$) | $137.036$ | $2.819070\times10^{27}$ | $7.297353\times10^{-3}$ |
| Earth about the Sun ($r=1$ AU, $v=(c/k_\odot)\sqrt{R_\odot/r}$) | $10065.41$ | $5.853651\times10^{50}$ | $9.935016\times10^{-5}$ |

Table 3.2. Recurrence counts, executed (test T4; the two routes of (3.2) agree to $2.8\times10^{-16}$). The Earth row takes $k_\odot=686.404$ from the Mercury precession (`bridge::k_Sun_from_precession`), so its $v$ is COMPUTED, and the row is a recurrence count.

This precession-derived $k_\odot$ is a separate input from the engine source length used in Tables 3.3 and 3.4. Those tables use $\mathrm{Om}_\odot=1477.046$ m, equivalent to $k_\odot=686.30$ under $\mathrm{Om}_\odot=R_\odot/k_\odot^2$; the Earth recurrence row uses $686.404$ and does not define the grazing-delay source length.

The circular law gives the continuous family of recurrences consistent with the kinematics. Discrete atomic states are selected by the closure condition of Chapter 26, transition rates by Chapter 28, and the shared circular law of Chapter 33 supplies the scaling that connects them.

## 3.6 Boundary circulation

For uniform tangential circulation at the boundary speed $c_{\rm b}$ around a circle of radius $\mathrm{Om}$,

$$\Gamma=\oint \vec v\cdot d\vec\ell=2\pi\,c_{\rm b}\,\mathrm{Om}. \tag{3.3}$$

$\Gamma$ has the dimension of an area per relay-count. Equation (3.3) is a definition for the stated geometry, and it fixes the circulation of every circular state in the book once $\mathrm{Om}$ and $c_{\rm b}$ are given.

## 3.7 Local and remote counts

Two places at different depth do not count the same oscillator at the same rate. The engine collects the relations in one set (`depth_closure`, `laws.hpp:2842–2946`), with depth $z=\mathrm{Om}/r=1/k^2=(v/c)^2$:

$$\begin{aligned}
&\text{(1) local closure } &\ell(z)&=\ell_\infty e^{-z},\\
&\text{(2) far-frame relay speed } &c_{\rm far}&=c_\infty e^{-2z},\\
&\text{(3) local oscillator rate } &C(z)&=e^{-z},\\
&\text{(4) spectral shift } &1+z_{\rm spec}&=e^{z_e-z_o}.
\end{aligned} \tag{3.4}$$

Depths add along a path, so the closures of successive layers multiply, $f(z_1+z_2)=f(z_1)f(z_2)$, and the continuous solution with first-order term $-z$ is $e^{-z}$. Relation (2) follows from (1) and (3). A hop of local length $\ell_\infty e^{-z}$ takes one local relay interval, and one local interval spans $e^{z}$ intervals of the remote reference oscillator, because the local oscillator runs at the fraction $e^{-z}$ of the remote rate. The far-frame speed is therefore hop length over remote count,

$$c_{\rm far}=\frac{\ell_\infty e^{-z}}{\tau_\infty e^{z}}=c_\infty e^{-2z}, \qquad z=-\tfrac12\ln\frac{c_{\rm far}}{c_\infty}, \tag{3.5}$$

one factor for the path length and one for the oscillator rate. The executed factorisation $c_{\rm far}=c\times(\text{closure factor})\times(\text{rate factor})$ held to the last digit for $z=0,0.1,\dots,0.9$, and the inverse `depth_from_c_far` returned $z$ to $1.6\times10^{-16}$ and equalled the closed form (3.5) at $z=0.1,0.5,0.9$ (tests T1, E4).

The domain is $z\ge0$, with no upper limit. At $z=1$, that is at $r=\mathrm{Om}$, where the circular speed of the shared law reaches $c$ (Chapter 2, Eq. 2.11), the rate is $e^{-1}=0.3679$ and the far-frame relay speed is $e^{-2}c_\infty=0.1353\,c_\infty$. Both reach zero only as $z\to\infty$: there is no relay wall at a finite radius.

![Figure 3.2: far-frame relay speed against depth for the two second-order candidates](../figures/ch03_fig2.svg)

*Figure 3.2. The far-frame relay speed $c_{\rm far}/c$ against the depth $z$ for the closure form $c\,e^{-2z}$ of (3.5) and the shared form $c(1-2z)$ (51 points, $z=0,\dots,0.5$). The two agree at first order and separate at second order, by $0.819$ against $0.800$ at $z=0.1$; the shared form reaches zero at $z=1/2$, the closure form at no finite depth.*

**The depth as an input.** The set (3.4) is stated for a depth profile $z(r)$. The engine's convergence-depth block takes $z=\mathrm{Om}/r$ (`laws.hpp:2845–2877`), which is the defined geometric ratio $z_{\rm depth}$ of the notation ledger, and this chapter evaluates the engine's relations with that depth. Every value below that rests on it is the engine's depth evaluated, and carries that label. Obtaining $z(r)$ from the contact mechanics, so that the closure factors (1)–(3) follow from the model, is the next step (Section 3.10).

**The two spectral forms.** The count ratio of two oscillators over one sequence of contacts is $C_o/C_e$ when a wavefront passes from emitter to observer, so the shift is $1+z_{\rm spec}=C_o/C_e=e^{z_e-z_o}$ (`spectral_shift`). The depth difference $z_e-z_o$ (`z_spectral`) is its first-order form and is exactly $\ln(1+z_{\rm spec})$. The two differ by

$$e^{z_e-z_o}-1-(z_e-z_o)=\tfrac12(z_e-z_o)^2+\tfrac16(z_e-z_o)^3+\cdots, \tag{3.6}$$

and $\ln(1+z_{\rm spec})=z_e-z_o$ was verified for five cases from $z_e=3/10$ to $z_e=10^{-6}$ to the last digit (test T2). For $z_o=z_e/3$ the difference divided by $z_e^2$ tends to $2/9$ (the executed values are $0.237808$, $0.227244$, $0.222717$, $0.222227$ and $0.222222$ for $z_e=3\times10^{-1}$ to $10^{-6}$); at the depth of the solar surface the relative difference of the two forms is $z_e/2\approx1.06\times10^{-6}$. Chapter 45 takes up how the two compose.

For the Sun the engine's depth is $z_\odot=\mathrm{Om}_\odot/R_\odot=2.123108\times10^{-6}$ and the depth at 1 AU is $9.873442\times10^{-9}$, so the shift from a line emitted at the solar surface and observed at 1 AU is $z_e-z_o=2.113234\times10^{-6}$ (COMPUTED; Table 3.3). The comparison with the measured solar shift, which is limited by convective blueshift, is carried out in Chapter 45.

| place | depth $z=\mathrm{Om}/r$ |
|---|---|
| Sun, surface ($\mathrm{Om}_\odot/R_\odot$; `depth_closure::z_spectral_Sun`) | $2.123108\times10^{-6}$ |
| Sun, at 1 AU | $9.873442\times10^{-9}$ |
| $z_e-z_o$, Sun surface to 1 AU | $2.113234\times10^{-6}$ |
| hydrogen at $a_0$ ($\mathrm{Om}_H/a_0=\alpha^2$) | $5.325135\times10^{-5}$ |
| hydrogen at $r=\mathrm{Om}_H=r_e$ | $1$ |

Table 3.3. Depths, executed (the engine's depth).

## 3.8 The integrated relay-speed deficit

A signal sent along a straight path through a depth profile reaches the receiver late, in counts of a remote oscillator, by the integrated difference between the reciprocal far-frame speed and the reciprocal of $c$. From (3.4),

$$\frac1{c_{\rm far}}-\frac1c=\frac{e^{2z}-1}{c}=\frac1c\sum_{k=1}^{\infty}\frac{(2z)^k}{k!}=\frac1c\Big(2z+2z^2+\tfrac43z^3+\cdots\Big), \tag{3.7}$$

where the series is that of $e^{2z}$ and was checked against direct evaluation at $z=10^{-3}$ to $1.3\times10^{-13}$ (test V2). With $z=\mathrm{Om}/r$ along a ray of impact parameter $b$, where $r^2=l^2+b^2$, the first-order integral is

$$\Delta_1=\frac{2\,\mathrm{Om}}{c}\int_{-l_1}^{l_2}\frac{dl}{\sqrt{l^2+b^2}}=\frac{2\,\mathrm{Om}}{c}\Big[\operatorname{asinh}\frac{l_1}{b}+\operatorname{asinh}\frac{l_2}{b}\Big]\approx\frac{2\,\mathrm{Om}}{c}\ln\frac{4r_1r_2}{b^2}, \tag{3.8}$$

with $l_i=\sqrt{r_i^2-b^2}$. The factor 2 is the coefficient of $z$ in (3.7); it comes from the two closure factors of (3.5) and is not inserted separately. The engine's `shapiro_delay` is the last form.

![Figure 3.3: a straight ray of impact parameter b past a body, with the end radii r1 and r2 and the path lengths l1 and l2](../figures/ch03_fig3.svg)

*Figure 3.3. Diagram of the path in (3.8). A straight ray of impact parameter $b$ meets the body's depth profile $z=\mathrm{Om}/r$; its end points lie at radii $r_1$ and $r_2$, at path lengths $l_1$ and $l_2$ from the foot of the perpendicular. The drawing is a schematic with $b$ equal to the radius of the body, as in the grazing case of Table 3.4.*

**Higher orders.** The $k$-th term of (3.7) integrates in closed form along the same ray. Writing $I_k=\int_{-l_1}^{l_2}dl\,(l^2+b^2)^{-k/2}$,

$$\Delta_k=\frac{2^k\,\mathrm{Om}^k}{k!\,c}\,I_k,\qquad I_1=\operatorname{asinh}\tfrac{l_1}{b}+\operatorname{asinh}\tfrac{l_2}{b},\quad I_2=\frac{\arctan\frac{l_1}{b}+\arctan\frac{l_2}{b}}{b},\quad I_3=\frac{1}{b^2}\Big(\frac{l_1}{r_1}+\frac{l_2}{r_2}\Big). \tag{3.9}$$

The closed forms $I_2$ and $I_3$ were validated on $b=l_1=l_2=1$, where $I_2=\pi/2$ and $I_3=\sqrt2$, against the quadrature of their integrands to $10^{-12}$ (test V3). For rays with $r_i\gg b$, $I_2\to\pi/b$ and $\Delta_2\to2\pi\,\mathrm{Om}^2/(c\,b)$.

Executed for a ray from 1 AU to 1.523679 AU grazing the solar limb ($b=R_\odot$; $\mathrm{Om}_\odot=1477.046$ m), with $c$ the unit bridge:

| term | expression | value (SI seconds) | relative to $\Delta_1$ |
|---|---|---|---|
| first order | $\Delta_1=2\,\mathrm{Om}\,I_1/c$ (inverse-hyperbolic form) | $1.236551069\times10^{-4}$ | 1 |
| second order | $\Delta_2=2\,\mathrm{Om}^2I_2/c$ | $6.556304\times10^{-11}$ | $5.302\times10^{-7}$ |
| third order | $\Delta_3=\tfrac43\,\mathrm{Om}^3I_3/c$ | $5.922195\times10^{-17}$ | $4.789\times10^{-13}$ |
| sum | $\Delta_1+\Delta_2+\Delta_3$ | $1.236551724655\times10^{-4}$ | |
| exact integral | quadrature of $(e^{2z}-1)/c$ along the ray | $1.236551724655\times10^{-4}$ | |
| engine form | $\tfrac{2\mathrm{Om}}{c}\ln(4r_1r_2/b^2)$ (`shapiro_delay`) | $1.236551831\times10^{-4}$ | |

Table 3.4. Order-by-order decomposition of the grazing delay (tests T3, E1, E2; the quadrature used the substitution $l=b\sinh u$, validated on a known integral in V1).

![Figure 3.4: contributions of the first three orders of the grazing delay on a logarithmic scale](../figures/ch03_fig4.svg)

*Figure 3.4. The three orders of the grazing delay of Table 3.4, relative to the first order, on a logarithmic scale (the executed $\Delta_1,\Delta_2,\Delta_3$ of the output of record): $1$, $5.302\times10^{-7}$ and $4.789\times10^{-13}$. Each order is smaller than the last by about six orders of magnitude at the solar surface, since the expansion parameter is $z\approx2\times10^{-6}$.*

The exact integral minus $\Delta_1+\Delta_2$ is $9.040\times10^{-7}$ of $\Delta_2$, the size of $\Delta_3/\Delta_2=9.033\times10^{-7}$, and minus $\Delta_1+\Delta_2+\Delta_3$ it is $6.8\times10^{-10}$ of $\Delta_2$ (a relative $4\times10^{-16}$ of the delay, the numerical noise of the quadrature). The engine's logarithmic form exceeds the inverse-hyperbolic form by a relative $6.2\times10^{-7}$ (the $r_i\gg b$ approximation) and exceeds the exact integral by $8.6\times10^{-8}$, which is the $6.16\times10^{-7}$ less $\Delta_2/\Delta_1=5.30\times10^{-7}$. The one-way excess is a path of $37.07$ km, or $2.2936\times10^{39}$ relay intervals; the round trip is $247.31$ microseconds in the unit bridge. The comparison with measured delays is the subject of Chapter 39.

**The two second-order candidates.** The engine carries $c_{\rm far}=c\,e^{-2z}$; the shared form $c(1-2z)$ agrees with it at first order and differs at second. Expanding $1/c_{\rm far}-1/c$ gives $(2z+2z^2+\cdots)/c$ for the first and $(2z+4z^2+\cdots)/c$ for the second, since $1/(1-2z)=\sum_k2^kz^k$ (test E3: $[1/(1-2z)-1]/(2z)=1+2z+4z^2+8z^3+16z^4$ at $z=10^{-3}$ to $2.2\times10^{-14}$). The deficits differ by the relative amount $z$, which is $2.1231\times10^{-6}$ at the solar surface, and the integrated grazing delay differs by $\Delta_2/\Delta_1=5.302\times10^{-7}$. The relay speed vanishes at no finite radius in the first and at $r=2\mathrm{Om}$ in the second, which is where the strong-field chapters (Chapters 39 and 40) separate them.

| quantity | closure form $c\,e^{-2z}$ | shared form $c(1-2z)$ |
|---|---|---|
| coefficient of $z$ in $1/c_{\rm far}-1/c$ (in units of $1/c$) | 2 | 2 |
| coefficient of $z^2$ | 2 | 4 |
| series of $1/c_{\rm far}-1/c$ | $2z+2z^2+\tfrac43z^3+\cdots$ | $2z+4z^2+8z^3+\cdots$ |
| far-frame speed at $z=0.1$ | $0.8187\,c$ | $0.80\,c$ |
| far-frame speed at $z=0.5$ | $0.3679\,c$ | $0$ |
| relative difference of the two deficits | $z$, which is $2.1231\times10^{-6}$ at the solar surface | |
| input status | CALIBRATED(1): the first-order coefficient is fixed by the measured solar spectral shift and the first-order Shapiro coefficient | candidate form |

Table 3.5. Comparison of the two second-order candidates for the far-frame relay speed. The entries are the algebra of (3.5) and (3.7) and test E3; the value at the solar surface is $z=2.123108\times10^{-6}$.

## 3.9 Input ledger

| quantity | role | label |
|---|---|---|
| $\ell_P$ | cell edge | CALIBRATED(1) as a stored number: the CODATA Planck length, whose definition carries $G$ numerically (`laws.hpp:111–119`) |
| $c$ | unit bridge | MEASURED-INPUT (SI exact) |
| $a_0$, $\alpha$, $r_e$ | hydrogen scales | MEASURED-INPUT (CODATA) |
| $R_\odot$, 1 AU | lengths | MEASURED-INPUT (IAU 2015, IAU 2012) |
| $k_\odot=686.404$ | speed ratio of the Sun | CONSTRUCTION with respect to $c$; contaminating input: the anomalous advance $\delta\phi$ of Mercury, a discrepancy of ephemeris fits whose force model uses $c$, entering through `bridge::k_Sun_from_precession`; $\mathrm{Om}_\odot$ in Tables 3.3 and 3.4 uses the engine's `bridge::koppa_Sun` with $k_\odot=686.3$ |
| closures (1) and (3) of (3.4) | relations of the depth-closure set | CALIBRATED(1): the coefficient 1 in the exponent of $e^{-z}$ is fixed by the measured solar spectral shift and the first-order Shapiro coefficient (GOM22; contaminating input entering at `laws.hpp:2866–2871`) |
| hop counts, recurrence counts | tables | COMPUTED |
| (3.1)–(3.3), (3.5)–(3.9), the series and the fork coefficients | exact identities and closed forms | DERIVED (exact) |
| Table 3.4 | order-by-order delay | COMPUTED (engine depth $z=\mathrm{Om}/r$) |

## 3.10 The next horizon

* **The depth profile from the contact mechanics (task K).** Derive $z(r)$ and the closure factors (1)–(3) of (3.4) from the model of the relay medium. The first-order coefficients (1 for the shift, 2 for the delay) then become predictions in place of constraints, and the exponent of the ledger row above leaves the calibrated set.
* **The dispersion relation of the medium (Chapters 1 and 14).** With $\omega(\kappa)$ in hand the phase, group and front speeds of Table 3.0 separate quantitatively; the uniform chain of Section 3.3 is the limit of no reversal.
* **The second-order candidates (Chapters 39 and 40).** Decide between $c\,e^{-2z}$ and $c(1-2z)$ through the coefficients 2 and 4 of (3.7) and the location where the relay speed vanishes.
* **Conservation of the boundary circulation.** Show that $\Gamma$ of (3.3) is conserved under changes of environment, from the traction, boundary work and transport of Chapters 15 and 16.

## 3.11 Implementation and verification

```
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch03_relay_kinematics -Promote
```

The instrument carries V1–V3 (instrument validation on known answers: the straight-ray quadrature, the series of the deficit, the closed forms $I_2$ and $I_3$), T1–T5 (the factorisation, the two spectral forms in exact rational arithmetic, the delay, the recurrence counts, the engine's counts) and E1–E4 (the second- and third-order terms, the fork series, the inverse relation). All 35 checks are met (`validation/ch03_output.txt`).

## 3.12 Exercises and answers

**Exercise 1.** How many relay intervals does light need to cross the Bohr radius?

*Answer.* $a_0/\ell_P=5.29177\times10^{-11}/1.616255\times10^{-35}=3.274\times10^{24}$.

**Exercise 2.** Show that the angle swept in one light-crossing of the reach of a circular state is $v/c$.

*Answer.* The crossing takes $r/c$ of any oscillator; the rate is $v/r$. The angle is $(v/r)(r/c)=v/c=1/k$.

**Exercise 3.** Evaluate the closure factor, the rate factor and the far-frame speed at $z=1/2$.

*Answer.* $e^{-1/2}=0.6065$ for each, so $c_{\rm far}=e^{-1}c=0.3679\,c$.

**Exercise 4.** Show (3.6).

*Answer.* $C_o/C_e=e^{-z_o}/e^{-z_e}=e^{z_e-z_o}$. Expand the exponential in $\Delta=z_e-z_o$ and subtract $1+\Delta$: $\tfrac12\Delta^2+\tfrac16\Delta^3+\cdots$.

**Exercise 5.** Obtain the logarithmic form of (3.8) from the inverse-hyperbolic form for $r_i\gg b$.

*Answer.* $\operatorname{asinh}x=\ln(x+\sqrt{x^2+1})\to\ln 2x$ for $x\gg1$, and $l_i\to r_i$, so the sum is $\ln(2r_1/b)+\ln(2r_2/b)=\ln(4r_1r_2/b^2)$.

**Exercise 6.** Two oscillators over the same sequence of contacts count $N_e$ and $N_o$. In terms of $z_e,z_o$, what is $N_o/N_e$?

*Answer.* Rates are proportional to $e^{-z}$ for the local oscillator, so $N_o/N_e=C_o/C_e=e^{z_e-z_o}=1+z_{\rm spec}$.

**Exercise 7.** For $r_i\gg b$ show that $\Delta_2/\Delta_1\to\pi\,\mathrm{Om}/\big(b\ln(4r_1r_2/b^2)\big)$ and evaluate it for the grazing geometry of Table 3.4.

*Answer.* $\arctan(l/b)\to\pi/2$, so $I_2\to\pi/b$ and $\Delta_2\to2\pi\mathrm{Om}^2/(cb)$, while $\Delta_1\to(2\mathrm{Om}/c)\ln(4r_1r_2/b^2)$. With $\mathrm{Om}/b=2.123\times10^{-6}$ and $\ln(4r_1r_2/b^2)=12.55$ the ratio is $5.32\times10^{-7}$, within 0.3 per cent of the executed $5.302\times10^{-7}$; the difference is the shortfall of the arctangent sum from $\pi$ at $b/l_1=4.7\times10^{-3}$.

**Exercise 8.** Find the relative difference of the deficits $1/c_{\rm far}-1/c$ of the candidates $c\,e^{-2z}$ and $c(1-2z)$ at depth $z$, and evaluate it at the solar surface.

*Answer.* The deficits are $(2z+2z^2+\cdots)/c$ and $(2z+4z^2+\cdots)/c$, which differ by $2z^2/c$ out of $2z/c$: the relative difference is $z$. At the solar surface it is $2.1231\times10^{-6}$.

## 3.13 Results and connections

Established in this chapter: duration as an oscillator count and the six speed roles; the hop counts of bodies and orbits and the recurrence counts of two circular states; the factorisation of the far-frame relay speed into a closure factor and a rate factor with its inverse; the spectral shift as the exponential of the depth difference; the relay-speed deficit as the series $\sum(2z)^k/k!$ with its first-order logarithmic form and closed forms for the second and third orders, reproducing the exact grazing delay; and the coefficients 2 and 4 that separate the two second-order candidates.

Chapter 13 gives the movement budget behind the circular law. Chapter 14 takes the dispersion relation. Chapter 33 uses the recurrence counts and Chapter 45 the two spectral forms. Chapters 39 and 40 take the higher-order delay and the strong-field fork.
