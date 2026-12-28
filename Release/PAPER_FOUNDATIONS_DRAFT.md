# Foundations of Spatial Displacement Theory: shared block for every paper (DRAFT)

**Status: draft for James's rulings. Not canon.** It is assembled from `Laws/SDT_Complete_Laws.md`,
`Theory/00_Ruleset.md`, `Theory/04_Notation.md`, `derivelist/README.md`,
`Release/PAPER_CANON_LEDGER.md` and `Engine/include/sdt/laws.hpp`. Where those sources disagree,
the conflict is listed in §9 and the draft text is marked **[R#]**. Nothing here goes into a
paper until every R item is ruled. After that, this file becomes the single source, and
`build_paper_manifests.py` (or a successor) writes it into each `paper-*.html` as a
`foundations` section.

**Naming.** *Spatial Displacement Theory* (SDT) is the theory. *Spation Dynamics* is the field
of study.

---

## 1. Ontology

Four categories: **Space, Matter, Movement, and the Ever-Present Now.** They are categories, not
numerical inputs.

- **Space** is the spation lattice. It is gap-free, contact-only, and relays nearest-neighbour
  at c = ℓ_P/t_P.
- **Matter** is a persistent displacement of spations: a vortex of circulating displaced
  spations.
- **Movement** is one budget, c², shared between a vortex's internal circulation and its
  translation.
- **Force** is the pressure difference left where matter occludes the convergence.

## 2. Axioms **[R1, R2]**

**Lattice and relay** (Law I numbering)

| | Axiom | Statement |
|---|---|---|
| R1 | Lattice | Space is a regular lattice of spations with nearest-neighbour spacing ℓ_P |
| R2 | Tick | Each tick t_P, every spation performs one relay. c·t_P = ℓ_P. |
| R3 | Pre-Clearing state | Before the Clearing, each spation held ε_held = a T_rec⁴ ℓ_P³ |
| R4 | The Clearing | Every spation became transmissive and released ε_held isotropically over 4π |
| R5 | Faithful relay | After the Clearing, every front is relayed without loss |
| R6 | Contact | Matter absorbs the content passed to it; that content becomes the vortex's mass-energy |
| R7 | Occlusion | A cross-section σ intercepts the fraction σ/(4πr²) of any front |

**Matter** (Law V numbering)

| | Axiom | Statement |
|---|---|---|
| M1 | Relay speed bound | No deformation propagates faster than ℓ_P/t_P = c |
| M2 | Vortex | Matter is a self-sustaining toroidal circulation, v_circ = ωR_min > 0 |
| M3 | Orthogonal composition | Circulation and translation are orthogonal at every boundary point |

## 3. The Six Laws

| Law | Name | Content | Key relation |
|---|---|---|---|
| I | Cosmological relay throughput | Shell multiplicity cancels inverse-square dilution, so every interior point carries the same convergent burden | Φ = Nε, N = R_CMB/ℓ_P, P_conv = Φ/ℓ_P³ |
| II | Release cascade | The local convergence is the superposed arrival of fronts released at the Clearing | ε = a T₀⁴ ℓ_P³ |
| III | Convergent boundary pressure | Balanced convergence compresses without net force. Matter occludes part of it, and the remainder pushes toward the occluder. | F = (π/4) P_eff R₁²R₂²/r², P_eff = 4αℏc/(π R_p,lock² r_e²) |
| IV | Inertial mass from throughput asymmetry | Acceleration makes the convergence anisotropic; the opposing gradient is inertia. Inertial and gravitational mass are the same V_disp. | m = Φ V_disp/(3 ℓ_P³ c²) |
| V | Movement budget | One velocity resource, c, shared by circulation and translation. Special relativity follows. | v_circ² + v² = c² **[R4]** |
| VI | Vortex topology quantisation | Toroidal closure, circulation quantisation, the movement budget and marginal stability fix the allowed vortices | gcd(p,q) = 1; ρ_eff c² = P_conv/3 |

The traction fraction is τ = ε_d/ε = 1/3, the normal projection of an isotropic stress tensor in
three dimensions. It is geometry, not tuning.

## 4. Koppa, Om and depth (celestial and atomic bridge)

| Name | Symbol | Definition | Kind | Sun |
|---|---|---|---|---|
| koppa | ϟ (or k) | c / v at a body's surface | pure number | 686.4 |
| Om | Ѻ | v²R/c² = R/ϟ²: the same for every orbit about the body | length | 1476.6 m |
| depth | z | Ѻ / r | pure number | z = 1/ϟ² at the surface |

- Orbits obey v²r = c²Ѻ, and the surface obeys zϟ² = 1. GM = c²Ѻ is an output. G and M are never
  inputs. **[R5]**
- Hydrogen's koppa is ϟ_H = 1/α, the hydrogen rung, so hydrogen's Om is α²a₀ = r_e.

## 5. External inputs and their roles

| Scale | Role |
|---|---|
| c, k_B, e | Unit bridges. SI definitions, with no physics to derive. |
| ℓ_P | Geometric closure, ℓ_P = √(Ѻ·ƛ). The dimensional seed. |
| {ℏ, m_e, m_p} | One mass/action seat |
| α | Hydrogen's koppa rung, extracted from the spectrum. Its geometric origin is open. |
| a₀ | Measured atomic seat **[R6]** |
| T_CMB | Measured boundary state: the present clock |

`sdt::laws::measured` is the only place measured values enter. Nothing fitted enters there.

## 6. Prohibited inputs

These may not enter any derivation:

- G or M as fundamentals;
- quarks, gluons, virtual particles;
- dark matter, dark energy, ΛCDM;
- wavefunctions as mechanism, probabilistic collapse, wave–particle duality;
- fields as ontological primitives.

## 7. Evidence labels **[R7]**

| Label | Meaning |
|---|---|
| DERIVED | Follows from the axioms and the inputs of §5 |
| COMPUTED | An executed numerical result |
| CALIBRATED(n) | n parameters fitted, each documented |
| CONSTRUCTION | Holds by construction or shared input; never independent evidence |
| OBSERVED | Compared with an external measurement |
| PENDING / OPEN | Mechanism named, result not yet obtained |
| EXCLUDED / WITHDRAWN | Ruled out by its own registered test, or retracted |

Agreement with Newtonian, GR or Standard-Model results is **convergent**. It is reported, never
used to downgrade a result, and it never counts as discrimination.

## 8. Standing open items every paper inherits

- P_eff rests on the FLM07 minimum-resistance-path premise for the proton lock radius.
- A geometric route to α, and the absolute magnitude of the seat.
- A native H₀ and cosmological distance law (CR05 open; CR09 G2).
- The neutron lifetime and the trefoil current ratio.

---

## 9. Conflicts that need a ruling

| # | Conflict | Sources | Draft uses |
|---|---|---|---|
| R1 | The axiom numbering differs. The Ruleset's R4 is "shell structure N = R_CMB/ℓ_P" and its R6 is "shell cancellation". In Law I, R4 is the Clearing, R6 is contact and R7 is occlusion (the occlusion equation is itself numbered R6 there). Law II lists R6 as occlusion. | `00_Ruleset.md`; Law I §2; Law II §2 | Law I's set, R1–R7 |
| R2 | M1–M3 mean different things. The Ruleset's are exclusion, circulation and budget; Law V's are speed bound, vortex and orthogonality, with the budget as a theorem. | `00_Ruleset.md`; Law V §1 | Law V's set |
| R3 | Settled by the engine. `laws.hpp` derives P_eff = 4αℏc/(π R_p,lock² r_e²) = 5.227 × 10³¹ Pa from the EMC04 balance (provenance: SDT-derived, class C; it inherits the FLM07 minimum-resistance-path premise). `PAPER_CANON_LEDGER.md` still says CALIBRATED(1) and is stale. | `laws.hpp`, P_eff block; `PAPER_CANON_LEDGER.md` | The engine's form |
| R4 | The movement budget has four terms in the Ruleset (v_T²+v_P²+v_C²+v_t²) and two in Law V and M3 | `00_Ruleset.md` operator 6; Law V | The two-term form |
| R5 | The Om length has three symbols: ℶ ("c-boundary", `04_Notation.md`, T17), ϟ (engine, `PAPER_CANON_LEDGER.md`), and Ѻ (your definition). Paper 06 uses ϟ for koppa, the pure number. | as listed | ϟ = koppa (pure number), Ѻ = Om |
| R6 | The Ruleset's admissible basis {ℓ_P, c, ℏ, k_B, T_CMB, α, m_e, m_p} has no a₀. Derivelist lists a₀ as measured and counts five inputs. | `00_Ruleset.md`; `derivelist/README.md` | Includes a₀ |
| R7 | The Ruleset's five labels are superseded by the two-axis spine (`05_Provenance_and_Correspondence.md`). The paper checker still allows IDENTITY, which the gateway replaces with CONSTRUCTION. | as listed | CONSTRUCTION; single axis |
| R8 | The Ruleset's T8 is named "charge quantisation", which the gateway prohibits in active prose. Canon edits are propose-and-wait. | `00_Ruleset.md` T8 | T8 omitted from the block |
| R9 | The laws document's "three SDT laws in sequence" numbers Law III as "Law 2" and Law IV as "Law 3" | `SDT_Complete_Laws.md` | Roman numerals I–VI only |
| R10 | Law VI's fundamental scale M₀ ≈ 1 TeV. The registered tests of the W ∈ {1, 3} spectrum are open or excluded (PPT09 H2 and H3 are G1). | Law VI; the PPT09 reset | Conditions stated; M₀ not quoted |
