# Derivelist: how each input scale sits

`sdt::laws::measured` in `Engine/include/sdt/laws.hpp` is a lookup of numerical values. A value's
presence there does not say what part it plays. This folder records, for each scale the engine
takes from outside, what it actually is: a unit bridge, part of the one mass/action seat, a
spectroscopic extraction, a geometric closure, or a measured boundary state. It also records which
derivations remain open.

**Author:** James Christopher Tyndall, Melbourne (record of 2026-07-30 authored as J. C. Harvey).
The full audit is [`AUDIT_2026-07-30.md`](AUDIT_2026-07-30.md). Each quantity has its own folder,
`01_…` to `09_…`, holding a `DERIVATION.md` dossier.

**Terms.** Koppa is the pure number k = c/v (hydrogen's rung k_H = 1/α). The Om, Ѻ = v²r/c², is a
length. The tool and the dossiers predate this split, and write the length as ϟ or `koppa`.

---

## The nine quantities

| # | Quantity | Role | Basis on record |
|---|---|---|---|
| 1 | c | Unit bridge | SI-definitional since 1983. The cR∞/R∞ route is a CODATA identity. The Mercury-perihelion closure (GOM04, benchmark B27) is withdrawn as a derivation (see below) and kept as a consistency check. |
| 2 | ℏ | Part of the one mass/action seat | Role derived as the W = 1 circulation quantum (FLM13). There is no ℏ-free route to its value. |
| 3 | ℓ_P | Geometric closure | ℓ_P = √(Ѻ·ƛ), Om times wake, mass-independent (FLM06 §3b). The present bridge check reuses the stored ℓ_P. A route counting subdivisions from recombination is excluded (short by 5 × 10⁵⁸). |
| 4 | α | Spectroscopic extraction | Read off the hydrogen spectrum two ways (APS05), and identified as hydrogen's koppa rung (PPT02). A geometric origin is open. A closed-form search (CONDENSA) is excluded. |
| 5 | m_e | Part of the one seat | Mechanism native (FLM12: mass is resistance to change of vector). Value is the seat form ℏ/(αc·a₀). |
| 6 | m_p | Part of the one seat | Occlusion-cost role (Law IV). Boundary route 4ℏ/(R_p c). The 6π⁵ ratio is a shared-input construction. |
| 7 | k_B | Unit bridge | Defines the kelvin (TD02). The blackbody suite comes from counted modes (TD06). |
| 8 | T_CMB | Measured boundary state | FIRAS. The present convergence temperature: a clock, not a constant of nature. The back-calculation from recombination (CR13) is a shared-input consistency check. |
| 9 | e | Unit bridge | The derivation basis has no current dimension, so no combination yields coulombs (EMC02). The physical target behind e is the effective pressure P_eff (EMC04). |

## The reduced basis

```
ℓ_P            geometric closure, √(Om · wake), mass-independent (FLM06)
one seat       {ℏ, m_e, m_p} collapse to one mass/action anchor via W = 1 / W = 3 (FLM13)
α              extracted from the hydrogen spectrum; geometric derivation open
a₀             measured; the length the seat form uses (no derived route in laws.hpp)
T_CMB          measured boundary state
c, k_B, e      unit bridges: SI definitions with no physics to derive
[R_p ≡ m_p]    one fact, not two; the 0.02% residual is shared
```

That leaves five external inputs: ℓ_P's dimensional seed, the seat, α, a₀ and T_CMB. The collapse
moves the open question from a mass to a length. A derivation of a₀ would shorten the list.

**Owed.** A geometric route to α. The absolute magnitude of the seat (FLM12 D-series).

**Resolved as constructions.** The PPT17 map conserving 6π⁵ Bohr-closure tube volumes into the
W = 3 torus at R_p is a shared-input construction, not an independent prediction.

## Why c from Mercury is withdrawn

The GOM04 closure reconstructs c = k☉·v_surface to +0.0009%. Algebraically, R☉ and v_surface
cancel, leaving c = v_Mercury √(6π/(δφ(1−e²))): the general-relativistic advance formula solved
for c. The contaminating input is δφ, the anomalous advance. It is a residual of ephemeris fits
whose force model already propagates light and GR accelerations with c (Pitjeva & Pitjev 2013;
Genova et al. 2018). So c enters upstream.

With engine inputs, `bridge::c_from_perihelion_advance` returns 299 794 943 m/s (+8.3 ppm).
Benchmark B27's "k☉ from precession" and "c from precession closure" rows are construction
checks, not earned predictions (`Datasets/DATA_REGISTER_2026-10-16.md` §3).

## The tool

[`derivelist_rederive.cpp`](derivelist_rederive.cpp) re-derives every row in one pass. The stored
output is [`derivelist_results.txt`](derivelist_results.txt).

```bash
g++ -std=c++20 -O2 -I../Engine/include derivelist_rederive.cpp -o derivelist && ./derivelist
```

**Rerun on 2026-12-28 at `8b64c99`.** Every deviation reproduces the stored file to the four
printed decimals, except one line that moves from +0.0004% to +0.0000%. The reference values
moved in the ninth or tenth significant figure when `measured` was updated to CODATA 2022, and
the stored file predates that update.

Key rows from the rerun:

| Row | Value | Deviation |
|---|---|---|
| 1/α, route B (2P splitting / cR∞) | 136.912 | −0.0905% |
| 1/α, route A (ionisation energy) | 137.073 | +0.0267% |
| R_p m_p c / ℏ (W + 1 = 4) | 4.00078 | +0.0195% |
| m_p / m_e = (4/α)(r_e/R_p) | 1835.794 | −0.0195% |
| m_p = 6π⁵ m_e | — | −0.0019% (shared-input construction) |
| T_CMB = T_rec/(1+z_rec) | 2.7003 K | −0.926% (shared-input consistency) |
| P_eff (EMC04) | 5.2273 × 10³¹ Pa | +0.0431% |

The tool's tags still say IDENTITY, IDENTITY-CLASS and CIRCULAR. The gateway's word for these is
construction.
