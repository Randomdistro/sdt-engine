# Open Problems

## Dated addition: interstitial deformation and substrate circulation (2026-11-04)

Direct investigation: [EMC05 assessment](../Projects/sdt-investigations/Investigations/03_Electromagnetism/EMC05_Interstitial_Substrate_Coupling/EMC05_ASSESSMENT.md). Geometric interstices are compatible with the no-empty-void premise when occupied by substrate. Fixed-centre perfect-sphere rotation leaves interstitial geometry unchanged; fully contacting no-slip tetrahedral/octahedral rigid clusters lack internal rolling motions. A direct rolling-centre construction supplies an opening path after a contact releases. A conservative effective rotational sector supports transverse coupled modes, but the mapping from actual occupied-interstitial boundary motion to that sector remains open. Derive the boundary energy/traction law, three-dimensional reciprocal transfer, physical relay and source coupling before promoting the electromagnetic identification. Registration was written before instrumentation but could not be committed because Git index writes are denied; no manuscript or deployment promotion follows.

Open problems remain in both computation and concept: α-from-topology (Conjecture, :29), R_p closure (02_Inputs:61 'Conjectured'), PPT08 angular DOF (H/He⁺ Lamb stickers OBSERVED; extraction withdrawn), galaxy rotation on SDT-native terms (GD05 negative), neutron barrier depth (OPEN).

## Aggregation / action (audited 2026-08-11; closed Iteration 42)

| Debt | Status | Pointer |
|---|---|---|
| Naive `N·r_e` body depth | EXCLUDED | MM01/MM02, CLM-12 |
| `ε_agg` as Om packing | WITHDRAWN (unit error) | MM02 |
| Law-III origin of `koppa_per_baryon` without `l_P↔G` | PARKED_PERMANENT | MM03 / Iter 42 |
| Native `A_s ≠ ℏ` | PARKED_PERMANENT | AS02 / Iter 42 |
| Spectroscopic Om = EM `r_e` | EXCLUDED | AS01 |
| Cherenkov constitutive `n(ω)` | UNDERDETERMINED | CR01 |
| SNO conversion mechanism | UNDERDETERMINED (scalar-loss EXCLUDED) | NU01 |
| Occupation MeV map | UNDERDETERMINED | NSEQ13 |
| GW radiation coeff without GR | UNDERDETERMINED | GW01 |
| Cassini raw shared-om integral | PARKED_PARTIAL_FETCH | OM02 |
| Fission as liquid-drop split | **WITHDRAWN as mechanism** (NP35) | flay / T12 remnant |
| Jacket Z_H from seating | EXCLUDED (NP36); ratio control remains | NP36 |
| Superheavy N≥168 → N_H=126 | PENDING_DATA | NP35 F3 switch |
| Lamb nS–nP | H 1057.845 MHz and He⁺ 14041.13 MHz ACCEPTED OBSERVED (two centers); extraction withdrawn; sign = incomplete-dyad strain (APS11) | APS11 / PPT08 |
| Cyclic reiteration threshold | PENDING amplitude; **chain COMPUTED** (Shapiro → T–P–c identities → IR → gamma `c_far→0`) | `Theory/07_Cyclic_Reiteration.md` |
| Earth-flyby anomaly: registered endpoint formula (GOM43) | **INCONSISTENT within tolerance** (GOM44, 2026-10-16: anomalous class 4/4, null class 9/9 outside tolerance; ρ = 0.375); classification PENDING; revision needs a new registration. Targets any revised bracket must reproduce without refit: B_needed = +0.146 (Galileo I), −0.173 (Galileo II), +0.655 (NEAR), +0.155 (Rosetta I), ≈ 0 for nulls | GOM44 |
| Equal-depth flyby control | **PENDING_DATA**: Hayabusa2 (|B| ≈ 0.02, only genuine control; registered prediction +0.29 mm/s) has no published Δv∞; tracking-gap times missing for Cassini, MESSENGER, Rosetta II/III, 2007–2024 flybys | GOM44 / `Datasets/DATA_REGISTER_2026-10-16.md` §12 |
| Descent onset n = 3, second route F(n) > K₃ = 12 | **OPEN candidate**: arithmetic agrees; premise (tier members contact one core) not established; icosahedral 12-around-1 leaves a 0.103 gap | `laws.hpp` `nuclear` provenance |
| Mercury c-closure (GOM04/B27) | **CONSISTENCY CHECK**: δφ shares c upstream via ephemeris fits; ±10.5 km/s input bound; B27 rows CONSTRUCTION | `derivelist/README.md` addendum |

