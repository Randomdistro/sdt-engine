# Foundations of Spatial Displacement Theory: shared block for every paper

**Status: settled by computation, 2026-12-28.** It is assembled from `Laws/SDT_Complete_Laws.md`,
`Theory/00_Ruleset.md`, `Theory/04_Notation.md`, `derivelist/README.md`,
`Release/PAPER_CANON_LEDGER.md` and `Engine/include/sdt/laws.hpp`. Where those sources
disagreed, §9 records how each conflict was settled: by arithmetic against `laws.hpp`
(`g++ -std=c++20 -IEngine/include`), by geometry, or by the logical status of the statement. No
conflict was settled by preference. This file is the single source for the `foundations`
section of every `paper-*.html`.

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

## 2. Axioms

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
| V | Movement budget | One velocity resource, c, shared by circulation and translation. Special relativity follows. | v_circ² + v² = c², where v_circ² is the sum of the squared internal modes |
| VI | Vortex topology quantisation | Toroidal closure, circulation quantisation, the movement budget and marginal stability fix the allowed vortices | gcd(p,q) = 1; ρ_eff c² = P_conv/3 (isotropic pressure is one third of the energy density) |

The traction fraction is τ = ε_d/ε = 1/3, the normal projection of an isotropic stress tensor in
three dimensions. It is geometry, not tuning.

## 4. Koppa, Om and depth (celestial and atomic bridge)

| Name | Symbol | Definition | Kind | Sun |
|---|---|---|---|---|
| koppa | ϟ(r) (or k) | c / v, the ratio of the relay speed to the circular-orbit speed at any distance r; the surface value is the body's own koppa | pure number | 686.4 at the surface |
| Om | Ѻ | v²r/c² = r/ϟ(r)²: the same at every distance about the body | length | 1476.6 m |
| depth | z | Ѻ / r = 1/ϟ(r)² | pure number | 2.12 × 10⁻⁶ at the surface |

