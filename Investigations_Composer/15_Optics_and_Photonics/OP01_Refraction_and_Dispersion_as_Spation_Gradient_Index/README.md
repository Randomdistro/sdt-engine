# OP01, refraction and dispersion as a spation gradient index (Composer run, 2026-06-27)

A gated run (phases 0–4) of the OP01 prompt. The canonical OP01 is
`Investigations/15_Optics_and_Photonics/OP01_Refraction_and_Dispersion_as_Spation_Gradient_Index/`.

| File | Role |
|---|---|
| `PROMPT.md` | Snapshot of the prompt as executed |
| `op01_gradient_index.cpp` | The tool, phases 0–4 |
| `op01_results.txt` | Stored ledger |
| `RUN_LOG.md` | Pre-registrations, adjudications ADJ-001 and ADJ-002, gate table |
| `OP01_DERIVATION.md` | Analytic steps H1–H4 |
| `OP01_VERDICT.md` | Long-form write-up |

## Compiled on 2026-12-28 (g++, `8b64c99`)

| Quantity | Value | Target | Standing |
|---|---|---|---|
| Limb deflection, OP01 radial eikonal | 0.8356″ | 1.75″ | Inconsistent. It is the Newtonian half, 52.3% from the closed form. |
| Limb deflection, GOM01 path integral | 1.7517″ | 1.75″ | Consistent. Convergent with GR and shared-input, so not discriminating. |
| Matter refractive index, route A | 1.000053 | 1.333 (water) | Open. Not reproduced. |
| Snell residual | 4.77 × 10⁻⁶ rad | ≤ 1 × 10⁻⁶ rad | Inconsistent. The stored ledger labels it PASS; the compiled tool labels it inconsistent. |

**Standing.** The OP01 gradient index does not reproduce the limb deflection on its own route.
The 1.75″ comes from the GOM01 path integral. Refraction in matter is not derived.
