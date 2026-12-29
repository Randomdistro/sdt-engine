# Chapter 45 — Pressure-Origin Redshift

*Volume VI — Sz, Pressure History and Coupled Ratios.* Edition of 18 November 2026. $z_e,z_o$ are geometric depth ratios $\mathrm{Om}/r$ at emitter and observer; $C=e^{-z}$ is the engine tick-rate ratio; $z_A=z_e-z_o$ is the additive convention; $z_B$ is the endpoint ratio convention. Executable companion: [`examples/ch45_pressure_origin_redshift.cpp`](../examples/ch45_pressure_origin_redshift.cpp). Output: [`validation/ch45_output.txt`](../validation/ch45_output.txt), 32 checks. No measured line shift enters.

## 45.1 Emitter, route and observer

Define spectral shift $z_{\rm spec}=\lambda_{\rm obs}/\lambda_{\rm reference}-1$. A complete observation separates emitter recurrence, transported recurrence count, route, and detector response. For local emitter frequency $f_e$ over remote interval $\Delta t$, the cycle count is $N=f_eC_e\Delta t$. Counting those cycles in observer duration $C_o\Delta t$ gives $f_o=N/(C_o\Delta t)$ and

$$\frac{f_e}{f_o}=\frac{C_o}{C_e}. \tag{45.1}$$

For $C=e^{-z}$, endpoint ratio yields

$$1+z_B=\frac{C_o}{C_e}=e^{z_e-z_o},\qquad z_B=e^{z_e-z_o}-1. \tag{45.2}$$

The engine’s additive convention is $z_A=z_e-z_o$. Their exact relation is

$$z_A=\ln(1+z_B),\qquad z_B-z_A=\tfrac12z_A^2+\tfrac16z_A^3+\cdots. \tag{45.3}$$

They agree at first order and differ at second order. At solar surface depth $z_e=2.123108\times10^{-6}$ with $z_o=0$, relative difference is $1.061555\times10^{-6}$ and absolute difference is $2.253795\times10^{-12}$. For the matched surface-to-1-AU case below, using the actual nonzero observer depth, the absolute difference is $2.2329\times10^{-12}$. At $z_e=0.3$, the relative difference is 16.62%; at $z_e\approx0.0199$, it reaches 1%.

## 45.2 Composition selects a convention constraint

For states with depths $(z_A,z_B,z_C)=(0.30,0.12,0.02)$, convention B composes multiplicatively:

$$ (1+z_{AB})(1+z_{BC})=1+z_{AC}. \tag{45.4}$$

Convention A composes additively, $z_{AB}+z_{BC}=z_{AC}$. The computed cross-discrepancies are $-0.02074153$ for B’s additive sum and $0.018$ for A’s multiplicative product. Chapter 44’s octave branch uses multiplicative composition, making (45.2) consistent with that premise; its octave count is $(z_e-z_o)/\ln2$. The two conventions are one law read on two scales: depth differences add, count ratios multiply, and (45.3) carries one into the other. The transport operator still requires a native derivation.

For depth pairs $(0.1,0.03)$ scaled by $s=10^{-3},10^{-2},10^{-1}$, relative branch differences are $3.5001\times10^{-5}$, $3.5008\times10^{-4}$ and $3.5082\times10^{-3}$; log-log slope is 1.00050. At strong depth the shift stays finite at every finite depth: $z_B(1,0)=e-1=1.718$ at $r_e=\mathrm{Om}$, growing without limit only as $z_e\to\infty$.

## 45.3 Matched solar surface-to-AU calculation

Stored solar source length and radius give emitter depth $2.123107587\times10^{-6}$; at 1 AU observer depth is $9.873442323\times10^{-9}$. Velocity-equivalent shifts $cz$ are:

| Convention | Velocity equivalent |
|---|---:|
| A: $cz_A$ | 633.531658 m/s |
| B: $cz_B$ | 633.532328 m/s |
| Difference | 0.000669401 m/s |

The difference is $1.057\times10^{-6}$ of the shift. This solar-depth comparison has little branch leverage; per-cent-level emitter depth is the range where the conventions separate materially.

## 45.4 Depth and pressure

The map $z_{\rm depth}=\mathrm{Om}/r$ is geometric. A mapping from this ratio to radial stress or ambient pressure requires a constitutive law from Chapter 43. Equal temperatures alone do not determine equal directional stress. The current comparison tests endpoint algebra and count bookkeeping, not a pressure gradient.

## 45.5 Input ledger and model contract

State: emitter and observer depths, endpoint tick rates, recurrence count and measured spectral reference. Rule: declared endpoint convention and recurrence-count identity. Numerical method: cancellation-free form `expm1`$(z_e-z_o)$. Ledger: endpoint ratios, composition discrepancies, branch difference and velocity-equivalent scale. Domain: static endpoints and specified tick-rate transport convention; route and detector response require separate constitutive equations.

| Quantity | Provenance |
|---|---|
| Solar source length | MEASURED-INPUT: stored engine value |
| $R_\odot$, AU and $c$ | MEASURED-INPUT: IAU/SI values |
| Endpoint depth grid | CONSTRUCTION: SYNTHETIC |
| Convention relations and composition | DERIVED |
| Solar convention shifts | COMPUTED |
| Spectral line shift | Forward comparison task |

## 45.6 The next horizon

- **P:** derive recurrence transport from the contact mechanism; derive the preserved count that (45.1) assumes.
- **K:** derive a constitutive map from geometric depth to pressure and directional stress.
- **P:** include route, absorption/re-emission and detector response; connect endpoint ratios to an observed line.
- **A:** measure at a high-depth emitter where second-order branch differences increase.

## 45.7 Implementation and verification

Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch45_pressure_origin_redshift -Promote`. The executed instrument met all 32 registered checks. Endpoint grids and recurrence-count fixture print `[SYNTHETIC]`.

## 45.8 Exercises with answers

1. **At $z_e=0.2,z_o=0$, find both conventions.** $z_A=0.2$, $z_B=e^{0.2}-1=0.2214$.
2. **Derive (45.3).** Take the logarithm of (45.2), then expand $e^{z_A}-1$.
3. **Why does B compose multiplicatively?** The intermediate $C_B$ cancels in $(C_B/C_A)(C_C/C_B)$.
4. **What distinguishes the solar example?** Only 0.000669401 m/s separates the conventions.
5. **What extra law turns depth into pressure?** A constitutive stress response relating contact state to directional traction.

## 45.9 Results and connections

The chapter isolates endpoint convention, composition law and pressure interpretation. Chapter 46 follows hydrogen-proton boundary crossing and the changes required when source and observer domains differ.