## 1. R/a Quantisation

**Problem**: Which specific aspect ratios of the genus-1 torus produce self-consistent mode-locked equilibria?

**What we know**: The modal coupling coefficient $\mathcal{C}_{TP} = a/R$ controls the coupling strength between toroidal and poloidal modes. The equilibrium mode velocities ($v_T, v_P, v_C$) are completely determined by $R/a$ and the helicity angle $\alpha$.

**What we need**: A lattice simulation that solves the coupled mode equations and finds the discrete set of $(R/a, \alpha)$ values where all three modes self-consistently balance.

**What it predicts**: The discrete mass spectrum — which specific exclusion volumes (and therefore masses) are stable.

## 2. Winding Number Quantisation

**Problem**: Which winding modes are dynamically stable, and why?

**What we know**: The $(1,1)$ electron mode is an unknot and the $(2,3)$ proton mode is the simplest non-trivial knot. PPT09's Alexander-polynomial classification distinguishes those knot types. Its first-order occlusion integral puts the tested W=2 branch exactly level with two separated W=1 branches; it does not establish a decay direction.

**What we need**: A lattice reconnection calculation that supplies the energy curve, barrier and dissipation law. The W=2 lifetime and the claim that only W={1,3} are stable remain open.

**What it predicts**: The complete stable particle catalogue from topology alone.

## 3. Fine Structure Constant from Topology

**Problem**: Can $\alpha = 1/137.036$ be derived from the W=1 torus geometry?

**Conjecture**: $\alpha = v_P/v_T$ at the W=1 equilibrium — the ratio of poloidal to toroidal circulation speed. This would make $\alpha$ a geometric property of the simplest stable torus.

**What it predicts**: If correct, this eliminates $\alpha$ as an independent input. The terminal input set becomes: $\ell_P$, $T_{\text{CMB}}$, $d=3$.

---

## Falsifiable Predictions

| # | Prediction | Test |
|---|-----------|------|
| 1 | $R_p = 4\hbar/(m_p c) = 0.84124$ fm | Next precision $R_p$ measurement |
| 2 | $W_{\text{eff}} = 3.000$ (integer) | Same measurement, inverse form |
| 3 | Neutrino has no magnetic moment | Improved neutrino magnetic moment bounds |
| 4 | No dark matter particles exist | Continued null results at direct detection experiments |
| 5 | Gravitational lensing = wake refraction | Precision lensing near low-mass objects |
| 6 | Genus-2 particles exist only at extreme energies | Collider searches for exotic heavy states |

## Dated addition: common Spaz response (2026-10-22)

Direct calculation: [Common Spaz metric assessment](../Investigations/SDT_Common_Spaz_Metric_2026-10-22/ASSESSMENT.md).

The orbital/relay core has four independent algebraic constraints among nine named quantities. A static equilibrium temperature-clock relation supplies a conditional additional lock, but the displacement-to-relay/source-structure response operator, absolute Sz calibration and state evolution rate remain unresolved. Derive the common contact-response law before assigning a proton-boundary crossing temperature or elapsed time. Keep proton structural response separate from hydrogen c-boundary circulation and retain directional transport for shadow/tail predictions.

Continuation: [Spaz response closure assessment](../Investigations/SDT_Spaz_Response_Closure_2026-10-22/ASSESSMENT.md), direct calculation 2026-10-22. Physical contact reduces to alpha*(mp/me)/(4*Cg)=1 with Cg=Rp/RpLock. A tested reduced universal-sector ansatz preserves the ratio; freezing the electron sector creates a conditional crossing. Derive the relative sector response, proper relay-length response and nonuniform native transport kernel rather than selecting a crossing from a shared dimensional rescaling. All 166 continuation checks passed; no native constitutive parameter or elapsed-time law was inferred.


## Dated addition: particle-zoo response constraints (2026-10-23)

