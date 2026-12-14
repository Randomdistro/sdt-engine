# Removal and change ledger (edition against the full textbook)

For each chapter: what the edition removed or recast (with the section of the full textbook where it remains),
what it added, and any statement of the original that the edition corrected. Nothing here is deleted from
`Textbook/`; the full record of every item below is there.

## Chapter 1

Removed / recast:
- Proposition 1.1 of the original, "a regular lattice ... is not a candidate for the physical medium" (a rejection of
  regular lattices): recast as the derived anisotropy factor (Proposition 1.3) and the selection of the statistically
  isotropic network as the medium's average structure (original 1.5).
- "The face-sharing helix and the close-packed icosahedral arrangement are each excluded as a global tiling": recast as the
  frustration statement (original 1.4 Status).
- Sentence on what the header does not claim about angular deficit and linear gap; remark comparing the proton cell count
  with N; the sentence "which of the two is the proton's cell count ... leave open" (moved to Path forward as the
  independent exclusion volume).
- Residuals R1.1-R1.7 -> Path forward (4 items) and, for R1.1, a result (descriptor decomposition). R1.7 (engine
  `ParticleRadii` electron entry, a proposal to the author) dropped; the statement of what r_e is was kept.
- "Not established" paragraph; run record paragraph (original 1.9, 1.11); dated author-statement attribution.
Added: Proposition 1.1 (causal reach, with proof); trace/deviator decomposition, invariants, irreducible parts; Boerdijk-Coxeter
distance equations and their solution; closed form of the icosahedral gap; derivation of the diamond packing; Propositions 1.2-1.3
(support function; anisotropy = circumradius/inradius; facet counts); Floquet statement; (1.17)-(1.18); Exercises 6-7. Tests
V4, E1-E6 (criteria registered before the extension; run 1 met all 75 checks).
Corrected: original Exercise 1 answer counted the trace, the deviator magnitude and three angles as six numbers; the six
numbers are three principal values and three angles (the deviator needs its magnitude and J3).
Labels: unchanged (CALIBRATED(1) for the stored l_P retained).

## Chapter 2

Removed / recast:
- "where each textbook form fails" framing and the four instrument assertions that alternative formulas lose accuracy
  (T1 arccos at 1e-8, T2 haversine and arccos at eps = 1e-8, T3 law-of-cosines chord): the error values stay in the
  instrument notes and Table 2.1 as a conditioning comparison; the assertions are not carried.
- the remark that the Helix-side dodecardinal frame is "listed as superseded architecture", and that the engine uses the word
  for a different arrangement (edition: source definition adopted, engine arrangement described under its own heading).
- "lattice fork ... recorded in Chapter 1" (Chapter 1 of the original does not contain it; the edition ties the direction sets
  to Prop. 1.3 and the isotropic network instead).
- residuals R2.1-R2.3 -> Path forward (2 items); "Not established" paragraph; the pre-registration/run history paragraph
  (V3 clause correction, run 2 addition of T8); "no exponent has been assigned to an SDT state" and "the refusal is an
  implementation restriction" recast as statements of the data type's domain.
Added: five-part components derived from coordinates; error laws of the three forms (Table 2.2) with half-ulp result (E1);
cap derivation and exact series (2.5)-(2.6), Table 2.3 (E3); Prop. 2.1 with proof; Prop. 2.2 equal Voronoi cells and Euler counts
(E2, E4); Exercises 7-8. Tests E1-E5, V5. Instrument fault in run 1 (V5 float accumulation; kept in Record/runs/ch02_run1);
run 2 met all 77 checks.
Labels: no measured input; rows tokenised.

## Chapter 3

