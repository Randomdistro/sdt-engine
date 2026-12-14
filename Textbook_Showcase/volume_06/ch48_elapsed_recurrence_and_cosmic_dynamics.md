# Chapter 48 — Elapsed Recurrence and Cosmic Dynamics

*Volume VI. Edition of 18 November 2026. Companion and output: [`ch48_elapsed_recurrence_and_cosmic_dynamics.cpp`](../examples/ch48_elapsed_recurrence_and_cosmic_dynamics.cpp), [`ch48_output.txt`](../validation/ch48_output.txt).* State relations specify configurations; progression laws specify traversals.

## 48.1 Duration and cycle count

For state coordinate $S$, progression rate $F_S=dS/d\tau$, and tick ratio $C=d\tau/dt$, elapsed remote duration is

$$\Delta t=\int_{S_0}^{S_1}\frac{dS}{C(S)F_S(S)}. \tag{48.1}$$

The integral requires a domain on which the denominator stays finite and nonzero. Registered analytic cases reproduce $2\ln2$, logarithmic growth toward a zero of $C$, and the finite truncated integral approaching a zero of $F_S$. For relay interval $\Delta\tau_{\rm hop}$, the two consistent cycle counts are $N=T_r/(\Delta\tau_{\rm hop}/C)=CT_r/\Delta\tau_{\rm hop}$. With $C=0.9$, $10^{-15}$ s and $10^{-6}$ s, both equal $9\times10^8$; mixing conventions introduces factors $1/C$ or $C$.

The integral follows from the two differential definitions $F_S=dS/d\tau$ and $C=d\tau/dt$. Wherever both are nonzero,

$$\frac{dt}{dS}=\frac{dt}{d\tau}\frac{d\tau}{dS}=\frac{1}{C(S)F_S(S)}. \tag{48.2}$$

Integration along the selected route yields equation (48.1). For constant $C$ and $F_S$ over a state interval of width $\Delta S$, this reduces to $\Delta t=\Delta S/(CF_S)$. The closed form provides a unit and scaling check for variable-rate calculations. Rescaling $F_S$ by a positive constant rescales the elapsed duration inversely; rescaling $C$ does the same. A rate law therefore carries the chronology, while a state relation alone carries no duration.

The endpoint behavior can be read from the local order of a zero. If $C(S)F_S(S)\sim A(S_*-S)^q$ as $S$ approaches an endpoint $S_*$, the integrand scales as $(S_*-S)^{-q}/A$. A finite endpoint contribution occurs for $q<1$; $q=1$ gives logarithmic divergence, and $q>1$ gives a stronger power divergence. The registered cases $C=1-S$ and $F_S=1-2S$ have simple zeros and logarithmic growth on one-sided intervals. A route crossing a zero changes the sign of the denominator and cannot be assigned a single monotone elapsed duration by equation (48.1). The route must be divided into domains, with a physical continuation rule at the zero.

The companion scans the product $CF_S$ before integration. Such a scan detects sampled sign changes and zeros. A numerical scan is a domain guard, not a proof that an arbitrary oscillatory or discontinuous function has no missed zero; stronger guarantees require analytic bounds, interval arithmetic or a root-isolation method for the chosen functions. For the declared smooth reference functions, closed forms provide the independent checks.

For a varying cycle interval, the count is an integral over the same local progression variable. If one relay cycle occupies $\Delta\tau_{\rm hop}(\tau)$, then

$$N=\int\frac{dt}{\Delta\tau_{\rm hop}/C}=\int\frac{d\tau}{\Delta\tau_{\rm hop}(\tau)}. \tag{48.3}$$

The equality follows from $d\tau=Cdt$. With constant $C$ and constant hop interval, equation (48.3) becomes the two equal formulas stated above. Mixing a remote interval with a local hop interval applies the conversion factor twice or omits the conversion; for $C=0.9$, the registered mixed counts differ from the consistent count by factors $1/C$ and $C$.

## 48.2 Progression law and acoustic scale

Consider a two-reservoir reference model with positive state space $T_1>0,T_2>0$ and equal heat capacities. Its operator is

$$\frac{dT_1}{d\tau}=-k(T_1-T_2),\qquad \frac{dT_2}{d\tau}=+k(T_1-T_2). \tag{48.4}$$

Adding the equations gives $d(T_1+T_2)/d\tau=0$. Defining the mean $m=(T_1+T_2)/2$ and separation $\Delta=T_1-T_2$ gives

$$\frac{dm}{d\tau}=0,\qquad \frac{d\Delta}{d\tau}=-2k\Delta,\qquad \Delta(\tau)=\Delta_0e^{-2k\tau}. \tag{48.5}$$

The closed solution is exact for either sign of $k$, within the positive-temperature domain. For the registered initial state $(400,300)$ and $k=+0.7$, the separation contracts from 100 to 6.081006 at $\tau=2$. For $k=-0.7$, the separation grows to 405.519997 at $\tau=1$. The conserved sum remains 700 in both cases. Conservation constrains the state path but does not select the sign of progression.

The product changes according to

$$\frac{d}{d\tau}\ln(T_1T_2)=k\frac{(T_1-T_2)^2}{T_1T_2}. \tag{48.6}$$

