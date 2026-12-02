# Chapter 16 — Conservation and Continuum Limits

*Volume II — Pressure Response, Inertia and Propagation.*  
Edition of 18 November 2026. A scaled count is $t=\varepsilon m$, where $m$ is recurrence count and $\varepsilon$ is hop spacing.  
Executable companion: [`examples/ch16_conservation_and_continuum_limits.cpp`](../examples/ch16_conservation_and_continuum_limits.cpp). Output of record: [`validation/ch16_output.txt`](../validation/ch16_output.txt), 39 checks.

## 16.1 Three conservation levels

Conservation can be exact under a discrete update, inherited to a specified order by a continuum limit, or preserved by a numerical scheme. Each level has a different statement and domain. This chapter derives the first two for the Chapter 14 recurrence and compares conservative and expanded discretisations of a diffusion equation. The engine's dilute monatomic transport kernel is then evaluated on a declared synthetic point.

![Impression 16.1: a ring of solid cells passing content around while the directional part fades](../figures/ch16_imp1.svg)

*Impression 16.1. Artist's impression: schematic, not to scale, not data. Sixteen solid cells on a ring pass content around; the arrow on each cell, which stands for its directional content, shortens around the ring as reversals act, while the total is kept.*

![Figure 16.1: flowchart from exact ring invariants through the telegraph limit to scheme conservation](../figures/ch16_fig1.svg)

*Figure 16.1. Flowchart of the chapter. Boxes name the premise (blue), the equations (amber), the results (red) and the executed checks of the output of record (green).*

## 16.2 Exact ring ledger

On a ring, summing the two-stream update over all cells gives total content $U=\sum_i(R_i+L_i)$ unchanged after every recurrence count. Directional momentum content $P=\sum_i(R_i-L_i)$ obeys

$$P(m+1)=(1-2s)P(m),\qquad P(m)=(1-2s)^mP(0). \tag{16.1}$$

![Figure 16.2: a ring of cells with right and left movers and a reversal fraction](../figures/ch16_fig2.svg)

*Figure 16.2. Diagram of the ring ledger. Each cell holds a right-moving part $R$ and a left-moving part $L$; a fraction $s$ of each reverses per count. The sum $u=R+L$ is unchanged and the difference $j=R-L$ is multiplied by $\rho=1-2s$, which gives (16.1).*

The reversing agent receives the momentum difference. The ring's content invariant is exact; the directional component decays according to the declared reversal setting. Execution on 200 cells over 200 counts gives content changes of $5.0\times10^{-15}$ and $1.1\times10^{-14}$ relative for $s=0.1$ and $s=0.3$. Momentum follows (16.1) within $4.6\times10^{-14}$ and $3.5\times10^{-14}$ relative to $|P(0)|$.

## 16.3 Two-field recurrence and continuum limit

Set $u=R+L$, $j=R-L$ and $\rho=1-2s$. Substitution into the exact update gives

$$u_i'=\tfrac12(u_{i-1}+u_{i+1})-\tfrac12\rho(j_{i+1}-j_{i-1}),$$

$$j_i'=-\tfrac12(u_{i+1}-u_{i-1})+\tfrac12\rho(j_{i-1}+j_{i+1}). \tag{16.2}$$

The first line is a continuity equation written as the difference of adjacent interface fluxes. The second evolves directional momentum content.

Take hop spacing $\varepsilon\to0$, $x=\varepsilon i$, $t=\varepsilon m$, and reversal fraction $s=\gamma\varepsilon$, keeping reversal rate $\gamma$ fixed. First-order expansion yields

$$\partial_tu=-\partial_xj+O(\varepsilon),\qquad \partial_tj=-\partial_xu-2\gamma j+O(\varepsilon). \tag{16.3}$$

Eliminating $j$ gives the telegraph equation

$$\partial_t^2u+2\gamma\partial_tu=\partial_x^2u. \tag{16.4}$$

