# Chapter 51 — Measurement and Enmeshment

*Volume VII. Edition of 18 November 2026. Companion and output: [`ch51_measurement_and_enmeshment.cpp`](../examples/ch51_measurement_and_enmeshment.cpp), [`ch51_output.txt`](../validation/ch51_output.txt).* Measurement claims require a chain from state to setting, record and estimator.

## 51.1 Correlations and strategies

For a two-setting correlation table, the constructed target gives $S=-2\sqrt2$; a local mixture fixture gives $S=1.97000\pm0.04469$. A separately constructed signalling strategy gives $S=4$ and unit marginal dependence. These values distinguish three mathematical constructions. The instrument's sampled target gives $S=-2.81200\pm0.04497$: the estimate lies 18.06 target standard deviations beyond the local bound $|S|=2$, and 13.28 combined standard deviations from the local mixture fixture. The five-sigma planning estimate is 72.85 trials per pair, rounded up to 73.

The result depends on declared response tables and sample counts. The correlation algebra, event sampling and inference procedure remain separate steps. A measurement interpretation requires setting randomisation, timing, event selection and detector-response records.

For outcomes $a,b\in\{-1,+1\}$ at settings $x,y\in\{0,1\}$, the joint table must satisfy

$$p(a,b\mid x,y)\ge0,\qquad \sum_{a,b}p(a,b\mid x,y)=1. \tag{51.1}$$

The correlator and the two marginals are

$$E_{xy}=\sum_{a,b}ab\,p(a,b\mid x,y),\quad p_A(a\mid x,y)=\sum_b p(a,b\mid x,y),\quad p_B(b\mid x,y)=\sum_a p(a,b\mid x,y). \tag{51.2}$$

Marginal independence requires $p_A(a\mid x,y)$ to be independent of $y$ and $p_B(b\mid x,y)$ to be independent of $x$. These equations distinguish a complete joint distribution from a single reported correlation value. Normalization, nonnegativity and marginals can be checked directly before an aggregate statistic is calculated.

For a deterministic local assignment, write its four outputs as $a_0,a_1,b_0,b_1\in\{-1,+1\}$. Its statistic is

$$S=a_0(b_0+b_1)+a_1(b_0-b_1). \tag{51.3}$$

Since $b_0,b_1$ are each signs, one parenthesis is zero and the other is either $+2$ or $-2$. Every deterministic vertex therefore has $S=\pm2$. There are $2^4=16$ such assignments. A stochastic mixture assigns nonnegative weights $w_j$ summing to one, so linearity gives $S=\sum_jw_jS_j$ and $|S|\le2$. The bound follows from the vertices and convexity; random sampling over mixtures is a numerical illustration, not the proof.

The comparison target $E_{xy}=-\cos(\theta_x-\theta_y)$ with $\theta_A=(0,\pi/2)$ and $\theta_B=(\pi/4,-\pi/4)$ gives $S=-2\sqrt2$. The constructed target uses uniform single-station marginals, independent of the remote setting. A separate PR-box table gives $S=4$ with the same marginal-independence property; a signalling table also gives $S=4$ but changes station A's marginal by one when station B's setting changes. The three cases show that marginal independence alone permits a wider correlation range than local factorisation. The cosine table is a comparison distribution, not a derivation from the contact model.

The experimentally discriminating object is therefore the full conditional table and its protocol, not the scalar $S$ alone. A model must specify how the shared preparation state, local setting, local response, propagation between stations and registration event combine to produce each entry of $p(a,b\mid x,y)$. The algebra identifies constraints on such a model while leaving the physical mechanism to a separately derived response law.

### 51.1.1 Timing constraint for a relay account

If a setting choice at one station could influence an outcome at the other only through a relay of speed $v$, a necessary kinematic condition is

$$v\ge v_{\min}=\frac{D}{\delta},\qquad \frac{v_{\min}}{c}=\frac{D}{c\delta}, \tag{51.4}$$

where $D$ is station separation and $\delta$ is the interval from setting choice to fixed outcome. For $D=400$ m and $\delta=100$ ns, equation (51.4) gives $v_{\min}/c=13.34$; a relay limited to $c$ cannot traverse that distance during that interval. At 10 m and 100 ns the ratio is 0.3336, so a relay at $c$ can arrive within the interval. These comparisons apply to the stated timing geometry. A full account also needs setting-generation, propagation and detection timestamps, plus the distributional prediction.

