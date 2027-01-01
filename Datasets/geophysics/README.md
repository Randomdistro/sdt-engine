# Geophysics datasets

## `PREM_TauP_prem.nd`

| | |
|---|---|
| Content | The Preliminary Reference Earth Model, tabulated: depth (km), P velocity (km/s), S velocity (km/s), density (g/cm³), Q_P, Q_S, with the named discontinuities as labels |
| Reference | A. M. Dziewonski and D. L. Anderson, *Phys. Earth Planet. Inter.* **25**, 297 (1981) |
| Retrieved | 2026-10-05, with curl, from `raw.githubusercontent.com/crotwell/TauP/main/src/main/resources/edu/sc/seis/TauP/StdModels/prem.nd` |
| Size, hash | 5,397 bytes; SHA-256 begins `efd896097313` (re-checked 2026-12-28; matches `../MANIFEST.md`) |
| Cross-check | The ObsPy copy (`obspy/taup/data/prem.nd`) has the same byte size. IRIS EMC refused direct download. |

This file is the TauP tabulation of the published model, not the paper's polynomial
coefficients.

**Use.** It is the comparison profile for
`Investigations/06_Gravitation_and_Orbital_Mechanics/GOM09_Earth_Core_Seismic_Speed`. Its density and
velocity columns are comparison data only, and nothing in an SDT chain takes them as input. Mass
enters SDT only as baryon count and spatial resistance.

## `ak135_obspy.tvel`

| | |
|---|---|
| Content | The ak135 travel-time model: depth (km), P velocity (km/s), S velocity (km/s), density (g/cm³) |
| Reference | B. L. N. Kennett, E. R. Engdahl, R. Buland, *Geophys. J. Int.* **122**, 108 (1995) |
| Retrieved | 2027-01-01, from the ObsPy 1.5.2 wheel on PyPI (`obspy/taup/data/ak135.tvel`) |
| Size, hash | 6414 bytes; SHA-256 begins `6f49b58a7c34` |

**Use.** GOM46 reads the two velocity columns, which come from travel times. The density column was
built with gravity-derived constraints. GOM46 uses it only to validate its own integrator.
