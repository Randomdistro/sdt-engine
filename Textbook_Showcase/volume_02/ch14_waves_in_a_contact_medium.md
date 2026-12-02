# Chapter 14 — Waves in a Contact Medium

*Volume II — Pressure Response, Inertia and Propagation.*  
Edition of 18 November 2026. Notation: $\mathrm{Om}=R/k^2$, $k=c/v$, $z_{\rm depth}=\mathrm{Om}/r$; spectral redshift $z_{\rm spec}$ is separate.  
Executable companion: [`examples/ch14_waves_in_a_contact_medium.cpp`](../examples/ch14_waves_in_a_contact_medium.cpp). Output of record: [`validation/ch14_output.txt`](../validation/ch14_output.txt), 50 checks.

## 14.1 Propagation levels

A propagating disturbance is a change of contact state. Three descriptions must remain distinct. Contact topology defines adjacency and the earliest possible arrival. A response operator defines amplitude, damping, dispersion and polarisation. A continuum equation approximates the response after a long-wavelength limit and supplies transport coefficients. Adjacency alone does not set a propagation spectrum.

This chapter constructs a two-stream reference model with an explicit reversal parameter. The lattice update is exact at each recurrence count; no continuum approximation is used to advance its state. Fourier analysis supplies its dispersion relation. Long-wavelength expansion then yields the diffusion coefficient. The model's parameter values are SYNTHETIC settings used to map the family; the engine's acoustic expression is evaluated separately.

![Impression 14.1: two streams along a chain of contacts with a packet travelling through](../figures/ch14_imp1.svg)

*Impression 14.1. Artist's impression: schematic, not to scale, not data. Two streams of relay along a chain of solid contacts: most of each continues and a fraction reverses at every contact. The bright spheres carry a packet.*

![Figure 14.1: flowchart from the two-stream update to waves, diffusion and transfer](../figures/ch14_fig1.svg)

*Figure 14.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

![Figure 14.2: the two-stream update at one contact, with a fraction s switching stream](../figures/ch14_fig2.svg)

*Figure 14.2. Diagram of the contact update (14.1): of each stream arriving at a contact a fraction $1-s$ continues and a fraction $s$ switches to the other stream.*

## 14.2 State space and contact update

Let $R_i(m),L_i(m)\ge0$ denote right-moving and left-moving content at cell $i\in\mathbb Z$ after recurrence count $m$. At each count a fraction $s$ reverses direction and each component advances one cell in its direction:

$$R_{i+1}(m+1)=(1-s)R_i(m)+sL_i(m),\qquad L_{i-1}(m+1)=(1-s)L_i(m)+sR_i(m),\quad 0\le s\le1. \tag{14.1}$$

The parameter $s$ is SYNTHETIC. It is the sole free parameter in the reference model; it does not stand for a measured collision probability. The state is a pair of nonnegative sequences with finite total content. For a finite periodic implementation, indices wrap around and the update is a two-component linear map.

Summing (14.1) over all $i$ shows that total content is conserved: the outgoing sum is $(1-s)\sum R+s\sum L+(1-s)\sum L+s\sum R=\sum(R+L)$. Nonnegative coefficients preserve nonnegative state. Each recurrence advances information at most one cell, so support after $m$ counts lies within $|i-i_0|\le m$. These properties hold exactly for all $s\in[0,1]$.

The two endpoint cases validate the update. At $s=0$, a right-moving unit packet reaches cell $+7$ after seven counts. At $s=1$, direction reversal sends the packet into the alternating two-cell cycle. The intermediate parameter family is tested from an isotropic initial state over 500 counts; total content remains unity within $2.8\times10^{-14}$ and every cell remains nonnegative.

## 14.3 Fourier modes and dispersion

For a plane wave $R_i,L_i\propto e^{i(\kappa i-\omega m)}$, one update multiplies the two-component amplitude by

$$M(\kappa)=\begin{pmatrix}(1-s)e^{-i\kappa}&se^{-i\kappa}\\se^{i\kappa}&(1-s)e^{i\kappa}\end{pmatrix}. \tag{14.2}$$

Its trace is $2(1-s)\cos\kappa$ and determinant is $1-2s$. The two eigenvalues satisfy

$$\lambda_\pm=(1-s)\cos\kappa\pm\sqrt{(1-s)^2\cos^2\kappa-(1-2s)},\qquad \lambda=e^{-i\omega}. \tag{14.3}$$

