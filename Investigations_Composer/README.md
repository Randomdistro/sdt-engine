# Investigations run in Cursor Composer

A separate tree for two investigation runs carried out in Cursor Composer in June 2026. It is
kept apart from `Investigations/`. Both runs predate the 2026-10-06 renewal, so neither is cited
as current. Do not merge anything from here into `Investigations/` without review.

| Run | Folder | Canonical counterpart | Standing |
|---|---|---|---|
| EMC04, SDT-native electropause | [`03_Electromagnetism_and_Charge/EMC04_Electropause_SDT_Native/`](03_Electromagnetism_and_Charge/EMC04_Electropause_SDT_Native/README.md) | `Investigations/03_Electromagnetism_and_Charge/EMC04_Electropause_Binding_Derivation/` | The stored ledger, a Python replay, graded it PASS. Compiled on 2026-12-28, the tool computes the same P_eff (2.78 × 10²⁷ Pa) and grades it inconsistent with the engine's 5.23 × 10³¹ Pa. |
| OP01, refraction and dispersion | [`15_Optics_and_Photonics/OP01_Refraction_and_Dispersion_as_Spation_Gradient_Index/`](15_Optics_and_Photonics/OP01_Refraction_and_Dispersion_as_Spation_Gradient_Index/README.md) | `Investigations/15_Optics_and_Photonics/OP01_Refraction_and_Dispersion_as_Spation_Gradient_Index/` | Compiled on 2026-12-28. The tool's own eikonal limb deflection is 0.836″ against 1.75″, and two gates are inconsistent. |

Each tool compiles against the engine from the repository root:

```bash
g++ -std=c++20 -O2 -IEngine/include <folder>/<tool>.cpp -o tool
```

The folder name `03_Electromagnetism_and_Charge` predates the gateway's terminology rule. It is
kept because filenames are exempt.