For modes $e^{ikx+\mu t}$, $\mu_\pm=-\gamma\pm\sqrt{\gamma^2-k^2}$. When $k>\gamma$, the roots describe a damped wave with unit front speed and decay rate $\gamma$. At $k\ll\gamma$, the slow root is $\mu_+\simeq-k^2/(2\gamma)$, so the parabolic limit has

$$D=\frac1{2\gamma}. \tag{16.5}$$

The limit is first order in $\varepsilon$ and requires $k\varepsilon\ll1$ and $s\ll1$. The telegraph equation retains finite propagation speed; the diffusion approximation applies after the response time scale set by $\gamma$.

For $\gamma=1$, Fourier eigenvalue comparison over four hop spacings gives:

| $k$ | $\mu_+$ | errors at $\varepsilon=0.1,0.05,0.025,0.0125$ | observed orders |
| ---: | ---: | --- | --- |
| 0.5 | $-0.133975$ | $1.515\times10^{-2},7.652\times10^{-3},3.846\times10^{-3},1.928\times10^{-3}$ | $0.985,0.992,0.996$ |
| 2.0 | $-1+1.732051i$ | $1.338\times10^{-1},6.192\times10^{-2},2.987\times10^{-2},1.468\times10^{-2}$ | $1.112,1.052,1.025$ |

Table 16.1. Fourier convergence of the discrete chain to the telegraph relation.

![Figure 16.3: error of the discrete root against hop spacing for two wavenumbers](../figures/ch16_fig3.svg)

*Figure 16.3. The errors of Table 16.1 against hop spacing on logarithmic axes (4 points per wavenumber, from test T2 of the output of record). Both fall with slope near $+1$, the first-order scaling limit of (16.3).*

The real-space limit is checked independently. A Gaussian on a periodic ring of length 40 is evolved to scaled count $t=2$ at 400, 800 and 1,600 cells. Relative $L^2$ errors against the Fourier solution are $2.83\times10^{-2}$, $1.40\times10^{-2}$ and $6.99\times10^{-3}$, with orders $1.011$ and $1.005$. Fourier and real-space checks therefore show the same first-order scaling limit.

## 16.4 Discrete scheme conservation

For $\partial_tu=\partial_x(D(x)\partial_xu)$ on a periodic ring, a flux-form discretisation updates by differences of interface fluxes. Summation telescopes, preserving $\sum u$ up to floating-point round-off. A central expanded form, $D_i u_{xx}+D'_i u_x$, represents the same continuum operator to second order, while its discrete sum changes at second order in grid spacing.

The registered evaluation uses $D(x)=1+\tfrac12\sin(2\pi x)$ on a unit ring with a Gaussian initial profile and scaled duration 0.05:

| points | steps | flux-form relative sum drift | expanded-form relative sum drift |
| ---: | ---: | ---: | ---: |
| 64 | 1,536 | $0$ | $2.653\times10^{-4}$ |
| 128 | 6,144 | $2.2\times10^{-16}$ | $6.634\times10^{-5}$ |
| 256 | 24,576 | $2.2\times10^{-16}$ | $1.659\times10^{-5}$ |

Table 16.2. Conservation under flux and expanded schemes. The expanded-form drift order is 2.000 under step refinement; flux-form conservation is at round-off. Conservation of a differential equation and conservation by a chosen discretisation are separate properties.

![Figure 16.4: relative drift of the sum for flux and expanded schemes against grid points](../figures/ch16_fig4.svg)

*Figure 16.4. The drifts of Table 16.2 against the number of grid points on logarithmic axes (3 points, from test T4). The expanded form falls with slope $-2$; the flux form sits at the round-off floor $2.2\times10^{-16}$.*

## 16.5 Engine monatomic transport kernel

The engine's dilute monatomic hard-lock domain uses mechanical boundary radius $b$, molecular mass $m$, pressure $P$, temperature $T$, and number density $n=P/(k_BT)$. Its collision measure is

