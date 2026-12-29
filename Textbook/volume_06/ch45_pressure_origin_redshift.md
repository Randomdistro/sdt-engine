# Chapter 45 — Pressure-Origin Redshift

*Volume VI — Sz, Pressure History and Coupled Ratios.*
Draft of 10 November 2026. Notation: $z_e$, $z_o$ the depths $\mathrm{Om}/r$ at emitter and observer (a defined geometric ratio; the identification with a pressure or a slowing is not made here); $C=e^{-z}$ the tick-rate ratio of `depth_closure::clock_rate`; $z_A=z_e-z_o$ the engine's `z_spectral`; $z_B$ the tick-rate-ratio form (45.1). Executable companion: `Textbook/examples/ch45_pressure_origin_redshift.cpp`; pre-registration and captured output in `Textbook/validation/`. No measured shift is read. The solar constants $R_\odot$ and AU (IAU) and the engine's `bridge::koppa_Sun` are used for one matched example.

## 45.1 Emitter, route and observer

Define the measured spectral shift as $z_{\rm spec}=\lambda_{\rm obs}/\lambda_{\rm reference}-1$, where the reference transition is specified in the observer's local state. Four entries are kept apart: the source recurrence, the transported recurrence count, the route, and the detector response. A pressure-dependent relay medium can change the emitter's and the observer's rulers without a cumulative wavelength loss along an unobstructed path. The recovered CR07 branch preserves the transported count, so that static endpoint transformations telescope; absorption and material re-emission are separate events with new boundary conditions; a path-integrated compounding strain law cannot be added to that branch without changing its premise.

**Count bookkeeping (T4).** An emitter with local frequency $f_e$ puts $N=f_eC_e\Delta t$ cycles into a remote window $\Delta t$. An observer who counts those $N$ cycles in their own duration $C_o\Delta t$ has $f_o=N/(C_o\Delta t)$, so $f_e/f_o=C_o/C_e$. Executed with $f_e=5\times10^{14}$ Hz and $\Delta t=10^{-9}$ s, the identity holds to the arithmetic floor. A deeper emitter ($z_e>z_o$) gives a positive shift and a shallower one gives a negative shift, both registered and met.

## 45.2 Two conventions for the depth comparison

The engine's depth difference $z_e-z_o$ (`z_spectral`) is convention A. The tick-rate ratio gives convention B (`spectral_shift`),

$$1+z_{\rm spec}=\frac{C_o}{C_e}=e^{z_e-z_o},\qquad z_B=e^{z_e-z_o}-1. \tag{45.1}$$

The two are one law read on two scales: $z_A=\ln(1+z_B)$ exactly. Depth differences add, count ratios multiply, and the logarithm carries one into the other. Both are conditional on the frequency and tick-rate transport convention that has been specified.

**Difference (T1).** $\ln(1+z_B)=z_A$ holds to $2.2\times10^{-16}$ over $z_e\in\{10^{-6},10^{-3},0.1,0.3,0.9\}$ and $z_o\in\{0,z_e/2\}$, and $z_B/z_A=1+\tfrac12z_A+\tfrac16z_A^2+\cdots$ depends on the depth difference alone. At the solar surface $z_e=2.123108\times10^{-6}$ the two differ by $1.061555\times10^{-6}$ of the shift (an absolute difference of $2.25\times10^{-12}$ in $z$); at $z_e=0.3$ they differ by $16.6$ per cent; at $z_e\approx0.0199$ they differ by 1 per cent. They agree to first order and part at second.

**Composition (T2).** For states $A,B,C$ with depths $(0.30,0.12,0.02)$ and $z_{XY}$ the shift from emitter $X$ to observer $Y$:

| | convention A | convention B |
|---|---|---|
| additive: $z_{AB}+z_{BC}-z_{AC}$ | $0$ | $-0.02074153$ |
| multiplicative: $(1+z_{AB})(1+z_{BC})-(1+z_{AC})$ | $0.018=z_{AB}z_{BC}$ | $0$ |

Convention B composes multiplicatively and convention A additively, each as the other requires. The CR07 branch (octaves, $1+z=2^{\Delta n}$) composes multiplicatively, so (45.1) is the shift to compare with a line, and its octave count is $\Delta n=(z_e-z_o)/\ln2$. This is a consistency statement; a derivation of the transport from the contact mechanism remains (R45.2).

**First-order agreement (T3).** Scaling the depths $(0.1,0.03)$ by $s=10^{-3},10^{-2},10^{-1}$ gives relative differences $3.5001\times10^{-5}$, $3.5008\times10^{-4}$, $3.5082\times10^{-3}$, a log-log slope of $1.0005$ (registered between $0.99$ and $1.02$); the difference is first order in the depth difference.

**Strong depth (T5).** The shift is finite and the tick rate positive at every finite depth: $z_B(1,0)=e-1=1.718$ at $r_e=\mathrm{Om}$, and $z_B$ grows without limit only as $z_e\to\infty$. The two forms separate most where the depth difference is largest.

## 45.3 One matched experiment

The emitter is the solar surface, $z_e=\varpi_\odot/R_\odot=2.123107587\times10^{-6}$ with $\varpi_\odot$ the engine's `bridge::koppa_Sun`; the observer is at 1 AU, $z_o=\varpi_\odot/\mathrm{AU}=9.873442\times10^{-9}$. Computed before any measured shift was consulted, the velocity equivalents $c\,z_{\rm spec}$ are

* convention A: $633.531658$ m/s,
* convention B: $633.532328$ m/s,