- Orbits obey v²r = c²Ѻ, and the surface obeys zϟ² = 1. At r = Ѻ the orbital speed is exactly c,
  so the Om is also the c-boundary radius (the Ruleset's T17). GM = c²Ѻ is an output. G and M are
  never inputs.
- Hydrogen's koppa is ϟ_H = 1/α, the hydrogen rung, so hydrogen's Om is α²a₀ = r_e.

## 5. External inputs and their roles

| Scale | Role |
|---|---|
| c, k_B, e | Unit bridges. SI definitions, with no physics to derive. |
| ℓ_P | Measured from matter: ℓ_P² = Ѻ_p · R_p,lock/4. Ѻ_p = 1.2421 × 10⁻⁵⁴ m is the Om of one proton, measured with torsion and beam balances (Ѻ = a r²/c²). R_p,lock = 4ℏ/(m_p c) = 0.84124 fm is the proton lock radius. No G, GR or QM enters. The five most precise balances give ℓ_P = 1.61625 × 10⁻³⁵ m within ±14 ppm; all sixteen classical balances fall between −156 and +97 ppm. Deriving Ѻ_p from the lattice alone is open. |
| {ℏ, m_e, m_p} | One mass/action seat. a₀ = ℏ/(m_e c α) follows from this seat and α; it is not a separate input. |
| α | Hydrogen's koppa rung, extracted from the spectrum. Its geometric origin is open. |
| T_CMB | Measured boundary state: the present clock |

`sdt::laws::measured` is the only place measured values enter. Nothing fitted enters there.

## 6. Prohibited inputs

These may not enter any derivation:

- G or M as fundamentals;
- quarks, gluons, virtual particles;
- dark matter, dark energy, ΛCDM;
- wavefunctions as mechanism, probabilistic collapse, wave–particle duality;
- fields as ontological primitives.

## 7. Evidence labels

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
- Ѻ_p from the lattice alone. ℓ_P is measured, not derived, so the Coulomb-to-gravity ratio α ƛ_p/Ѻ_p is a measured ratio, not a derived one.
- The neutron lifetime and the trefoil current ratio.
- The mass spectrum. Law VI's four conditions stand; its mass formula m = M₀/(p²q)^¼ with
  M₀c² = 1002 GeV does not (see R10).

---

## 9. How each conflict was settled

| # | Conflict | Settled by | Result |
|---|---|---|---|
| R1 | Axiom numbering: the Ruleset's R1–R6 against Law I's R1–R7 | Logic. The Ruleset's R4 (N = R_CMB/ℓ_P) is Law I's Definition D4, and its R6 (shell cancellation) is Law I's Theorem 1, which Law I proves from R1, R4 and R5. A definition and a proved theorem cannot be axioms. | Law I's R1–R7. Law II's citation of occlusion as "R6" predates the insertion of the contact axiom, so it reads R7. |
| R2 | M1–M3: the Ruleset's (exclusion, circulation, budget) against Law V's (speed bound, vortex, orthogonality) | Logic. The Ruleset's M3, the budget, is Law V's Theorem 10, proved from Law V's M1–M3. Exclusion is the axiom of Law IV §3. | Law V's M1–M3. Exclusion stays with Law IV. |
| R3 | P_eff: CALIBRATED(1) or derived | The engine. `laws.hpp` gives 4αℏc/(π R_p,lock² r_e²) = 5.2273 × 10³¹ Pa, and f = P_eff/P_conv = 2.1242 × 10⁻¹⁷ | Derived (class C), resting on the FLM07 premise. `PAPER_CANON_LEDGER.md` is stale. |
| R4 | Budget: four terms against two | Pythagoras. The four-term form has three orthogonal internal modes plus translation, and the internal modes sum to v_circ². Law VI's v_p² + v_t² = c² at rest is the same statement. | Both stand; they are one law at two resolutions. Symbol clash: Law VI's v_t is toroidal, while the Ruleset's v_t is translation (it writes toroidal as v_T). The block writes translation as v. |
| R5 | Om symbol: ℶ, ϟ or Ѻ | Arithmetic and definition. For the Sun, R/ϟ² = 1476.6 m, and v²r = c²Ѻ gives v = c exactly at r = Ѻ. So ℶ (the "c-boundary") and the engine's length "ϟ" are the same quantity. | Ѻ is the Om, a length; ϟ is the koppa, a pure number. ℶ and the engine's length-valued `koppa` are older names for the Om. |
| R6 | Is a₀ an input? | Arithmetic. ℏ/(m_e c α) = 5.291772105467 × 10⁻¹¹ m against CODATA's 5.291772105440 × 10⁻¹¹ m: a relative difference of 5.2 × 10⁻¹², rounding only. | a₀ is not independent. The Ruleset's basis is right, and derivelist's separate a₀ entry counts one input twice. |
| R7 | IDENTITY or CONSTRUCTION | The gateway (§1) | CONSTRUCTION. `verify_papers.py` should drop IDENTITY from its allowed set. |
| R8 | The name of T8 | The gateway (§1) | The relation R = √(R_p r_e) = 1.5398 × 10⁻¹⁵ m stands, renamed the coupling radius. |
| R9 | Law numbering in the "three laws" summary | Count. The document's own headings run I–VI. | Roman numerals I–VI as headed. The summary is an earlier three-law sequence. |
| R10 | Law VI's M₀ ≈ 1 TeV | Arithmetic. With the engine's P_conv = 2.4608 × 10⁴⁸ Pa, M₀c² = 1002.2 GeV. To reach the electron, m = M₀/(p²q)^¼ needs p²q = 1.48 × 10²⁵, and the proton needs 1.30 × 10¹². The canon electron is W = 1. | The mass formula is inconsistent with the canon spectrum and is not used. Conditions I–IV stand. |

**Found by the same arithmetic.** Law V eq. 10.4 writes the marginal stability as ρc² = P_conv, and
Law VI's Condition IV writes ρc² = P_conv/3. Isotropic content of energy density u exerts a
pressure of u/3, which is the same projection that gives τ = 1/3, and the engine's `P_rad = u_CMB/3`
does the same. So Law VI is right, and Law V's 10.4 is missing the factor 1/3. Theorem 10 does not
depend on that factor: its saturation argument uses only that the balance requires the relay limit.