$$\sigma=\frac67(2b)^2. \tag{16.6}$$

The coefficients returned by the common collision kernel are

$$\eta=\frac5{16}\frac{\sqrt{mk_BT/\pi}}{\sigma},\qquad
\kappa=\frac{75}{64}\frac{k_B\sqrt{k_BT/(\pi m)}}{\sigma},\qquad
D=\frac38\frac{\sqrt{k_BT/(\pi m)}}{n\sigma}. \tag{16.7}$$

Their ratios are fixed by the shared moments. With $c_p=5k_B/(2m)$ and $\rho_m=nm$,

$$\mathrm{Pr}=\frac{c_p\eta}{\kappa}=\frac23,\qquad
\mathrm{Sc}=\frac{\eta}{\rho_mD}=\frac56,\qquad
\mathrm{Le}=\frac{\mathrm{Sc}}{\mathrm{Pr}}=\frac54. \tag{16.8}$$

At the declared SYNTHETIC point $T=300\,\mathrm K$, $P=101325\,\mathrm{Pa}$, $m=6.6\times10^{-26}\,\mathrm{kg}$ and $b=1.8\times10^{-10}\,\mathrm m$, the engine returns $\eta=2.624165\times10^{-5}\,\mathrm{Pa\,s}$, $\kappa=2.058551\times10^{-2}\,\mathrm{W\,m^{-1}K^{-1}}$, and $D=1.950367\times10^{-5}\,\mathrm{m^2\,s^{-1}}$. The ratios in (16.8) are reproduced within $1.8\times10^{-16}$.

The registered scaling checks give, at fixed pressure, $T\to4T$ multipliers $(2,2,8)$ for $(\eta,\kappa,D)$; $P\to2P$ leaves $\eta,\kappa$ fixed and halves $D$; $b\to2b$ divides all three by four; $m\to4m$ multiplies $\eta$ by two and halves $\kappa,D$. Compared with rigid spheres of diameter $2b$, the $6/7$ collision measure yields a common coefficient ratio $7/6=1.166667$. These are engine-kernel calculations in the stated dilute hard-lock domain.

## 16.6 Exact Fourier operator and positivity

For a Fourier mode of wavenumber $k$ on the ring, write $q=k\varepsilon$ and use the state vector $(\widehat u,\widehat j)^T$. Equation (16.2) becomes the matrix update

$$\begin{pmatrix}\widehat u'\\\widehat j'\end{pmatrix}=
\begin{pmatrix}\cos q&-i\rho\sin q\\-i\sin q&\rho\cos q\end{pmatrix}
\begin{pmatrix}\widehat u\\\widehat j\end{pmatrix}. \tag{16.9}$$

The trace is $(1+\rho)\cos q$ and determinant is $\rho$, so the exact discrete amplification factors satisfy

$$\Lambda^2-(1+\rho)\cos q\,\Lambda+\rho=0. \tag{16.10}$$

Substitute $\rho=1-2\gamma\varepsilon$, $q=k\varepsilon$ and $\Lambda=e^{\mu\varepsilon}$. Expanding through second order gives $\mu^2+2\gamma\mu+k^2=O(\varepsilon)$, whose limiting roots are those in §16.3. The characteristic polynomial shows how the telegraph branches arise from the discrete recurrence and supplies a direct finite-spacing dispersion check. The small-$k$ diffusion branch follows by expanding the slow root in $k/\gamma$; the high-$k$ branch retains the finite propagation speed inherited from nearest-neighbour streaming.

The recurrence also preserves positivity for reversal fraction $0\le s\le1$. Each post-stream directional pair is a convex combination,

$$R'=(1-s)R_{\rm in}+sL_{\rm in},\qquad L'=sR_{\rm in}+(1-s)L_{\rm in}. \tag{16.11}$$

