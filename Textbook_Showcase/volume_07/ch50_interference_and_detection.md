# Chapter 50 — Interference and Detection

*Volume VII. Edition of 18 November 2026. Companion and output: [`ch50_interference_and_detection.cpp`](../examples/ch50_interference_and_detection.cpp), [`ch50_output.txt`](../validation/ch50_output.txt).* A spatial intensity pattern and a detector's event process are separate model layers.

## 50.1 Pattern and events

The two-aperture construction computes a summed spatial pattern and compares the normalised result with a single-aperture pattern. The instrument reports total-variation distance 0.32219, close to $1/\pi=0.31831$ for the declared geometry. Event locations are then generated from the pattern, separating the spatial law from sampling noise.

For two propagated contributions represented by complex phase markers $A_1$ and $A_2$, the constructed intensity is

$$I=|A_1+A_2|^2=|A_1|^2+|A_2|^2+2\operatorname{Re}(A_1A_2^*). \tag{50.1}$$

The complex notation stores relative phase in the calculation; the cross term is the testable spatial prediction of the declared propagation rule. For equal point-aperture magnitudes and phase difference $\psi$, $I=2|A|^2(1+\cos\psi)$. Maxima occur at $\psi=2\pi n$, equivalently at path difference $\Delta\ell=n\lambda$ under constant wavelength along the two routes. For aperture separation $d$ and screen distance $L$ much greater than $d$, the location is $y_n\simeq n\lambda L/d$. The exact path calculation gives the first five maxima with relative departures from this paraxial location between $2.5\times10^{-7}$ and $3.25\times10^{-6}$ for the registered geometry.

For unequal point-aperture amplitudes $A$ and $rA$, with $0\le r\le1$, the extrema are $I_{\max}=|A|^2(1+r)^2$ and $I_{\min}=|A|^2(1-r)^2$. Their normalized contrast is

$$V=\frac{I_{\max}-I_{\min}}{I_{\max}+I_{\min}}=\frac{2r}{1+r^2}. \tag{50.2}$$

At $r=0.5$, the predicted contrast is 0.8, as recovered by scanning the constructed pattern. Equation (50.2) separates amplitude imbalance from phase: a fixed amplitude ratio sets the contrast envelope, while the phase difference sets the positions of maxima and minima.

For an accumulate-and-fire detector with a threshold rule, the simulated mean is 20.37073, variance 0.23329 and Fano ratio 0.011452; the predicted bound is 0.011443, below $1/(4\mu)=0.012273$. A Poisson event stream gives mean 20.37092, variance 20.41849 and Fano ratio 1.002335. The distinction follows the event-generation rule. A 40-bin pattern comparison gives $\chi^2$/dof 0.9249.

Finite spectral width averages the phase cross term over wavenumber. For a normalized Gaussian spectrum centered at $k_0$ with standard deviation $\sigma_k$, the complex coherence factor is

$$\Gamma(\Delta\ell)=\frac{\int S(k)e^{ik\Delta\ell}\,dk}{\int S(k)\,dk},\qquad |\Gamma|=e^{-\sigma_k^2\Delta\ell^2/2}. \tag{50.3}$$

Visibility therefore falls as path difference grows. With $\sigma_k=0.05k_0$ and $k_0=2\pi/(500\ {\rm nm})$, the computed values at path differences 1, 3 and 10 $\mu$m are 0.820869, 0.169225 and $2.675\times10^{-9}$. The characteristic inverse-width scale $1/\sigma_k$ is approximately 1.6 $\mu$m. This scale is a property of the declared spectral distribution; source preparation and detector response determine experimental weighting.

Blocking one aperture changes the intensity function point by point because one contribution and its cross term disappear. After normalization, the two-aperture and one-aperture distributions have total-variation distance

$$D_{\rm TV}(p,q)=\frac12\int |p(y)-q(y)|\,dy. \tag{50.4}$$

The registered finite-width calculation gives $D_{\rm TV}=0.32219$. For many fringes under a slowly varying common envelope, the two-aperture pattern is proportional to the envelope times $1+\cos\psi$. Averaging the absolute modulation gives $\tfrac12\langle|\cos\psi|\rangle=1/\pi$, which accounts for the comparison value 0.31831. The finite calculation includes the specific slit geometry, exact routes and finite observation window; proximity to $1/\pi$ reflects convergence toward the many-fringe estimate, while finite-apparatus details retain their own contribution.

## 50.2 Event process and detector reference models

The optical pattern is a geometric construction; detector rules define event statistics. The instrument uses explicit synthetic event generation and a fixed random stream. Agreement establishes implementation consistency for the registered construction; a measured detector comparison requires calibrated apparatus data.

For the threshold rule, let $\mu=m+f$ with integer $m$ and fractional part $f\in[0,1)$. A uniformly distributed initial stored fraction $\varphi\in[0,1)$ gives

