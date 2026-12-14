# Chapter 9 — Directional Convergence

*Volume II — Pressure Response, Inertia and Propagation.*
Edition of 18 November 2026. This chapter uses none of the circulation-boundary symbols of `NOTATION_LEDGER.md`. Executable companion: `examples/ch09_directional_convergence.cpp`; output of record: `validation/ch09_output.txt` (81 checks, all met).

## 9.1 The physical question and the results

Chapter 4 gave the content a point receives, $\Phi = \kappa N\varepsilon$, and its direction-resolved form: along each ray the content arrives at a rate $\kappa\varepsilon/\ell$ per unit path length. A body in that arrival is pushed by it. Three questions fix what the push is.

1. How is the arriving content distributed over directions, and what does that distribution imply for a body at rest, for a body displaced from the centre of the domain, and for a pair of bodies?
2. What does a face or a body do to the content it receives? Arrival fixes the momentum brought to a surface; the momentum transferred depends on what the surface does with it.
3. Which of the factors that appear in the engine ($1/3$, $1/6$, $1/4$, $\pi/4$) belong to the arrival and which to the response of the body?

**Results of this chapter.**

1. At the centre of the domain the arrival is isotropic, $\phi=\Phi/4\pi$, with first moment $M_1=0$ (the first law of motion) and second moment $\Pi_{ij}=\tfrac\Phi3\delta_{ij}$ (the Ruleset's T7).
2. The normal tractions of a plane under isotropic arrival are $U/6$ (absorbing), $(1+\rho)U/6$ (diffuse, albedo $\rho$) and $U/3$ (specular, equal to $\operatorname{tr}\Pi/3$); executed to $2.6\times10^{-14}$, with a tangential part of $4.7\times10^{-18}$.
3. The stress at a displaced target has exact closed forms for every displacement (9.7). It is isotropic to relative order $s^2/15R^2$, with $\Pi_\parallel=R/4$, $\Pi_\perp=R/8$ at the edge of the domain, and the net directional content is first order.
4. A sphere in a parallel beam feels $q_b\sigma$ for an absorbing or a specular surface and $q_b\sigma(1+4\rho/9)$ for a diffuse one; the executed coefficient $4/9$ is not the flat-plate $2/3$.
5. The force that a shadow removes is $F=\tfrac\pi4\,U\,R_1^2R_2^2/r^2$ (9.10), the form of Law III: the $1/r^2$ and the coefficient $\pi/4$ follow from the geometry of the shadow and the response of the target. The projected solid angle and the unweighted cap differ by the factor $G(x)=2(1-\sqrt{1-x})/x$, which is $2$ at contact and $1+x/4+x^2/8+\cdots$ in the far field.
6. The medium's displacement cascade, one excluded volume carried through spheres of growing area, gives $t(r)=V/4\pi r^2$, and the shells reach the grain of the medium at $r_*=\sqrt{V/4\pi\ell_P}$: $2.2168\times10^{-14}$ m for the electron's exclusion volume and $9.4990\times10^{-13}$ m for the proton's.

![Impression 9.1: two solid plates in the same isotropic arrival, the specular plate receiving twice the push of the absorbing one](../figures/ch09_imp1.svg)

*Impression 9.1. Artist's impression: schematic, not to scale, not data. The same isotropic arrival on two solid plates. The arrivals reach each plate from every direction of the hemisphere above it; the plate that reverses the normal part of each arrival receives twice the push of the plate that absorbs it.*

![Figure 9.1: flowchart from the arrival of content to the force that a shadow removes](../figures/ch09_fig1.svg)

*Figure 9.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

## 9.2 Premises

Premises P1–P6 are those of Chapter 4 (Section 4.2). Two are added.

| id | premise | source |
| --- | --- | --- |
| P7 | Content in transit carries momentum along its direction of travel at the rate (energy rate)$/c_{\rm relay}$. A density $U$ of arriving content, isotropic over directions, therefore has the directional momentum flux $q = U/4\pi$ per steradian. | Law III premise |
| P8 | A body acts on the content it receives through a stated boundary response: absorb, reverse the normal component, or re-emit with a stated angular distribution. | bookkeeping cases of the geometry |

In the engine's variables $U$ is $P_{\rm conv}=\Phi/\ell^3$ (`law_I::P_conv`, `laws.hpp:288`), read as a density of arriving content. The Ruleset's $\Pi_{ij}=(P_{\rm conv}/3)\delta_{ij}$ (T7) is then the second moment of the distribution (Section 9.3), and $P_{\rm conv}/3$ is the engine's isotropic stress (`law_IV`, `laws.hpp:607`; the engine writes $P_{\rm cf}=P_{\rm conv}/3$). The vocabulary of P8 (absorb, reverse, re-emit) is the vocabulary of radiation pressure. Exclusion does not absorb movement, and spations and particles are different operators (a spation relays; a particle excludes and carries circulation). The three responses are therefore limiting bookkeeping cases that fix the coefficients of the geometry, and the operator-level statement of the same push is the subject of Section 9.9.

## 9.3 The directional distribution and its moments

By Eq. (4.3) the content received from the cone $d\Omega$ about $\hat n$ is $d\Phi = (\kappa\varepsilon/4\pi\ell)\,L(\hat n)\,d\Omega$. Define the directional content

$$\phi(\hat n) = \frac{\kappa\,\varepsilon}{4\pi\,\ell}\,L(\hat n), \qquad \Phi = \oint\phi\,d\Omega. \tag{9.1}$$

At the centre of a ball of radius $R$, $L\equiv R$ and

$$\phi(\hat n) = \frac{\Phi}{4\pi}\quad\text{for every }\hat n \tag{9.2}$$

(Complete Laws, Theorem 3, which the Ruleset and the engine do not number; Chapter 5, Table 5.4). The moments of $\phi$ are the physical content of the distribution.

$$M_0 = \oint\phi\,d\Omega = \Phi,\qquad
M_1 = \oint\phi\,\hat n\,d\Omega = \frac{\kappa\varepsilon}{\ell}\langle L\hat n\rangle,\qquad
\Pi_{ij} = \oint\phi\,n_in_j\,d\Omega. \tag{9.3}$$

$M_1$ is Eq. (4.6). For the isotropic distribution (9.2),

$$M_1 = 0,\qquad \Pi_{ij} = \frac{\Phi}{3}\,\delta_{ij}. \tag{9.4}$$

The vanishing of $M_1$ is the first law of motion in this framework (Complete Laws, Corollary 3.1): a body in isotropic arrival has no net direction pushed on it. The value of $\Pi_{ij}$ follows from $\oint n_in_j\,d\Omega=(4\pi/3)\delta_{ij}$ (instrument test V1; Chapter 5, Eq. 5.2 gives all moments). Dividing by $\ell^3$ turns $\Phi$ into $U=P_{\rm conv}$ and (9.4) into the Ruleset's T7. The Complete Laws' Corollary 3.2 writes $\Phi/(3\ell_P^3)$, which is the stress $\Pi$ of (9.4), the engine's $P_{\rm cf}$.

## 9.4 Tractions of a plane

$\Pi_{ij}$ describes the flow of momentum across an imaginary surface. An actual surface also acts on what arrives. Take isotropic arrival with $q=U/4\pi$ and a plane with outward normal $\hat m$; content arrives from the hemisphere $\hat n\cdot\hat m>0$ and travels along $-\hat n$.

*Absorbing plane.* Each direction delivers momentum rate $q\,(\hat n\cdot\hat m)\,d\Omega$ per unit area along $-\hat n$. The tangential parts cancel and

$$t_{\rm abs} = \int_{\hat n\cdot\hat m>0} q\,(\hat n\cdot\hat m)^2\,d\Omega = \frac{2\pi q}{3} = \frac{U}{6}. \tag{9.5}$$

*Specular plane.* Reversal of the normal component doubles the normal impulse:

$$t_{\rm spec} = 2\,t_{\rm abs} = \frac U3 = \frac{\operatorname{tr}\Pi}{3}. \tag{9.6}$$

*Diffusely re-emitting plane, albedo $\rho$.* The energy flux onto the plane per unit area is $c_{\rm relay}\int q\,\mu\,d\Omega = c_{\rm relay}U/4$, where $\mu=\hat n\cdot\hat m$. Re-emission with the cosine distribution of a diffuse surface returns recoil $2/3$ of the emitted momentum rate along the normal. Hence $t = U/6 + (2/3)\rho\,(U/4) = (1+\rho)\,U/6$, which equals (9.5) at $\rho=0$ and (9.6) at $\rho=1$.

*Proposition 9.1.* For the same isotropic arrival, the normal traction on a plane is $U/6$, $(1+\rho)U/6$ or $U/3$ according to the response (absorbing, diffuse with albedo $\rho$, specular). The engine's isotropic stress $P_{\rm conv}/3$ is the specular value and the trace share of the transport tensor; the traction on an absorbing face is half of it. With $q=U/4\pi$ stated, (9.5) and (9.6) are the same calculation with different responses.

Executed values (tests T1, T2): $t_{\rm abs}/U = 0.166666666667$ and $t_{\rm spec}/U = 0.333333333333$, each within $2.6\times10^{-14}$ of the exact fraction, the specular value equal to $\operatorname{tr}\Pi/3$ to $3.5\times10^{-15}$; the tangential part of the absorbing traction was $4.7\times10^{-18}$.

## 9.5 The displaced observer and the limit of isotropy

For the target displaced a distance $s$ from the centre of a ball of radius $R$ (common-ball premise, Section 4.6), $L(\theta)$ is Eq. (4.12) and $M_1$ is Eq. (4.13). The second moment becomes directionally split rather than proportional to $\delta_{ij}$. By symmetry it has the form $\Pi_{ij}=\Pi_\parallel\hat s_i\hat s_j+\Pi_\perp(\delta_{ij}-\hat s_i\hat s_j)$, with $\Pi_\parallel=(\kappa\varepsilon/\ell)\langle L\mu^2\rangle$ and $\Pi_\perp=(\kappa\varepsilon/\ell)\langle L(1-\mu^2)/2\rangle$, $\mu=\cos\theta$. The term of $L$ that is odd in $\mu$ gives nothing to either, and with $A=R^2-s^2$

$$\Pi_\parallel=\frac{\kappa\varepsilon}{\ell}\!\int_0^1\!\mu^2\sqrt{A+s^2\mu^2}\,d\mu,\qquad
\Pi_\perp=\frac{\kappa\varepsilon}{\ell}\,\tfrac12\!\int_0^1\!(1-\mu^2)\sqrt{A+s^2\mu^2}\,d\mu .$$

The integrals are elementary. With $\epsilon=s/R$, and using $\operatorname{asinh}(\epsilon/\sqrt{1-\epsilon^2})=\operatorname{atanh}\epsilon$ as in Chapter 4,

$$\Pi_\parallel=\frac{\kappa\varepsilon R}{\ell}\left[\frac{1+\epsilon^2}{8\epsilon^2}-\frac{(1-\epsilon^2)^2}{8\epsilon^3}\operatorname{atanh}\epsilon\right]
=\frac{\kappa\varepsilon}{\ell}\left[\frac R3-\frac{s^2}{15R}-\frac{s^4}{105R^3}-\cdots\right],\qquad
\Pi_\perp=\tfrac12\big(\Phi(s)-\Pi_\parallel\big)
=\frac{\kappa\varepsilon}{\ell}\left[\frac R3-\frac{2s^2}{15R}-\frac{s^4}{35R^3}-\cdots\right], \tag{9.7}$$

where $\Phi(s)=\operatorname{tr}\Pi=\Pi_\parallel+2\Pi_\perp=(\kappa\varepsilon R/\ell)\big[\tfrac12+\tfrac{1-\epsilon^2}{2\epsilon}\operatorname{atanh}\epsilon\big]$ is the scalar content of Chapter 4, Eq. (4.14). The anisotropy follows in the leading order as

$$\Pi_\parallel-\Pi_\perp = \frac{\kappa\varepsilon}{\ell}\,\frac{s^2}{15R}\left[1+\frac27\frac{s^2}{R^2}+O\!\left(\frac{s^4}{R^4}\right)\right],\qquad
\frac{\Pi_\parallel-\Pi_\perp}{\Phi} = \frac{s^2}{15R^2}\quad(s\ll R). \tag{9.8}$$

At the edge of the domain, $\epsilon\to1$, the logarithmic term vanishes and $\Pi_\parallel\to\kappa\varepsilon R/4\ell$, $\Pi_\perp\to\kappa\varepsilon R/8\ell$, $\Phi\to\kappa\varepsilon R/2\ell$, with $(\Pi_\parallel-\Pi_\perp)/\Phi\to\tfrac14$.

*Proposition 9.2.* Under the common-ball premise, the stress seen by a displaced target is isotropic to relative order $s^2/15R^2$, with the stress larger along the displacement; the net directional content (4.13) is first order, $s/3R$ relative to $\Phi$. The first-order term is the only one that exerts a net force on a small body; the second-order anisotropy is a shear that appears across an extended one.

*Executed values (tests T3, E1).* The exact $L(\theta)$ was integrated by Gauss–Legendre quadrature in $\mu$ to $10^{-15}$. The trace equals the closed form of $\Phi(s)$ to $8\times10^{-16}$ relative, and the closed forms (9.7) equal the quadrature of $\Pi_\parallel$ and $\Pi_\perp$ to $7\times10^{-16}$ at $s/R=0.1,0.5,0.9$; at $s=1-10^{-12}$ they return $0.25000000000$, $0.12500000007$ and $0.5000000001$ for $\Pi_\parallel$, $\Pi_\perp$ and $\Phi$ (in units $\kappa\varepsilon R/\ell$). The scaled anisotropy $(\Pi_\parallel-\Pi_\perp)R/s^2$ is:

| $s/R$ | executed | $1/15$ | relative difference | $\tfrac27(s/R)^2$ correction |
| --- | --- | --- | --- | --- |
| 0.01 | 0.066668572 | 0.066666667 | $2.9\times10^{-5}$ | $2.9\times10^{-5}$ |
| 0.05 | 0.066714345 | 0.066666667 | $7.2\times10^{-4}$ | $7.1\times10^{-4}$ |
| 0.10 | 0.066858101 | 0.066666667 | $2.9\times10^{-3}$ | $2.9\times10^{-3}$ |

and the exact anisotropy ratio at larger displacement:

| $s/R$ | $\Pi_\parallel$ | $\Pi_\perp$ | $\Phi$ | $(\Pi_\parallel-\Pi_\perp)/\Phi$ | $s^2/15R^2$ |
| --- | --- | --- | --- | --- | --- |
| 0.1 | 0.332665711 | 0.331997130 | 0.996659971 | 0.000671 | 0.000667 |
| 0.5 | 0.316015294 | 0.297982157 | 0.911979608 | 0.019774 | 0.016667 |
| 0.9 | 0.270207969 | 0.192596488 | 0.655400946 | 0.118418 | 0.054000 |

Table 9.1. Stress at a displaced target in units $\kappa\varepsilon R/\ell$ (executed, E1). The $(2/7)(s/R)^2$ correction of (9.8) is the next term of the same expansion; at $s/R=0.10$ it predicts $0.0668571$ against the executed $0.0668581$.

![Figure 9.2: anisotropy of the stress at a displaced target against the displacement, exact and leading term](../figures/ch09_fig2.svg)

*Figure 9.2. The anisotropy $(\Pi_\parallel-\Pi_\perp)/\Phi$ of the stress at a target displaced by $s$ from the centre of the domain, from the closed forms (9.7) (97 points, $s/R=0.02,\dots,0.98$), with the leading term $s^2/15R^2$. The marked values are those of Table 9.1; the exact curve rises to $\tfrac14$ at the edge of the domain, where the leading term has reached only $1/15$.*

*Scale.* With $R=R_{\rm CMB}=9.527\times10^{26}$ m (`measured::R_CMB`) and $s=1$ AU $=1.496\times10^{11}$ m, $s^2/15R^2\approx1.6\times10^{-33}$. At that displacement the shear is negligible beside the first-order term, which carries the whole effect.

## 9.6 A sphere in a beam

The Law III derivation applies the pressure deficit to the cross-section $\sigma_2=\pi R_2^2$ of body 2. This is exact for a sphere whose response is absorbing or specular, and depends on the response otherwise.

Take a sphere of radius $a$ in a parallel beam of momentum flux $q_b$ (per unit area normal to the beam), travelling along $-\hat z$. A surface element with outward normal $\hat m$ and $\mu=\hat m\cdot\hat z>0$ is lit; it presents the area $\mu\,dA$ to the beam.

* Absorbing: $dF=q_b\,\mu\,dA$ along $-\hat z$. With $dA=a^2d\mu\,d\phi$, $F=q_b\pi a^2=q_b\sigma$.
* Specular: $d\vec F=-2q_b\mu^2\hat m\,dA$. The $z$-component integrates to $q_b\sigma$ (the factor $2\mu^3$ integrates to the same $\pi a^2$ as the absorbing $\mu$) and the transverse components cancel.
* Diffuse re-emission, albedo $\rho$: add the recoil $-(2/3)\rho\,q_b\mu\,\hat m\,dA$, whose $z$-component integrates to $(4/9)\rho\,q_b\sigma$.

*Proposition 9.3.* A sphere's total force from a parallel beam is $q_b\sigma$ for an absorbing or a specular surface, and $q_b\sigma\,(1+4\rho/9)$ for a diffuse surface of albedo $\rho$. The flat-plate coefficient $2\rho/3$ is replaced by $4\rho/9$ for the sphere.

![Figure 9.3: a sphere in a parallel beam, with the lit hemisphere and a surface element of normal m](../figures/ch09_fig3.svg)

*Figure 9.3. Diagram of the sphere in a beam. The beam of momentum flux $q_b$ lights the hemisphere $\mu=\hat m\cdot\hat z>0$; an element with outward normal $\hat m$ presents the area $\mu\,dA$ to the beam. The forces on an absorbing, a specular and a diffusely re-emitting sphere are those of Proposition 9.3.*

Executed (test T4): absorbing $1.000000000000$, specular $1.000000000000$ with transverse part $1.8\times10^{-17}$, and the diffuse sphere at $\rho=0.25,\,0.5,\,1$: $1.1111111111$, $1.2222222222$, $1.4444444444$; each within $1.1\times10^{-14}$ of $1+4\rho/9$. The recoil coefficient per unit albedo was $0.444444444444$.

![Figure 9.4: plate and sphere responses against the albedo, relative to the absorbing surface](../figures/ch09_fig4.svg)

*Figure 9.4. The normal traction of a plate, $1+\rho$ in units of the absorbing value, and the force on a sphere, $1+4\rho/9$ in units of the absorbing value, against the albedo $\rho$ of a diffusely re-emitting surface (21 points). At $\rho=1$ the plate reaches the specular value $2$ and the sphere $1.444444$, the executed value of test T4.*

| response | plate normal traction (units of $U$) | sphere force (units of $q_b\sigma$) |
|---|---|---|
| absorbing | $1/6=0.166667$ | $1$ |
| diffuse, $\rho=0.25$ | $0.208333$ | $1.111111$ |
| diffuse, $\rho=0.5$ | $0.250000$ | $1.222222$ |
| diffuse, $\rho=1$ | $0.333333$ | $1.444444$ |
| specular | $1/3=0.333333$ | $1$, transverse part $1.8\times10^{-17}$ |

Table 9.2. Comparison of the response of a plate and of a sphere to the same arrival (executed, tests T1, T2 and T4). The specular plate carries twice the absorbing traction, while the specular sphere carries the same force as the absorbing sphere.

## 9.7 The force that a shadow removes

A body 1 of radius $R_1$ at distance $r$ takes out of the arriving distribution the cap of directions it subtends, half-angle $\alpha$ with $\sin\alpha=R_1/r$. Body 2 is an absorbing or specular sphere, so by Proposition 9.3 each direction $\hat n$ that reaches it contributes the force $\sigma_2\,q\,d\Omega$ along $-\hat n$, whatever the direction. Isotropic arrival gives zero in total; removing the cap leaves the removed part with the sign reversed. Along the axis,

$$F = \sigma_2\,q\int_{\rm cap}\mu\,d\Omega
= \sigma_2\,q\;2\pi\!\int_{\cos\alpha}^{1}\!\mu\,d\mu
= \sigma_2\,q\;\pi\sin^2\alpha
= \sigma_2\,q\,\frac{\pi R_1^2}{r^2}. \tag{9.9}$$

The weight $\mu$ is the projection of each removed direction on the axis. With $q=U/4\pi$ and $\sigma_2=\pi R_2^2$,

$$\boxed{\;F = \frac{\pi}{4}\,U\,\frac{R_1^2R_2^2}{r^2}.\;} \tag{9.10}$$

This is the Law III form with $U$ for the pressure coefficient. The $1/r^2$ and the coefficient $\pi/4$ come from the geometry of the shadow and the response of the target, and (9.9) is exact for every $r\ge R_1$ when the target is of negligible size. For a finite spherical target the partial coverage of its cross-section enters, and Chapter 10 shows that the total, (9.10), is exact for every $r\ge R_1+R_2$.

The projected solid angle $\Omega_{\rm proj}=\pi R_1^2/r^2$ is not the unweighted cap $\Omega_{\rm cap}=2\pi(1-\sqrt{1-R_1^2/r^2})$. Their ratio is $G(x)=2(1-\sqrt{1-x})/x$, $x=(R_1/r)^2$, with the series $G=1+\tfrac x4+\tfrac{x^2}8+\tfrac{5x^3}{64}+\cdots$ (Chapter 2, Eq. 2.6):

| $r/R_1$ | $\Omega_{\rm cap}/\Omega_{\rm proj}$ |
| --- | --- |
| 1 | 2.000000000 |
| 1.5 | 1.145898034 |
| 2 | 1.071796770 |
| 5 | 1.010205144 |
| 10 | 1.002512579 |
| 100 | 1.000025001 |

They agree in the far field and differ at contact by a factor 2. The force of a single removed direction is $\sigma_2 q$ along the line of the beam; only the axial part survives the sum, so the projected form (9.9) is the force of a removed cap on an absorbing or a specular sphere. The unweighted cap is a different quantity, the engine's near-contact saturation form (the E105 form, `solid_angle_cap`, `laws.hpp:578`), and the distinction matters for $r/R_1\lesssim2$.

Executed (tests T5, T6, E3): for $r/R_1=1,\,1.5,\,2,\,5,\,10,\,100$, $\int_{\rm cap}\mu\,d\Omega$ and $\Omega_{\rm cap}$ by quadrature agree with $\pi R_1^2/r^2$ and $2\pi(1-\sqrt{1-R_1^2/r^2})$ to $2.3\times10^{-13}$ relative or better, and `law_III::solid_angle_occluded`, `solid_angle_cap`, `cap_over_projected` (`laws.hpp:567, 578, 587`) and `F_occlusion` (`laws.hpp:535`) equal the closed forms to $2.2\times10^{-16}$ or better; the engine's $G$ at $r/R_1=10$ equals the four-term series to $5.5\times10^{-10}$, the size of the next term $7x^4/128$.

## 9.8 The medium and the displacement cascade

The bookkeeping of this chapter (content that arrives, a surface that returns it) is the integral account of the behaviour of a medium, and the medium is not a void crossed by corpuscles. It is an inviscid, non-solid, superfluid, crystalline-like arrangement at high pressure, of point granularity and volumetric consistency. A persistent form is a dislocating presence in it. The spations about the presence shrink slightly and rise in hardness along a gradient that is radial and omnidirectional; the arrival, the shadow and the responses of Sections 9.4 to 9.7 are the integral bookkeeping of that gradient. A body in steady motion through an inviscid superfluid meets no drag below the medium's limiting speed, which is the relay speed $c$ of the movement budget (Chapter 13), and nothing strikes it.

**The cascade.** Let a presence exclude the volume $V$ (for a sphere, radius $R$ with $V=\tfrac43\pi R^3$). The spations that surrounded that volume are displaced by it, and they displace the next, and so on outward: displacement breeds displacement. Each successive shell holds the same volume $V$. The shell $k$ lies between the radii $R(k+1)^{1/3}$ and $R(k+2)^{1/3}$, and the shell whose inner radius is $r$ has thickness

$$t(r)=\frac{V}{4\pi r^2}\qquad(r\gg R), \tag{9.11}$$

which is the outward displacement of the medium at $r$; at the excluding surface $t(R)=R/3$, and the first shell has the exact thickness $(2^{1/3}-1)R=0.2599\,R$. The inverse square is the statement that one volume is carried through spheres of growing area. The shells thin until one is a single spation thick, at

$$r_*=\sqrt{\frac{V}{4\pi\,\ell_P}}, \tag{9.12}$$

beyond which each further shell is less than one spation: the displacement continues, below the grain of the medium. The number of shells to $r_*$ is $(r_*/R)^3$.

| presence | $V=V_{\rm disp}$ (m³) | $R_{\rm excl}$ (m) | $t(R_{\rm excl})=R_{\rm excl}/3$ (m) | $r_*$ (m) | shells to $r_*$ |
| --- | --- | --- | --- | --- | --- |
| electron | $9.980898\times10^{-62}$ | $2.877577\times10^{-21}$ | $9.5919\times10^{-22}$ | $2.2168\times10^{-14}$ | $4.572\times10^{20}$ |
| proton | $1.832645\times10^{-58}$ | $3.523681\times10^{-20}$ | $1.1746\times10^{-20}$ | $9.4990\times10^{-13}$ | $1.959\times10^{22}$ |

Table 9.3. The displacement cascade for the two exclusion volumes of Chapter 1 (COMPUTED from the Law IV volumes, which carry $m_e$, $m_p$, the stored $\ell_P$ and $R_{\rm CMB}$; executed, E2). The shell volumes of $k=0\ldots5$ equal $V$ to $2.9\times10^{-15}$, $t(R_{\rm excl})=V/4\pi R_{\rm excl}^2$ equals $R_{\rm excl}/3$ to $2.6\times10^{-16}$, and the ratio $r_{*,p}/r_{*,e}=\sqrt{m_p/m_e}=42.850352$ follows from (9.12) to the last digit.

*Relation to the shadow bookkeeping.* Equation (9.11) and the shadow result (9.10) carry the same $1/r^2$ for one geometric reason, a conserved quantity crossing spheres of area $4\pi r^2$: the displaced volume in the first, the removed solid angle in the second. The map from the displacement $t(r)$ to the push on a second presence, with its coefficient, is the content of Section 9.9.

## 9.9 Emitting boundaries and the operator-level account

A body in the medium is not an inert absorber. Net traction is the momentum of the arriving content minus the momentum carried away by what the body returns, plus any momentum released from stored deformation. Proposition 9.3 gives the first example of the dependence: the same incident beam produces $q_b\sigma$ or $q_b\sigma(1+4\rho/9)$ depending on how the surface returns it. An outgoing distribution that is isotropic in the body's rest state returns no net momentum, so the absorbing value stands. A rotating, occluding or anisotropically processing body can have a net outgoing momentum, and then the force on it differs from (9.10) by that amount. Chapter 10 treats the geometry of occlusion in more detail; Chapter 12 takes up the stored deformation.

## 9.10 Input ledger

The quantities in Sections 9.4–9.7 are geometric: the executed values depend on no measured input. The scale estimate in Section 9.5 uses `measured::R_CMB` and the IAU astronomical unit.

| quantity | role | label |
| --- | --- | --- |
| (9.2)–(9.10), Propositions 9.1–9.3 | moments, tractions, sphere force, shadow force | DERIVED (exact) given P7 and P8 |
| Table 9.1, the series of $G$ | stress at a displaced target, cap ratio | DERIVED (exact); COMPUTED (quadrature) |
| Table 9.3, (9.11), (9.12) | displacement cascade | COMPUTED from the Law IV volumes, carrying $m_e$, $m_p$, the stored $\ell_P$ (CALIBRATED(1) as a stored number) and $R_{\rm CMB}$ |
| $U=P_{\rm conv}$ | coefficient of the arrival | COMPUTED, carrying $T_{\rm CMB}$, $R_{\rm CMB}$ and the stored $\ell_P$ |

## 9.11 The next horizon

* **Momentum carried by the content (P7, task K).** Derive from the relay premises that content in transit carries momentum (energy)$/c_{\rm relay}$ with the isotropic flux $q=U/4\pi$, and identify $P_{\rm conv}$ with the density $U$.
* **The response of a persistent form (P8, tasks K and P).** Derive from the structure of a persistent form its effective response, so that the coefficient $\pi/4$ of (9.10) is the same across the Coulomb, gravity and nuclear forces, and give the operator-level statement of the push (the relay operator of a spation against the exclusion and circulation of a particle) with no absorption. The coefficients $U/6$, $U/3$ and $\pi/4$ are the targets that such an account reproduces.
* **From displacement to push.** Derive the law that takes the displacement $t(r)$ of (9.11), with the accompanying shrink and hardening of the spations, to the push on a second presence; (9.10) is the coefficient it must give.
* **The traction factor of the engaged volume (Chapter 12).** Decide between $P_{\rm conv}/3$, the specular value (9.6) that the resistance law uses, and $P_{\rm conv}/6$ or an intermediate $(1+\rho)/6$ for the boundary of the engaged volume. The Ruleset's T7 states $\tau=1/3$ as the normal projection of the isotropic tensor, which is (9.4) and (9.6).
* **The domain structure.** Whether any anisotropy exists in Section 9.5 rests on the common-ball premise (Chapter 4, Section 4.10).

## 9.12 Implementation and verification

Build and run:

```
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch09_directional_convergence -Promote
```

The instrument uses Gauss–Legendre quadrature in $\cos\theta$ and a trapezoid rule in $\phi$; no vector type is used. It carries V1–V3 (instrument validation on known integrals), T1–T6 (the plane tractions, the displaced observer, the sphere in a beam, the shadow cap, the engine's agreement) and E1–E3 (the exact stress, the displacement cascade, the cap series). All 81 checks are met (`validation/ch09_output.txt`). T6 shows that the chapter and the engine state the same expressions; it does not test the magnitude of $P_{\rm eff}$, which is Chapter 11's.

## 9.13 Exercises and answers

**Exercise 1.** Show that the traction of an absorbing plane under isotropic arrival is $U/6$.

*Answer.* $t=\int_{\mu>0}q\,\mu^2\,d\Omega = q\cdot2\pi\int_0^1\mu^2d\mu = 2\pi q/3$. With $q=U/4\pi$, $t=U/6$.

**Exercise 2.** A plane has albedo $\rho$ and re-emits diffusely. Find the normal traction.

*Answer.* The absorbed momentum rate is $U/6$. The absorbed energy flux over $c_{\rm relay}$ is $U/4$; the re-emitted part is $\rho U/4$, and the diffuse recoil carries $2/3$ of it: $\rho U/6$. Total $(1+\rho)U/6$.

**Exercise 3.** Show that $\Pi_{ij}$ of an isotropic distribution has trace $\Phi$.

*Answer.* $\operatorname{tr}\Pi=\oint\phi\,\hat n\cdot\hat n\,d\Omega=\oint\phi\,d\Omega=\Phi$, and isotropy makes $\Pi_{ij}=A\delta_{ij}$, so $3A=\Phi$.

**Exercise 4.** Expand $L(\theta)$ to second order in $s/R$ and derive the leading terms of (9.7).

*Answer.* $L\approx R - s\mu - s^2(1-\mu^2)/2R$. The $-s\mu$ term is odd in $\mu$ and gives zero against $\mu^2$ and $1-\mu^2$. With $\kappa\varepsilon/\ell=1$ and $\phi=L/4\pi$, the remaining integrals are $\int(1-\mu^2)\mu^2d\mu=4/15$ (parallel) and $\tfrac12\int(1-\mu^2)^2d\mu=8/15$ (perpendicular), giving the corrections $-s^2/15R$ and $-2s^2/15R$ added to $R/3$.

**Exercise 5.** Find the force on a sphere of radius $R_2$ from a cap of directions of half-angle $\alpha$ when the response is absorbing.

*Answer.* $F=\sigma_2q\,\pi\sin^2\alpha$ by (9.9). For $\alpha=\pi/2$ (the half-space), $F=\sigma_2q\pi=\sigma_2U/4$.

**Exercise 6.** At what $r/R_1$ does the unweighted cap exceed the projected by 1 %?

*Answer.* $G=1+x/4+\dots=1.01$ gives $x\approx0.04$, so $r/R_1\approx5.0$. The executed value of $G$ at $r/R_1=5$ is $1.010205$.

**Exercise 7.** Obtain the edge values of $\Pi_\parallel$, $\Pi_\perp$ and $\Phi$ from (9.7).

*Answer.* As $\epsilon\to1$, $(1-\epsilon^2)^2\operatorname{atanh}\epsilon\to0$ and $\Pi_\parallel\to(1+1)/8=\tfrac14$ in units $\kappa\varepsilon R/\ell$. $\Phi\to\tfrac12$ because $(1-\epsilon^2)\operatorname{atanh}\epsilon\to0$, so $\Pi_\perp=\tfrac12(\tfrac12-\tfrac14)=\tfrac18$ and $(\Pi_\parallel-\Pi_\perp)/\Phi=\tfrac{1/8}{1/2}=\tfrac14$.

**Exercise 8.** Show that the shells $r_k=R(k+1)^{1/3}$ each hold the volume $V=\tfrac43\pi R^3$ and find the number of shells to $r_*$ for the electron.

*Answer.* $\tfrac{4\pi}3(r_{k+1}^3-r_k^3)=\tfrac{4\pi}3R^3\big[(k+2)-(k+1)\big]=V$. The number of shells to $r_*$ is $(r_*/R)^3=(2.2168\times10^{-14}/2.877577\times10^{-21})^3=(7.704\times10^6)^3=4.57\times10^{20}$.

## 9.14 Results and connections

Established in this chapter, from P1–P8: the isotropy of the arrival at the centre and the moments (9.2)–(9.4); the tractions of the absorbing, diffuse and specular plane ($U/6$, $(1+\rho)U/6$, $U/3$); the exact stress at a displaced target and its anisotropy $s^2/15R^2$, with the edge values $\tfrac14$, $\tfrac18$ and $\tfrac12$; the force on a sphere in a beam for three responses; the force of a removed cap, $(\pi/4)\,U\,R_1^2R_2^2/r^2$, exact for $r\ge R_1$ with an absorbing or specular target of negligible size and (Chapter 10) for every $r\ge R_1+R_2$ with a finite spherical target; and the displacement cascade of the exclusion volumes with its thinning radius $r_*$. The quadratures reproduce these to $10^{-12}$ or better. The magnitude of the coefficient $U$ is $P_{\rm conv}$ here; the engine's force law uses the atomic $P_{\rm eff}$, a separate quantity taken up in Chapter 11.

Chapter 10 takes the shadow geometry (overlaps, finite-body corrections); Chapter 11 sets (9.10) against the engine's Law III with $P_{\rm eff}$ and the transfer function; Chapter 12 resolves the traction factor for the engaged volume.
