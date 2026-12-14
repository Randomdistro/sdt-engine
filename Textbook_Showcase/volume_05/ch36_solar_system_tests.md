# Chapter 36 — Solar-System Tests

*Volume V — Bodies, Fields and Propagation.* Edition of 18 November 2026. $\varpi_i$ is the source length of body $i$; $c^2\varpi_i$ is the ephemeris source-strength parameter. Epoch: JD 2451545.0 TDB. Executable companion: [`examples/ch36_solar_system_tests.cpp`](../examples/ch36_solar_system_tests.cpp). Output: [`validation/ch36_output.txt`](../validation/ch36_output.txt), 14 checks. Input vectors and comparison positions are JPL Horizons DE441 processed ephemeris data.

## 36.1 Conditional integration

The experiment begins with a stated frame, epoch, fitted initial states and source-strength ledger. The model contains the Sun and eight planetary-system barycentres; Earth and Moon form one barycentre. The engine kernel advances all nine bodies with RK4 at a 0.125-day step:

$$\vec a_i=c^2\sum_{j\ne i}\varpi_j\frac{\vec r_j-\vec r_i}{|\vec r_j-\vec r_i|^3}. \tag{36.1}$$

The tested observable is heliocentric angular separation and relative distance difference against the ephemeris at 360, 1800, 3650 and 7300 days. The ephemeris initial states and source strengths are fitted inputs; the integration tests conditional dynamics and numerical implementation. The instrument verifies 731 rows per body at ten-day spacing and the J2000 epoch. A two-body circular return using the same integrator has relative position error $3.05\times10^{-12}$ after one period. Mercury step refinement from 0.125 to 0.0625 days changes the 1800-day angular position by 0.0203 arcsec.

## 36.2 Twenty-year comparison

| System | 360 d | 1800 d | 3650 d | 7300 d | Max relative distance difference |
|---|---:|---:|---:|---:|---:|
| Mercury | 0.125″ | 3.784″ | 8.149″ | 2.453″ | $2.5\times10^{-6}$ |
| Venus | 0.184″ | 0.873″ | 1.709″ | 3.457″ | $2.0\times10^{-7}$ |
| Earth–Moon barycentre | 0.073″ | 0.366″ | 0.722″ | 1.447″ | $5.2\times10^{-9}$ |
| Mars | 0.047″ | 0.184″ | 0.309″ | 0.680″ | $4.4\times10^{-7}$ |
| Jupiter | 0.002″ | 0.125″ | 0.738″ | 1.182″ | $9.3\times10^{-7}$ |
| Saturn | 0.001″ | 0.129″ | 0.560″ | 1.500″ | $1.4\times10^{-6}$ |
| Uranus | 0.002″ | 0.032″ | 0.062″ | 0.125″ | $1.8\times10^{-7}$ |
| Neptune | 0.001″ | 0.018″ | 0.025″ | 0.074″ | $3.7\times10^{-7}$ |

All 32 angular and distance comparisons fall inside the registered 60-arcsec and $10^{-5}$ windows. The largest angular difference is Mercury at 3650 days, 8.149 arcsec; the largest relative distance difference is Mercury at $2.5\times10^{-6}$. Mercury’s angular difference is non-monotonic: 0.125, 3.784, 8.149, then 2.453 arcsec. Angular separation of an eccentric orbit oscillates with orbital phase and does not directly measure a monotonic accumulated term.

## 36.3 Conservation and input sensitivity

Pair antisymmetry conserves the weighted momentum $\sum_i\varpi_i\vec v_i$. The initial nine-body value is $8.615\times10^{-8}$ of $\varpi_{\rm tot}v_{\max}$, reflecting the difference between the model’s body list and the complete ephemeris barycentre. Over twenty years, the largest relative momentum change is $4.731\times10^{-18}$. Weighted-barycentre drift is $1.412709\times10^{-5}$ AU, matching $P_0t/\varpi_{\rm tot}$ to six digits.

Three synthetic perturbations quantify source dependence over twenty years:

| Perturbation | Mercury | Jupiter | Saturn | Neptune |
|---|---:|---:|---:|---:|
| Jupiter source length increased by 0.02% | 0.0042″ | 0.9544″ | 1.3203″ | 0.0576″ |
| Neptune source omitted | 0.0171″ | 2.2892″ | 6.1870″ | 1.5334″ |
| Mercury initial radius increased by 1 km | 2.5949″ | 0.0000″ | 0.0000″ | 0.0000″ |

The 1-km initial-radius perturbation grows to 2.59 arcsec at Mercury through mean-motion phase accumulation. A 0.02% Jupiter source change moves Jupiter and Saturn by about 1.0 and 1.3 arcsec. Omitting Neptune moves Saturn by 6.19 arcsec. Precision statements therefore require the source ledger and interval alongside the trajectory error.

## 36.4 Input ledger and model contract

State: nine barycentric positions and velocities at J2000. Equation (36.1) and RK4 form the evolution rule. Ledger: angular and radial error at four epochs, weighted momentum, barycentre drift and sensitivity to selected inputs. The comparison uses processed ephemeris states and source parameters, and omits relativistic terms, asteroids, Pluto, solar quadrupole, the separate lunar orbit and giant-planet satellites. If $s_i$ denotes the published ephemeris source-strength parameter, the engine length input is $\varpi_i=s_i/c^2$; the conversion does not turn the fitted ephemeris input into a prediction.

| Quantity | Provenance |
|---|---|
| J2000 vectors and comparison trajectories | OBSERVED: processed DE441 ephemeris |
| Ephemeris source-strength parameters | MEASURED-INPUT: fitted ephemeris values |
| $c$ and AU | MEASURED-INPUT: unit conversions |
| Angular errors, conservation ledger and sensitivity | COMPUTED by Showcase companion |
| Perturbation cases | CONSTRUCTION: SYNTHETIC |

## 36.5 The next horizon

- **S:** separate omitted-body, relativistic and quadrupole contributions against independent ephemeris solutions; attribute the discrepancy structure.
- **N:** replace fitted source strengths with an independently measured baryon/source ledger; remove input circularity.
- **P:** add retardation, occlusion and movement-budget response to the same initial-value problem.
- **S:** extend integration intervals and quantify sensitivity to initial-state covariance; bound long-baseline phase growth.

## 36.6 Implementation and verification

Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch36_solar_system_tests -Promote`. The executed instrument met all 14 registered checks. Ephemeris files remain OBSERVED processed inputs; sensitivity cases print `[SYNTHETIC]`.

## 36.7 Exercises with answers

1. **What does the twenty-year comparison test?** Conditional integration from fitted DE441 initial states and source strengths.
2. **What was the largest angular difference?** 8.149 arcsec for Mercury at 3650 days.
3. **Why can Mercury’s difference fall at 7300 days?** Heliocentric angular separation oscillates with the orbital phase of an eccentric trajectory.
4. **Why is weighted momentum conserved yet nonzero initially?** Pair antisymmetry conserves the model ledger; omitted bodies shift the nine-body initial barycentre and momentum.
5. **Which perturbation most shifts Saturn?** Omitting Neptune’s source, by 6.187 arcsec.

## 36.8 Results and connections

The chapter provides a time-bounded, input-conditional solar-system comparison and identifies source-ledger leverage at arcsecond scale. Chapter 37 turns to stellar structure and the pressure and energy balances needed beyond point-source orbits.
