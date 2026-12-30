# CH10 — The bond as electrons on closure orbits under the handed force

**Author:** James Christopher Tyndall, Melbourne · **Registered:** 2026-12-30, before the tool exists.
**Tool:** `ch10_closure_orbit_bond.cpp` · Follows CH01 (owed root-find) and CH05 (missing three-centre term).

## Model
Every electron rides a closed orbit about the bond axis at radius ρ. The one-turn closure that seats hydrogen at a₀ fixes its
speed: v = αc·a₀/ρ, energy ½(a₀/ρ)² in units of α²m_ec². All pushes are Law III handed forces (F_coulomb). Electron positions and
bond length are outputs. No 2a₀, no Ry/2, no wavefunction, no fitted number.

## Exposure
The H₂ case is algebraically Bohr's 1913 molecule. Svidzinsky, Scully and Herschbach (PNAS 2005, doi:10.1073/pnas.0505778102) report
R = 1.10 a₀ and 2.73 eV for it, against 1.401 a₀ and 4.745 eV. H₂ is therefore a reproduction check and is expected to miss CH01's gates.
The H₃ result is not known to me from this model.

## Gates (fixed)
- **V0.** H atom −½, R₀ = a₀ to 1e-9. H₂ reproduces R = 1.10 ± 0.01, D = 0.100 ± 0.002.
- **P1.** H₂ against CH01's gates: R within 5% (up to 20% is partial), D within 20% of measurement.
- **P2.** H₂⁺ against R = 1.997 a₀, D = 2.79 eV; same gates.
- **P3 three-centre.** Collinear symmetric H₃: must lie above H + H₂ by 0 to 100 kJ/mol (measured barrier about 40). Bound H₃ fails.
- **P4.** He₂ must not be bound by more than 1 kJ/mol.
HCN/HNC is attempted only if P1 and P3 pass.
