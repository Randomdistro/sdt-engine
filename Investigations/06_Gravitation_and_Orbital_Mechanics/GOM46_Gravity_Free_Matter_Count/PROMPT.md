# GOM46 — Counting the matter in the Earth and Moon without gravity

**Author:** James Christopher Tyndall, Melbourne · **Registered:** 2027-01-01, before the tool exists.
**Engine:** `#include <sdt/laws.hpp>` · **Tool:** `gom46_matter_count.cpp`

## Question
Paper 06 §5.7 places the equal-shell point at r₁/r₂ = √(N₁/N₂) and the equal-depth point at r₁/r₂ = N₁/N₂, with the ratio
taken from orbits. Does a count of matter made without orbits, weights or G return the same ratio, 81.30?
Second question: does the push follow the baryon count, or the count less the share held in binding?

## Routes to the Earth
| Route | Input | Gravity enters? |
|---|---|---|
| E1 | IceCube, 10.7 yr neutrino absorption: 7.25 (6.31–8.31) × 10²⁴ kg, arXiv:2607.02644 | No |
| E2 | Donini et al., one year of public IceCube data: 6.0 (4.7–7.6) × 10²⁴ kg, doi:10.1038/s41567-018-0319-1 | No |
| E3 | ak135 travel-time velocities + laboratory velocity–density relations (below) | No |

E1 and E2 share a detector and overlap in method. They are not independent and are not averaged. E1 supersedes E2.

**E3 construction.** Only the Vp and Vs columns of ak135 are read.
- Surface to 660 km: straight line of density on Vp, fitted to Birch's 10 kbar laboratory rocks (1960), anhydrous mafic and
  ultramafic rocks only: gabbro, diabase, norite, dunite, pyroxenite, bronzitite, harzburgite. Excluded in advance: the serpentinised
  Webster dunite (2.980) and the iron-rich Moonihoek dunite (3.744). Band: ± the fit's rms scatter, common to all depths.
- 660 km to the core: bulk sound speed squared Φ = Vp² − (4/3)Vs² = K/ρ, inverted with the measured Vinet curve of 13%-iron bridgmanite
  (Wolf et al. 2015: V₀ 163.16 Å³, K₀ 243.8 GPa, K₀′ 4.160). Band: iron-free bridgmanite (162.12, 262.3, 4.044) to 13% iron, and an
  adiabatic/isothermal factor of 1.00–1.05 on K. Centre: 13% iron, 1.025.
- Core: the same inversion with liquid iron (Anderson & Ahrens 1994: 7019 kg/m³, 109.7 GPa, 4.66, −0.043 GPa⁻¹), fourth-order
  Birch–Murnaghan. Pure iron carries no light elements, so this is expected to run high. The published light-element correction was
  obtained by comparison with a gravity-based model and is a prohibited input here. Band: density factor 0.90–1.00, from
  laboratory-plausible light-element content; centre 1.00 is quoted as the main value and the band as one-sided.

## Route to the Moon
Radius from the engine. Three layers; uniform ranges:
- crust 28–60 km thick (range of seismic solutions, Garcia et al. 2019), 2200–2910 kg/m³ (measured highland bulk to grain density, Kiefer et al. 2012);
- mantle: Vp 7.5–8.2 km/s, density from the same Birch line, ± its scatter;
- core radius 310–380 km, 4000–7000 kg/m³.
Published lunar density models are not used: they are fitted to the Moon's mass.

## Combination
Monte Carlo, 10⁶ draws, fixed seed. Split-normal for E1 and E2, uniform inside the stated bands for E3 and the Moon. Report median and central 68% and 95%.

## Validation before use
- V1 integrator: the ak135 density column returns 5.97 × 10²⁴ kg within 1%.
- V2 inversion: each equation of state returns its own density from its own Φ to 1e-9 over the range used.
- V3 a uniform sphere returns 4πR³ρ/3 to 1e-6.

## Gates
- **T1 (E1), T2 (E2), T3 (E3):** the orbital ratio 81.30 is *consistent* if inside the central 95% interval, *inconsistent* if outside.
  State also whether it is inside the 68% interval.
- **T4 (binding).** Write the push source as mass × [1 + β(B/A_r − 1)]: β = 1 is the bare baryon count, β = 0 the inertial mass.
  Received push: MICROSCOPE final Ti–Pt, (−1.5 ± 2.3 ± 1.5) × 10⁻¹⁵, with Δ(B/A_r) = 0.00079 (Fayet 2019).
  Exerted push: lunar ranging, |S(Al,Fe)| < 3.9 × 10⁻¹⁴ (Singh et al. 2023), with Δ(B/A_r) computed from isotope masses.
  β = 1 is excluded if its expected signal exceeds the limit fivefold.

## Exposure
The orbital ratio, E1 and E2 were known when this was written. A hand estimate with a uniform Moon of 3320 kg/m³ gave 82 for E2 and 99 for E1.
E3 had not been computed in any form.

## Scope
Agreement would show that the push goes with an independently counted quantity of matter. It would not show that the displaced shell exists:
any law whose strength goes with matter passes the same test.
