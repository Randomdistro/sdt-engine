# GOM46 — assessment (direct execution, 2027-01-01)

**Result.** Neutrino counts of the Earth, set against a Moon built from laboratory rock densities, return the orbital ratio 81.30 inside their 95%
intervals. The travel-time route (E3) misses: 85.95, 95% interval 82.04 to 90.10. The push follows inertial mass, binding included; a push that
counts bare baryons is excluded. Tool `gom46_matter_count.cpp`; output `results.txt`; gates in `PROMPT.md`, registered in commit 447faf3.

| Gate | N₁/N₂, median (68%) [95%] | Reading |
|---|---|---|
| V1–V3 | 5.972 × 10²⁴ kg; 8e-12; 0 | PASS |
| T1, IceCube 10.7 yr | 104.8 (90.8–119.5) [77.5–134.2] | consistent at 95%, **outside 68%** |
| T2, one-year public data | 88.5 (68.6–110.1) [50.2–131.8] | consistent, inside 68% |
| T3, travel times + laboratory | 85.95 (83.9–88.1) [82.0–90.1] | **INCONSISTENT as registered** |
| T4, binding | β = (−1.9 ± 3.5) × 10⁻¹² received; \|β\| < 8.2 × 10⁻¹¹ exerted | β = 1 excluded on both sides |

T1 and T2 use the same detector and a closely related method. T1 supersedes T2; they are not two confirmations.

## Tracing the T3 miss
The Earth half does not carry it. E3 gives 6.01 × 10²⁴ kg (95%: 5.84–6.18), against 5.97 from orbits. With a pure-iron core it gives 6.22, high by 4.2%,
the direction registered in advance, since a core of pure iron leaves out the lighter elements.
The Moon half does: 6.99 × 10²² kg (95%: 6.74–7.25), against 7.35 from orbits, low by 4.8%.

*Premise at fault (diagnosis after the fact, not a gate).* One velocity–density line, fitted to terrestrial rocks, was applied to the lunar mantle. Iron raises
density and lowers velocity, so an iron-rich mantle reads too light on that line. Birch's own table shows the sign: the iron-rich
harzburgite and the excluded Moonihoek dunite lie above the line. Lunar samples point the same way: cumulate olivine near Fo 81.5,
against Mg# 88.5–91 for fertile peridotite on Earth (both as quoted in search summaries; primary papers not read).
The mantle would have to be about 5% denser than the line gives. No correction was applied: the target is known, so a corrected run needs a new registration with the lunar iron content fixed from samples alone.

## What the search established
- No published gravity-free count of the whole Moon was found. Neutrino work covers the Earth only. The lunar density models reviewed by Garcia et al. that reach the core are fitted to the Moon’s mass.
  The Moon half therefore rests on rock densities and a layer model, and it is the weak half of every row above.
- No free-oscillation density model without the mass and moment of inertia as constraints was found.
- No neutrino-oscillation measurement of the Earth's total mass from data was found; those papers are forecasts or impose the mass.
- IceCube’s most probable value lies above the orbital mass; about 9% of its posterior lies below it, by its own account.

## Consequence for the displaced volume
Law IV's V_disp ∝ m is the form that survives. A displaced volume fixed per baryon, with binding left out, would shift titanium against platinum
by 7.9 × 10⁻⁴; the limit is 7.0 × 10⁻¹⁵. `Datasets/geophysics/README.md` says "Mass enters SDT only as baryon count and spatial resistance". The first
half of that line, read alone, is the excluded form. Left unedited pending the Operator's reading.

## Scope
T1 and T2 show that the push goes with an independently counted quantity of matter, to about 15–25%. They do not show that the shell exists, and they do not separate this law from any other
inverse-square law whose strength goes with matter. The mass converted from neutrino absorption uses the calculated neutrino–nucleon interaction rate; that rate, not gravity, sets its scale.

## Open
1. T3 rerun with sample-fixed lunar iron, newly registered.
2. Neutrino counting of the Earth to 5% or better, which would make T1 a sharp test.
3. The crossover located by an effect other than the push.
