# Chapter 61 — Experimental Instruments

*Volume VIII. Edition of 18 November 2026. Companion and output: [`ch61_experimental_instruments.cpp`](../examples/ch61_experimental_instruments.cpp), [`ch61_output.txt`](../validation/ch61_output.txt).* Phase reversal, drift projection and blank runs form a compact instrument-design example.

## 61.1 Signal and control

Forward and reversed phase states preserve $\cos2\phi=0.7$ while the sine component changes from 0.25 to 0.35. The designed reversal separates an even component from an odd component. For drift amplitude $d=0.05$, over 3.3 turns the projection onto $\cos2\phi$ is $-3.157065\times10^{-2}$, matching the analytic value $-3.157043\times10^{-2}$. Over 3.5 turns the projection is approximately zero because the interval spans an integer number of periods.

The mechanical readout is governed by a damped torsion oscillator,

$$I\ddot\theta+\gamma\dot\theta+\kappa\theta=\tau_0\sin\omega t,\qquad \omega_0=\sqrt{\frac{\kappa}{I}},\qquad Q=\frac{I\omega_0}{\gamma},\qquad r=\frac{\omega}{\omega_0}. \tag{61.1}$$

In steady state, the normalized angular amplitude and phase lag relative to the drive are

$$\frac{\kappa A}{\tau_0}=\frac{1}{\sqrt{(1-r^2)^2+(r/Q)^2}},\qquad \delta=\operatorname{atan2}\!\left(\frac rQ,1-r^2\right). \tag{61.2}$$

The quasistatic relation $\kappa\theta=\tau$ is the low-frequency limit. With $Q=50$, the dynamic amplitude differs from the static value by about 0.09% at $r=0.03$ and 1.01% at $r=0.1$. At resonance, the gain is 50 and the lag is $\pi/2$. The response frequency and sensor transfer must therefore accompany every torque estimate; a calibration at zero frequency cannot be carried into resonance unchanged.

For an angular signal $s(\phi)=A\cos2\phi+B\sin2\phi+dt$, forward rotation $\phi=\Omega t$ yields a drift contribution $-d/\Omega$ to the sine projection over an integer number of turns. Reversing rotation to $\phi=-\Omega t$ changes the sign of the sine basis while preserving the even cosine term. Thus the two sine estimates satisfy $B_+=B-d/\Omega$ and $B_-=B+d/\Omega$, giving

$$B=\frac{B_++B_-}{2},\qquad \frac d\Omega=\frac{B_--B_+}{2}. \tag{61.3}$$

With $B=0.3$ and $d/\Omega=0.05$, the forward and reversed estimates are 0.249999594 and 0.350000406; half-sum recovers 0.300000000, half-difference 0.05000041. The cosine coefficient remains 0.7 in both runs over integer turns. Reversal separates a geometry-fixed even component from an orientation-odd drift leakage without fitting away either term.

For a noninteger acquisition window, drift can also project onto the cosine basis. The normalized projection is

$$C_d(T)=\frac{2d}{T}\int_0^Tt\cos(2\Omega t)\,dt=\frac{2d}{T}\left[\frac{T\sin(2\Omega T)}{2\Omega}+\frac{\cos(2\Omega T)-1}{4\Omega^2}\right]. \tag{61.4}$$

At 3.3 turns, $\Omega=1$ and $d=0.05$, the computed value is $-3.157065\times10^{-2}$, matching the closed form $-3.157043\times10^{-2}$. Equation (61.4) is linear in $d$; unit drift amplitude gives $C_d=-0.631409$. At 3.5 turns the interval spans seven full periods of $\cos2\phi$, so the projection is approximately zero. Integer-cycle choice is a control against leakage, while counter-rotation remains a direct diagnostic of orientation-odd terms.

Across 4000 registered-signal runs, every run lies within five sigma. Blank-run standard deviation is 0.02379 versus $\sqrt{2/M}=0.02357$; mean is $-4.832\times10^{-4}$. The covariance check gives $\rho(\cos2\phi,t)\simeq0$ and $\rho(\sin2\phi,t)=-0.0975$. These values characterize the simulated acquisition and drift model.

For $M$ equally spaced samples over an integer number of turns, the cosine column has squared norm $\sum_i\cos^2(2\phi_i)=M/2$. Under independent white noise with variance $\sigma_n^2$, least-squares covariance therefore gives

$$\operatorname{var}(\hat A)=\frac{2\sigma_n^2}{M},\qquad \operatorname{SE}(\hat A)=\sigma_n\sqrt{\frac2M}. \tag{61.5}$$

With $M=3600$ and unit noise, the predicted standard deviation is 0.02357; 4000 blank runs give 0.02379 and mean $-4.832\times10^{-4}$. All 4000 simulated runs containing registered amplitude 0.1 lie within five predicted standard errors. A blank series estimates the noise and nuisance projection under the same acquisition geometry; signal and blank acquisitions should retain matching configuration, timing and preprocessing.