Direct execution: [PPT19 assessment](../Projects/sdt-investigations/Investigations/02_Particle_Physics_and_Topology/PPT19_Common_Spaz_Particle_Response/ASSESSMENT.md). Frozen PDG 2026.0: 1,170 particle-state rows across 438 property groups; 7,938 branching definitions. The current run independently derived and checked the contact cancellation and a conditional conservative scale-response witness. Shared dimensional factors preserve species ratios. Derive topology-dependent contact resistance, restoring curvature, kinetic response and outgoing-channel transfer from a common evolution law; preserve the observed mass/lifetime hierarchy during the repair. A separate evolution rate remains necessary for elapsed time. Earlier common-Spaz folders linked above were not recovered in accessible searched locations during PPT19; historical check counts were not reused as evidence.

## Dated addition: deep-dive ledger update (2026-11-27)

Direct execution: [deep-dive assessment](../Investigations/SDT_Deep_Dive_2026-11-27/ASSESSMENT.md); change proposals (none applied to canon): [PROPOSALS.md](../Investigations/SDT_Deep_Dive_2026-11-27/PROPOSALS.md); spation-scale record: [assessment](../Investigations/SDT_Spation_Scale_Determination_2026-11-27/ASSESSMENT.md).

| Item | Status | Pointer |
|---|---|---|
| T3/T4 label mismatch (held since 2026-10-16) | **CLOSED**: `laws.hpp:517-519` reads T3 with the 2026-10-16 correction; no other T4 use | deep dive §8 |
| Spation length ℓ_P as a stored literal | **PROPOSED** (awaiting the author): closure ℓ_P = √(Ѻ_b,obs · ħ/(m_p c)) from one observed koppa reproduces the stored value (ratio 1.000000); shared input G | PROPOSALS P3, K1 |
| Spation as a surface (no radius); invariant ratios, hop count N a count | **PROPOSED** wording for Ruleset R2/R4, Notation, `derivelist/03` | PROPOSALS P4, P6; K5, K6 |
| Age of this iteration | **OPEN**: Σ(hop periods) is set by the hop index of the exponent change z_x; 3.1×10¹⁰ Gyr (z_x = 1.6) to 8×10⁴ Gyr (z_x = 20) at fixed hop count. R_CMB/c = 100.70 Gyr is a constant-c crossing time, not an age; `cosmology.hpp` carries a second, imported 48 Gyr | spation assessment (age section); K3 |
| R_CMB origin | **OPEN**: `cosmology.hpp:122`, `laws.hpp:194` and the 2026-07-08 ledger entry disagree; the author states the origin | K2, PROPOSALS P1-P2 |
| Transfer function f = P_eff/P_conv (2.12×10⁻¹⁷) | **OPEN, candidate**: with the far-field spation s = √(λ³/R_CMB) (1.1–1.6×10⁻¹⁸ m) f = 1.5–2.1; unregistered, wager chosen after outcomes | deep dive §7 |
| `state28d.hpp` P11/P12 scales (10¹⁰ Pa/m, 10⁻²⁰ J) | **OPEN**: stated candidate for P11 is 48–53 decades off; P12 function has no caller | K8, K9 |
| Electron body scale | **OPEN**: `r_electron_body_open` 3.0×10⁻²⁰ m vs `R_excl_e` 2.878×10⁻²¹ m (factor 10.4) | K10 |
| `T_rec`/`z_rec` migration to the `*_release` pair (`laws.hpp:177`) | **OPEN** | M5 |
| Ruleset T16, R2, R4; Notation ℶ | **PROPOSED** revisions | PROPOSALS P4 |
| Retired register in canon and theory (identifiers `R_charge`, `e_charge`; counts per file) | **PROPOSED** rename and rewrite | PROPOSALS P5; deep dive §4 |
| Pointers to `derivelist/`, `Hubble/`, `Experiments/`, `Papers/`, `Release/`, `ATOMICUS/` after the 2026-11-10 separation | **OPEN**: working tree lacks them; present locations in deep dive §5 | PROPOSALS P8 |
| `Theory/07_Cyclic_Reiteration.md` body | **OPEN**: one line; needs the author's chain | PROPOSALS P9 |