This follows by differentiating the two logarithms and substituting equation (48.4). For positive temperatures, the sign matches $k$ except at equality, where the derivative vanishes. The function $\ln T_1+\ln T_2$ rises under $k>0$ and falls under $k<0$ for unequal reservoirs. The result characterizes this declared operator and its positive state space; a conserved sum does not impose the sign of $k$.

When $k<0$ and $T_1>T_2$, the colder reservoir reaches zero at

$$\tau_*=\frac{1}{2|k|}\ln\!\left(\frac{T_1(0)+T_2(0)}{T_1(0)-T_2(0)}\right). \tag{48.7}$$

For the registered state and coefficient, equation (48.7) gives $\ln7/1.4=1.389936$. The reference model's positive-temperature domain ends there. Continuing the algebraic solution through zero would leave the declared state space; an additional operator or boundary rule would be needed for a physical continuation.

The release-acoustics construction recomputes a present-equivalent scale of 145.8335 Mpc, ratio 0.9921 to the observed 147 Mpc. Its chain can be displayed as

$$n_\gamma=16\pi\zeta(3)\left(\frac{k_BT_0}{hc}\right)^3,\quad n_{b,0}=\eta_{\rm BBN}n_\gamma,\quad \rho_{\rm rad}=\frac{a_{\rm rad}T_0^4}{c^2},\quad N=\frac{n_{b,0}m_p}{\rho_{\rm rad}}, \tag{48.8}$$

$$n_b=n_{b,0}N^3,\quad c_s=\frac{c}{\sqrt{3(1+3/4)}},\quad \Gamma_{\rm esc}=c\sqrt{\frac{8\pi}{3}\,\kappa n_b},\quad L_{\rm eq}=\frac{c_s}{2\Gamma_{\rm esc}},\quad L_0=NL_{\rm eq}. \tag{48.9}$$

Here $\eta_{\rm BBN}=6.1\times10^{-10}$ and $\kappa$ is the stored per-baryon resistance coefficient. The executed values are $n_\gamma=4.107268\times10^8\ {\rm m}^{-3}$, $n_{b,0}=0.2505434\ {\rm m}^{-3}$, $N=902.165776$, $c_s=1.308402\times10^8\ {\rm m\,s}^{-1}$, $\Gamma_{\rm esc}=1.311564\times10^{-14}\ {\rm s}^{-1}$, and $L_{\rm eq}=4.987943\times10^{21}$ m. The product $L_0=NL_{\rm eq}$ is $4.499951\times10^{24}$ m or 145.8335 Mpc. The independent evaluation matches the engine output; the 147 Mpc observed scale enters only in the subsequent comparison.

The dependence on the named inputs follows by substitution. With constants other than $T_0$, $\eta_{\rm BBN}$ and $\kappa$ held fixed, $n_\gamma\propto T_0^3$, $n_{b,0}\propto\eta_{\rm BBN}T_0^3$, $\rho_{\rm rad}\propto T_0^4$, and hence $N\propto\eta_{\rm BBN}/T_0$. Equation (48.9) then gives $n_b\propto\eta_{\rm BBN}^4$ and

$$L_0\propto c_s\,T_0^{-1}\eta_{\rm BBN}^{-1}\kappa^{-1/2}. \tag{48.10}$$

This scaling identifies the sensitivity structure without assigning uncertainty widths. In logarithmic form, $d\ln L_0=d\ln c_s-d\ln T_0-d\ln\eta_{\rm BBN}-\tfrac12d\ln\kappa$. Shared provenance between the BBN abundance, FIRAS temperature and stored coefficient must be represented by covariance when a combined uncertainty is computed.

Using the observed 147 Mpc scale, the loaded speed $c/\sqrt{5.25}$ gives a compatibility duration of 1098.6 Myr; the separate $c/\sqrt3$ convention gives 830.43 Myr. Using the computed 145.8335 Mpc scale instead gives 1089.9 and 823.8 Myr, respectively. Both pairs are scale-over-speed calculations. Since $t=L/c_s$, changing the assumed scale changes the result in direct proportion at fixed speed. The ratio of the two duration conventions is $\sqrt{1.75}=1.322876$, exactly the inverse ratio of their speeds. Neither arithmetic operation integrates a history $c_s(t)$ over time. An integrated sound horizon requires an epoch-dependent speed and the corresponding progression law.

## 48.3 Input ledger

| Quantity | Provenance | Label |
|---|---|---|
| CODATA/FIRAS constants | Measurement chain | MEASURED-INPUT |
| BBN abundance | External abundance input | OBSERVED |
| Stored length scale | Engine value | CALIBRATED(1) |
| Reservoir rates and temperatures | Declared fixtures | CONSTRUCTION |
| Present-equivalent scale | Release model | COMPUTED |

## The next horizon

- Derive $F_S$ and $C$ from contact dynamics (Z, K), then integrate time-varying acoustic response (C).

**Implementation.** The executed instrument met all 34 registered checks. Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch48_elapsed_recurrence_and_cosmic_dynamics -Promote`.

**Exercises.** (1) Evaluate (48.1) for $C=1-S/2$, $F_S=1$, $S\in[0,1]$: $2\ln2$. (2) Show conservation: add the two reservoir equations; the right-hand sides cancel.

## Results and connections

Volume VII examines the mechanical and statistical correspondences that use the progression quantities defined here.