Nonnegative incoming populations therefore remain nonnegative, and adding the two equations gives local content conservation. Summing over a periodic ring cancels streaming fluxes at opposite cell faces, yielding the exact global invariant in §16.2. Positivity, conservation and spectral stability are separate properties: convex mixing proves the first two, while amplification-factor magnitudes determine the third for each Fourier mode.

## 16.7 Input ledger

| quantity | label | provenance |
| --- | --- | --- |
| Ring reversal fraction, initial states, grid sizes, Gaussian and scheme parameters | SYNTHETIC | Reference-model and convergence fixtures |
| $\gamma$, hop spacings and scaled count | CONSTRUCTION | Continuum scaling settings |
| $T,P,m,b$ transport point | SYNTHETIC | Declared kernel evaluation values |
| $k_B$ | MEASURED-INPUT | Unit bridge in the engine lookup |
| Chain recurrence, telegraph limit and diffusion coefficient | DERIVED / COMPUTED | Equations (16.1)–(16.5), Fourier and real-space checks |
| Hard-lock moments and engaged fraction | DERIVED | Engine transport-kernel definitions |
| $\eta,\kappa,D$, Pr, Sc, Le and scaling ratios | COMPUTED | Engine kernel output and algebra |

## 16.8 The next horizon

1. Derive the real contact medium's response operator and its continuity and momentum fluxes; this would extend the exact reference-model ledger to physical transport (K).
2. Derive the relaxation count of the engine transport kernel; this would fix the crossover between finite-front and parabolic response (K).
3. Derive the physical temperature and loading variables from the relay state; this would convert the transport coefficients from declared kernel inputs to state-derived outputs (K, C).
4. Derive hard-lock collision moments and the engaged fraction from the same contact geometry; this would close the transport coefficients from the underlying rule (K, N).

## 16.9 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch16_conservation_and_continuum_limits -Promote
```

The instrument checks Fourier-mode known answers, ring invariants, Fourier and real-space continuum convergence, numerical conservation, transport ratios and parameter scalings. The output tags generic settings `[SYNTHETIC]` and reports **39 checks, all criteria met**.

## 16.10 Exercises and answers

**Exercise 1.** Derive the momentum recurrence in (16.1).

*Answer.* Sum the two directional updates: $\sum R'-\sum L'=((1-s)-s)(\sum R-\sum L)=(1-2s)P$.

**Exercise 2.** Derive the telegraph equation from (16.3).

*Answer.* Differentiate $\partial_tu=-\partial_xj$ in time and substitute $\partial_tj=-\partial_xu-2\gamma j$. Since $\partial_xj=-\partial_tu$ at leading order, $\partial_t^2u=\partial_x^2u-2\gamma\partial_tu$.

**Exercise 3.** Derive the diffusion coefficient in (16.5).

*Answer.* Expand $\mu_+=-\gamma+\gamma\sqrt{1-k^2/\gamma^2}$ for small $k/\gamma$: $\mu_+=-k^2/(2\gamma)+O(k^4)$, so $D=1/(2\gamma)$.

**Exercise 4.** Why does the flux scheme preserve the sum on a ring?

*Answer.* Every interface flux enters one cell and leaves its neighbour, so $\sum_i(F_{i+1/2}-F_{i-1/2})=0$.

**Exercise 5.** Derive the Prandtl number from (16.7).

*Answer.* $\eta/\kappa=(5/16)/(75/64)\,(m/k_B)=4m/(15k_B)$. Multiplication by $c_p=5k_B/(2m)$ gives $2/3$.

**Exercise 6.** Derive the rigid-sphere coefficient ratio.

*Answer.* The engine collision measure is $6/7$ of $(2b)^2$. Each coefficient is inversely proportional to the collision measure, so the ratio to the rigid-sphere expression is $7/6$.

## 16.11 Results and connections

Chapter 14 supplies the discrete recurrence and wave/diffusion branches. Chapter 15 supplies regional balance accounting. Volume III applies the transport and continuum distinctions to persistent atomic and nuclear structures.
