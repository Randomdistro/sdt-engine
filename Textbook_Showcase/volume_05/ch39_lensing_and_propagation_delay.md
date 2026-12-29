# Chapter 39 — Lensing and Propagation Delay

*Volume V — Bodies, Fields and Propagation.* Edition of 18 November 2026. $z=\varpi/r$ is a geometric depth ratio; $c_{\rm far}$ is far-frame relay speed, $n=c_\infty/c_{\rm far}$, $b$ is impact parameter and $x=\varpi/b$. Executable companion: [`examples/ch39_lensing_and_propagation_delay.cpp`](../examples/ch39_lensing_and_propagation_delay.cpp). Output: [`validation/ch39_output.txt`](../validation/ch39_output.txt), 17 checks. No measured delay or deflection is loaded.

## 39.1 Delay from the relay profile

For a stationary relay-speed profile, path time is $t=\int ds/c_{\rm far}$. The engine profile is

$$c_{\rm far}=c_\infty e^{-2z},\qquad \frac1{c_{\rm far}}=\frac1{c_\infty}\big(1+2z+2z^2+\tfrac43z^3+\cdots\big). \tag{39.1}$$

The first-order excess is $\Delta t=(2/c_\infty)\int z\,ds$. For a straight path with impact parameter $b$ and endpoint distances $s_1,s_2$,

$$\int\frac{ds}{\sqrt{b^2+s^2}}=\operatorname{asinh}(s_1/b)+\operatorname{asinh}(s_2/b). \tag{39.2}$$

For distant endpoints, $s_i\simeq r_i$, this gives $\Delta t=(2\varpi/c)\ln(4r_1r_2/b^2)$. At a grazing solar path with $r_1=1$ AU, $r_2=1.524$ AU, $b=R_\odot$, the engine source-length convention $\varpi_\odot=1477.046$ m gives delay $1.2365726\times10^{-4}$ s one way. Using the mass-derived $GM_\odot/c^2=1476.625039$ m instead gives $1.2362202\times10^{-4}$ s. The exact-endpoint first-order form differs by $6.16\times10^{-7}$ relative. Round-trip first-order delay is 247.314 $\mu$s under the engine convention. The exact integrand exceeds first order by $6.5563\times10^{-11}$ s, matching the second-order term to $9.0\times10^{-7}$ relative; the remainder is $5.9\times10^{-17}$ s.

## 39.2 Bending from the same index

At weak depth, $n\simeq1+2z$. Integrating the transverse gradient gives

$$\alpha\simeq\int_{-\infty}^{\infty}\frac{2\varpi b\,ds}{(b^2+s^2)^{3/2}}=\frac{4\varpi}{b}. \tag{39.3}$$

For a spherically symmetric index and periapsis $r_0$, with $b=n(r_0)r_0$, the Bouguer integral is

$$\alpha=2\int_{r_0}^{\infty}\frac{b\,dr}{r\sqrt{n^2r^2-b^2}}-\pi. \tag{39.4}$$

The numerical integral gives zero deflection for constant $n$ to $1.01\times10^{-10}$ and $1.99996\times10^{-4}$ rad for $n=1+\epsilon/r$, $\epsilon=10^{-4}$, against $2\epsilon/b=1.99980\times10^{-4}$. The active profile fit at $x=10^{-3},2\times10^{-3},4\times10^{-3}$ gives $c_1=4.0000014$, $c_2=12.5636$, $c_3=49.43$ in $\alpha=c_1x+c_2x^2+c_3x^3$. At the solar limb, the engine source length $\varpi_\odot=1477.046$ m gives $4\varpi_\odot/R_\odot=8.4924\times10^{-6}$ rad, or 1.75169 arcsec; the mass-derived $1476.625039$ m gives 1.75118 arcsec.

## 39.3 Strong-depth branch sensitivity

An alternative profile $c_{\rm far}/c_\infty=1-2z$ shares the first-order index $n=1+2z+O(z^2)$ with (39.1), while changing the quadratic coefficient: $1/(1-2z)=1+2z+4z^2+\cdots$. For $n=1+2z+az^2$, fitted second-order bending coefficient follows $c_2\simeq\pi(a+2)$: values are 12.5642, 15.7042 and 18.8398 for $a=2,3,4$. Adjacent differences agree within 1%; $c_1=4$ across the three cases. The active profile has $a=2$ and the alternate $a=4$, so they differ by $\Delta c_2=6.27616\simeq2\pi$.

At the solar limb $x=2.12\times10^{-6}$, the bending difference is $2.829\times10^{-11}$ rad, or $5.835\times10^{-6}$ arcsec. The second-order delay difference is $6.572\times10^{-11}$ s (66 ps) one way. The current limb observables therefore provide an extremely small branch difference at this order. A higher-depth path or independent local-duration response would amplify discrimination.

## 39.4 Input ledger and model contract

State: relay-speed profile and ray path. Rule: integrate inverse speed for delay and transverse index gradient for bending. Numerical method: straight-path analytic integral plus Bouguer quadrature with 4000 panels. Ledger: delay orders, bending coefficients and branch differences. Validation: exact path integral and constant-index ray. Domain: weak-depth straight-path expansion for (39.2)–(39.3), spherical stationary profile for (39.4).

| Quantity | Provenance |
|---|---|
| Solar source length and radius | MEASURED-INPUT: stored engine values |
| Active relay profile | CONSTRUCTION: engine profile |
| Alternative quadratic profiles | CONSTRUCTION: SYNTHETIC branch family |
| Delay and bending integrals | DERIVED / COMPUTED |
| Solar-limb branch differences | COMPUTED |

## 39.5 The next horizon

- **P:** jointly predict delay and bending from one source and relay profile; remove separate observable fits.
- **K:** measure or derive local-duration response and compare with far-frame propagation; select the quadratic profile.
- **S:** include solar finite extent, quadrupole and plasma response in a measured-path comparison.
- **P:** use a higher-depth path with a larger $x$ to increase second-order branch separation.

## 39.6 Implementation and verification

Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch39_lensing_and_propagation_delay -Promote`. The executed instrument met all 17 registered checks. Epsilon-index and polynomial profile fixtures print `[SYNTHETIC]`.

## 39.7 Exercises with answers

1. **What coefficient multiplies the first-order depth in $1/c_{\rm far}$?** Two, from the expansion of $e^{2z}$.
2. **What is the weak-depth bending coefficient?** $4\varpi/b$.
3. **Why do two profiles share first-order bending?** Both have $n=1+2z+O(z^2)$.
4. **What is $\Delta c_2$ for $a=2$ and $a=4$?** Approximately $2\pi$.
5. **How large is the second-order delay difference at the solar limb?** 66 ps one way.

## 39.8 Results and connections

Delay and bending emerge from one relay-speed profile; the quadratic response controls the first branch-sensitive correction. Chapter 40 applies source and propagation accounting to compact-object boundaries.