The instrument evolves complex eigenmodes directly on a 128-cell periodic chain for ten counts; amplitudes agree with $\lambda^{10}$ within $6.4\times10^{-13}$ across 16 modes. At $s=0$, eigenvalues reduce to $e^{\pm i\kappa}$ and both streams propagate one cell per count.

For $s<1/2$, a complex wave branch exists when

$$\sin\kappa>\frac{s}{1-s},\qquad \kappa_c<\kappa<\pi-\kappa_c,\qquad \sin\kappa_c=\frac{s}{1-s}. \tag{14.4}$$

The computed cutoffs are $\kappa_c=0.111341$ at $s=0.1$ and $0.442911$ at $s=0.3$. On the wave branch the eigenvalues are complex conjugates, hence $|\lambda|^2=1-2s$. The amplitude attenuation per count is $-\tfrac12\ln(1-2s)$, giving $0.111572$ and $0.458145$ for those two settings.

Write the eigenvalue phase as $\varphi$, where $\cos\varphi=(1-s)\cos\kappa/\sqrt{1-2s}$. Then phase speed is $\varphi/\kappa$ and group velocity is $d\varphi/d\kappa$. Differentiation gives

$$v_g=\frac{(1-s)\sin\kappa}{\sqrt{1-2s}\sin\varphi}=\frac1{\sqrt{1-\left(\frac{s}{(1-s)\sin\kappa}\right)^2}}. \tag{14.5}$$

![Figure 14.3: group velocity against wavenumber inside the propagating band for two reversal fractions](../figures/ch14_fig3.svg)

*Figure 14.3. The group velocity (14.5) against the wavenumber, for $s=0.1$ and $s=0.3$, over the band $\kappa_c<\kappa<\pi-\kappa_c$ of the larger $s$ (121 points). The group velocity is the envelope velocity of a wave packet in a lossy band: it exceeds one cell per count near the band edge and is not a signal velocity. At $s=0.1$ and $\kappa=\pi/2$ it is $1.006231$.*

At the five registered wavenumbers $0.6,1,\pi/2,2,2.4$, the phase/group pairs are $(0.984719,1.019943)$ through $(1.002845,1.013810)$ at $s=0.1$, and $(0.698403,1.535922)$ through $(1.052294,1.293770)$ at $s=0.3$. Central differences of the eigenphase reproduce (14.5) within $3.6\times10^{-10}$. At $\kappa=0.6$, $s=0.3$, the group speed is 1.535922 hops per count: anomalous dispersion in the lossy wave band. This is an envelope speed, not a signal speed; finite support of the update fixes the causal front at one hop per count.

## 14.4 Diffusion and transport coefficient

Below the wave-band edge the eigenvalues are real. For the slowly varying branch, expansion about $\kappa=0$ gives $\lambda_+=1-D\kappa^2+O(\kappa^4)$ with

$$D=\frac{1-s}{2s}. \tag{14.6}$$

This coefficient can also be obtained from the direction autocorrelation. With $\rho=1-2s$,

$$\sigma^2(m)=m\frac{1+\rho}{1-\rho}-\frac{2\rho(1-\rho^m)}{(1-\rho)^2},\qquad \lim_{m\to\infty}\frac{\sigma^2(m)}{2m}=D. \tag{14.7}$$

![Figure 14.4: variance per count approaching the diffusion coefficient for three reversal fractions](../figures/ch14_fig4.svg)

*Figure 14.4. The variance per count $\sigma^2(m)/(2m)$ of (14.7) against the number of counts (16 points, logarithmic axis), for $s=0.1,0.3,0.5$, approaching the diffusion coefficients $D=4.5$, $1.166667$ and $0.5$. The variances at $m=1000$, $8960$, $2331.111111$ and $1000$, are those of the direct simulation.*

| $s$ | band edge $\kappa_c=\arcsin\frac{s}{1-s}$ | $D=\frac{1-s}{2s}$ | $\sigma^2/(2m)$ at $m=1000$ |
|---|---|---|---|
| 0.1 | 0.11134 | 4.500000 | 4.48 |
| 0.3 | 0.44291 | 1.166667 | 1.165556 |
| 0.5 | none (the band closes at $\kappa_c=\pi/2$) | 0.500000 | 0.5 |

Table 14.1. Comparison of the three reversal fractions: the band edge of (14.4), the diffusion coefficient (14.6) and the long-run variance per count of the simulation ($m=1000$). At $s=1/2$ the update is the symmetric random walk and the wave band is closed.

