# Chapter 59 — Contracts and Deterministic Sessions

*Volume VIII. Edition of 18 November 2026. Companion and output: [`ch59_contracts_and_deterministic_sessions.cpp`](../examples/ch59_contracts_and_deterministic_sessions.cpp), [`ch59_output.txt`](../validation/ch59_output.txt).* A runtime contract defines accepted state, limits and error semantics; a checkpoint must preserve the trajectory state required for continuation.

## 59.1 Contract boundaries

The schema accepts the valid arena-spherical case and a null velocity locus. It refuses malformed radius, non-finite angle, invalid body count, incompatible integrator or frame, a central body at zero radius, and a zero vector encoded where absence is required. The execution records 2 accepted cases, 10 refused cases and 8 distinct refusal reasons.

Contract 4.0.0 treats a body location as an SI spherical locus $[r,\theta,\varphi]$ and velocity as either null or a spherical vector $[v,\theta_v,\varphi_v]$. Null carries the zero-velocity state. A radius-zero body is not a locus in this representation; the arena origin must be selected away from every body. The declared domain accepts 2 through 64 bodies and the `velocity_verlet` integrator in the `arena_spherical` frame. Contract version, frame, integrator and numeric state are checked together, so a syntactically valid object from another version does not silently inherit this behavior.

The reference validator accepts the valid two-body state and the null-velocity case. Ten malformed cases are refused: zero and non-finite radius, one body, 65 bodies, an incompatible integrator, an unknown version, a Cartesian frame, a non-finite polar angle, an origin-centered body and a zero-magnitude velocity vector in place of null. The cases produce eight distinct reasons because two pairs of cases share a reason: one body and 65 bodies (invalid body count), and zero radius and the central body (one geometric reason). Explicit reasons make the boundary contract testable by callers.

Handle routing is disjoint at the version boundary: handles from $0x2000000000000000$ up to but excluding $0x4000000000000000$ route to version 4.0.0; handles at or above $0x4000000000000000$ route to version 3.0.0; a value below the first range is refused. Boundary values on each side are exercised in the companion. Version routing is part of the state contract because the same serialized fields can have different accepted ranges and execution semantics.

These cases exercise a reference validator against the written contract and a synthetic session model. The promoted results describe those declared cases; an implementation runtime would need separate conformance evidence.

Two uninterrupted executions produce trajectory hash `53ff9020183b71f2337b3bbc69051ee94a2095e5267f4863f1124f39a186f875`. Full-history resume reproduces the uninterrupted endpoint $(9.619907449,-9.619907449)$. Latest-only resume ends at $(9.620207246,-9.620207246)$, a summed absolute coordinate difference of $5.996\times10^{-4}$ (Euclidean $4.240\times10^{-4}$) at step 1000. The difference quantifies omitted history in the reduced checkpoint.

A session can be represented as a transition system: create validates the initial state; advance applies one deterministic update; checkpoint serializes the continuation state; resume restores that state and advances under the same transition; destroy releases the handle. For retarded dynamics, the transition at step $n$ reads source state at earlier indices. If the force uses a 20-step delay, the checkpoint must preserve the required delayed source positions in addition to the latest position and velocity. Replacing those entries with current positions defines a different trajectory.

Two uninterrupted five-body integrations of 2000 steps, with fixed initial state and step interval, produce the same trajectory hash in the tested build. For eight bodies, six random permutations preserve accelerations to a worst relative difference of $1.734\times10^{-16}$ after mapping outputs back to original body indices, while 58 of 144 components differ in at least one bit. Floating-point addition is order-dependent, so deterministic replay requires a fixed canonical accumulation order, serialization order and arithmetic environment. A matching hash establishes bitwise identity for the tested build and state; cross-compiler identity requires a separate contract.

In the retarded two-body reference system, uninterrupted and full-history-resumed trajectories both end at $(9.619907449,-9.619907449)$ after 1000 steps. Latest-only resume ends at $(9.620207246,-9.620207246)$, giving a combined position difference of $5.996\times10^{-4}$. This isolates the checkpoint's state sufficiency: full history is a continuation state for this operator, while latest-only data is not.

## 59.2 State sufficiency and replay invariants

A deterministic stepper with a finite delay can be written as

$$x_{n+1}=G(x_n,x_{n-1},\ldots,x_{n-h};\theta), \tag{59.1}$$

where $h$ is the maximum lag and $\theta$ contains fixed model settings. The Markov state for continuation is the augmented vector $Y_n=(x_n,x_{n-1},\ldots,x_{n-h})$. The update shifts the stored window and appends $G(Y_n;\theta)$. Given identical $Y_n$, $\theta$ and arithmetic order, the next augmented state is identical. Induction then gives identical trajectories for every subsequent step. A checkpoint containing only $x_n$ is sufficient exactly when the update has no dependence on earlier states beyond information already encoded in $x_n$.

This criterion separates state compression from storage policy. A reduced checkpoint may still be sufficient if a proved recurrence reconstructs omitted entries from stored state; a raw latest-state checkpoint cannot reconstruct an arbitrary delayed trajectory. For a $h$-step delay, the direct state requires $h+1$ successive source states, plus parameters and integrator state such as multistep history. The 20-step delay fixture therefore tests a concrete state window, and the resumed endpoint difference measures the consequence of omitting that window in the declared model.

Deterministic replay also has a numerical contract. Floating-point addition is not associative, so a sum $\sum_j a_j$ can depend on permutation even when the mathematical sum is invariant. Canonical body ordering fixes the reduction sequence; fixed serialization ordering preserves the same association after checkpoint and resume. A reproducibility descriptor can therefore include the contract version, integrator, frame, units, state ordering, model parameters, delay window, timestep, arithmetic format and implementation build identity. Hashing the canonical serialization then tests byte-level repeatability for that descriptor.

Three validation claims remain logically distinct. Schema validation checks that serialized input lies inside the declared domain. Replay validation checks that a checkpoint continues the same discrete trajectory. Physical validation compares the state transition with a measured or analytically known system. The chapter's reference validator and synthetic trajectory cover the first two claims for registered cases; runtime conformance and physical validation require their own observations. A single matching trajectory hash cannot establish either claim outside its tested contract.

## 59.3 Input ledger

| Quantity | Provenance | Label |
|---|---|---|
| Contract and registration text | Source files | OBSERVED |
| Test states | Declared cases | CONSTRUCTION |
| Hashes and trajectory differences | Companion | COMPUTED |

## The next horizon

- Specify a sufficient state and error budget for resumable trajectories (Z), then bind hardware records to the contract (A).

**Implementation.** The executed instrument met all 36 registered checks. Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch59_contracts_and_deterministic_sessions -Promote`.

**Exercises.** (1) Why can a latest-only checkpoint change a resumed trajectory? Omitted state carries information needed by the integrator. (2) What does equal hash establish? Deterministic output for the tested build and input.

## Results and connections

Chapter 60 applies the session’s error record to quadrature and retarded-time integration.
