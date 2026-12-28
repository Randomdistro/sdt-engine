# CR02: Zone-of-Avoidance and bulge foreground residual test (formerly CQ18i)

**Status: specification only.** This README is the whole investigation so far. There is no
tool, no data and no assessment. None of the catalogues it needs is in `Datasets/`.

## Question

After the standard kinematic corrections and H₀-rescaling controls, do redshift and
peculiar-velocity residuals show a smooth geometric pattern that can be tested by mirroring
across the Milky Way's disk and bulge? Or are the residuals random, or produced by the
catalogues?

In SDT terms, the question is whether the local foreground medium adds a path-dependent residual
to an otherwise isotropic throughput. In conventional terms, it is a foreground and systematics
audit of the velocity catalogues. This is not a test of whether the Great Attractor exists, and a
positive result would not establish SDT. It would show only that the residuals contain a
foreground-linked structure not exhausted by the Great Attractor dipole, dust or survey masks.

If no stable geometry survives the catalogue masks, dust maps, bootstrap and shuffled nulls,
the pathway is removed from the investigation tree.

## Data required

| Dataset | Use | Fields |
|---|---|---|
| Cosmicflows-4 | Primary all-sky peculiar velocities | l, b, CMB-frame velocity or redshift, distance, peculiar velocity or distance modulus |
| 6dFGSv | Independent southern-sky control | RA, Dec, cz, log distance ratio, peculiar velocity if given |
| SFD, or Planck/Meisner–Finkbeiner dust map | Test whether a residual is dust or extinction selection | E(B−V) at each source |
| 2MASS / 2MRS / ZoA redshift coverage | Completeness and selection near \|b\| < 10° | Sky coverage |

## Hypotheses

- **N0. Random residuals.** No stable dependence on latitude, longitude, bulge angle, dust column
  or ring position, once masks and errors are applied.
- **N1. Ordinary foreground bias.** Residuals track E(B−V), source density or completeness, and
  vanish once those are controlled.
- **N2. Great Attractor dipole only.** Residuals follow the projection onto the GA or bulk-flow
  vector and vanish on the ring 90° from it.
- **N3. Structured Galactic foreground.** Smooth, mirror-testable geometry remains after the N1 and
  N2 controls.

N3 stands only if it beats N0, N1 and N2 under bootstrap and shuffled-null tests.

## Features per source (l, b)

- `abs_b = |b|`, and `zoa_kernel = exp(−|b|/b0)`.
- `ga_cos`: the cosine of the angle to the GA direction. `ga_ring = |angle_to_GA − 90°|`.
- `bulge_north` and `bulge_south`: Gaussian kernels about (0°, ±b_bulge). Also their sum
  (`bulge_sym`) and their difference (`bulge_asym`).
- `dust = E(B−V)`.

What decides is whether a coherent residual field remains after dust, mask, distance and
kinematic projection have been removed. No single coefficient decides it.

## Tests and exclusion conditions

| Test | Measures | Excluded if |
|---|---|---|
| T1, latitude profile | Residuals binned by \|b\| | No stable latitude dependence after bootstrap and dust/completeness controls |
| T2, north–south mirror | +b against −b at matched longitude and distance | The asymmetry is dominated by coverage or dust uncertainty |
| T3, the 90° ring | Coherent residual where the first-order GA projection is zero | It disappears under H₀ rescaling or shuffled longitudes |
| T4, bulge-cap kernel | Bulge terms against dust-only and GA-only models | No improvement in AIC, BIC or cross-validation |
| T5, distance shells | T1–T4 repeated in shells | The signal flips between shells, or appears in only one |

## Outputs the tool must produce

- `count_total` and `count_used`.
- For each \|b\| bin: mean residual, σ and N.
- On the 90° ring: mean residual, quadrupole amplitude and N.
- Regression coefficients: intercept, distance, `ga_cos`, `zoa_kernel`, `bulge_sym`, `bulge_asym`
  and `dust`.
- Bootstrap intervals and shuffled-null p-values.
- The decision: N3 stands or is excluded.

A tool and its thresholds must be pre-registered, and validated on synthetic fields with a
known answer, before any catalogue is loaded.
