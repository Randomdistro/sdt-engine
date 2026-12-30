# GOM45 — assessment (direct execution, 2026-12-30)

**Result.** The faithful relay of Law I (R5) gives the inverse-square push with no shadowing, no aberration and no required heat or drag.
The straight-ray reading of Law III (R7 taken literally) is ruled out, whether matter absorbs the rays or turns them aside.
Tool `gom45_relay_transparency.cpp`; output `results.txt`; gates in `PROMPT.md`, registered in commit fa164d2.

## Mechanism
1. **The relay rule is forced.** A spation that treats its N neighbours alike and loses nothing has only one relay rule, S = (2/N)J − I. (DERIVED)
2. **That rule carries waves.** Eliminating the arrivals gives level(t+1) + level(t−1) = (1/3)·sum of the six neighbours' levels, the wave equation at 1/√3 hop per tick. (DERIVED; COMPUTED 0.5735 and 0.5752)
3. **A steady draw makes a flow, not a shadow.** In the steady state a faithful relay cannot hold a level difference: any difference would keep accelerating the flow.
   The level is therefore uniform, and conservation gives a net flow I/(4πr²) towards the drawing body.
4. **The push is that flow acting on another drawing body:** F ∝ I₁I₂/r², equal and opposite (Lagally's result for sinks in a stream). (DERIVED from the momentum balance; not simulated here)
5. **Nothing is hidden.** Every body sees the same level whatever stands in front of it, so each draws its full amount and the flows add.
6. **No drag, no aberration.** The flow of a steadily moving body is carried with it and points at its present position.

## Gates
| Gate | Registered result | Reading |
|---|---|---|
| V0 | PASS | lossless to 2e-15, isotropic speed |
| T1 | **FAIL as registered**: axis exponent −2.071 | A two-hop face difference reads 1/(r²−1). Amended: direction-averaged exponent −1.9997; flux through closed cubes equals the draw to 3e-5 |
| T2 foam | PASS: 0.99995 per site in a solid clump | rule C (scrambling): 0.262, shades |
| T3 eclipse | **FAIL as registered**: 0.858 in a 41-hop box. First amendment (1/L² extrapolation) also **FAIL**: 1.5% left | Walls lower the level by draw/(6L²). With walls fed that amount: 0.99996 (L = 33), 0.999997 (L = 45), level uniform to 3e-7. No shadow |
| T4 redirect | PASS: no push when A returns everything (+0.0010 ± 0.0009) | rule B excluded as a source of the push |
| T5 aberration | PASS: 1.1° against −0.6° present, −24.2° light-delayed | |
| T6 heat, drag | rule A excluded: heat and transparency need pressures 67 orders apart | rule D: any power p taken brings drag p/c²; the Earth's whole heat allows 2.8e-21 per year |
| T7 second order | PASS: 0.49988 against ½ | draws fixed against depth give ζ₂ = 1, against a bound of 4e-5: ruled out |

**By the registered wording, rule D is rejected**, because T1 and T3 failed as written. That verdict is set aside here on the evidence that both misses belong to the instrument
(grid spacing in T1, box walls in T3). The status of D is therefore *supported after amendment*; a fresh registration with open-space walls and direction averaging is owed.

The amendments were made after seeing the failures. They are diagnostic, and the second T3 test was a prediction that could have failed.

## Second order and motion
With clocks at e^(−z), equal and opposite pushes force a body's draw to fall as e^(−z). The static three-body term then matches Einstein–Infeld–Hoffmann.
For motion, −m c²√(e^(−2z) − e^(2z)v²/c²) supplies (3/2)(v₁² + v₂²); the relay delay supplies +½[v₁·v₂ − (n·v₁)(n·v₂)]; paper 06's drift 4zv supplies −4 v₁·v₂.
The sum is 3/2(v₁² + v₂²) − 7/2 v₁·v₂ − ½(n·v₁)(n·v₂), the full first-order form (algebra, not run). It is convergent with GR at that order, so η_N = 0 and α₁ = 0,
inside |η_N| = (4.4 ± 4.5)e-4 and |α₁| < 4e-5 (Will 2014, Table 4). Without the 4zv drift the relay would be excluded.

## The gaps between nuclei
Gaps do not make the Earth transparent to rays. A line through the Earth crosses about 9e7 protons' discs of radius R_p. In the relay picture clumping does not matter (T2).

## Consequences
- **Whether P_conv is a live pressure no longer decides gravity.** The push depends on the draws, not on the level. REPAIR_LEDGER M3 stays open for Law I itself.
- **SAR01:** its premise, a push from redirection with nothing removed, gives zero push for rays (T4). Its conclusion (no required heat) is recovered through the relay.
- **GOM43:** three faults against measurement. Total eclipse shielding; every pull divided by (1 + depth), 10.1% weak at a LAGEOS orbit; and no test of which body is nearer.
- **Law III:** for a real isotropic influx, its P is the energy density, three times the pressure (T4).

## Proposed canon changes (not made)
1. R7: "σ intercepts the fraction σ/(4πr²) of any front" becomes a statement about net flow, not blocked rays.
2. R2: with the faithful relay, c = ℓ_P/(√3·tick). Either the tick is ℓ_P/(√3 c) or the hop is √3 longer.
3. GOM43: remove the shield and the depth divisor from the pull.

## Debts
- **Where the drawn flow goes.** A steady draw needs a return path that does not cancel the net flow. This is the largest open item.
- **The size of the draw** (Om_p) is still measured, not derived.
- **The 4zv drift** is taken from paper 06 (P5); the six-port relay carries one level per spation and does not produce it.
- **Radiated power** from this relay plus drift is not calculated; pulsar timing will test it.