With $n$ independent trials per setting pair and an estimator $\hat E_{xy}$, the chapter's planning approximation is $\sigma_S\simeq\sqrt{2/n}$ for the selected target. The gap above the local deterministic limit is $\Delta=2\sqrt2-2$. Requiring $\Delta/\sigma_S=5$ gives

$$n=2\left(\frac{5}{2\sqrt2-2}\right)^2=72.85. \tag{51.5}$$

The integer planning count is 73 trials per pair under this variance approximation. The registered four-setting simulation uses 1000 trials per pair and returns $S=-2.81200\pm0.04497$ for the constructed target, while an equal mixture of two local vertices returns $1.97000\pm0.04469$. Both uncertainties describe the instrument's seeded samples. A real protocol would estimate uncertainty from its outcome records and preserve dependencies introduced by shared calibration, drift or event selection.

## 51.2 Finite-sample estimator and covariance

For each setting pair, let $X_i=a_ib_i\in\{-1,+1\}$ be the trial product. With independent identically distributed outcomes, $\widehat E=n^{-1}\sum_iX_i$ is unbiased and

$$\operatorname{var}(\widehat E)=\frac{1-E^2}{n}. \tag{51.6}$$

If the four setting-pair estimates are independent, then

$$\operatorname{var}(\widehat S)=\frac1n\sum_{xy}(1-E_{xy}^2). \tag{51.7}$$

For the cosine comparison table, each $|E_{xy}|=1/\sqrt2$, so the sum contains four terms of $1/2$ and gives $2/n$, recovering the planning approximation used in (51.5). For other tables, the exact plug-in variance uses each pair's own estimated correlator. Shared run drift, common source fluctuations or outcome-dependent event selection introduce covariance terms $2\operatorname{cov}(\widehat E_i,\widehat E_j)$ into (51.7); treating setting pairs as independent would then misstate the uncertainty.

The estimator also depends on the trial inclusion rule. If every setting assignment generates one recorded binary outcome at each station, the setting-pair table has a fixed denominator. If a trial can be absent because of detector registration, the conditional table uses a selected subset and the inclusion probability becomes part of the model. Reporting the four denominators, the joint event rule and the outcome coding allows reconstruction of each $\widehat E_{xy}$ and its uncertainty. A pooled total trial count cannot recover setting imbalance or outcome-dependent selection.

Random setting assignment and outcome registration need a shared timing ledger. For each trial, the record should carry setting-generation time, station-local outcome time, event identifier, detector state and any exclusion reason. A relay-speed comparison such as (51.4) uses the interval between setting availability and the fixed outcome event; timestamp uncertainty widens the admissible interval. If independent timing errors have standard uncertainties $u_s$ and $u_o$, the interval variance is $u_\delta^2=u_s^2+u_o^2$ under the independence assumption. The geometric threshold then propagates as $d\ln v_{\min}=d\ln D-d\ln\delta$, so an interval error directly changes the inferred relay-speed requirement.

This protocol layer completes the route from an algebraic table to an experimental statistic. The joint distribution fixes ideal correlators; the assignment sequence determines which conditional rows receive trials; detector response maps physical events to recorded signs; the estimator maps records to $\widehat S$; and the covariance model sets the uncertainty. Agreement at one layer does not substitute for specification at the next.

## 51.3 Input ledger

| Quantity | Provenance | Label |
|---|---|---|
| Correlation tables and strategies | Declared construction | CONSTRUCTION |
| Trial draws | Fixed random stream | SYNTHETIC |
| $S$ and trial planning | Companion | COMPUTED |

## The next horizon

- Derive detector mode response and calibration (A), then register the setting-to-record chain with measured apparatus data (A).

**Implementation.** The executed instrument met all 26 registered checks. Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch51_measurement_and_enmeshment -Promote`.

**Exercises.** (1) Compute $S=E_{00}+E_{01}+E_{10}-E_{11}$ from a supplied table. (2) Which additional records turn a correlation construction into an apparatus result? Settings, event rules, timing, calibration and raw outcomes.

## Results and connections

Chapter 52 separates mode geometry, population rules and boundary response in thermal calculations.
