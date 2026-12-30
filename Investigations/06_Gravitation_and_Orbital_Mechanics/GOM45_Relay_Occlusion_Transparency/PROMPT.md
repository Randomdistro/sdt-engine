# GOM45 — Relay occlusion: why matter does not shield, heat or drag

**Author:** James Christopher Tyndall, Melbourne · **Registered:** 2026-12-30, before the tool exists.
**Engine:** `#include <sdt/laws.hpp>` · **Tool:** `gom45_relay_transparency.cpp`

## Question
Law III gives the push between two bodies. Which transport rule for the convergence gives that push and also
(a) no shadowing of one body by another, (b) no heating, (c) no drag on steady motion, (d) no aberration?
Paper 06 §8.2 lists the absence of drag and the fate of the blocked convergence as underived.

## Candidate transport rules (all four run)
| Rule | Reading of Law I / Law III |
|---|---|
| A. Ray, absorbing | Fronts travel in straight lines; matter removes a share (R6, R7 read literally) |
| B. Ray, redirecting | As A, but matter only turns fronts aside and loses nothing (SAR01's reading) |
| C. Relay, scrambling | Each spation shares what it holds equally among all neighbours, itself included in the return |
| D. Relay, faithful | Each spation passes on every arrival, isotropically and without loss (R5) |

**Uniqueness claim for D (algebra, to be checked numerically).** A spation with N equivalent neighbours, linear,
memoryless and treating all neighbours alike, has the scattering rule S = aJ + bI (J the all-ones matrix). Lossless
means S orthogonal: b² = 1 and a(Na + 2b) = 0. The only rule that relays is a = 2/N, b = −1 up to overall sign.
Matter at a site draws a share G of the site level.

## Exposure
Expected landings are known from classical wave and flow theory (transmission-line networks; Lagally's force on a
sink in a stream; Le Sage's drag and heating). Expected: A shades, heats and drags; B gives no push at all; C gives 1/r²
but shades; D gives 1/r² with no shading. The runs can contradict any of these.

## Gates (fixed)
- **V0 validation.** D in a closed box conserves Σa² to 1e-12 over 500 ticks. A uniform loaded lattice stays uniform to 1e-12.
  A pulse travels at (1/√N·√2 hops per tick for N = 6) = 1/√3 within 2% along the axis and the body diagonal.
- **T1 inverse square.** Rule D, one drawing site: fitted exponent of the net flow over r = 5…15 is −2.00 ± 0.05.
- **T2 clumping (the foam test).** Draw per site of a solid clump against one isolated site, extrapolated in 1/L² from three box sizes.
  D: equal within 1%. C: reduced by more than 10%. A result outside these rejects the claimed difference.
- **T3 eclipse.** Source S, clump M, probe P in line, against M moved aside. Change in S's flow at P: D < 1%; ray rule A expects 100% for an opaque M.
- **T4 redirect theorem.** Rule B by Monte Carlo on two spheres: push at albedo 1 consistent with zero (3σ), rising with absorption.
- **T5 aberration.** Rule D, a drawing source moving at 0.4 of the relay speed. Flow at a point abreast points at the present position within 3°;
  the light-delayed position is more than 15° away.
- **T6 heat and drag, compared with measurement.** For A: heat and drag per kg implied by the measured push at the lunar-ranging floor pressure, against
  47 TW for the Earth and Γ < 1e-12 per year (paper 06 §8.2). For D: state what the push requires and what it does not.
- **T7 second order.** With the engine's e^(−z), requiring equal and opposite pushes (one energy function for all bodies) fixes how a body's draw changes with depth.
  Compare the static three-body energy at order Om² with the Einstein–Infeld–Hoffmann coefficient ½. Reject if it differs by more than 1e-3.
  Control: draws that do not change with depth; quote the self-acceleration against the pulsar bound ζ₂ < 4e-5.

## Rejection
D is rejected as the explanation if T1, T2, T3 or T5 fails, or if T7 differs from the measured second-order behaviour.
Whatever passes is a statement about the transport rule. It does not derive the size of Om_p, and where the drawn flow goes is a registered debt whatever the outcome.
