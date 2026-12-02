# Chapter 35 — Retarded Many-Body Occlusion

*Volume V — Bodies, Fields and Propagation.* Edition of 18 November 2026. $R$ is body radius, $\rho=R/3$, $\beta=v_s/c$, and $t_r$ is retarded time. The seven-circle arrangement is the engine’s declared numerical boundary model. Executable companion: [`examples/ch35_retarded_many_body_occlusion.cpp`](../examples/ch35_retarded_many_body_occlusion.cpp). Output: [`validation/ch35_output.txt`](../validation/ch35_output.txt), 33 checks.

## 35.1 Seven-channel geometry

The face-on disc of radius $R$ is represented by a central circle and six ring circles, each of radius $\rho=R/3$. Ring centres lie at $2R/3=2\rho$ from the centre. Neighbouring ring centres are separated by $2\rho$; the outer extent is $R$. The seven circles occupy $7/9$ of the disc area.

Area bookkeeping assigns central weight $w_0=1/9$. The uncovered $2/9$ is shared across the six outer channels, giving

$$w_1=\frac19+\frac{2/9}{6}=\frac4{27},\qquad w_0+6w_1=1. \tag{35.1}$$

The second moment of the seven channel centres alone is $0.197531R^2$; including the finite radius of each channel gives $0.2253R^2$. The uniform-disc value is $R^2/4=0.25R^2$, so the like-for-like comparison is between 0.2253 and 0.25. Each channel’s disc response uses six Gauss–Legendre radial nodes and sixteen azimuth nodes; the checks recover $\sum w=2$, $\sum wx^2=2/3$ and $\sum wx^{10}=2/11$.

## 35.2 Solid-angle and occultation response

The exact axial solid angle of a disc is

$$\Omega(d)=2\pi\left(1-\frac{d}{\sqrt{d^2+R^2}}\right). \tag{35.2}$$

The companion compares the engine quadrature against this value. Relative errors at $d/R=100,10,3,1,0.5,0.2,0.1$ are $7.72\times10^{-13}$, $4.22\times10^{-15}$, $1.91\times10^{-12}$, $6.31\times10^{-8}$, $1.16\times10^{-5}$, $9.06\times10^{-4}$ and $1.52\times10^{-2}$. At $d=2R$, off-axis reference-grid comparisons have relative differences $-3.86\times10^{-7}$ for offset $0.5R$ and $-9.07\times10^{-8}$ for $1.5R$.

For a half-plane edge at coordinate $t$ crossing a unit target disc, the exact covered fraction is

$$F(t)=\begin{cases}1,&t\le-1,\\[2pt](\arccos t-t\sqrt{1-t^2})/\pi,&|t|<1,\\[2pt]0,&t\ge1.\end{cases}\quad F'(t)=-\frac{2\sqrt{1-t^2}}{\pi}. \tag{35.3}$$

Across 4001 edge positions, the weighted seven-circle fractions are monotone, have exact endpoint values and maximum absolute error 0.0207. A Boolean centre-visibility model has maximum error 0.2033. The derivative peaks in magnitude at $2/\pi\approx0.637$ per body radius, converting an edge-position error $\delta$ into at most about $0.64\delta$ fractional-area error near the centre.

For overlapping blockers, pairwise deficit addition must account for shared blocked routes: two coincident blockers remove a fraction $F$, not $2F$. A deterministic channel summation order supports repeatable evaluation. Law-IV and Law-V response acts after geometric integration; at $v=0.6c$, $\gamma=1.25$, giving parallel factor $\gamma^{-3}=0.512$ and transverse factor $\gamma^{-1}=0.8$.

## 35.3 Retarded-time solve

For target event $t$ and source history $x_s$, retardation solves

$$t_r=t-\frac{|x_{\rm target}(t)-x_s(t_r)|}{c}. \tag{35.4}$$

For uniform line-of-centres motion without a target crossing, the iteration is $\tau_{n+1}=t-D+\beta\tau_n$, with error ratio $\beta$. Thus

$$N=\left\lceil\frac{\ln(\mathrm{tol}/e_0)}{\ln\beta}\right\rceil. \tag{35.5}$$

For $t=5$, $D=10$ and initial iterate $\tau_0=t-D$, the initial error is $e_0=5\beta/(1-\beta)$. At tolerance $10^{-9}$, values $\beta=0.01,0.1,0.5,0.9,0.99$ give $e_0=0.0505051,0.555556,5,45,495$ and require 4, 9, 33, 233 and 2680 iterations. The near-unit-$\beta$ cost grows approximately as $1/(1-\beta)$. Finite precision also imposes an error floor scaled by $\epsilon|t_r|/(1-\beta)$, so a numerical contract needs a tolerance above that floor, an iteration cap and a convergence diagnostic. Target crossings change the absolute-value branch and require a separate piecewise equation.

## 35.4 Input ledger and model contract

State: channel positions and weights, source histories and target event. Geometry: seven-circle boundary model. Integration: fixed polar quadrature. Retardation: fixed-point iteration with explicit tolerance and maximum count. Ledger: area weights, quadrature convergence error by distance, edge fraction and retarded-time discrepancy. Scope: the reader’s geometric and timing calculations; spherical-coordinate solver contracts and channel-phase effects under shielding require separate execution.

| Quantity | Provenance |
|---|---|
| Seven-circle layout and weights | CONSTRUCTION: declared engine boundary model; exact geometry relations |
| Disc and edge reference values | DERIVED: analytic forms (35.2)–(35.3) |
| Quadrature errors, occlusion errors, iteration counts | COMPUTED by Showcase companion |
| Motion and edge fixtures | CONSTRUCTION: SYNTHETIC |
| $\gamma$ factors | DERIVED from Law V at $0.6c$ |

## 35.5 The next horizon

- **K:** derive the finite-body channel geometry from the contact response; remove the area-allocation convention.
- **K:** refine near-contact and occultation-edge quadrature against force-level references; reduce geometric force error.
- **P:** include history interpolation and moving blockers in a retarded many-body solve; extend beyond uniform-motion contraction.
- **K:** execute the spherical-coordinate implementation with phase rotations and shielding; quantify phase dependence.

## 35.6 Implementation and verification

Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch35_retarded_many_body_occlusion -Promote`. The executed instrument met all 33 registered checks. Generated geometric and edge fixtures print `[SYNTHETIC]`.

## 35.7 Exercises with answers

1. **Why does each outer weight equal $4/27$?** Its circle contributes $1/9$ and receives one sixth of the uncovered $2/9$.
2. **What is the edge-fraction derivative at $t=0$?** $-2/\pi$.
3. **How many iterations at $\beta=0.5$?** With $e_0=5$ and tolerance $10^{-9}$, 33 iterations.
4. **What changes when a blocker crosses the target?** The absolute-distance equation changes branch.
5. **Why does a small time discrepancy alone fail to bound force error?** Edge-position sensitivity converts timing error into channel occultation error, with geometry-dependent gradients.

## 35.8 Results and connections

The chapter separates channel geometry, quadrature, edge response and retardation cost. Chapters 36–40 carry those source and propagation mechanisms into solar-system tests, stellar structure and compact-object boundaries.
