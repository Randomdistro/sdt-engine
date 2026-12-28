# NEXSCI Exoplanet Solver

Two C++20 programs that express a star and its planets through one length, the star's **Om**
(Ѻ = v²r/c² = GM/c², the same for every orbit), and never separate G from the stellar mass.
The source files still label the length `Ϟ`. Read it as Om (Ѻ). Koppa is the pure number
k = c/v.

*Rewritten 2026-12-28 after rebuilding and rerunning both programs at `8b64c99`. The previous
README quoted outputs that the programs do not produce (a solar scatter of 0.005% and a
TRAPPIST-1 Om of 1.530 m) and presented a check that holds by construction as validation.*

---

## What the programs do

| Program | Input | Output |
|---|---|---|
| `cq18a_solar_zdecomp.cpp` | Period and semi-major axis of the eight planets; the measured solar gravitational redshift and radius | Ѻ☉ from each planet, compared with Ѻ☉ = z☉R☉ from spectroscopy; the Earth's Ѻ from the Moon's orbit |
| `cq18b_multiplanet_zdecomp.cpp` | Catalogue log g, R★, periods and semi-major axes for a list of systems (Proxima Cen, TRAPPIST-1, Kepler-90 and others) | Ѻ★ = g R★²/c², then orbital speed, orbital acceleration and redshift for each planet |

## Results on the current build

**Solar system (cq18a).** Ѻ☉ from the eight planets ranges from 1476.22 m (Saturn) to 1478.52 m
(Uranus). The four terrestrial planets give 1476.57–1476.68 m, consistent with the engine's
Ѻ☉ = 1476.6 m. Against the spectroscopic value (1474.88 m), the planets sit 0.09% to 0.25% high,
because the measured solar redshift has its own uncertainty. The Moon's orbit gives Earth's
surface gravity 1.09% above the measured 9.807 m/s².

**Other systems (cq18b).** The program computes Ѻ★ from catalogue log g and radius, then
evaluates each planet's orbit with that value. The `Ϟ_check` column prints the same Ѻ★ for every
planet, and the "field consistency" line compares Ѻ★ with itself. Both show +0.00% by construction,
so they test nothing. For TRAPPIST-1 the program gives Ѻ★ = 129.05 m.

## Scope

- **Circularity.** Catalogue semi-major axes are usually derived from the stellar mass through
  Kepler's third law. Ѻ = 4π²r³/(T²c²) computed from them returns that mass prior. Agreement
  between planets of one system is therefore expected, not evidence. A predictive test fits raw
  transit or radial-velocity timings without catalogue semi-major axes.
- **Equivalence.** Ѻ = GM/c² is an algebraic restatement of the gravitational parameter. Its
  agreement with Newtonian results is convergent and does not discriminate between frameworks.
- **The `Ϟ_check` column** should be replaced by an Ѻ computed independently for each planet from
  its own T and r. Until then, it carries no information.

---

## Files

| File | Purpose |
|---|---|
| `cq18a_solar_zdecomp.cpp` | Solar-system Om from orbital timing against spectroscopy |
| `cq18b_multiplanet_zdecomp.cpp` | Multi-system Om from log g and R★ |
| `sdt/include/laws.hpp` | Export of `Engine/include/sdt/laws.hpp` (byte-identical at `8b64c99`) |
| `CMakeLists.txt` | Builds both programs |
| `LICENSE` | Apache 2.0 |

## Building

```bash
cmake -S Release/NEXSCI_Exoplanet_Solver -B build-nexsci
cmake --build build-nexsci --config Release
```

or directly:

```bash
g++ -std=c++20 -O2 -I sdt/include cq18a_solar_zdecomp.cpp -o cq18a
g++ -std=c++20 -O2 -I sdt/include cq18b_multiplanet_zdecomp.cpp -o cq18b
```

---

## Licence

Apache 2.0, free for research and academic use with attribution. See [LICENSE](LICENSE).

**Author:** James Christopher Tyndall, Melbourne, Australia.