$$n=\lfloor\mu+\varphi\rfloor=\begin{cases}m,&\text{probability }1-f,\\m+1,&\text{probability }f.\end{cases} \tag{50.5}$$

Thus $\mathbb E[n]=m+f=\mu$, $\operatorname{var}(n)=f(1-f)$, and $F=\operatorname{var}(n)/\mu\le1/(4\mu)$. At $\mu=20.37$, $f=0.37$ and the predicted variance is $0.2331$; the seeded simulation returns 0.23329 and Fano ratio 0.011452. This is an exact statement about the declared threshold rule with randomized initial phase.

For Poisson sampling, the count law imposes $\operatorname{var}(n)=\mathbb E[n]$, so $F=1$. The simulation returns mean 20.37092, variance 20.41849 and $F=1.002335$. The observed finite-run difference between the two reference rules is a factor of about 87 in Fano ratio. Neither rule follows from the spatial pattern alone: a probability density for event positions does not specify a count law, and a count law does not specify where events occur.

The position sampler draws from the normalized two-aperture pattern and bins 200,000 generated positions into 40 bins. The resulting $\chi^2/\mathrm{dof}=0.9249$ checks consistency between a generated sample and the distribution used to generate that sample. The comparison calibrates sampler consistency against the input distribution. An independent detector prediction requires a separately derived response law. A contact-based detector model would need a state variable for stored excitation, an update rule driven by local transfer, a threshold or transition condition, reset dynamics, noise sources, and an accounting of energy entering and leaving each registration event.

## 50.3 Coherence and event-count covariance

Combining amplitude imbalance with finite spectral width gives an observable fringe contrast. For amplitudes $A$ and $rA$ and normalized coherence factor $\Gamma(\Delta\ell)$, the spatial intensity is

$$I(y)=|A|^2\left[1+r^2+2r\operatorname{Re}\Gamma(\Delta\ell(y))\right],\qquad V(y)=\frac{2r|\Gamma(\Delta\ell(y))|}{1+r^2}. \tag{50.6}$$

Equation (50.6) reduces to (50.2) for a monochromatic route with $|\Gamma|=1$ and equal phase-aligned maxima. For the Gaussian spectrum in (50.3), visibility falls as $\exp[-\sigma_k^2\Delta\ell^2/2]$. Amplitude balance and spectral width therefore enter as multiplicative factors: increasing spectral width reduces long-path contrast even when aperture amplitudes remain equal. A fit across path difference can separate the constant amplitude ratio from the coherence envelope if the path range spans an appreciable fraction of $1/\sigma_k$.

Let normalized bin probabilities from the spatial model be $p_b$, and let the total registered count be a random variable $N$ with mean $\mu$ and variance $\sigma_N^2$. Conditional on $N$, assume independent positions drawn from $p_b$. The bin count $N_b$ then has

$$\mathbb E[N_b]=\mu p_b,\qquad \operatorname{var}(N_b)=\mu p_b(1-p_b)+\sigma_N^2p_b^2, \tag{50.7}$$

and distinct bins $b\ne c$ have covariance

$$\operatorname{cov}(N_b,N_c)=p_bp_c(\sigma_N^2-\mu). \tag{50.8}$$

The first terms arise from assigning individual events to bins; the second terms arise from fluctuations of the total count. For Poisson counts, $\sigma_N^2=\mu$ and distinct-bin covariance vanishes. For the threshold rule, $\sigma_N^2=f(1-f)\le1/4$, so sufficiently large mean gives negative cross-bin covariance under the stated conditional-position model. The same mean spatial pattern can thus accompany distinct count and bin-covariance statistics.

The factorization $P(N,\{y_i\})=P_N(N)\prod_{i=1}^{N}p(y_i)$ is a declared reference process. Detector dead time, event clustering, correlated source preparation or position-dependent efficiency changes the factorization and requires a joint process model. A useful acquisition records both the total-count distribution and the spatial-bin covariance, allowing the event operator to be tested independently from the normalized pattern.

## 50.4 Input ledger

| Quantity | Provenance | Label |
|---|---|---|
| Aperture geometry and thresholds | Declared construction | CONSTRUCTION |
| Event sequences | Random stream | SYNTHETIC |
| Pattern distances and statistics | Companion | COMPUTED |

## The next horizon

- Derive aperture response from the contact kernel (K), then replace event rules with calibrated detector response and measured noise (A).

**Implementation.** The executed instrument met all 22 registered checks. Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch50_interference_and_detection -Promote`.

**Exercises.** (1) Contrast the Fano ratios for accumulate-and-fire and Poisson counts. (2) Why does pattern agreement alone not determine event statistics? The event-generation rule is a separate operator.

## Results and connections

Chapter 51 follows the detector chain into record formation, estimator choice and shared-input covariance.
