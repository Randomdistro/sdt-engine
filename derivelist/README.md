# DERIVELIST — acyclic dependency and provenance ledger

> **J. C. Harvey, Melbourne — 2026-07-30. Direct run, no agents.**
> Tool: `derivelist_rederive.cpp` (VS2022 `cl /std:c++20 /O2 /W4`, exit 0, zero warnings).
> Output: `derivelist_results.txt`. One folder per audited quantity; each holds a
> `DERIVATION.md` dossier citing the earned repo record and the re-run numbers.

`Engine/include/sdt/laws.hpp`, namespace `measured`, is a numerical lookup
namespace, not an admission list. This folder audits each quantity in one pass
and records its actual dependency role: dimensional seed, unit bridge,
mass/action seat, spectroscopic derivation, measured mechanical boundary,
shared-input construction, validation anchor, or comparison datum. Appearance
in the namespace does not by itself confer derivational status.

**Rerun 2026-12-28 at `8b64c99`** (g++ `-std=c++20 -O2`): every deviation in the stored
`derivelist_results.txt` reproduces to the printed four decimals except one line, which moves from
+0.0004% to +0.0000%. The reference values and the `koppa_H` length changed in the ninth or tenth
significant figure when `measured` moved to CODATA 2022, and the stored file predates that
move. The output labels `koppa_H` and the IDENTITY tags predate the koppa/Om separation and
the CONSTRUCTION vocabulary. Read `koppa_H = α²a₀` as hydrogen's Om, Ѻ_H.

**Terms.** Koppa is the pure number k = c/v (hydrogen's rung k_H = 1/α). The Om, Ѻ = v²r/c²,
is a length.

## The list

| # | Item | Route on record | Status |
|---|------|-----------------|--------|
| 1 | ~~c~~ | SI-definitional since 1983 — no c-free wavelength exists, so there is no independent spectroscopic extraction (audit F1: the cR∞/R∞ route is a CODATA identity); Mercury closure withdrawn, retained as consistency only | **line drawn** — unit bridge, full stop |
| 2 | ~~ℏ~~ | W=1 circulation quantum (FLM13, role); value collapses into the one mass/action seat | **line drawn** — role earned; two of three seat constants leave the list |
| 3 | ~~ℓ_P~~ | FLM06 §3b: ℓ_P = √(Ѻ·ƛ) (Om times wake), mass-independent; proton wake R_p/(W+1) | **geometric relation derived** — SDT length scale retained; current bridge check reuses stored ℓ_P |
| 4 | ~~α~~ | extracted from the hydrogen spectrum by two routes (APS05); identified as the H-ground-state koppa rung (PPT02) | **spectroscopic derivation** — extracted, not dialled; topology-only origin remains open |
| 5 | ~~m_e~~ | velocity-resistance seat form ℏ/(αc·a₀); mass mechanism native (FLM12) | **line drawn** — mechanism earned; value = the seat |
| 6 | ~~m_p~~ | occlusion-cost formula (Law IV); boundary route 4ℏ/(R_p c); 6π⁵ tube-volume packing construction | **line drawn** — role + boundary route; ratio construction resolved as shared-input |
| 7 | ~~k_B~~ | kelvin unit bridge (TD02 delete-test); blackbody suite from counted modes (TD06) | **line drawn** by reclassification |
| 8 | **T_CMB** | FIRAS measurement of the present convergence boundary state; CR13 backtrack is shared-input consistency | **measured mechanical boundary**, not a fitted law parameter |
| 9 | ~~e~~ | current unit bridge (EMC02), not a substance; the physical pressure target is derived in EMC04 | **line drawn** by reclassification |

## Acyclic dependency basis

The remaining roles are heterogeneous and therefore must be recorded
separately:

```
l_P            GEOMETRIC CLOSURE — sqrt(Om * wake), mass-independent (FLM06)
ONE mass seat  {hbar ≡ m_e ≡ m_p} collapsed via W=1/W=3 (FLM13) — a baryon-count anchor
alpha          SPECTROSCOPIC DERIVATION — APS05/PPT02; topology-only origin open
a_0            MEASURED — the length the seat form rides on (audit F3)
T_CMB          MEASURED MECHANICAL BOUNDARY — present convergence state
c, k_B, e      unit bridges — SI definitions carrying no physics to derive
[R_p ≡ m_p     one fact, not two — the 0.02% residual is shared]
```

The audit therefore reports roles and dependency edges, not a count of
quantities admitted by policy. The remaining derivational debts are the
topology-only origin of the hydrogen rung, the absolute seat magnitude, and any
future reduction of the dimensional seed. See `AUDIT_2026-07-30.md`.

## Provenance note on c (recorded 2026-07-30)

The Mercury-precession closure (`GOM04`, tallied as B27) reconstructs
c = k_Sun·v_surface to +0.0009%. It is **withdrawn as a derivation of c**: the
ephemeris orbital elements it consumes (eccentricity, precession rate) are produced
by fits that model light propagation with c, so c enters upstream of the closure.
The spectroscopic route stands as primary: one hydrogen ladder measured as
frequency and as wavenumber returns the one relay speed. The closure is retained
as a cross-domain consistency check.

**Addendum (2026-10-16, direct execution; `Datasets/DATA_REGISTER_2026-10-16.md` §3).**
- *Algebra:* R_Sun and v_surface cancel identically. c = v_Mercury √(6π/(δφ(1−e²))), v_Mercury = 2πa/T — the GR advance formula solved for c. `bridge::c_from_perihelion_advance` implements it; with the engine inputs it returns 299 794 943 m/s (+8.3 ppm) against 299 795 136 m/s (+8.9 ppm) from the stored `v_surface_Sun`, a 0.64 ppm rounding of that stored value.
- *Contaminating input (named):* δφ, the anomalous advance, is a residual to ephemeris fits whose force model propagates light and GR accelerations with c (Genova et al. 2018; Pitjeva & Pitjev 2013). The residual to the GR-modelled advance is −2.0 ± 3.0 mas/cy (Pitjeva & Pitjev 2013 Table 4), 7×10⁻⁵ of 42.98″/cy, which maps to ±10.5 km/s on c; the 9 ppm agreement is below the input uncertainty.
- *Propagation:* B27 rows "k_Sun from precession" and "c from precession closure" are CONSTRUCTION (they were COMPUTED and DERIVED); the earned tally moves 66/66 → 64/64; the closed-form row is CONSTRUCTION. `bridge` block in `laws.hpp` carries the STATUS paragraph.

## Construction-resolved mechanisms

- the PPT17 map conserving `6π⁵` point-electron Bohr-closure tube volumes into
  the W=3 torus at `R_p` (shared-input construction, not independent prediction)
- the geometric route to α (E51/OP-3; the CONDENSA closed-form search is excluded)
- the absolute magnitude of the one seat (FLM12 D-series)
