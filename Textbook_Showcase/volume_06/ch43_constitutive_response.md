# Chapter 43 — Constitutive Response

*Volume VI — Sz, Pressure History and Coupled Ratios.* Edition of 18 November 2026. $S$ is the state coordinate, $\eta$ denotes controls, $J$ is a throughput vector, $\lambda$ are constraint multipliers, and $S_{kj}=\partial y(t_k)/\partial\theta_j$ is an output sensitivity matrix. Executable companion: [`examples/ch43_constitutive_response.cpp`](../examples/ch43_constitutive_response.cpp). Output: [`validation/ch43_output.txt`](../validation/ch43_output.txt), 19 checks.

## 43.1 Constitutive map and progression law

Compatibility relations constrain the admissible response $Q_i(S)$; a constitutive law selects a route through that set. Write $Q_i=Q_i(S;\eta)$ separately from progression $dS/d\tau=F_S(S,\eta)$. The first determines correlated changes; the second determines progression rate. A calibrated ladder can constrain the former without fixing elapsed duration or the operator controlling the latter.

For output vector $y$ and parameters $\theta$, local identifiability depends on rank and conditioning of $S_{kj}=\partial y(t_k)/\partial\theta_j$ after known symmetries are removed. A nearly singular sensitivity matrix means distinct parameter changes produce nearly indistinguishable outputs.

For $y(t)=ae^{-bt}+ce^{-dt}$ with $\theta=(a,b,c,d)=(1,1,1,1+\Delta)$ at $t_k=0.2k$, $k=1\ldots10$, the condition numbers are $4.36\times10^2$, $2.80\times10^5$ and $2.75\times10^8$ for $\Delta=1,0.1,0.01$. At $\Delta=0$, two response components coincide; the two smallest singular values are $5.30\times10^{-17}$ and $9.06\times10^{-17}$, against largest singular value 2.339. The model loses two independent directions at exact coincidence and becomes poorly conditioned as the components approach one another.

At $\Delta=0.1$, duplicating the same ten sampling times leaves condition number $2.8023\times10^5$. Adding ten later samples $t=4,4.5,\ldots,8.5$ lowers it to $5.9584\times10^4$, a factor 4.70. New measurements help when new times separate response directions; repeated samples strengthen existing directions without changing their relative geometry.

## 43.2 Constrained allocation and dual response

For a supplied functional $F(J,X)$ under $CJ=b$, the Lagrangian is $\mathcal L=F+\lambda^T(CJ-b)$. Stationarity gives

$$\nabla_JF+C^T\lambda=0,\qquad \frac{\partial F^*}{\partial b}=-\lambda. \tag{43.1}$$

The multiplier is the marginal change of the constrained optimum with respect to the constraint level. For the known case $F=\tfrac12(J_1^2+J_2^2)$, $J_1+J_2=1$, the solution is $J=(1/2,1/2)$, $\lambda=-1/2$ and $F^*=1/4$.

For a four-channel positive-definite quadratic and two constraints, the computed optimum is $J=(0.210365,0.511900,-0.023033,0.300768)$, $\lambda=(-0.549290,-0.973820)$ and $F^*=0.15862572$. Stationarity and constraint discrepancies are $2.2\times10^{-16}$. Central differences of $F^*$ with respect to the constraint levels match $-\lambda_i$ within $1.8\times10^{-12}$. The negative third component shows that a throughput sign convention must explicitly allow or constrain reverse flow.

## 43.3 Reference-model contract and input ledger

State: channel vector $J$ and parameter vector $\theta$. Allocation solver: KKT linear system for a declared quadratic functional. Identifiability solver: analytic sensitivity matrix and one-sided Jacobi singular values. Ledger: stationarity, constraint discrepancies, singular values and condition number. Validation: two-channel known solution and analytic parameter coincidence. Sensitivity: component separation $\Delta$ and observation times control conditioning. Domain: parameterized response curves; no material measurement is included.

| Quantity | Provenance |
|---|---|
| Quadratic functional and channel matrix | CONSTRUCTION: SYNTHETIC |
| Exponential response curve and sample times | CONSTRUCTION: SYNTHETIC |
| KKT stationarity and envelope identity | DERIVED |
| Optimum, singular values and condition numbers | COMPUTED |

## 43.4 The next horizon

- **K:** derive the physical contact functional and allowed throughput signs; replace the quadratic allocation form.
- **Z:** derive $F_S(S,\eta)$ and the constitutive map from one response operator; distinguish state path from progression rate.
- **A:** design measurements that maximize sensitivity separation; reduce parameter covariance.
- **K:** join material sectors through a measured interface law; identify couplings and reservoir balances.

## 43.5 Implementation and verification

Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch43_constitutive_response -Promote`. The executed instrument met all 19 registered checks. Allocation and response models print `[SYNTHETIC]`.

## 43.6 Exercises with answers

1. **Why is $\partial F^*/\partial b=-\lambda$?** The envelope derivative leaves only the explicit $-\lambda^Tb$ term at the stationary optimum.
2. **Solve the two-channel case.** Equal channels give $J_1=J_2=1/2$, $\lambda=-1/2$, $F^*=1/4$.
3. **Why does duplicate sampling preserve condition number?** It multiplies $S^TS$ by two and all singular values by $\sqrt2$.
4. **What happens at $\Delta=0$?** The two exponentials coincide and parameter directions become rank-deficient.
5. **Which samples improved conditioning?** Later times from 4 through 8.5, reducing the condition number by factor 4.70.

## 43.7 Results and connections

The chapter turns constraint compatibility into measurable operator requirements: identifiability, measurement design and dual marginal response. Chapter 44 applies coupled-state reasoning to thermal recurrence and spectral ratios.
