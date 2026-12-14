# Chapter 60 — Quadrature, Retardation and Convergence

*Volume VIII. Edition of 18 November 2026. Companion and output: [`ch60_quadrature_retardation_convergence.cpp`](../examples/ch60_quadrature_retardation_convergence.cpp), [`ch60_output.txt`](../validation/ch60_output.txt).* Smooth kernels and visibility boundaries require separate error accounting.

## 60.1 Resolution and boundary sensitivity

The smooth integrand at $(6,16)$ has relative error $4.182\times10^{-10}$. A discontinuous shadow integrand has absolute error 0.04941 at $(6,16)$ and 0.01154 at $(6,256)$; increasing angular and radial resolution changes error differently. In the fixed-point fixture, increasing the iteration count from 4 to 8 adds four iterations. For $v=0.5$, the time error contracts geometrically by $v^4=1/16$; the measured smooth-force and visibility ratios, 17.532 and 16.370, are consistent with that contraction plus response and sampling effects. These ratios do not establish fourth-order quadrature convergence.

The reference model partitions the integral into smooth and shadowed regions, records quadrature resolution, and tracks classification changes at visibility boundaries. A single formal order cannot describe a discontinuous integrand; convergence is measured separately in each region and observable.

For a smooth rule with asymptotic error $E(h)=Q(h)-I\simeq Ch^p$, three resolutions estimate order by

$$\hat p=\log_2\left|\frac{Q(h)-Q(h/2)}{Q(h/2)-Q(h/4)}\right|. \tag{60.1}$$

Composite Simpson integration of $e^x$ on $[0,1]$ gives $\hat p=3.99789$; the composite trapezoid rule gives 1.99965. At extreme refinement, successive differences can fall to rounding scale: Simpson at $n=2^{14},2^{15},2^{16}$ returns $-0.939$, where the ratio estimates floating-point noise rather than the truncation order. For a step integrand, trapezoid estimates remain 1.0000 over eight tested triples because the integrated error is proportional to cell width. The edge reduces convergence to first order, but the order estimate remains stable for this aligned family.

## 60.2 Independent quadrature controls

The unit-disc reference integral for the shadow region $x<0.3$ has exact area $I=\pi-[\cos^{-1}(0.3)-0.3\sqrt{0.91}]=2.161670741$. Radial Gauss nodes and azimuth midpoints are independent controls. The error table shows each control's contribution:

| Radial nodes $n_r$ | Azimuth nodes $n_\varphi$ | Absolute shadow-integral error |
|---:|---:|---:|
| 6 | 16 | $4.941\times10^{-2}$ |
| 6 | 256 | $1.154\times10^{-2}$ |
| 96 | 16 | $4.589\times10^{-4}$ |
| 96 | 256 | $2.259\times10^{-4}$ |

At $n_r=6$, increasing azimuth resolution leaves an error floor near $1.2\times10^{-2}$ from the radial rule. At $n_\varphi=16$, increasing radial resolution leaves an error of $4.589\times10^{-4}$ from angular discretization. Refining both gives $2.259\times10^{-4}$. A plateau after one-axis refinement therefore measures the other axis's contribution; a two-dimensional refinement can still retain an edge-location discrepancy.

For the smooth axisymmetric integrand $e^{-r^2}$, rotating the azimuth grid does not change the integral because each ring samples a constant function of azimuth. The shadow boundary breaks that symmetry. Shifting the grid origin by fractions of one azimuth cell gives a spread of $9.187\times10^{-2}$ at 16 azimuth nodes and $1.639\times10^{-2}$ at 64 nodes, a reduction by 5.6. Phase-origin sensitivity is thus a diagnostic of angular sampling at discontinuous boundaries; the physical rotation and the quadrature-grid rotation must be distinguished.

## 60.3 Retarded-time error and visibility changes

For a source moving at constant speed $v$ along a line, with observer at $x_o$ and light speed normalized to one, the retarded event satisfies

$$t_r=t-(x_o-vt_r),\qquad t_r^{(j+1)}=t-x_o+vt_r^{(j)}. \tag{60.2}$$

