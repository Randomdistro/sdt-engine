# Alpha contact-energy phase closure: run of 2026-10-03

One frozen execution of `../PROMPT.md`. It asks whether the alpha particle's contact geometry,
its circulation phases and its energy close into one physical state without new fitted
coefficients. This run predates the 2026-10-06 renewal.

## Outcome (from `VERDICT.md`)

**Parent physical class: open.** No new fitted coefficients were added, and the 66 frozen
canonical and public sources were confirmed unchanged.

**The conditional result that survives.** Radial circulation axes on the equatorial ring of
unlike contacts satisfy conditional spherical rolling with zero slip. Opposite axes of the same
species cancel the full calibrated magnetic vector, to 1.3 × 10⁻¹⁵ μ_N. This cancellation follows
from geometry, needs no alpha-specific coefficient, and was established before any comparison
with measurement.

| Gate | Standing |
|---|---|
| G0, baseline and provenance | consistent |
| G1, contact and tangency of finite bodies | open: the tested embeddings fail contact or tangency |
| G2, joint phase response | open |
| G3, native energy map and selection | open. NP17 gives 4.454 MeV in the point-seat tetrahedron, with no interior equilibrium. |
| G4, common-state observable | open. The radial proxy cancellation is consistent. |
| G5, dissociation and stability | open |
| G6, independent measurement | none |

**Mechanism debt.**

- Identity placement makes the contact cores interpenetrate. Reseating closes the gaps but not
  strand tangency.
- Six internal modes remain, and no restoring law selects among them.
- Taking R_p,lock as the engaged-domain boundary gives 1753 J per sphere, about 1.2 × 10¹³ times
  the rest-energy scale. That excludes the automatic boundary identification, not Law IV.
- The wake grid's final change is 4.35%, above the 0.1% convergence gate.

Read `VERDICT.md`, `DERIVATION.md` and `MECHANISM_INTERFACES.md` together. Each label, proxy score,
kinematic constraint and physical closure keeps its own status.

## Reproduction

Run from the repository root. Keep `SOURCE_FREEZE.json`, and use a new directory for any new
frozen run.

```powershell
$run = 'Investigations/SDT_Alpha_Contact_Energy_Phase_Closure/run_2026-10-03_01'
node "$run/baseline.js"
node "$run/original_controls.js"
cmake -S $run -B "$run/build" -G 'Visual Studio 17 2022' -A x64
cmake --build "$run/build" --config Release --parallel 4
& "$run/build/Release/sdt_alpha_controls.exe" | Set-Content -Encoding UTF8 "$run/NATIVE_CONTROLS.json"
ctest --test-dir "$run/build" -C Release --output-on-failure
py -3 -B "$run/geometry.py"
py -3 -B "$run/braid_geometry.py"
py -3 -B "$run/contact_reseat.py"
py -3 -B "$run/constraints.py"
py -3 -B "$run/joint_response.py"
py -3 -B "$run/overlap_control.py"
py -3 -B "$run/magnetic_far.py"
py -3 -B "$run/path_work.py"
node "$run/radial_control.js"
py -3 -B "$run/radial_geometry.py"
node "$run/radial_energy.js"
py -3 -B "$run/assemble_report.py"
```

The toolchain was Python 3.13, NumPy 2.2.5, SciPy 1.16.3, Node 22.14.0, and MSVC 19.44 (C++20, x64
Release, `/fp:strict`). The build printed a non-fatal message about a missing `pwsh` post-build
step; the executable and CTest ran. This run was not repeated on 2026-12-28.