Removed / recast:
- R3.2 supersession note (the Ruleset still lists T16 as the earlier clock-rate form; "the earlier form gave half the
  solar shift"): dropped from the edition (it records a superseded relation). Original 3.9, R3.2.
- R3.6 and the "Status of the depth" paragraph, which called the engine's identification z = Om/r "an error to be removed"
  (author's ruling of 2026-11-03): recast as "The depth as an input" (the engine's depth evaluated; deriving z(r) from the
  contact mechanics is Path forward item 1). The disclosure that every value rests on the engine's depth is KEPT.
- R3.1 (exponent set to reproduce measured first-order coefficients): the substance is kept as a ledger row, now with the token
  CALIBRATED(1) (original wording: "posited relations ... contaminating input: measured solar spectral shift and first-order
  Shapiro coefficient"). The token is an edition decision: it states exactly what the original disclosed.
- R3.3-R3.5 -> Path forward (4 items); "Not established" paragraph; run history paragraph (T2 changed to exact rationals
  before run 1; V1 repaired after run 1; the T-results of run 1 not quoted).
- "the shared circular law cannot supply discrete occupancy ..." recast as pointers to Chapters 26, 28, 33.
Added: dispersion of the uniform one-way chain (omega = c kappa); inverse relation (3.5); series sum (k+1) z^k with closed forms
for the second and third order (3.9), Table 3.4 (E1, E2, V3); fork coefficients 3 vs 4 and the relative splittings z/2 and
Delta2/(3 Delta1) (E3); Exercises 7-8. Instrument note "clock rate" -> "oscillator rate". Run 1 met all 35 checks.
Labels: CALIBRATED(1) stored l_P retained (the engine header at laws.hpp:111-119 gives the same tier).

## Chapter 4

Removed / recast:
- Residuals R4.1-R4.4 -> Path forward (4 items). "Domain premise" paragraph (the per-target alternative giving F = 0
  everywhere; "Law I's premises do not select between these two") recast as premise P7 (common source ball, engine's
  convergence floor) plus a Path forward item.
- "Record of the run" paragraph (run 1 missed T5 by 2.6e-12 against 1e-12 because the two routes rounded tau differently;
  an instrument fault, repaired in the original instrument); the sentence on the Ruleset/Laws numbering conflict and the
  "supersession ledger"; the remark that comments in laws.hpp quote T_CMB = 2.725 K values; "Not established" paragraph.
- Proposition 4.2's wording "divergent alternatives that Law I excludes" -> the unique-exponent statement.
Added: n-dimensional exponent; disc-target correction derivation; shell-width-one population 4 pi d^2 + pi/3 derivation;
Prop. 4.3 (Madelung form of the lattice offsets, theta representation, Table 4.1); Props. 4.4-4.5 (exact directional and scalar
content of the displaced observer, series, edge value 1/2, Table 4.2); the two gradients distinguished; Exercises 7-9.
Instrument rebuilt on tb_common (mojibake removed; tests V3, E1-E5 added). Run 1 stopped at V3 (cancellation in theta - 1:
instrument fault, kept in Record/runs/ch04_run1); run 2 met all 23 checks.
Labels: l_P CALIBRATED(1) (aligned with Ch1 and Ch3 and with the engine header; the original Ch4 row described the same stored
number without the token); kappa = 1 tokenised CONSTRUCTION; a_rad tokenised "unit bridge" (stored value).

## Chapter 5

Removed / recast:
- Section 5.5 "Theorem numbering and supersession": the four numbered "discrepancies" and "the supersession ledger carries each"
  became a cross-reference table (Table 5.4) with a citation rule; the Ruleset T16 square-root form, "the engine defines no
  function of that name any longer", the 2026-10-16 label correction note, and "None of these discrepancies is edited here" are
  not carried. Residuals R5.1-R5.5 (Ruleset currency, numbering of T7-T9, boundary event, wake, Law II) -> Path forward (3 items).
- "A limit of the scan" paragraph recast as a reading note; run history (run 1 output-encoding fault) dropped.
- Instrument: the assertions "T18 absent from the Ruleset table", "no function of the earlier dilation name", "Ruleset T16 row names a
  square-root form" are not carried; the reporting of the Ruleset NAME column (quoted names include a word the register excludes)
  is replaced by the theorem ids. Chapter text uses the book's own names (interaction-radius relation).
Added: Prop. 5.1 (isotropic moments: monomial closed form with Gaussian proof, fourth-moment tensor, directional traction mean and
variance) with executed checks; Law VI winding budget (5.5) with exact check; principal-relation column of Table 5.2; Exercises 6-8.
Tests V3, E1-E4. Run 1 failed V3 line 1 (registered tolerance 1e-15 below the rounding of a 384-term sum; marked post-run clause in
the registration, kept in Record/runs/ch05_run1); run 2 met 23 checks; run 3 (E4 added before it) met all 26 and is the run of record.
Labels: none measured; rows tokenised.

## Chapter 6

Removed / recast:
- Residual R6.5 (a_rad stored to five digits, a proposal to store more digits) and the Table 6.2 framing of the last row: the row stays
  as a stored-digits statement (4.4e-6), the proposal is not carried. R6.3 (migration of tools off T_rec/z_rec) not carried (engine
  hygiene). Residuals R6.1, R6.2, R6.4, R6.6 -> Path forward (4 items).
- Disclosure wording: "R_CMB ... fails the delete-test (class X)" -> "conditions the Law I chain; the magnitudes inherit it";
  "the account the framework does not follow" (T_rec, z_rec) -> "retained legacy values"; "mu_* ... a borrowed unit" -> "in nuclear
  magnetons, recast to a native ratio before use". Same recasts in the edition's sources/MEASURED_CLASSIFICATION.md (role names
  unchanged; identifiers unchanged, including the engine identifier e_charge, quoted).
- Run history (run 1 V2 clause contradiction), "Not established" paragraph.
Added: explicit dimension matrix and null space of S1; proof that Dw = 0 gives unit-independence (the original said "row space of D^T":
corrected to the row space of D); photon number density and mean photon energy (E2, E3); third spectral convention (per logarithmic
interval, n = 4, E1) with Table 6.3; general root equation (6.4); correlated-ratio formula and Exercises 4, 7, 8 replacing the a_rad
digit exercise. Run 1 met all 51 checks.
Labels: l_P CALIBRATED(1) retained (engine tier).

## Chapter 7

Removed / recast:
- "A discrepancy in the engine's comment" (laws.hpp:2404 quotes the cinquefoil polynomial for the proton's trefoil) and residual R7.1
  (proposed correction): NOT carried (an engine text finding; it remains in the full textbook and in Textbook/sources/ENGINE_PROPOSALS.csv).
  The edition states the correct trefoil polynomial. Instrument T2 assertions about the quoted polynomial not carried.
- "the engine records that PPT09 puts W=2 exactly level with two separated W=1 branches and determines no barrier, lifetime ..." recast
  as Path forward item 2; R7.2 (the lock "is not derived") recast as the target statement of Proposition 7.1 plus Path forward item 1;
  R7.3, R7.5 -> Path forward; R7.4 kept as a "posited" ledger row. "A ledger that omits outgoing channels is incomplete; it does not
  show a failure of conservation" -> statement that a winding change conserves when the outgoing channels carry the difference.
- Run paragraph; "Not established" paragraph.
Added: genus and crossing-number columns (E2); Milnor-conjecture remark; Proposition 7.1 (kinematic reading of the lock: common
angular rate, equal budget per winding, varpi = c/(a sqrt(q(p+q))), with proof); smoothing rates in the closed form
varpi^2(p^2 m^2 + q^2 n^2) (E3); Conway recurrence for T(2,n) (E1); Exercises 7-8. Run 1 met all 36 checks.

## Chapter 8

Removed / recast:
- "TOY" label and the sentence "Examples marked TOY are generic": the one-dimensional relay update is built out into a reference
  model (Section 8.4); its parameters are declared CONSTRUCTION and printed with the SYNTHETIC tag.
- Section 8.6 and Table 8.3 of the original reported the loss of accuracy of the engine's `step_locus` near the centre (budget 8u/rho^2,
  total loss at rho = 1e-8) and a proposal to use the half-angle form in `step_locus` (R8.5): NOT carried as an engine finding. The
  edition presents the two algebraic forms of the step in the instrument's own implementation (Table 8.6) and keeps the statement
  that a floor is not a continuation (T4 floor check kept). The engine finding remains in the full textbook.
- The double-precision totals "1.0045 at f = 0.75, 1.4e6 at f = 1" and the run-1 "registered criterion could not be met" remark:
  reframed as the statement that a floating-point sum of a growing oscillation is not a conservation measure; totals not tabulated.
- Run history (three runs: double-precision criterion, overflow trip at 11/20), residuals R8.1-R8.5 (-> Path forward, 4 items),
  "Not established" paragraph, "The engine contains a function of this kind ... not covered by the uniqueness theorem" recast as
  existence (Peano) plus exact engaged volume plus a Path forward item.
Added: Section 8.4 reference model (Definition 8.4; Propositions 8.1-8.4 with proofs: conservation, positivity iff f d_max <= 1,
l1 contraction, spectral stability with bipartite coincidence and the fcc 1/8 vs 1/12 split, exact relaxation rate, continuum limit
with truncation coefficient f/2 - 1/12 and fourth order at f = 1/6); six periodic contact graphs incl. the coordination-4 diamond
network; Tables 8.1-8.4; (8.3) exact engaged volume; Exercises 6-9. Tests V4, E1-E7. Run 1: 100/101 (E6 mass at f = 1/6: coefficient
rounding over 24,576 steps; instrument evaluation changed to flux form, criterion unchanged; run 1 kept); run 2 met all 101.

## Chapter 9

Removed / recast:
- Residuals R9.1-R9.7 -> Path forward (5 items: P7, P8 with the operator-level account, displacement-to-push law, traction factor of the
  engaged volume, domain). Source column of the P7/P8 premises ("not derived from P1-P6; recorded as residual R9.1/R9.2") recast to
  "Law III premise" and "bookkeeping cases of the geometry"; the ledger states "DERIVED given P7 and P8".
- "Numbering" paragraph (Complete Laws writes P_conv = Phi/(3 l^3) in Corollary 3.2; "the two sources use the symbol for different
  quantities; the supersession ledger carries the entry"): reduced to a one-sentence identification (the corollary's expression is
  the engine's P_cf). The sentence on "the earlier factor-six discrepancy in the traction work of 2026-10-27" and the remark that
  the 2026-10-27 investigation records u_CMB/3 as not the same quantity as P_conv: not carried.
- Section 9.2.1 header ("Added 16 November 2026 ... not yet placed under a registered instrument (R9.7)") and "Two classical objections
  to shadow models therefore have no object here" (a defensive framing): the positive description of the medium is kept and moved to
  Section 9.8; the cascade is now under an instrument (E2); "No significance is assigned to r_*" not carried.
- the registered-limit column of the T3 table; run paragraph ("single run met every criterion"); "Not established" paragraph.
Added: exact closed forms of Pi_par and Pi_perp for every displacement with edge values 1/4, 1/8, 1/2 and 1/4 (E1); the s^4 coefficients;
Table 9.1 at s/R = 0.1, 0.5, 0.9; verified displacement cascade (Table 9.2, E2) with exact first-shell thickness; the G(x) series (E3);
Exercises 7-8. The instrument moved onto the shared helper. Run 1: 77/81 (four registered tolerances were arithmetic slips: edge size
and the omitted 7x^4/128 term; marked post-run clauses; kept); run 2 met all 81.
Labels: the cascade rows carry the stored l_P (CALIBRATED(1)).

## Chapter 10

Removed / recast:
- Table 10.1 rows at r = 0.75 (R1+R2) ("bodies overlapping, not physical": ratios 0.904030, 0.794813, 0.858923), the paragraph "Below contact the
  upper limit becomes r < R1+R2 and the integral is truncated; the ratio falls below 1 ... outside the model" and the instrument assertion
  "ratio < 1 for r < R1+R2": not carried; the domain statement r >= R1+R2 is kept. Exercise 6 of the original (why the ratio is below 1) recast
  as Exercise 8 (why the integral changes character).
- Residuals R10.1-R10.5 -> Path forward (5 items); R10.4 ("the relation between geometry and weights is a modelling choice, not a derivation") ->
  "derive the weights"; "Not established" paragraph; the registration/run paragraph.
Added: far-field force for bodies of any shape (10.7); Proposition 10.2 (Cauchy projected-area mean S/4 with proof; orientation-mean
coefficient U S1 S2/(64 pi r^2)) verified for cube, cylinder, sphere (E1); interception cross-section of a cubic cell (1, 3/2, sqrt3) supporting the
Chapter 4 path item; symmetry of the finite-body force (E2); Exercises 6-7. Run 1 met all 32 checks.

## Chapter 11

Removed / recast:
- The original rejection of the geometry `R_nuc = Z R_p` and its squared-count test; the edition presents the registered linear source-count relation as the engine rule and exercises the rule for one and two counts.
- The original run-history paragraph, residual list R11.1-R11.8, status and scope sections, stale-comment report, and uninstrumented-arithmetic framing; positive derivations and the five short path-forward routes are retained.
- Statements about the unresolved sign, contact derivation, radius selection, and independent spation-pitch route are recast as explicit future derivations, with closure-task tags K/P/N/B/Z.
Added: finite-sphere assembly from Chapters 9-10; pressure closed forms and log-sensitivities; pressure ladder and transfer-volume identity; two-count and Om-scaled force relations; surface hierarchy; gravity-class conversion and G output form; dimension checks; input ledger; six exercises with answers. The registered extended instrument reports all 73 checks met. The measured G value appears only as an OBSERVED comparison input; the forward force law uses the stored pressure and lengths.
Labels: stored l_P remains CALIBRATED(1); proton and cosmological boundary values remain OBSERVED; force-count and hydrogen balance constructions remain CONSTRUCTION.

## Chapter 12

Removed / recast:
- The source-comparison sections on alternative angular distributions and their finite-speed response; the showcase presents the retained first-order dipole derivation and registers no comparison assertions.
- The source's unexecuted equivalence framing; the edition keeps the Law IV momentum-volume relation and routes the gravity-class connection through Path forward.
- Failure history and residual lists R12.1-R12.6 are omitted from the reader chapter; the derivations still dependent on contact, transport, or geometry are expressed as future work.
Added: derivation of the isotropic second moment and momentum relation; exact radial lock integral and complementary wake; the boundary-conditioned convergence floor; a tokenised mass-derived nuclear volume table; factor sensitivity; six answered exercises. The edition instrument registers helper, angular, momentum, volume, floor, volume-ledger, and sensitivity checks. Run 1 met all 27 criteria.
Labels: stored l_P remains CALIBRATED(1); the floor inherits OBSERVED R_CMB; nuclear volume bookkeeping remains CONSTRUCTION because measured masses generate both sides.

## Chapter 13

Removed / recast:
- The original source-comparison sections on alternative depth allocations and differing derivation routes; the edition states the engine's depth identities and assigns constitutive selection to Path forward.
- The source residual register and run history; positive derivations, exact algebra, engine correspondence, and stated premises are retained.
- The action reconstruction is presented conditionally on fixed action per local cycle. Depth, transverse response, mode weighting, and endpoint transition remain concise future derivations.
Added: budget circle and sensitivities; recurrence/oscillator relation; two-leg longitudinal closure; persistence-action derivation of energy, momentum and invariant; cancellation-free kinetic energy; direction-resolved response; depth and hop-duration identities; varying-parameter response; circular branch; finite-energy endpoint; technical exercises. The edition companion was built and run directly; 39 checks met.
Labels: c remains a unit bridge; the saturated budget is CONSTRUCTION; E0 and m0 inherit Law IV inputs; persistence action and finite-energy family retain their stated conditional/construction roles.

## Chapter 14

Removed / recast:
- Generic-model and source rejection framing; the two-stream process is presented as a parameterised reference model with a declared SYNTHETIC parameter and strict domain.
- Original run history and open-problem list; response kernel, polarisation, energy flux, physical reversal and loading inputs are stated as specific next derivations.
Added: state-space contract, exact recurrence update, conservation and positivity proof, causal support, Fourier matrix and eigenvalues, band edge, attenuation, phase/group relations, diffusion coefficient, direction-correlation variance, wavelength-conditioned parameter bounds, known-gradient ray equation, RK4 step-halving at observed order 4.00116, acoustic relation, and directional-transfer solution. Run 1 retained; run 2 met all 50 criteria.
Labels: reversal parameter and known-gradient ray profile are CONSTRUCTION/SYNTHETIC; model outputs are DERIVED or COMPUTED; acoustic relation is COMPUTED from the engine input.

## Chapter 15

Removed / recast:
- Original source rejection and run-history commentary; the chapter presents the region balance, the engine kernel identities, contact-state handling, and emitter flux as positive mechanisms.
- The chain is titled and specified as a reference model, with all free fixture values tagged SYNTHETIC.
- The engine energy-order assessment uses the eccentric-orbit step-halving results; circular-orbit values remain outside the reader-facing result.
Added: region content and momentum equations including explicit recoil; pairwise proof of weighted momentum, angular momentum and energy invariants; measured Verlet/RK4 order on an eccentric orbit; equal-source three-body check; synthetic finite-body contact-state fixture; dipole-emitter momentum flux; tokenised input ledger; five closure routes and six exercises. Run 1 met all 22 criteria.
Labels: all generic chain, body, collision and angular-pattern parameters are SYNTHETIC; c remains a unit bridge; computed closures inherit engine definitions.

## Chapter 16

Removed / recast:
- Original failure and residual framing; the edition states exact, continuum-order, and scheme-specific conservation as separate positive mechanisms.
- Chain and scheme cases are designated reference-model fixtures with SYNTHETIC parameters. Engine transport coefficients are kept within the stated dilute hard-lock domain.
- Measurement-comparison commentary is omitted; the chapter reports the registered kernel equations, ratios, and input scalings.
Added: exact ring recurrence, two-field balance system, first-order telegraph limit, parabolic diffusion coefficient, Fourier and real-space convergence tables, flux-form conservation, expanded-scheme order, engine transport formulas, Pr/Sc/Le ratios, scaling laws, and exercises. Run 1 met all 39 criteria.
Labels: model and transport evaluation settings are SYNTHETIC; k_B remains a unit bridge; engine moments retain their engine-derived provenance.

## Chapter 17

Removed / recast:
- The unregistered electron-extent comparison and multiple candidate confinement loads; the edition retains the three engine-defined route/boundary/interaction lengths and assigns independent spectral-radius inference to Path forward.
- Residual and source-status lists; the route and its engine response are presented as computed kernel results, with electron-specific closure given as research tasks.
Added: hydrogen-rung and circulation-ladder identities; three-length table; central-power-law equilibrium and epicyclic derivation; stability boundary at p=3; engine pair-response check; central reference-model contract; RK4 step-halving at observed order 3.99989; input ledger and six exercises. Runs 1-4, including convergence-probe revisions, are retained. Run 5 met all criteria; run 6 is the output of record at 25 checks.
Labels: shared CODATA relations remain shared-input; central exponents and perturbations are SYNTHETIC; engine and ladder identities retain computed provenance.

## Chapter 18

Removed / recast:
- Original unregistered engine-throughput, mismatch-output, and turbine narratives; no numerical or causal claim from that section is presented as an executed result.
- Original residual and run-history framing; open measurement and response work appears as concrete path-forward derivations.
- The lock-radius comparison is retained with the distinct operational definitions and missing uncertainty metadata stated alongside the ratio.
Added: independent coordinate void construction; tetrahedral channel moment derivation and quadrature; ordered lock-length comparison; explicit inverse-evaluation classification of the wake closure; interaction-volume and pressure identity; input ledger and five exercises. Showcase run 1 met all 29 registered checks.
Labels: generated directional fixtures are SYNTHETIC; stored constants, engine definitions, derived geometry, and shared-input identities retain distinct provenance.

## Chapter 19

Removed / recast:
- Original run-history narrative from the reader chapter; all source runs remain preserved in the textbook validation record.
- Failure and residual framing around the endpoint solver and capacity helper; the reader presents the registered final kinematics and the exact capacity domain.
- The open conversion programme remains as rate, spectrum, medium-recoil and spatial-contact derivations, without an assigned lifetime.
Added: free-conversion Q and endpoint derivation; direct convention-mass endpoint sensitivity; synthetic phase-space coverage probe; max-flow formulation and min-cut capacity derivation; four parent contact ledgers; engine capacity domain comparison; input ledger and four exercises. Showcase run 1 met all 23 registered checks.
Labels: sampler fixtures are SYNTHETIC; channel masses are engine convention values; rest energies are measured inputs; graph outcomes are exact computed integers.

## Chapter 20

Removed / recast:
- Original run-history and residual framing; the reader presents the exact algebra, its tested domain and the separate physical observables required downstream.
- Table-coverage discussion is retained as an arithmetic consequence of the $(Z,N)$ wedge, without presenting coverage as independent evidence for physical modules.
Added: independent integer compositions; alpha and helion validity domains; raw-pair recomputation of isotope aggregates; binary rearrangement derivation and exhaustive split enumeration; unimodular $(Z,N)$ relabelling and overlay identities; input ledger and four exercises. Showcase run 1 met all 24 registered checks.
Labels: all checks use exact integer arithmetic; isotope pairs retain their stored-list provenance; physical module evidence is assigned to contact, geometry and energy work in following chapters.

## Chapter 21

Removed / recast:
- Original residual and discrepancy framing; the reader gives the exact capacity domain and separates the declared slot rule from geometric placement.
- Original validation prose about classifications is replaced by a positive table of the registered frozen-geometry results.
Added: flow/min-cut proof; module internal-contact identity and slack ledger; named-nucleus table; alpha, tetrahedral, bent-rod, star and icosahedral geometry results; input ledger and five exercises. Showcase run 1 met all 23 registered checks.
Labels: normalized coordinate and sphere-radius fixtures are SYNTHETIC; the degree-three limit remains an engine construction rule; computed graph and geometry results retain their specific domains.

## Chapter 22

Removed / recast:
- Historical rigid-sphere closure claims and unregistered radius comparisons are omitted from reader results; the record retains the source chapter and registered arithmetic run.
- Open residual framing is recast as specific derivations for pricing, later-tier topology, deformation response and independent prediction.
- The parity match is presented as a $(Z,N)$ identity through $n_t=N-Z$, not as independent evidence.
Added: triangular lattice derivation; exact shell/link split; closure and onset-family tables; forward-value status of 184; Euler bound and later-tier domain; parity set and input ledger; five exercises. Showcase run 1 met all 23 registered checks.
Labels: stored closures are comparison inputs; 184 is computed forward; pricing remains a construction premise; geometric histories are not presented as current execution.

## Chapter 23

Removed / recast:
- Original rejection-framed constant-contact hypothesis test; reader presents the computed per-contact values and relative spread as a positive result.
- Historical mass-registration correction and unrerun whole-range radius comparison; source runs and registrations remain in `Textbook/validation/`.
- Residual-list framing; energy functional, Hessian, barriers and measurement maps are stated as concrete next derivations.
Added: mass-form binding ledger, contact-energy spread instrument, separation-energy equations and mirror identity, distinct bulk/contact/measured radius values, reference-model contract and five path-forward routes. Showcase run 1 met all 16 registered checks.
Labels: nuclear masses are stored measured entries; alpha binding is a typed construction input; contact counts are derived from fixed graphs; radius values retain distinct operational roles.

## Chapter 24

Removed / recast:
- Original label-inventory and residual framing; reader focuses on multipole geometry, orientation averaging and exact inversion classifications.
- No measured-label comparison is stated; source measured labels are not part of the registered structural instrument.
Added: normalized multipole invariant; symmetric-solid rank table; weighted cancellation example; module multipole table; SO(3) average proof and execution; labelled inversion table; reference-model contract and five path-forward routes. Showcase run 1 met all 25 registered checks.
Labels: all point coordinates and weights are SYNTHETIC; computed rank content applies only to the stated fixtures; parity needs circulation and observable transformation data.

## Chapter 25

Removed / recast:
- Original unrerun measured-line comparisons and run-history framing; the reader reports the executed internal routes and closed-form values.
- The rotation-field relation is presented with its computed $1/\sqrt Z$ scaling and the general-$Z$ algebraic form as a derivation target.
- Residual lists are recast as sourced line-list, higher-order, restoring-operator and independent-depth tasks.
Added: 50-state ladder identities; rotation-field ratio; Rydberg and wavelength routes; isotope reduced-mass response and second-order remainder; approximation scale; input ledger and four exercises. Showcase run 1 met all 22 registered checks.
Labels: CODATA constants remain stored measured inputs; Rydberg comparisons share those inputs; line-list comparison remains future work.

## Chapter 26

Removed / recast:
- Original failure and root-finder repair history; source runs remain preserved outside the reader edition.
- Closure-versus-persistence distinction is retained as a response-spectrum result, without a rejection-framed conclusion.
- Historical speed-limit framing is stated as the leading-order domain of the ladder.
Added: conditional recurrence derivation; kernel-exponent family and radial response; Ritz and series-limit identities; speed budget; reference-model contract and four exercises. Showcase run 1 met all 20 registered checks.
Labels: exponent sweep is SYNTHETIC; action and Rydberg checks are shared-input; formulas retain fixed-source and central-route domains.

## Chapter 27

Removed / recast:
- Original run history and registered-rejection language; the edition instrument records the hyperfine-to-finite-size ratio numerically.
- Line-extraction history is omitted; no measured splitting comparison is presented in the structural result.
- Original residual list is recast as mode-operator, coefficient and measurement-map derivations.
Added: fine-scale formula and $l(l+1)$ comparison; three hydrogen correction orders and adjacent ratios; input ledger and four exercises. Showcase run 2 met all 11 registered checks.
Labels: stored constants retain measured provenance; comparison splitting is not an input; hyperfine and finite-size entries are scale estimates.

## Chapter 28

Removed / recast:
- Original unmeasured-line caveats and residual list; reader gives the model domains and concrete response, detector, mode-coupling and medium-recoil tasks.
- Initial T5 return-error probe is retained in the working record; the refined 128/256/512-step run is the promoted output.
Added: response-kernel/FWHM derivation; independent convolution identities; Voigt computation; route Fourier/Bessel reference model; RK4 convergence and energy/angular-momentum ledger; stable recoil identity; input ledger and five exercises. Promoted run 3 met all 24 registered checks.
Labels: response, broadening and route fixtures are SYNTHETIC; hydrogen recoil derives from stored transition and mass inputs.

## Chapter 29

Removed / recast:
- Original run history and minimizer diagnostic phrasing; the edition reports the energy, stationary residual, curvature minors and start counts.
- The bounded multi-start result is stated as a numerical comparison over registered initial states, with scope stated in the reader chapter.
Added: energy functional and pair-price table; analytic gradient checks; independent log-radius starts; Hessian positivity; first-ionization and frozen-versus-relaxed energy tables; reference-model contract; input ledger and exercises. Showcase run 1 met all 16 registered checks.
Labels: starts are SYNTHETIC; seat geometry and pair prices are CONSTRUCTION; measured ionization energies retain observed provenance.

## Chapter 30

Removed / recast:
- Original rejection-class vocabulary and residual list; the reader states the rank-2 comparison as a positive computed relation with its equal-weight domain.
- Historical registration language; a new Showcase pre-registration and run record carry the edition execution.
Added: constrained similarity objective; exact-fit and fixed-seed freedom results; symmetry-rank table; isotope scale inputs; input ledger; four tagged path-forward tasks and exercises. Showcase run 1 met all 14 registered checks.
Labels: random geometries and magnitudes are SYNTHETIC; solid and seat directions are CONSTRUCTION; moments and residuals are COMPUTED.

## Chapter 31

Removed / recast:
- Failure-framed source history and self-deprecating model labels; analytic domain conditions and parameterized reference families remain.
- Draft-only chronology and run-history clauses; the Showcase registration and promoted execution hold the edition record.
Added: equilibrium and dissociation definitions; Mie closed forms and inverse mapping; isotope ratios; curve-shape discriminator; relaxed pathway calculation; reference-model contract; input ledger, tagged path forward and exercises. Showcase run 1 met all 22 registered checks.
Labels: energy curves and route surfaces are SYNTHETIC; stored masses are MEASURED-INPUT; calculated molecular ratios are DERIVED or COMPUTED.

## Chapter 32

Removed / recast:
- Stand-in labels and source residual inventory; the reader specifies parameterized reference states, exact domains and module boundary.
- Instrument rejection-class descriptions; tensor stability and anisotropy are stated as relations with their numerical values.
Added: cubic eigenvalue derivation; Voigt/Reuss identity; coexistence slope; thermal half-space solution and numerical comparison; material aggregation contract; input ledger, tagged path tasks and exercises. Showcase run 1 met all 20 registered checks.
Labels: all generated material constants and grids are SYNTHETIC; outputs are DERIVED or COMPUTED; measured material properties remain a forward comparison.

## Chapter 33

Removed / recast:
- Source commentary on identity and residual categories; reader separates pointwise identities from cross-radius evidence.
- Draft chronology and source run clauses; Showcase pre-registration, instrument and promoted output carry the edition execution.
Added: circular state equations; shared-input hydrogen ladder; observed processed six-planet table; independent Earth surface/lunar comparison; state derivative; input ledger, tagged path items and exercises. Showcase run 1 met all 16 registered checks.
Labels: atomic constants and stored Earth values retain MEASURED-INPUT provenance; orbital elements are OBSERVED processed inputs; computed estimates are COMPUTED; illustrative state functions are SYNTHETIC.

## Chapter 34

Removed / recast:
- Source run history and repair chronology; the reader gives the point-source condition and the resulting equations.
- Stand-in and residual-list presentation; the $r^{-3}$ perturbation is a parameterized response family with an explicit domain.
Added: conserved radial ledger; turning-point and open-route formulas; exact apsidal response; integrated values and numerical settings; input ledger, tagged path items and exercises. Showcase run 1 met all 27 registered checks.
Labels: trajectories and perturbations are SYNTHETIC CONSTRUCTION; analytic relations are DERIVED; integration values are COMPUTED.

## Chapter 35

Removed / recast:
- Source build/run repair history and rejection phrasing; reader reports promoted geometry, quadrature and retardation values.
- Model self-labels and residual inventory; seven-circle boundary model is named with moment and distance-dependent error values.
Added: channel weight derivation; solid-angle and edge equations; overlap accounting; retardation contraction; input ledger and numerical contract; tagged path tasks and exercises. Showcase run 1 met all 33 registered checks.
Labels: edge and motion fixtures are SYNTHETIC; channel geometry is CONSTRUCTION; integrations and residuals are COMPUTED.

## Chapter 36

Removed / recast:
- Registered-ordering rejection and run-history clauses; output records the numerical ordering by epoch without a rejection criterion.
- Source review notes; reader states fitted ephemeris inputs, conditional scope and omitted source terms.
Added: nine-body kernel and integration conditions; four-epoch comparison table; momentum/barycentre ledger; source and initial-state sensitivity; input provenance; tagged path tasks and exercises. Showcase run 1 met all 14 edition checks.
Labels: DE441 states and comparison positions are OBSERVED processed inputs; ephemeris source parameters are MEASURED-INPUT; perturbation cases are SYNTHETIC.

## Chapter 37

Removed / recast:
- Source argumentative objections and non-quantitative history; reader states pressure dimensions and the missing transfer equation directly.
- Solar interior stand-in label and residual inventory; reader defines the polytropic reference closure, state, equations and domain.
Added: source-length hydrostatic relation; Lane–Emden contract and known answers; solar count and central values; pressure-domain calculation; luminosity-conditioned chain accounting; input ledger, tagged path and exercises. Showcase run 1 met all 23 registered checks.
Labels: luminosity is MEASURED-INPUT; solar source length is OBSERVED processed; structural and chain quantities are COMPUTED; polytropic interior is SYNTHETIC CONSTRUCTION.

## Chapter 38

Removed / recast:
- Incorrect registered peak prediction and rejection-class output; the computed disc/scalar curve and numerical peak are reported directly.
- Source residual inventory and proposal commentary; reader gives the baryonic construction and the required independent response derivation.
Added: exponential-disc Bessel formula and asymptotic check; inferred source-length slope; baryonic-disc comparison table; reference-model contract; input ledger, tagged path items and exercises. Showcase run 1 met 20 edition checks.
Labels: rotation data are OBSERVED compiled literature inputs; disc profile and engine baryonic parameters are CONSTRUCTION; computed curve and ratios are COMPUTED; random controls are SYNTHETIC.

## Chapter 39

Removed / recast:
- Source tolerance-repair chronology and untested header-comment comparison; reader reports the executed delay and branch-sensitive quantities.
- Residual list and external-theory comparison framing; reader centers the common relay profile and its shared delay/bending consequences.
Added: inverse-speed expansion; path delay; Bouguer integral; strong-depth branch comparison; reference contract, input ledger, tagged path tasks and exercises. Showcase run 1 met all 17 registered checks.
Labels: solar boundary constants are MEASURED-INPUT; active profile is CONSTRUCTION; alternate profiles are SYNTHETIC; computed values are COMPUTED.

## Chapter 40

Removed / recast:
- Run repair chronology from the reader; retained as interrupted run records in the working ledger.
- Strong-depth scope and residual list; reader states active-profile equations, conditional interior construction and transfer requirements.
Added: regular interior reference family; exact coordinate-time and local-duration integrals; late-time scaling; angular-impulse ledger; input contract, tagged path and exercises. Run 3 met all 18 registered checks.
Labels: closure profile is CONSTRUCTION; interior fixtures are SYNTHETIC; stored source lengths and integrated values are COMPUTED.

## Chapter 41

Removed / recast:
- Generic-function toy labels and residual inventory; functions are identified as SYNTHETIC reference inputs with explicit domains.
- Failure-framed chart wording; output records nonpositive-input counts and product-composition differences.
Added: ratio and derivative transformation; compatibility relations; distinct constitutive routes; chart-domain computation; input contract, tagged path tasks and exercises. Showcase run 1 met all 19 registered checks.
Labels: all response functions and reparameterizations are SYNTHETIC; identities are DERIVED; numerical residuals are COMPUTED.

## Chapter 42

Removed / recast:
- Registered rejection and run-history clauses; the complete coordinate-row rank result is stated directly.
- Unexamined nonlinear and provenance items are converted to tagged path-forward tasks; nullity scope is stated as an inventory property.
Added: exact rational rank/nullity; null-basis and span verification; pairwise versus hyperedge counts; independent-row and information-gain tests; input contract, path tasks and exercises. Showcase run 1 met 20 edition checks.
Labels: matrix and basis are CONSTRUCTION from the frozen atlas; arithmetic results are COMPUTED exact; physical classification remains PENDING.

## Chapter 43

Removed / recast:
- Generic stand-in labels and source repair history; reader presents parameterized reference models and numerical conditioning.
- Analogy discussion and residual inventory; reader retains only the KKT result and physical operator derivation tasks.
Added: state-map versus progression equation; sensitivity singular values and measurement-time comparison; KKT stationarity and envelope response; reference contract, input ledger, tagged path and exercises. Showcase run 1 met all 19 registered checks.
Labels: allocation and response functions are SYNTHETIC; KKT relations are DERIVED; numerical outputs are COMPUTED.

## Chapter 44

Removed / recast:
- Source run repair and proposal-to-author clauses; reader reports computed constants, stored rounding and their numerical effect.
- Residual inventory; reference-spectrum calibration, octave-origin calibration and shape comparison are separated by domain.
Added: three readings and peak-variable relation; equal-energy mixture residual; octave ratios and Earth-scale offset; input ledger, reference-model contract, tagged path tasks and exercises. Showcase run 1 met all 34 registered checks.
Labels: CMB is OBSERVED FIRAS input; SI constants are MEASURED-INPUT; octave origin is CALIBRATED(1); mixture fixtures are SYNTHETIC.

## Chapter 45

Removed / recast:
- Numerical cancellation repair history; reader gives the stable endpoint form and its relation to the ratio definition.
- Comment and residual inventory; reader keeps competing conventions, composition and the constitutive depth/pressure distinction.
Added: count bookkeeping; exact A/B comparison; composition residuals; solar matched calculation; input contract, tagged path tasks and exercises. Showcase run 1 met all 32 registered checks.
Labels: solar values are MEASURED-INPUT; endpoint fixtures are SYNTHETIC; relation and results are DERIVED or COMPUTED.

## Chapter 46

Removed / recast:
- Source chronology and route alternatives; reader states the log-response crossing equation and its evaluated paths.
- Boundary labels are explicit: CODATA inputs are MEASURED-INPUT, stored proton radius is OBSERVED, lock radius is DERIVED, and response-rate fixtures are SYNTHETIC.
Added: lock-to-stored radius correction, constant and variable response crossings, end-state radius comparison, tagged path tasks and exercises. Showcase run 1 met all 23 registered checks.