The direct 1,000-count simulations give variances $8960$, $2331.111111$, and $1000$ for $s=0.1,0.3,0.5$. The corresponding long-run estimates $\sigma^2/(2m)$ are $4.480$, $1.165556$, and $0.500$, against coefficients $4.500$, $1.166667$, and $0.500$. Equation (14.7) reproduces the simulated variances to $5.5\times10^{-14}$ or better. At $s=1/2$, $\rho=0$ and the update becomes the symmetric random walk with variance exactly $m$.

The same parameter $s$ fixes the band edge, attenuation, modal dispersion and diffusion coefficient. The parameters are coupled consequences of one update rule. The continuum diffusion coefficient is an asymptotic description; the discrete recurrence remains the reference model at finite wavelength.

For a wavelength $\lambda$ on a lattice of pitch $\ell_P$, $\kappa=2\pi\ell_P/\lambda$. Requiring a wave branch at the registered visible and radio wavelengths gives model-family bounds of approximately $s\lesssim2\times10^{-28}$ at $500\,\mathrm{nm}$ and $s\lesssim10^{-34}$ at $1\,\mathrm m$. These are conditional bounds on the synthetic parameter under the recurrence rule.

## 14.5 Ray response in a known gradient

For a stationary, isotropic, nondispersive branch with $\omega=c(\mathbf x)|\boldsymbol\kappa|$, define $n=c_{\rm ref}/c$. The ray tangent $\hat t$ evolves with path length $s_r$ as

$$\frac{d\hat t}{ds_r}=\nabla_\perp\ln n=-\nabla_\perp\ln c. \tag{14.8}$$

The known profile $n(y)=1/y$ admits circular rays centered on $y=0$. With initial position $(0,1)$ and tangent $(1,0)$, the exact curve is $(x,y)=(\sin s_r,\cos s_r)$. The registered Runge–Kutta integration at step $10^{-3}$ reproduces this curve through path length $1.2$ with maximum position deviation $8.96\times10^{-14}$. Step halving from $4\times10^{-3}$ to $2\times10^{-3}$ gives observed order $p=4.00116$, consistent with RK4. The next halving to $10^{-3}$ gives error $8.9563\times10^{-14}$ and a successive ratio of about 12.5 rather than 16, indicating that roundoff is affecting this point. The contact response determines the physical profile $c(\mathbf x)$; (14.8) determines ray curvature once the profile is specified.

## 14.6 Polarisation and acoustic branch

The two-stream scalar state has one component per direction. A transverse wave with two independent polarisations requires a shear-capable response operator. In the general causal formulation, for contact states $Q_a$ and stationary reference $\bar Q_a$, define $\eta_a=Q_a-\bar Q_a$. A response-kernel model is

$$\eta_a(m)=\sum_{b\in\mathcal N(a)}\int_0^\infty K_{ab}(s)\eta_b(m-s)\,ds+f_a(m). \tag{14.9}$$

Here $K_{ab}$ controls local response and $f_a$ represents an external source. A fixed-delay relay is a special kernel. Stability, conservation, rotational covariance, damping and mode count constrain $K_{ab}$; contact adjacency alone does not provide those response functions.

The engine's acoustic relation for baryon loading $R_{\rm load}$ is

$$\frac{c_s}{c}=\frac1{\sqrt{3(1+R_{\rm load})}}. \tag{14.10}$$

The evaluated ratios are $0.577350$ at zero loading, $0.4564354646$ at $R_{\rm load}=0.6$, and $0.4364357805$ at $R_{\rm load}=3/4$. The function decreases monotonically for nonnegative loading. The loading input and epoch branch are kept explicit.

## 14.7 Directional transfer

For a homogeneous scalar slab with optical depth $\tau$, direction cosine $\mu$, incident intensity $I_{\rm in}$ and source function $S$, the transfer solution is

$$I_{\rm out}=I_{\rm in}e^{-\tau/\mu}+S(1-e^{-\tau/\mu}). \tag{14.11}$$

Extinction, emission and redistribution carry separate source and boundary information. A large elastic-scattering depth by itself does not determine thermalisation; geometry, opacity, source function and energy exchange enter the solution. The same transfer form can be applied to a ring layer, stellar emitting layer or cometary coma after each system supplies those inputs.

## 14.8 Reference-model specification and input ledger