The fixed-point error contracts by $v$ per iteration for $0\le v<1$. Once the retarded time is known, source-position error scales as $v|\delta t_r|$ for this uniform-motion fixture. A smooth response such as $F(s)=1/(2-s)^2$ changes continuously with that position error. A visibility indicator $H(s)=1[s<0.5]$ changes discontinuously: any sample crossing the edge flips the full visible contribution, even when the position error is small.

For $v=0.5$, $x_o=3$ and 200,000 seeded retarded-time samples, increasing the iteration count from 4 to 8 reduces the smooth-region maximum force error from $1.3778\times10^{-1}$ to $7.8585\times10^{-3}$, a factor 17.532. Four extra iterations predict a fixed-point time-error contraction of $v^4=1/16$; the observed force-error factor also includes the response to that time error. The fraction of samples with a changed visibility falls from 8.144% (16,288 cases) to 0.4975% (995 cases), a factor 16.370. Each flipped sample changes the visibility contribution by the full local force. The absolute edge jump stays finite while the frequency of edge-crossing samples decreases with the iteration error.

This separation informs tolerance design: smooth force error can be tied to a norm of the retarded-time discrepancy, while boundary error needs an edge-distance or classification measure. A single time tolerance cannot represent both observables without a limit on how many source states lie near the visibility surface.

## 60.4 Product quadrature and retarded-state bounds

For a tensor-product integral $I=\int_a^b\int_0^{2\pi} f(r,\phi)\,d\phi\,dr$, let $Q_r$ and $Q_\phi$ denote the two discrete integration operators. The total error has the exact decomposition

$$Q_rQ_\phi-I_rI_\phi=(Q_r-I_r)Q_\phi+I_r(Q_\phi-I_\phi). \tag{60.3}$$

The first term is radial error applied to the angular approximation; the second is angular error integrated in radius. Taking norms gives an additive upper estimate from the two directional errors. This decomposition explains the refinement table: increasing one resolution reduces its associated term, then reveals the other term as a plateau. For discontinuous visibility masks, each directional estimate also depends on how the boundary intersects the corresponding cells, so the smooth tensor-product order does not transfer automatically to the masked integral.

The fixed point in equation (60.2) is available in closed form for uniform motion:

$$t_r=\frac{t-x_o}{1-v}. \tag{60.4}$$

If the iteration begins at $t_r^{(0)}$, subtraction from the fixed point gives $e_j=t_r^{(j)}-t_r=v^j e_0$. Source-position error is $|\delta x_r^{(j)}|=v^{j+1}|e_0|$. For a differentiable force response with $|F'(s)|\le L_F$ over the relevant interval, the mean-value theorem yields $|\delta F|\le L_F|\delta s|$. The smooth observable therefore inherits a linear error estimate from the retarded-position error.

For a visibility surface $s=s_*$, define signed margin $m=s-s_*$. If $|m|>|\delta s|$, the numerical and exact positions lie on the same side and the indicator remains unchanged. If $|m|\le|\delta s|$, classification is not guaranteed; the jump magnitude is the local force contribution. A complete edge-error estimate consequently needs both an error estimate and a distribution or deterministic count of samples within that margin. The chapter's flipped-ray count is an empirical measure for its seeded fixture, while the margin criterion gives a per-ray certificate when the exact geometry is available.

## 60.5 Input ledger

| Quantity | Provenance | Label |
|---|---|---|
| Geometry and ray fixtures | Declared cases | CONSTRUCTION |
| Quadrature estimates and convergence ratios | Companion | COMPUTED |

## The next horizon

- Derive the retarded contact kernel (K), then propagate boundary error into trajectory observables (Z, B).

**Implementation.** The executed instrument met all 24 registered checks. Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch60_quadrature_retardation_convergence -Promote`.

**Exercises.** (1) Compute the refinement ratio for fourth-order error under halving the step. (2) Why does a discontinuity change the expected convergence order? Boundary misclassification dominates smooth truncation error.

## Results and connections

Chapter 61 uses convergence and uncertainty accounting to design measurements with phase reversal and noise controls.
