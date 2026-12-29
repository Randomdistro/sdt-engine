# Chapter 53 — Collapse and Singularity

*Volume VII. Edition of 18 November 2026. Companion and output: [`ch53_collapse_and_singularity.cpp`](../examples/ch53_collapse_and_singularity.cpp), [`ch53_output.txt`](../validation/ch53_output.txt).* A finite state coordinate, a finite displacement integral and bounded response are distinct closure conditions.

## 53.1 Arrest and accumulated displacement

The reference model classifies parameterised trajectories by four criteria: arrest, finite accumulated displacement, finite accumulated energy and finite accumulated traction. For $dD/dt=v(t)$ with $v(t)=1/(1+t)$, $D(t)=\ln(1+t)$; the state rate tends to zero while accumulated displacement diverges. For $v(t)=(1+t)^{-p}$, the tail displacement is finite exactly when $p>1$. Rate decay alone therefore does not imply finite displacement.

The instrument scanned 40 declared models: 25 satisfy the arrest predicate, 25 finite displacement, 24 bounded energy, 24 bounded traction and 18 all four. These are property counts over a synthetic parameter grid. The counts characterize the defined family and grid, not a physical population.

The power-law family exposes the separate exponents behind these predicates. Let $\chi\ge1$ be a monotone loading coordinate, with mobility $\mu=\chi^{-p}$, drive $F=\chi^m$, and loading rate $d\chi/dt=\chi^k$. The response speed and displacement element are

$$v=\mu F=\chi^{m-p},\qquad dD=v\,dt=\chi^{m-p-k}\,d\chi. \tag{53.1}$$

The speed tends to zero exactly when $p>m$. With $q=k+p-m$, integration gives

$$D(\chi_{\max})=\begin{cases}\dfrac{1-\chi_{\max}^{-(q-1)}}{q-1},&q\ne1,\\[4pt]\ln\chi_{\max},&q=1.\end{cases} \tag{53.2}$$

The upper-limit contribution is finite exactly when $q>1$, or $k+p-m>1$. The boundary case produces logarithmic growth; for $q<1$, the power term grows. Thus arrest and finite accumulated displacement are independent inequalities on the model exponents.

| $(m,p,k)$ | $v(10^6)\to v(10^{12})$ | $D(10^{12})$ | Speed tends to zero | Finite tail displacement |
|---|---:|---:|---|---|
| $(1,3,1)$ | $10^{-12}\to10^{-24}$ | 0.5 | yes | yes |
| $(1,1.5,1)$ | $10^{-3}\to10^{-6}$ | 1.999998 | yes | yes |
| $(1,1.2,1)$ | $0.0631\to0.00398$ | 4.980095 | yes | yes |
| $(2,2.5,0.5)$ | $10^{-3}\to10^{-6}$ | 27.631021 | yes | no |
| $(2,1,1)$ | $10^6\to10^{12}$ | $9.99999999999\times10^{11}$ | no | no |

The $(2,2.5,0.5)$ row is the boundary case $q=1$: speed decreases by six orders across the displayed range while displacement increases by $\ln(10^6)=13.8155$. The finite value at any finite cutoff does not imply finite displacement as $\chi_{\max}\to\infty$.

Energy and traction add two separate state functions. For power laws $U\sim\chi^w$ and $\tau\sim\chi^m$, boundedness as $\chi\to\infty$ requires $w\le0$ and $m\le0$, respectively. The case $(m,p,k,w)=(1,3,1,1)$ has $v\to0$ while traction and stored energy grow without limit. No implication from decreasing speed to bounded response follows without a constitutive link among these exponents.

## 53.2 Axial degeneration and coordinate limits

For rotation by angle $\alpha$ around an axis, an off-axis point at perpendicular radius $\rho$ moves through chord length

$$\Delta r=2\rho\left|\sin\frac{\alpha}{2}\right|,\qquad v_{\rm tan}=\rho\dot\varphi. \tag{53.3}$$

On the rotation axis, $\rho=0$, so the material displacement under rotation about that same axis is zero. At $\rho=0$, the azimuth $\varphi=\operatorname{atan2}(y,x)$ has no unique value, while material displacement and speed remain finite. A transverse rotation is a different map: a point at axial distance $s$ from a pivot moves by $2|s|\sin(\alpha/2)$. For $s=3$ and $\alpha=0.7$, the recorded displacement is 2.0573868. The distinction prevents an angular coordinate from being treated as a material speed.

## 53.3 Closure conditions

A compact endpoint requires a state domain, evolution law, constitutive response and integrability analysis. For a traction law $F(D)$ and rate $v(D)$, accumulated work is $W=\int F(D)\,dD$; finite trajectory length does not by itself limit $W$ if the response diverges near the endpoint.

