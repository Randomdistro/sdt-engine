# SDT Atomic Lobe-Tour Modeller

A browser instrument that draws a selected natural isotope as an SDT construction. The
nucleus is built from alpha, deuteron and triton modules, and the electrons are carriers on
tours around it. Each carrier is moved by the engine's occlusion force. It is a model
instrument, not an atomic validation: no observed electron trajectory, spectral residual or
many-electron density is compared with it.

*Rewritten 2026-12-28. The previous README was one long list of implementation notes. That
detail is kept in the code and in [`MODEL_CORRECTIONS.md`](MODEL_CORRECTIONS.md). The quantity
it called `K` is the atom's Om, and its prose used terms the gateway retires.*

---

## Run

```powershell
.\serve-atomic-shell-modeller.ps1        # serves the repository root on port 8766
```

Open `http://127.0.0.1:8766/Release/SDT_Atomic_Shell_Modeller/index.html`. On Linux or macOS,
`python -m http.server 8766` from the repository root does the same.

## What the model uses

**From the engine (`Engine/include/sdt/laws.hpp`):**

- The atomic seat `r_atom = a₀ n²/Z`.
- Koppa `k = c/v` for the valence carrier.
- The atom's Om `Ѻ = r_atom/k²`. For hydrogen, `v = αc`, `k = 1/α` and `Ѻ_H = α²a₀ = 2.8179403 fm`,
  the classical electron radius. The app shows the ratio between this Om and the packed
  nucleus, and flags any packing that exceeds it.
- The Law III occlusion force, projected onto each tour's tangent. This is the only driving
  term. The display clock only changes how fast the motion is rendered.
- Law IV displacement volumes `V_disp,e` and `V_disp,p`, used in the electron back-filter.

**Nuclear construction.** The ATOMICUS grammar (one alpha core plus n_d deuterons and n_t
tritons) applies from Z = 3. H-1, H-2, H-3, He-3 and He-4 are explicit bases. Li-6 and Li-7 are
an alpha core with one face-capping deuteron or triton.

**Measured inputs (`data/`):**

| File | Source | Used for |
|---|---|---|
| `iaea-livechart-ground-states-2026-08-28.csv` | IAEA LiveChart | Isotope list (natural abundance > 0), A, Z, half-life, decay |
| `iaea-livechart-natural-charge-radii-2026-08-28.json` | IAEA LiveChart `radius` field | RMS radius of the nucleon distribution, the constraint on the packed envelope |
| `nist-codata-2022-hydrogen-boundary.json` | NIST/CODATA 2022 | α, a₀, classical electron radius, light-nucleus RMS radii |
| `nist-neutral-ground-state-configurations.json` | NIST | Neutral occupation records, used as starting geometry |
| `nist-neutral-excitation-map.json` | NIST ASD | 20 bound states and first-ionisation limits, H to Ne |

`build_nist_excitation_map.ps1` regenerates the excitation map.

## Scope

- The s, p, d, f lobe shapes provide only the angular starting geometry. No quantum radial
  density, selection rule or spin rule drives the motion. The ground state `1s²` is a circular tour.
- An RMS radius describes a distribution. It is not a hard nuclear edge, and no loaded
  measurement locates a turning point at the Om.
- Magnetism (traction geometry) and excitation dynamics are not modelled.
- The lithium pair is an isotope control: both isotopes share the `1s² 2s` occupation, while their
  measured nuclear spins and moments differ.

## Files

| File | Role |
|---|---|
| `index.html`, `atomic-shell-modeller.js` | The app |
| `MODEL_CORRECTIONS.md` | The eleven corrections from 2026-08-27, with what is implemented and what is not |
| `data/` | Measured inputs above |
| `serve-atomic-shell-modeller.ps1` | Local server |

**Author:** James Christopher Tyndall, Melbourne.