The design matrix includes columns $\cos2\phi$, $\sin2\phi$, constant offset and linear time. Over four integer turns, the cosine coefficient is uncorrelated with the drift to $2.9\times10^{-17}$, while $\rho(\sin2\phi,t)=-0.0975$. The inverse normal matrix gives $[(X^TX)^{-1}]_{00}=5.555556\times10^{-4}=2/M$, recovering equation (61.5). Fitting the sine term without the time column would transfer part of the drift into the phase quadrature; retaining the full covariance preserves the uncertainty of both coefficients.

## 61.2 Estimator geometry and nuisance projection

For observations $y_i$ at phases $\phi_i$ and times $t_i$, define the response vector and design matrix by

$$\mathbf y=(y_1,\ldots,y_M)^T,\qquad X_i=(\cos2\phi_i,\ \sin2\phi_i,\ 1,\ t_i). \tag{61.6}$$

The coefficient vector $\widehat{\boldsymbol\beta}=(\hat A,\hat B,\hat a,\hat d)^T$ minimizes $\|\mathbf y-X\boldsymbol\beta\|_2^2$. When $X$ has full column rank,

$$\widehat{\boldsymbol\beta}=(X^TX)^{-1}X^T\mathbf y. \tag{61.7}$$

This expression exposes a distinction between a basis coefficient and a raw projection. A raw inner product $2\sum_i y_i\cos2\phi_i/M$ equals the fitted cosine coefficient only when the cosine column is orthogonal to every other fitted column. Integer-cycle acquisition supplies orthogonality to the constant under uniform phase sampling. Drift orthogonality depends on the chosen phase origin and time weighting. The recorded four-turn calculation has negligible cosine–time correlation, while the sine–time correlation remains measurable. The normal equations account for both geometries without treating either projection as isolated.

Write $x$ for the cosine column and $N$ for the nuisance columns (sine, offset and drift). Let $P_N=N(N^TN)^{-1}N^T$ be the orthogonal projector onto the nuisance-column space. Eliminating nuisance coefficients from the least-squares problem leaves the residualized cosine vector $x_\perp=(I-P_N)x$. The fitted amplitude and its variance under independent equal-variance noise are

$$\hat A=\frac{x_\perp^T\mathbf y}{x_\perp^Tx_\perp},\qquad \operatorname{var}(\hat A)=\frac{\sigma_n^2}{x_\perp^Tx_\perp}. \tag{61.8}$$

Equation (61.8) reduces to $2\sigma_n^2/M$ when $x_\perp^Tx_\perp=M/2$. Any overlap between the signal template and nuisance space lowers the residualized norm and raises uncertainty. The information fraction $\eta=(x_\perp^Tx_\perp)/(x^Tx)$ therefore lies between zero and one; variance grows by $1/\eta$ relative to a perfectly orthogonal design. This provides a direct design criterion: phase schedule and nuisance model should preserve cosine norm after projection, rather than optimize the unprojected norm alone.

For noise covariance $\Sigma$, generalized least squares replaces the Euclidean metric with the inverse covariance metric:

$$\widehat{\boldsymbol\beta}_{\!\Sigma}=(X^T\Sigma^{-1}X)^{-1}X^T\Sigma^{-1}\mathbf y,\qquad \operatorname{Cov}(\widehat{\boldsymbol\beta}_{\!\Sigma})=(X^T\Sigma^{-1}X)^{-1}. \tag{61.9}$$

The independent-noise result follows by setting $\Sigma=\sigma_n^2I$. For colored readout noise, a blank sequence estimates the acquisition covariance and phase-dependent leakage under the same sampling schedule. Covariance estimation must retain the temporal order: shuffling a blank sequence preserves its marginal histogram while destroying its autocorrelation and therefore changing the coefficient uncertainty.

## 61.3 Reversal calibration and transfer function

The half-sum/half-difference decomposition in equation (61.3) assumes matched response to forward and reversed acquisitions. A compact calibration model makes the dependency explicit. Let measured sine coefficients be

$$B_+=g_+B+q_+ +\ell_+d,\qquad B_-=g_-B+q_- -\ell_-d, \tag{61.10}$$

where $g_\pm$ are phase-channel gains, $q_\pm$ are additive offsets and $\ell_\pm$ are drift-leakage factors. Under matched gains and offsets, $g_+=g_-=g$ and $q_+=q_-=q$, calibration gives $B=[(B_++B_-)/2-q]/g$ and the odd component is $[(B_+-B_-)/2]$. Under the unit-gain, zero-offset normalization and equal leakage factors $\ell_+=\ell_-=1/\Omega$, equation (61.3) follows. Separate gain and offset measurements are required whenever reversal changes the sensor path or phase reference.

The mechanical transfer function follows from the complex steady-state ansatz $\theta(t)=\Re(\Theta e^{i\omega t})$ and $\tau(t)=\Re(\tau_0e^{i\omega t})$:

$$H(\omega)=\frac{\Theta}{\tau_0}=\frac{1}{\kappa-I\omega^2+i\gamma\omega}. \tag{61.11}$$