a difference of $6.69\times10^{-4}$ m/s, equal to $\tfrac12c\,(z_e-z_o)^2$ ($1.057\times10^{-6}$ of the shift). The conventions are indistinguishable by any solar-line measurement. They separate only where $z_e-z_o$ reaches the per-cent level (45.2).

## 45.4 Pressure is not a unique scalar proxy

The map $z_{\rm depth}=\mathrm{Om}/r$ is geometric. Identifying depth with $\Delta\sigma_{rr}/P_{\rm ambient}$ needs a constitutive derivation (Chapter 43), and equal temperatures do not guarantee equal directional stress. This chapter treats $z$ as the defined ratio only and does not compute a pressure.

## 45.5 Numerical note

Forming $z_B$ as $(C_o/C_e)-1$ subtracts 1 from a number within $10^{-6}$ of 1 at the solar depth and loses about ten digits (run 1 of the instrument; recorded in the pre-registration). The form `expm1`$(z_e-z_o)$ is stable and is used for the run of record.

## 45.6 Input ledger and residuals

| quantity | value | label |
|---|---|---|
| depths $z_e$, $z_o$ | defined ratios $\mathrm{Om}/r$ | CONSTRUCTION (defined geometric ratio) |
| $\varpi_\odot$ (`koppa_Sun`) | `bridge` | MEASURED-INPUT (stored: $R_\odot/k_\odot^2$ with the four-digit speed ratio $k_\odot=686.3$, scaled from planetary orbital speeds; neither $G$, a mass nor the stored $\ell_P$ enters; Chapter 39 ledger) |
| $R_\odot$, AU | `measured` | IAU values |
| $C=e^{-z}$ | `clock_rate` | the engine's tick-rate ratio (first-order coefficient GOM22; exponential form from the composition rule, Chapter 3) |
| (45.1) and the two shifts | Section 45.2 | COMPUTED |

**Residuals.**

* **R45.1 — the depth to pressure map.** No constitutive relation between $\mathrm{Om}/r$ and a pressure or stress is derived.
* **R45.2 — the transport.** That the transported count is preserved, so that the shift is $C_o/C_e$, is a premise of the CR07 branch and is not derived from the contact mechanism.
* **R45.3 — the route.** No route term is computed; the CR07 branch sets it to zero for an unobstructed static path and absorption/re-emission paths were not examined.
* **R45.4 — observer reference.** The reference transition in the observer's local state, and the detector response, are specified but not computed.
* **R45.5 — first-order readings.** `z_spectral` returns the depth difference; the shift itself is `spectral_shift`. A caller who reads the first as the second at strong depth is wrong by $\tfrac12(z_e-z_o)$ of the shift.

## 45.7 Implementation and verification

```
powershell -File Textbook\tools\tb_run.ps1 -Stem ch45_pressure_origin_redshift
```

Criteria were registered in `Textbook/validation/ch45_PRE_REGISTRATION.md` before the instrument existed. Run 1 (`ch45_run1_output.txt`) failed four criteria through cancellation: the product form of $z_B$ lost digits at shallow depth, and two registered quantities were differences of near-equal numbers whose floating-point floor exceeds the registered $10^{-12}$ (a registration error). Both are recorded in the pre-registration; the criteria were evaluated in their equivalent cancellation-free forms and not retuned. Run 2 (`ch45_run2_output.txt`) met every criterion. The criteria that depend on the closure were amended for $e^{-z}$; run 3 (`ch45_run3_output.txt`) met every criterion and is the run of record.

## 45.8 Exercises and answers

**Exercise 1.** A neutron-star-like depth $z_e=0.2$ observed from $z_o=0$: what are $z_A$ and $z_B$?

*Answer.* $z_A=0.2$; $z_B=e^{0.2}-1=0.2214$.

**Exercise 2.** Show that $z_B/z_A$ depends only on $z_e-z_o$.

*Answer.* With $\Delta=z_e-z_o$, $z_B/z_A=(e^{\Delta}-1)/\Delta=1+\tfrac12\Delta+\cdots$.

**Exercise 3.** Why does (45.1) compose multiplicatively?

*Answer.* $(1+z_{AB})(1+z_{BC})=\dfrac{C_B}{C_A}\dfrac{C_C}{C_B}=\dfrac{C_C}{C_A}=1+z_{AC}$.

**Exercise 4.** Find the depth difference at which the two conventions differ by 1 per cent.

*Answer.* $\tfrac12\Delta+\tfrac16\Delta^2=0.01$ gives $\Delta=0.0199$.

**Exercise 5.** Why does the product form lose digits for the Sun?

*Answer.* $e^{z_e-z_o}$ differs from 1 by about $2\times10^{-6}$; subtracting 1 from a double-precision number near 1 leaves about $10^{-16}/2\times10^{-6}\approx5\times10^{-11}$ relative accuracy.

**Exercise 6.** What bounds $z_B$ for a deeper emitter?

*Answer.* Nothing in (45.1): $z_B$ is finite at every finite depth and grows without limit as $z_e\to\infty$; the domain of the engine's tick-rate function is $z\ge0$.

## 45.9 Scope

Established: the count bookkeeping and sign of the shift; the exact relation of the two conventions, $z_A=\ln(1+z_B)$; their first-order agreement and second-order difference; that (45.1) composes multiplicatively and the engine's difference form additively; the solar example in both conventions, differing by $6.7\times10^{-4}$ m/s.

Not established: the transport of the count from the contact mechanism (R45.2), the depth to pressure map (R45.1), a route term (R45.3), the observer reference and detector response (R45.4).

*Where it leads.* Chapter 46 asks when the hydrogen boundary ratio $\mathrm{Om}_H/R_p$ reaches the proton boundary.
