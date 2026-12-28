# CQ: the retired CQ-numbered corpus

The CQ numbering scheme (May–June 2026) was retired in favour of domain codes. This folder
holds CQ-era material that was recovered from git history and is kept under its original name.
At present that is one investigation, CQ26.

## CQ26 Universal Drafting Crossover

**Continued as** APS03, at
`Investigations/04_Atomic_Physics_and_Spectroscopy/APS03_Universal_Drafting_Crossover/`.

**Recovery.** Commit `2672d41` deleted the folder, and it was never restored. On 2026-07-30 it was
recovered byte-exact with `git checkout 2672d41^ -- Investigations/CQ26_Universal_Drafting_Crossover`.
A PowerShell restore was tried first and rejected because it added a BOM and changed the line
endings.

**Contents.**

| File | Role |
|---|---|
| `INVESTIGATION.md` | The CQ26 methodology record. No other copy survives. |
| `PROMPT.md` | The CQ26-era specification. APS03 holds a later revision. |
| `cq26_corpus.csv` | The corpus. 3,520 data rows: scale A = 37, B = 77, C = 3,012, D = 394 (counted 2026-12-28). |
| `snapshot_509row_pre_classC/cq26_corpus.csv` | An earlier 509-row state with scales A, B and D, and no class-C rows |
| `cq26_output.txt`, `cq26_provenance.txt` | The original run output and row provenance |
| `cq26_drafting_crossover.cpp` | The CQ26-era tool |
| `fetch_nuclear.py`, `fetch_stellar.py` | The corpus builders |
| `mass_1.mas20.txt`, `nubase_4.mas20.txt`, `nuclear_binding.csv` | AME2020 and NUBASE nuclear inputs |
| `stellar_orbits.csv` | Stellar inputs (the fetch log named in July is no longer present) |

**Corpus continuity.**

- *2026-07-30.* `cq26_corpus.csv` and APS03's `aps03_corpus.csv` were line-for-line identical
  (3,521 lines each).
- *2026-12-28.* They are no longer identical. `aps03_corpus.csv` now has 3,475 data rows, and its ξ
  column differs from the first data row on. It was last committed in `b2b895d` (2026-12-14). The
  CQ26 file is therefore now the only copy of the original corpus.

**Open discrepancy.** `INVESTIGATION.md` gives the corpus as 3,443 rows and calls it "EXECUTED
(4 scales)". No committed state has 3,443 rows. Commit `5669a16` already carries 3,520 rows across
all four scales. Also, 3,443 equals A + C + D, which is three scales. Treat the corpus as
authoritative and the document's count as unverified.

## Other `cq*` files left where they are

These are working parts of live investigations or packages, so they were not moved here:

- `Investigations/01_Foundations_and_Lattice_Mechanics/FLM08_Lattice_Structure_Geometry/cq53_lattice_structure.*`
- `Investigations/02_Particle_Physics_and_Topology/PPT08_Angular_DOF_from_Trefoil/PPT08A_Per_Spation_Rolling_Mechanics/cq35_results.txt`
- `Hubble/tools/cq18a_solar_zdecomp.cpp`
- The CQ18 sources in `Release/JPL_SPHEREx_H0_Correction/`, `Release/JPL_SSD_Orbital_Ephemeris/` and
  `Release/NEXSCI_Exoplanet_Solver/`
- `Release/HTML_SDT_Website/cq06-eclipse.html`

The top-level `Investigations/CQ##_*` folders are also from this era. See `../README.md`.