Its magnitude and argument produce equations (61.2). A torque estimate is $\widehat\tau_0=\widehat\Theta/H(\omega)$, so amplitude calibration and phase calibration are coupled through the complex response. For a narrow frequency interval around $\omega$, uncertainty propagation uses the Jacobian of $H^{-1}$ with respect to $I$, $\gamma$, $\kappa$ and $\omega$. Near resonance, the large magnitude response improves angular readout for fixed torque while increasing sensitivity to resonance-frequency and damping calibration. Away from resonance, the quasistatic approximation follows by expanding $H(\omega)\kappa=[1-r^2+i r/Q]^{-1}$ in small $r$; the leading correction contains both an amplitude term of order $r^2$ and a phase term of order $r/Q$.

The acquisition should consequently be specified by the tuple $(M,\phi_i,t_i,\omega,\Sigma,H)$: count, phase schedule, sampling times, drive frequency, noise covariance and mechanical transfer. Equation (61.8) assesses template separation, equation (61.9) incorporates noise correlation, and equation (61.11) maps angular response back to torque. Transfer calibration precedes reversal; reversal then tests orientation parity.

For integer turns and uniform sampling, the cosine template has squared norm $M/2$ and is orthogonal to the constant and linear-time columns under the registered centered schedule. The sine template remains correlated with time because its first time moment is generally nonzero. In the continuous limit, with $T=N\pi/\Omega$,

$$\frac2T\int_0^T t\sin(2\Omega t)\,dt=-\frac1\Omega,\qquad \frac2T\int_0^T t\cos(2\Omega t)\,dt=0. \tag{61.12}$$

The first identity produces the drift term in (61.3); the second shows why complete-cycle windows remove linear-drift leakage from the cosine quadrature. A phase origin shift adds a constant to the drift model, which is absorbed by the intercept column. Missing cycles, unequal weighting or gaps break the exact orthogonality and return the problem to the full design matrix.

Under colored noise, project the cosine template against nuisance columns in the inverse-covariance metric. Let $W=\Sigma^{-1}$ and let $N$ contain nuisance columns. The weighted projection is $P_N=N(N^TWN)^{-1}N^TW$, and the cosine information after nuisance removal is $\mathcal I_A=x^TW(I-P_N)x$. The variance limit for an unbiased linear estimate is

$$\operatorname{var}(\hat A)\ge\mathcal I_A^{-1}. \tag{61.13}$$

Equality holds for generalized least squares under the stated covariance model. The matrix $I-P_N$ is an ordinary orthogonal projector only in the whitened coordinate system; weighted residualization should preserve the covariance metric. This form allows phase schedules to be compared through information retained after offset, drift and other declared nuisance components are projected out.

The transfer-function sensitivities follow by differentiating the complex denominator $D(\omega)=\kappa-I\omega^2+i\gamma\omega$ in (61.11):

$$\frac{\partial\ln H}{\partial\kappa}=-\frac1D,\quad \frac{\partial\ln H}{\partial I}=\frac{\omega^2}{D},\quad \frac{\partial\ln H}{\partial\gamma}=-\frac{i\omega}{D},\quad \frac{\partial\ln H}{\partial\omega}=\frac{2I\omega-i\gamma}{D}. \tag{61.14}$$

For parameter covariance $C$ of $(\kappa,I,\gamma,\omega)$, first-order complex response covariance is obtained from the sensitivity vector $J$ as $C_H\simeq J C J^\dagger$. Near resonance, $|D|$ becomes small and parameter uncertainty is amplified; a frequency sweep estimates the shape and a separate static calibration anchors the torque scale. The derivative formula identifies which calibration improvements most reduce the uncertainty for a chosen drive frequency.

The resulting instrument chain has three independent uncertainty layers: the event-series coefficient covariance from (61.9) or (61.13), the mechanical transfer covariance from (61.14), and the applied-drive calibration. For torque inferred from angle, these combine by the Jacobian of $\tau_0=\Theta/H$. Reversal addresses odd/even parity in the event series; blanks characterize noise and drift; frequency calibration maps sensor response to applied torque. Retaining each covariance separately permits a later joint propagation without double counting the same calibration source.

## 61.4 Input ledger

| Quantity | Provenance | Label |
|---|---|---|
| Phase and drift settings | Declared cases | CONSTRUCTION |
| Blank and signal sequences | Simulated acquisition | SYNTHETIC |
| Projected coefficients and statistics | Companion | COMPUTED |

## The next horizon

- Derive apparatus response and noise covariance from calibration data (A), then register an observable that separates contact-response alternatives (K).

**Implementation.** The executed instrument met all 48 registered checks. Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch61_experimental_instruments -Promote`.

**Exercises.** (1) Which phase terms remain invariant under reversal? (2) Why include a blank run? To estimate drift and noise absent the registered signal.

## Results and connections

Chapter 62 assembles instrument parameters and propagated uncertainty under explicit provenance labels.
