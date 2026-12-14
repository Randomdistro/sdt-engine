# Chapter 38 — Galactic Environments

*Volume V — Bodies, Fields and Propagation.* Edition of 18 November 2026. $\mathrm{Om}_{\rm eff}=v^2r/c^2$ is the source length inferred from circular speed; $\varpi_{\rm bar}$ is the stored total baryonic source length; $h_R$ is disc scale length. Executable companion: [`examples/ch38_galactic_environments.cpp`](../examples/ch38_galactic_environments.cpp). Output: [`validation/ch38_output.txt`](../validation/ch38_output.txt), 20 checks. The rotation table is OBSERVED compiled literature data.

## 38.1 Extended exponential disc

For a thin exponential disc with surface source density proportional to $e^{-r/h_R}$ and total source length $\varpi_d$, the inverse-square kernel gives

$$v^2(R)=\frac{2c^2\varpi_d}{h_R}y^2[I_0(y)K_0(y)-I_1(y)K_1(y)],\qquad y=\frac R{2h_R}. \tag{38.1}$$

At large radius, $v^2R/(c^2\varpi_d)$ approaches one with leading correction $9/(8y^2)$. Integral-evaluated Bessel functions reproduce the values at $y=1$ to $10^{-10}$; the Wronskian discrepancy is $4.44\times10^{-16}$. At $R=200h_R$, the computed ratio is 1.000112553 versus leading-correction value 1.000112500.

Compare the disc with a scalar enclosed-source approximation. The enclosed fraction is $m(R)=1-e^{-R/h_R}(1+R/h_R)$ and $v_{\rm sph}^2=c^2\varpi_d m(R)/R$. The disc/scalar speed-squared ratios at $R/h_R=0.5,1,2.2,5,10,20$ are 0.758, 1.052, 1.319, 1.247, 1.059 and 1.012. The computed peak is 1.345 at $2.90h_R$; the reported grid maximum is near $2.89h_R$. Geometry determines how a scalar enclosed-source reduction compares with the extended disc.

## 38.2 Effective source length from observed rotation

For an observed circular speed, $\mathrm{Om}_{\rm eff}=v^2r/c^2$ is a direct inference. The engine’s stored Milky Way table yields a log slope of $\ln\mathrm{Om}_{\rm eff}$ versus $\ln r$ of 0.9861 over nine points from 5 to 14 kpc. Selected values are:

| Radius | Speed | $\mathrm{Om}_{\rm eff}$ | $\mathrm{Om}_{\rm eff}/\varpi_{\rm bar}$ |
|---:|---:|---:|---:|
| 3 kpc | 235 km/s | $5.6881\times10^{13}$ m | 0.745 |
| 5 kpc | 228 km/s | $8.9238\times10^{13}$ m | 1.169 |
| 8.178 kpc | 229.2 km/s | $1.474\times10^{14}$ m | 1.931 |
| 14 kpc | 225 km/s | $2.4333\times10^{14}$ m | 3.187 |
| 25 kpc | 185 km/s | $2.9376\times10^{14}$ m | 3.847 |

The stored total baryonic source length is $7.636328\times10^{13}$ m. The observed speed curve therefore implies a growing effective source length over the outer disc. Reconstructing $v=c\sqrt{\mathrm{Om}_{\rm eff}/r}$ from the same table is an identity; the reconstruction maps the required radial response but does not predict it. Engine closure $zk^2=1$ holds to $4.44\times10^{-16}$ over 100 radii.

## 38.3 Baryonic exponential-disc reference

Assign the stored baryonic source length to a single exponential disc with $h_R=2.6$ kpc. This is a declared geometric construction; bulge, gas and arms are aggregated into the same disc. The comparison is:

| Radius | Disc speed | Table speed | Ratio |
|---:|---:|---:|---:|
| 5.0 kpc | 181.2 km/s | 228.0 km/s | 0.795 |
| 8.178 kpc | 173.2 km/s | 229.2 km/s | 0.756 |
| 11.0 kpc | 155.6 km/s | 230.0 km/s | 0.676 |
| 16.0 kpc | 127.0 km/s | 218.0 km/s | 0.583 |
| 25.0 kpc | 97.3 km/s | 185.0 km/s | 0.526 |

The construction peaks near $2.15h_R=5.6$ kpc and declines at larger radii. Beyond a bounded source distribution, the inverse-square kernel approaches $v^2=c^2\varpi_{\rm bar}/R$; at 25 kpc the stored total gives about 94 km/s. Matching the observed effective source length there requires a factor 3.85 relative to $\varpi_{\rm bar}$ or a different radial response. The mechanism that supplies the additional effective source length remains the research question.

## 38.4 Reference-model contract and input ledger

State: thin-disc source-length distribution with exponential radial profile. Governing rule: inverse-square kernel integrated over the disc, equation (38.1). Numerical work: integral Bessel functions, scalar enclosed-source comparator, and fixed rotation-table lookup. Ledgers: asymptotic source length, disc/scalar ratio, and observed/inferred speed ratio. Validation: Bessel values, Wronskian, large-radius correction and exact reconstruction identity. Sensitivity: scale length and source profile alter the intermediate curve; total source length controls the bounded-source asymptote. Domain: thin exponential disc and circular response.

| Quantity | Provenance |
|---|---|
| Milky Way rotation points | OBSERVED: stored compiled literature table |
| Stored baryonic total and scale length | CONSTRUCTION: canonical engine parameters |
| Bessel functions and disc ratios | DERIVED / COMPUTED from (38.1) |
| Random radii and speeds | CONSTRUCTION: SYNTHETIC |
| Twin-regime enhancement exponents | CALIBRATED engine inputs, excluded from this comparison |

## 38.5 The next horizon

- **K:** derive the outer effective source-length response from extended baryonic geometry and contact transport; replace the imposed disc-only distribution.
- **K:** separate bulge, gas, bar and arms with one sourced mass ledger; reduce composition uncertainty.
- **C:** freeze geometry and response on one galaxy family, then predict another radial range and viewing orientation.
- **K:** predict vertical motion and propagation observables with the same response; remove rotation-only tuning.

## 38.6 Implementation and verification

Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch38_galactic_environments -Promote`. The executed instrument met all 20 registered checks. The rotation table retains OBSERVED provenance; random controls are tagged `[SYNTHETIC]`; the exponential-disc profile is `[CONSTRUCTION]`.

## 38.7 Exercises with answers

1. **What does the large-radius limit of (38.1) become?** $v^2=c^2\varpi_d/R$ at leading order.
2. **Why is $v=c\sqrt{\mathrm{Om}_{\rm eff}/r}$ a reconstruction?** $\mathrm{Om}_{\rm eff}$ is defined from the same $v$.
3. **What is the disc/scalar ratio at $2.2h_R$?** 1.319.
4. **What fraction of observed speed does the disc give at 25 kpc?** 0.526.
5. **What must an independent galactic prediction specify?** Baryonic geometry, transport response and observables before reading the comparison curve.

## 38.8 Results and connections

The chapter converts a rotation curve into a radial source-length requirement and evaluates an extended baryonic construction against that requirement. Chapters 39–40 examine propagation delay, compact sources and boundary behavior.