The reference-model grid applies four independent predicates: decreasing response speed, finite late displacement, bounded stored energy and bounded traction. Each predicate is evaluated from its corresponding exponent rule and checked against finite-grid numerical classification. Across 40 combinations, 25 meet the arrest rule, 25 the finite-displacement rule, 24 the bounded-energy rule, 24 the bounded-traction rule and 18 all four. The joint count demonstrates that single-condition screening does not substitute for a conjunction of regularity conditions.

A regularity theorem for a physical compact boundary would need to establish the state-space domain and all four response properties for a coupled medium. If progression itself slows as a tick ratio $C$ tends to zero, elapsed remote duration introduces a further integral, $\Delta t=\int dz/[C(z)F_z(z)]$. For the closure $C=e^{-z}$ and $F_z=1$ it is $e^{z}-1$: finite at every finite depth and growing exponentially, so no finite depth is a remote-time barrier. That duration result constrains the progression coordinate; a stress law, energy law and continuation rule remain separate parts of the theorem.

## 53.4 Endpoint classification and truncation error

The four predicates can be stated directly as inequalities for the power-law family. Speed arrest requires $m-p<0$. Finite displacement requires $m-p-k<-1$. Bounded state energy $U\sim\chi^w$ requires $w\le0$, and bounded traction $\tau\sim\chi^m$ requires $m\le0$. The joint regularity region is the intersection

$$p>m,\qquad k+p-m>1,\qquad w\le0,\qquad m\le0. \tag{53.4}$$

Each boundary has a distinct asymptotic signature. At $p=m$, the response speed tends to a nonzero constant. At $k+p-m=1$, accumulated displacement grows logarithmically. At $w=0$ or $m=0$, the corresponding state function approaches a finite nonzero constant under the unit-amplitude normalization. Strict inequalities in the first two conditions are therefore essential, while equality remains admissible for bounded energy and traction.

The finite-domain computation has an exact tail estimate whenever $q=k+p-m>1$. From (53.2), the omitted displacement after a cutoff $\chi_{\max}$ is

$$D_\infty-D(\chi_{\max})=\int_{\chi_{\max}}^\infty\chi^{-q}\,d\chi=\frac{\chi_{\max}^{1-q}}{q-1}. \tag{53.5}$$

This expression gives both a convergence rate and a cutoff-selection rule. To attain absolute displacement tolerance $\varepsilon$, it is sufficient to choose $\chi_{\max}\ge[(q-1)\varepsilon]^{-1/(q-1)}$. The requirement becomes severe as $q\downarrow1$, reflecting the logarithmic boundary case. A grid can therefore classify the analytic predicate exactly while a finite numerical integral still carries a large tail error near the threshold; classification and approximation error are separate outputs.

Finite displacement also leaves accumulated work unconstrained unless the response is integrable against the displacement measure. Let $D$ approach a finite endpoint $D_*$ and let $F(D)=F_0[(D_*-D)/L]^{-a}$ for positive scale $F_0,L$. With $x=D_*-D$, the endpoint work contains $\int_0^{x_0}x^{-a}dx$. The integral is finite for $a<1$, logarithmic at $a=1$ and divergent for $a>1$. A trajectory may therefore have a finite limiting coordinate and finite path length while work diverges. The result follows from endpoint integrability and does not depend on the chosen time parameterization.

Rotational coordinates exhibit a different endpoint structure. In cylindrical coordinates, azimuth is undefined on the axis because every azimuth label denotes the same point when $\rho=0$. The Cartesian displacement under axial rotation is $\Delta\mathbf r=(R_\alpha-I)\mathbf r$, where $R_\alpha$ is the rotation matrix. Its norm is $2\rho|\sin(\alpha/2)|$, which tends continuously to zero with $\rho$. The coordinate chart loses uniqueness while the physical displacement map remains regular. This distinction parallels the asymptotic classification: singularity of a chosen coordinate or parameter does not by itself imply divergence of the state-space observable.

## 53.5 Input ledger

| Quantity | Provenance | Label |
|---|---|---|
| Parameter grid and rate laws | Reference-model fixtures | CONSTRUCTION |
| Integrals and predicate counts | Companion | COMPUTED |

## The next horizon

- Derive contact response near compact boundaries (K, B), couple particle routing (P), and calculate progression to the endpoint (Z).

**Implementation.** The executed instrument met all 46 registered checks. Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch53_collapse_and_singularity -Promote`.

**Exercises.** (1) Determine when $\int_0^\infty(1+t)^{-p}dt$ converges. (2) Give an example of finite displacement with unbounded accumulated work by choosing a response singular at the limiting state.

## Results and connections

Chapter 54 assembles large-scale histories while keeping the state coordinate, integrated displacement and response limits separate.
