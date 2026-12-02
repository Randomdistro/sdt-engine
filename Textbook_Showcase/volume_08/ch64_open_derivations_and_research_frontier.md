# Chapter 64 — The Research Programme

*Volume VIII. Edition of 18 November 2026. Companion and output: [`ch64_research_programme.py`](../examples/ch64_research_programme.py), [`ch64_output.txt`](../validation/ch64_output.txt).* The research programme is a set of derivations with declared outputs, cross-links and dependencies.

## 64.1 Closure tasks

| Code | Derivation target | Reader-facing consequence |
|---|---|---|
| K | Contact-response and constitutive operator | Fixes force, traction, transport and boundary response |
| P | Particle routes, persistence and progression | Connects topology and route geometry to measured lifetimes |
| N | Nuclear seating and composite response | Computes stable structure and source response |
| A | Atomic modes, emission and detector response | Connects boundaries to spectra and recorded events |
| S | Stellar processing and release | Closes interior transport and luminosity histories |
| Z | State progression and duration | Maps state paths to physical elapsed time |
| C | Cosmological history and distance | Connects release, propagation and present observables |
| B | Compact boundary closure | Determines finite state, stress and response at compact endpoints |

The dependency register gives K as the common constitutive foundation; P, N, A, S and Z depend on K; C depends on K and Z; B depends on K and Z. This ordering keeps local response and progression upstream of large-scale history and compact-boundary integrations. The research-programme companion scans each chapter's “The next horizon” section and writes the chapter-to-task relation table to [`RESEARCH_PROGRAMME.csv`](../sources/RESEARCH_PROGRAMME.csv).

## 64.2 Execution order

First derive K with a stated state space, constitutive law, conservation ledger and calibrated comparison. Then derive branch-specific closures P, N, A, S and Z. Combine Z with K to compute C and B. Each task requires input provenance, parameter covariance, known-answer checks, convergence order and a stated domain before outputs are compared with observations.

## 64.3 Input ledger

| Quantity | Provenance | Label |
|---|---|---|
| Task definitions and dependencies | Edition protocol | CONSTRUCTION |
| Chapter-to-task map | Direct scan of reader chapters | COMPUTED |
| Required measured inputs | Future acquisition or named source | PENDING |

## The next horizon

- Execute K first, then the linked particle, nuclear, atomic, stellar and progression branches.
- Integrate cosmological and compact-boundary closures after the common response and progression laws are specified.
- Replace synthetic fixtures with traceable measured inputs and propagate covariance through each full calculation.

## Implementation and verification

The executed instrument met all registered checks. Execute: `python -I Textbook_Showcase\examples\ch64_research_programme.py`. The generated task map is recorded with the edition sources.

## Exercises with answers

1. **Why does K precede C and B?** Both large-scale branches use the contact response as constitutive input; C and B also require state progression Z.
2. **Which task turns a state path into duration?** Z supplies the progression law.
3. **What makes a listed task executable?** A state space, equations, input ledger, numerical method, convergence and comparison criterion.

## Results and connections

The task graph orders shared constitutive response and progression before particle, nuclear, atomic, stellar, cosmological and compact-boundary calculations. Each chapter retains a route tied to a specified output and dependency.
