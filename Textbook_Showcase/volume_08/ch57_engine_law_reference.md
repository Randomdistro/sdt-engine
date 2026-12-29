# Chapter 57 — Engine Law Reference

*Volume VIII. Edition of 18 November 2026. Companion and output: [`ch57_engine_law_reference.cpp`](../examples/ch57_engine_law_reference.cpp), [`ch57_output.txt`](../validation/ch57_output.txt).* This chapter indexes the implementation surface and tests documentation links against the single source of engine laws.

## 57.1 Reference index

The inspected header contains 2917 lines, 19 top-level namespace names, 128 `[[nodiscard]]` declarations and 160 inline constant declarations. The citation scan found 66 references, including eight references to the Planck-length entry. The companion indexes declarations and citations against the source files.

The top-level map groups the implementation by role:

| Namespace | Reference role |
|---|---|
| `measured` | External constants, masses, radii and stored observational anchors |
| `law_I` | State, pressure, shell and conversion quantities |
| `law_II` | Release references and pressure domains |
| `law_III` | Interaction pressure and occlusion force |
| `law_IV` | Displacement volume, resistance and transport |
| `law_V` | Movement-budget kinematics and response quantities |
| `law_VI` | Winding and persistence relations |
| `bridge` | Circulation, baryon geometry and scale bridges |
| `atomic`, `nuclear` | Atomic recurrence and nuclear construction |
| `depth_closure` | Local length, tick-rate ratio and far-frame speed |

These 11 principal namespaces sit within 19 top-level namespace names in `laws.hpp`. The wider snapshot spans 14 headers; line counts range from 74 in `lattice_structure.hpp` to 2917 in `laws.hpp`, with the remaining declarations distributed across `cosmology`, `dynamics`, `galactic`, `magnetosphere`, `materials`, `neutrino`, `nuclear`, `occlusion`, `occlusion_sphere`, `packing`, `sphere_frame` and `state28d`. The promoted output carries the full per-file line counts and SHA-256 digests. Standard hash test vectors and repeat-hash checks validate the digest implementation and snapshot stability for that run.

The 66 manuscript citations resolve to existing, nonblank source lines in the captured snapshot. Eight point to the stored $\ell_P$ definition at `laws.hpp:99`. Citation resolution establishes addressability only. Interpretation still depends on reading the source line together with its surrounding declaration, input provenance and calling domain. Chapter citations therefore act as navigation anchors; equation derivations remain in the chapter text and the source ledger records provenance.

These are repository and documentation properties. The instrument indexes definitions and references; the index does not replace derivations in the relevant law chapters. Numerical constants retain the provenance shown at each defining entry.

The index supports a four-part lookup for a reported quantity: reader equation, implementation namespace and symbol, input chain, and verification output. The same numeric expression can enter through a stored constant, a computed bridge or an explicit construction. The label therefore attaches to the value's ancestry rather than to the apparent familiarity of the formula. A source change can alter either the implementation or a cited line, so the file digest and revision record in the companion output define the exact snapshot used for the citation scan.

Source-level counts summarize text patterns in one header. Semantic coverage, declaration uniqueness and mathematical inventory completeness require symbol-level inspection. A symbol-level reference needs declaration identity, type, units, domain, dependencies and reader destinations; the current companion provides digest and citation checks plus a principal-namespace check.

### 57.1.1 Traceability chain

For an equation $Q=f(x_1,\ldots,x_n)$, the source record should identify the defining symbol for $f$, each input's label and source, the equation's domain and approximation order, the chapter's executed value, and the promoted output line that reproduces the value. This chain separates four distinct checks: the citation exists; the source declaration is interpreted correctly; the stated inputs are the ones consumed; and the numerical evaluation matches the output. The instrument automates citation existence and snapshot digests. Physical interpretation and input classification remain explicit prose obligations.

## 57.2 Numerical domains and caller contracts

The source reference states each function's physical domain and guards it: an argument outside the domain returns NaN, so no out-of-domain call yields a finite value that could be read as a physical state. The executed domain probes:

| Call | Returned value | Domain interpretation |
|---|---:|---|
| `depth_closure::clock_rate(1.5)` | $0.223130$ | Inside the domain $z\ge0$; depth has no upper limit |
| `depth_closure::clock_rate(-0.1)` | NaN | Negative depth argument |
| `depth_closure::clock_rate(0.25)` | $0.778801$ | Inside the domain |
| `law_V::gamma(1.1c)` | NaN | Translational speed above $c$ |
| `law_V::v_circ(1.2c)` | NaN | Input speed outside the movement-budget domain |
| `depth_closure::depth_from_c_far(1.5c,c)` | NaN | A far speed above $c_\infty$ |
| `depth_closure::z_spectral(-0.1,0)` | NaN | A negative depth, outside the domain |
| `bridge::circular_speed_from_koppa(1,-1)` | NaN | Negative radius |

The guards follow one rule: a square-root branch with no real value and an algebraically real continuation outside the declared interval are treated alike, and both return NaN.

The interior response follows the same rule. For uniform enclosed density the interior expression is $g(r)=v^2R(r/R)^3/r^2$; with the Earth fixture the engine returns $7.70545\times10^{-7}$ m s$^{-2}$ at $r=0.5$ m, equal to the expression, and $3.08218\times10^{-6}$ m s$^{-2}$ at $r=2$ m. It returns zero at the centre and NaN for a negative radius (test T3).

## 57.3 Caller contracts and trace records

A reusable reference entry can be represented by the tuple

$$\mathcal R=(q,\mathcal U,\mathcal D,\mathcal P,\mathcal S,\mathcal V), \tag{57.1}$$

where $q$ is the reader quantity, $\mathcal U$ its unit convention, $\mathcal D$ its argument domain, $\mathcal P$ its input provenance, $\mathcal S$ its source declaration and snapshot digest, and $\mathcal V$ the output or known-answer check. Each component answers a separate audit question. A source address without a unit does not determine the physical quantity; a unit without a domain does not define admissible calls; an output comparison without provenance does not identify whether the result is measured, calibrated or constructed.

The call-domain table illustrates three boundary behaviors. A square-root argument below zero propagates a non-real result; a denominator or algebraic continuation can return a finite value outside the declared physical interval; an explicit guard can return a designated error state. These outcomes are not interchangeable API contracts. A caller wrapper can enforce the physical domain before evaluating the raw function, returning a structured status that includes the violated interval and source state. Such a wrapper should preserve the raw function result in the trace record so a policy decision remains distinguishable from the underlying arithmetic.

Units can also be represented at the interface boundary. For the point-source acceleration $c^2\mathrm{Om}/r^2$, dimensions reduce to $(\mathrm{m}^2\mathrm{s}^{-2})(\mathrm m)/(\mathrm m^2)=\mathrm{m\,s}^{-2}$. The interior branch $v^2R(r/R)^3/r^2$ has the same dimension because $r/R$ is dimensionless. A finite numerical result with the wrong units would pass a pure range check but fail this dimensional contract. Unit metadata therefore belongs with the symbol signature and with each reader equation that maps the symbol into an observable.

The digest binds citation resolution to the inspected byte sequence. A line-number citation can remain syntactically valid after a source edit while pointing to changed semantics; digest comparison exposes that change at file scope. Conversely, equal digest and resolved line establish snapshot identity and addressability, while symbol meaning still requires declaration-level interpretation. The durable trace record couples equation number, symbol, units, domain, provenance, source digest and output line, allowing a reader to move from the published expression to the executed value without collapsing those checks into one.

## 57.4 Input ledger

| Quantity | Provenance | Label |
|---|---|---|
| Source files and revision | Repository state | OBSERVED |
| Citation counts and digests | Companion | COMPUTED |
| Constant classifications | Engine entries | OBSERVED |

## The next horizon

- Add guarded-domain documentation at each function boundary (K, Z), then keep generated indices synchronized with source revisions.

**Implementation.** The executed instrument met all 29 registered checks. Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch57_engine_law_reference -Promote`.

**Exercises.** (1) Why must an index include revision and digest? To bind references to the exact inspected source. (2) What does a citation count establish? Link coverage, not the validity of a derivation.

## Results and connections

Chapter 58 treats the numerical conditioning of the spherical coordinate forms indexed here.