| feature | specification |
| --- | --- |
| State | $R_i,L_i\ge0$ on a one-dimensional integer lattice |
| Update | Exact two-stream rule (14.1), one recurrence count per step |
| Parameter | $s\in[0,1]$, SYNTHETIC; no measurement assigned |
| Conservation | Sum of both streams invariant under every update |
| Positivity | Nonnegative coefficients preserve nonnegative state |
| Causal support | At most one cell per count; after $m$ counts, $|i-i_0|\le m$ |
| Known answers | $s=0$ ballistic stream; $s=1$ two-cell cycle; periodic plane-wave eigenvalues |
| Sensitivity | $D=(1-s)/(2s)$; band edge $\sin\kappa_c=s/(1-s)$; attenuation $-\tfrac12\ln(1-2s)$ |
| Domain | Linear, two-stream, one-dimensional recurrence; continuum diffusion only at long wavelength |

Table 14.2. Reference-model contract.

| quantity | label | role |
| --- | --- | --- |
| State update and Fourier matrix | CONSTRUCTION | Declared reference model |
| Reversal fraction $s$ and evaluated settings | SYNTHETIC | Parameter sweep; no physical value assigned |
| Band edge, attenuation, speeds, diffusion and variance | DERIVED / COMPUTED | Exact model analysis and direct execution |
| Lattice pitch $\ell_P$ | CALIBRATED(1) | Converts wavelength to model wavenumber |
| $n(y)=1/y$ ray profile | CONSTRUCTION | Known-answer numerical fixture |
| $R_{\rm load}$ | COMPUTED input | Engine acoustic loading state |
| $c$ | unit bridge | Engine relay-speed scale |
| Slab $\tau,\mu,S$ | CONSTRUCTION | Generic transfer equation variables |

## 14.9 The next horizon

1. Derive the real contact-response kernel $K_{ab}$ from the six contact rules and obtain its eigenmodes; this would replace the synthetic reversal fraction with derived response coefficients (K).
2. Derive the tensor/shear response and polarisation multiplicity; this would determine transverse and longitudinal branches from one contact operator (K, P).
3. Derive the energy-flux operator and compare transported flux with stored perturbation energy; this would give an energy velocity alongside phase, group and front speeds (K).
4. Derive the contact origin and scale dependence of attenuation; this would determine whether the reference-model bounds apply to physical propagation (K, C).
5. Derive the acoustic loading and epoch inputs from the same response kernel; this would make the sound-speed relation an evaluated medium prediction (C).

## 14.10 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch14_waves_in_a_contact_medium -Promote
```

The instrument checks limiting states, nonnegative conserved recurrence, plane-wave evolution, band edges, attenuation, phase/group response, front support, variance, the known-circle ray, and the engine acoustic relation. The output of record prints the model parameter with a `[SYNTHETIC]` tag and reports **50 checks, all criteria met**.

## 14.11 Exercises and answers

**Exercise 1.** Derive the eigenvalue polynomial from (14.2).

*Answer.* The trace is $2(1-s)\cos\kappa$ and determinant is $1-2s$. Therefore $\lambda^2-2(1-s)\cos\kappa\,\lambda+1-2s=0$.

**Exercise 2.** Derive the wave-band edge.

*Answer.* The discriminant in (14.3) is negative when $(1-s)^2\cos^2\kappa<1-2s$. Rearrangement gives $\sin\kappa>s/(1-s)$.

**Exercise 3.** Derive (14.5) from the eigenphase relation.

*Answer.* Differentiate $\cos\varphi=(1-s)\cos\kappa/\sqrt{1-2s}$. Use $(1-2s)\sin^2\varphi=(1-s)^2\sin^2\kappa-s^2$ to eliminate $\sin\varphi$.

**Exercise 4.** Evaluate $D$ and $\kappa_c$ at $s=0.3$.

*Answer.* $D=0.7/0.6=1.1666667$ and $\kappa_c=\arcsin(3/7)=0.442911$.

**Exercise 5.** Show the variance for $s=1/2$ is $m$.

*Answer.* $\rho=0$ in (14.7), leaving $\sigma^2(m)=m$.

**Exercise 6.** Evaluate the acoustic ratio at $R_{\rm load}=0.6$.

*Answer.* $c_s/c=1/\sqrt{3(1.6)}=0.4564354646$.

## 14.12 Results and connections

Chapter 15 develops energy and momentum ledgers for a traversed region. Chapter 16 derives continuum transport coefficients from response kernels. Chapter 39 applies the ray equation to propagation delay and bending. Chapter 52 develops extinction and thermal transfer with system-specific source functions.
