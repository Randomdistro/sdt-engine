# Datasets — cache manifest

*Standing reference cache so investigations do not re-pull online. Pulled/collected during the 2026-07 nuclear+radius phase.*

**Rule:** every investigation that consumes a dataset cites it by the path below. Re-pull only to refresh; log the date here when you do.

| file | what it is | source | used by | sha256 (12) | bytes |
|---|---|---|---|---|---|
| `nuclear/AME2020_mass_excess.txt` | AME2020 atomic mass evaluation (mass excesses) | IAEA / AMDC — mass_1.mas20 | nuclear binding energies, mass defects | `e8599c6d7f72` | 472,648 |
| `nuclear/NUBASE2020.txt` | NUBASE2020 ground-state properties (spin, half-life, abundance, decay) | IAEA / AMDC — nubase_4.mas20 | stability, spin, magnetism, monoisotopy | `1585a5eea86c` | 761,906 |
| `nuclear/IAEA_ground_states_radii.csv` | IAEA live-chart ground states incl. measured boundary radii (Angeli-Marinova) | nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=all | triton-contraction rule, shell compaction | `8aee5dc431af` | 900,613 |
| `nuclear/IAEA_U235_independent_FY.csv` | U-235(n_th,f) independent fission yields | nds.iaea.org relnsd independent_fy parents=235U | fission spectrum, anchor walk, nu=100-A(Zr) | `87fcd49503a5` | 121,193 |
| `nuclear/IAEA_U235_cumulative_FY.csv` | U-235(n_th,f) cumulative fission yields | nds.iaea.org relnsd cumulative_fy parents=235U | cumulative products, Tc-99 | `dd2c4ff493e4` | 120,337 |
| `nuclear/ionisation_energies.txt` | Elemental ionisation-energy ladders | Wikipedia/CRC compilation | I1 Moseley check, valence coupling | `5833cda96148` | 64,583 |
| `stellar/SPARC_meta.txt` | SPARC rotation-curve galaxy metadata | SPARC (Lelli+2016) | GD05/E46 galaxy rotation | `19b6f9ad1116` | 6,673 |
| `stellar/stellar_partial.csv` | partial stellar census (T_eff, L, R, type) | E109 DUNES koppa work | E109 solar prism, koppa table | `47f34beae8a7` | 8,623 |
| `solar_system/SDT_ephemeris.csv` | solar-system ephemeris | local 'SDT solar system' folder | orbital mechanics, koppa, resonance | `d0b0f69477df` | 286,583 |
| `solar_system/SDT_resonance_lattice.csv` | SDT resonance-lattice map | local 'SDT solar system' folder | resonance structure | `a86d29430647` | 2,223 |
| `solar_system/solar_system_mass_inventory.md` | solar-system mass inventory | local 'SDT solar system' folder | mass-free orbital checks | `b9fc37ff3c42` | 4,063 |
| `pressure/sibling_run_20250812_pressure.csv` | pressure-field run output | Spatial_displacement_theoriser/runs/run_20250812T074635Z | pressure-domain reference (provenance: sibling repo) | `fa8158aa0c9c` | 6,416 |
| `solar_system/JPL_SBDB_comets.json` | JPL SBDB comet orbital elements, 4069 comets (full_name, e, a, q, i) | NASA/JPL SBDB Query API (signature embedded in file) | E106 lumiopause tests (docket D05) | `67bd0c3dfd40` | 242,303 |
| `cosmology/PantheonPlusSH0ES.dat` | Pantheon+SH0ES SN Ia compilation (zHD, m_b_corr, MU_SH0ES, Cepheid calibrator flags) | Pantheon+ release (Scolnic 2022) + SH0ES (Riess 2022) | CR10-12 / E42 / E49 re-audit (docket D02), Hubble-tension work | `1cb0fc379ef0` | 579,283 |
| `stellar/SPARC_full_175.mrt` | full SPARC mass models MRT — 175 disk galaxies, Spitzer photometry + rotation curves | SPARC (Lelli, McGaugh & Schombert 2016) | GD05 / E46 re-audit (docket D01) | `9108994b12cc` | 269,518 |
| `nuclear/radii_compact.csv` | compact measured rms boundary-radius subset (z, n, symbol, radius, unc) | IAEA live chart (Angeli–Marinova) subset pull | quick radius checks | `7bb8c087189d` | 955 |
| `nuclear/U235_FY_ranked.txt` | ranked U-235 thermal fission products with grammar columns (n_d, n_t, yield%, cum%) | derived in-repo from the IAEA U-235 FY tables above | NP25 / NP26 fission work | `13f2556672e7` | 39,119 |
| `nuclear/nucdata_snapshot.js` | compact JS nuclear table (SYM/NUC arrays: Z, A, energy, spin, abundance) for HTML tools | derived snapshot of AME/NUBASE-class values | HTML viewers and tools | `529356382545` | 80,024 |
| `nuclear/NIST_ionisation_snapshot.txt` | raw HTML snapshot of a NIST ASD ionisation-energy page (UNPARSED — not clean data) | NIST ASD (web snapshot) | provenance backup for ionisation ladders | `a18139668194` | 3,262 |
| `nuclear/ionisation_energies.json` | parsed ionisation-energy ladders keyed by Z (eV) | parsed from NIST/CRC compilation | valence / ionisation tooling | `ff53c50eeeb3` | 6,784 |
| `nuclear/magnetic_moments_compact.txt` | raw HTML snapshot of a nuclear magnetic-moments reference page (UNPARSED — measured anchors only) | web reference snapshot | NP15 moment audits (OBSERVED anchors) | `217ded58b36c` | 1,954 |
| `nuclear/UVaNCD_SOG_data.dat` | Sum-of-Gaussians **movement-distribution** parameters (Z, A, rms, width, 12 R/Q pairs per nuclide) | UVa Nuclear Charge Density archive, `discovery.phys.virginia.edu/research/groups/ncd/dldata/` — De Vries, de Jager & de Vries 1987 (ADNDT 36, 495) | NP30 §12 radial-load test (F9) | `ac270d4f603b` | 3,585 |
| `nuclear/UVaNCD_SOG_normalized_columns.dat` | **pre-computed ρ_mv(r) profiles**, SOG, 17 nuclides incl. ¹⁶O/⁴⁰Ca/⁴⁸Ca/¹²⁴Sn/²⁰⁸Pb; r=0–10 fm at 0.01 fm. **Integrates to A** (0.997–0.999), i.e. movement density per nucleon count, NOT per Z | as above | NP30 §12 (the file the verdict was computed from) | `02186bfbc73e` | 272,054 |
| `nuclear/UVaNCD_FB_data.dat` | Fourier-Bessel movement-distribution coefficients | as above | NP30 §12 cross-check; ⁹⁰Zr available here (absent from SOG set) | `e977046004c9` | 18,306 |
| `nuclear/UVaNCD_FB_normalized_columns.dat` | pre-computed ρ_mv(r) profiles, Fourier-Bessel, ~90 nuclides incl. ⁹⁰Zr | as above | NP30 §12 cross-check / ladder completion | `781c672721f3` | 1,219,845 |
| `nuclear/fission_yields/IAEA_232Th_independent_FY.csv` | Th-232(n,f) **independent** yields (fast+14 MeV; no thermal — fast-only fissioner) | IAEA NDS relnsd `independent_fy parents=232TH` | NP32 scission cut, cross-fissioner test | `6641d35d4f2c` | 85,712 |
| `nuclear/fission_yields/IAEA_232Th_cumulative_FY.csv` | Th-232(n,f) cumulative yields | IAEA relnsd `cumulative_fy parents=232TH` | NP32 post-decay | `2d86d478f326` | 84,947 |
| `nuclear/fission_yields/IAEA_233U_independent_FY.csv` | U-233(n,f) independent yields (thorium-cycle fissile; thermal+fast+14 MeV) | IAEA relnsd `independent_fy parents=233U` | NP32 cross-fissioner test | `878e4e6c1f39` | 128,347 |
| `nuclear/fission_yields/IAEA_233U_cumulative_FY.csv` | U-233(n,f) cumulative yields | IAEA relnsd `cumulative_fy parents=233U` | NP32 post-decay | `08b4e458db1c` | 126,426 |
| `nuclear/fission_yields/IAEA_238U_independent_FY.csv` | U-238(n,f) independent yields (fast+14 MeV; no thermal) | IAEA relnsd `independent_fy parents=238U` | NP32 cross-fissioner test | `e602f666aeb3` | 90,478 |
| `nuclear/fission_yields/IAEA_238U_cumulative_FY.csv` | U-238(n,f) cumulative yields | IAEA relnsd `cumulative_fy parents=238U` | NP32 post-decay | `ad78c4e488b4` | 90,142 |
| `nuclear/fission_yields/IAEA_237Np_independent_FY.csv` | Np-237(n,f) independent yields (thermal+fast) | IAEA relnsd `independent_fy parents=237NP` | NP32 minor-actinide test | `a14c5e3540fe` | 88,035 |
| `nuclear/fission_yields/IAEA_237Np_cumulative_FY.csv` | Np-237(n,f) cumulative yields | IAEA relnsd `cumulative_fy parents=237NP` | NP32 post-decay | `7015089edca3` | 86,940 |
| `nuclear/fission_yields/IAEA_239Pu_independent_FY.csv` | Pu-239(n,f) independent yields (MOX/breeder/weapon; thermal+fast) | IAEA relnsd `independent_fy parents=239PU` | NP32 cross-fissioner test (key out-of-sample) | `8e9272960f54` | 98,073 |
| `nuclear/fission_yields/IAEA_239Pu_cumulative_FY.csv` | Pu-239(n,f) cumulative yields | IAEA relnsd `cumulative_fy parents=239PU` | NP32 post-decay | `c81261918347` | 97,507 |
| `nuclear/fission_yields/IAEA_241Pu_independent_FY.csv` | Pu-241(n,f) independent yields (thermal+fast) | IAEA relnsd `independent_fy parents=241PU` | NP32 cross-fissioner test | `52bbb5be8087` | 93,869 |
| `nuclear/fission_yields/IAEA_241Pu_cumulative_FY.csv` | Pu-241(n,f) cumulative yields | IAEA relnsd `cumulative_fy parents=241PU` | NP32 post-decay | `6824eda417a5` | 92,783 |
| `nuclear/fission_yields/IAEA_241Am_independent_FY.csv` | Am-241(n,f) independent yields (minor actinide; thermal+fast) | IAEA relnsd `independent_fy parents=241AM` | NP32 minor-actinide test | `a75a4ecd5109` | 100,715 |
| `nuclear/fission_yields/IAEA_241Am_cumulative_FY.csv` | Am-241(n,f) cumulative yields | IAEA relnsd `cumulative_fy parents=241AM` | NP32 post-decay | `f4c7c23400d5` | 99,413 |
| `nuclear/neutron_multiplicity/Nishio1998_U235_nth_f_nuA.csv` | ²³⁵U(n_th,f) per-fragment ν̄(A), author table, 66 pts | EXFOR 22464/004 (Nishio 1998, Nucl.Phys.A 632,540) via `X4sGetSubent` | reorganisation/sawtooth ν test (fit system) | `9cd58c5c2bae` | 1,371 |
| `nuclear/neutron_multiplicity/Nishio1998_U233_nth_f_nuA.csv` | ²³³U(n_th,f) per-fragment ν̄(A), author table, 90 pts | EXFOR 22660/005 (Nishio 1998, JNST 35,631) via `X4sGetSubent` | reorganisation/sawtooth ν test (held-out, same mechanism) | `a8d7f5919c0f` | 1,864 |
| `nuclear/neutron_multiplicity/BudtzJorgensen1988_Cf252_sf_nuA.csv` | ²⁵²Cf(sf) per-fragment ν̄(A), digitized curve, 106 pts | EXFOR 23175/008 (Budtz-Jørgensen & Knitter 1988, Nucl.Phys.A 490,307) via `X4sGetSubent` | reorganisation/sawtooth ν test (held-out, cross-mechanism: spontaneous vs neutron-induced) | `2f0990416bfa` | 1,688 |

| `solar_propagation_2026-08/raw/jpl_horizons_emb_sun_vectors_2025.csv` | Earth-Moon-barycenter vector table relative to the Sun, 2025, 14-day cadence | NASA/JPL Horizons API, DE441 product; exact query in local manifest | GOM25 D1 orbit/depth audit | `99570b90b814` | 10,537 |
| `solar_propagation_2026-08/raw/harps_lfc_tablea1.dat` | 188 HARPS-LFC published line shifts | CDS J/A+A/643/A146; laboratory-wavelength dependency | GOM25 D3 strong-line reconstruction | `1b662d02add6` | 14,288 |
| `solar_propagation_2026-08/raw/harps_lfc_tablea2.dat` | 97 HARPS-LFC 3D global line shifts | CDS J/A+A/643/A146; CO5BOLD model dependency | GOM25 D3 processed comparator | `70be075001f8` | 7,275 |
| `solar_propagation_2026-08/raw/cassini_sce1_157_tdf.tdf` | Cassini SCE1 primary closed-loop tracking-data sample | NASA PDS CORS_0021; label and URL in local manifest | GOM25 D4 decoder/readiness check | `354d6904bc19` | 18,668,160 |
| `solar_propagation_2026-08/MANIFEST.md` | full source, checksum, and processing-dependency ledger | GOM25 retrieval 2026-08-07 | GOM25 data provenance | `see local manifest` | — |

## External cache (large files, outside OneDrive)

Files **>100 MB** live in `C:\sdt-data\` — outside OneDrive sync (stale-file hazard, APS03 precedent) and **never committed**. Investigations cite the absolute path; sha256 discipline identical to above.

| path | what it is | source | used by | sha256 (12) | bytes |
|---|---|---|---|---|---|
| `C:\sdt-data\eb_wide_binaries.fits.gz` | Gaia wide-binary catalog (El-Badry et al.) | Zenodo (see `C:\tmp\zenodo_eb.json` metadata) | E108 / wide-binary gravity floor tests | `d49025e25fa0` | 882,786,816 |

## Solar propagation (GOM25, 2026-08-07)

Full per-file SHA-256 and admissibility labels:
`solar_propagation_2026-08/MANIFEST.md`.

| file | what it is | source | used by | sha256 (12) | bytes |
|---|---|---|---|---|---:|
| `solar_propagation_2026-08/raw/jpl_horizons_emb_sun_vectors_2025.csv` | EMB–Sun DE441 vectors, 14 d, 2025 | JPL Horizons API | GOM25 | `99570b90b814` | 10,537 |
| `solar_propagation_2026-08/raw/harps_lfc_tablea2.dat` | HARPS-LFC Fe line 3D-fit shifts | CDS J/A+A/643/A146 | GOM25 | `70be075001f8` | 7,275 |
| `solar_propagation_2026-08/raw/cassini_sce1_157_tdf.tdf` | Cassini RSS ATDF (binary) | PDS CO-SS-RSS-1-SCE1 | GOM25 D4 PENDING | `354d6904bc19` | 18,668,160 |

## GPS clock-anchor provenance (GOM20, 2026-08-07)

Full source URLs, full checksums, retrieval exception, and evidentiary
boundaries: `gps_clock_2026-08/MANIFEST.md`.

| file | what it is | source | used by | sha256 (12) | bytes |
|---|---|---|---|---|---:|
| `gps_clock_2026-08/raw/is_gps_200n.pdf` | GPS interface specification | U.S. Coast Guard NAVCEN | GOM20 provenance only | `54ec544bfe7e` | 3,338,120 |
| `gps_clock_2026-08/raw/nasa_1980_navstar4_metadata.json` | NAVSTAR-4 observation-analysis metadata | NASA NTRS | GOM20 processing-path audit only | `0255b566bca1` | 4,182 |
| `gps_clock_2026-08/MANIFEST.md` | source/checksum/evidence ledger | GOM20 retrieval 2026-08-07 | GOM20 provenance | `see local manifest` | — |

## Provenance notes
- **IAEA live-chart** pulls used `nds.iaea.org/relnsd/v1/data` (single-nuclide queries; `nuclides=all` for the full ground-state chart). Boundary radii are the measured rms values (Angeli & Marinova 2013 via the live chart).
- **AME2020 / NUBASE2020** are the canonical mass/ground-state evaluations (AMDC).
- **Boundary radius** = proton displacement boundary, NOT 'charge radius' (no charge substance).
- The **sibling repo** `Spatial_displacement_theoriser` is a code framework, not a data trove — its only run-output data (`pressure.csv`) is cached here; the stellar/solar data lived in the separate local 'SDT solar system' folder and in this repo's own `Hubble/data/` and `Experiments/E109_.../data/`.
- Not re-copied (already in-repo): `Hubble/data/`, `Experiments/E109_Solar_Spectral_Prism/data/` (dunes_koppa_table), `ATOMICUS/tools/_iaea_ground_states.csv` (same IAEA pull, kept beside the enrichment tool).
- **2026-07-23 migration** (dual-front campaign prep): `cosmology/`, `stellar/SPARC_full_175.mrt`, six `nuclear/` extras, and the external-cache Gaia wide-binary file were migrated from the `C:\tmp` working cache. `C:\tmp` originals retained until Harvey OKs deletion. The 842 MB external file was verified by full-64-char sha256 source-vs-destination match. Regenerable caches (`.pkl`/`.npy`) deliberately not migrated.
- Outstanding wanted data lives in `Datasets/MUST_FETCH_2026-07-23.md` — check it before assuming a dataset is unavailable.
| `nuclear/fission_yields/endf_b8_sfy/ENDF-B-VIII.0_sfy.zip` | ENDF/B-VIII.0 spontaneous fission yields (9 materials incl. Cf-252), byte-verified to NNDC checksums | nndc.bnl.gov/endf-b8.0/zips/ENDF-B-VIII.0_sfy.zip | NP35 F3 SF hold-out (F12 partly satisfied) | `7a13c998eb8a` | 1,674,846 |
| `gw/GWTC_eventapi_2026-10-05.json` | GWOSC event API, all GWTC catalogue events (391 unique; per-event medians incl. m1, m2, final mass, chi_eff) | gwosc.org/eventapi/json/GWTC/ (curl, 2026-10-05) | GOM19 f(q) test (MUST-FETCH F10) | `9802865cc8b4` | 738,435 |
| `geophysics/PREM_TauP_prem.nd` | PREM tabulated Earth model (depth, vp, vs, density, Q) | Dziewonski and Anderson 1981 via TauP (github raw) | GOM09 comparison profile | `efd896097313` | 5,397 |
| `geophysics/ak135_obspy.tvel` | ak135 travel-time Earth model (depth, vp, vs, density) | Kennett, Engdahl and Buland 1995 via ObsPy 1.5.2 (PyPI wheel, retrieved 2027-01-01) | GOM46; density column used for instrument validation only | `6f49b58a7c34` | 6414 |
| `cosmology/BOSS_DR12_BAO_Alam2017_Table3.csv` | BOSS DR12 post-reconstruction BAO-only D_M and H at z = 0.38, 0.51, 0.61 (three methods) | Alam et al. 2017 (arXiv:1607.03155) Table 3, read 2026-10-05 | CR08 comparison column | `e1deafb494da` | 938 |

| `cosmology/Pantheon_DS17f_binned_sys_covariance.txt` | Pantheon binned (40 bins) systematic covariance matrix, first line = 40, then 40x40 values row-major; total covariance = this + diag(dmb^2) of `Investigations/07_Cosmology_and_Redshift/CR06_Redshift_Emission_Propagation_Split/data/pantheon_binned_DS17f.txt` | Scolnic et al. 2018 (arXiv:1710.00845), github.com/dscolnic/Pantheon/Binned_data/sys_DS17f.txt, fetched 2026-10-09 | CR06 reframe run (2026-10-09) | `642391b0a56e` | 17,662 |


## External audit intake (2026-10-16)

Full register: `DATA_REGISTER_2026-10-16.md`. Per-file hashes for the 31 raw sources (incl. `raw/horizons/`): `external_audit_2026-10-16/MANIFEST.md`. Publisher-copyright reading copies (PRL 100, 091102; AIAA 98-4287) are in `C:\sdt-datalyby_2026-10-16\` and are never committed.

| file | what it is | source | used by | sha256 (12) | bytes |
|---|---|---|---|---|---|
| `external_audit_2026-10-16/MANIFEST.md` | per-file source URL, byte size and full sha256 for the 31 cached sources and 11 derived tables | retrieval 2026-10-16 (main session) | EXTERNAL_AUDIT_2026-10-16_ASSESSMENT; DATA_REGISTER_2026-10-16 | `d424f2361f18` | 12,219 |
| `external_audit_2026-10-16/VERIFICATION_LOG.txt` | V1–V16 instrument-validation and arithmetic log | computed in session | DATA_REGISTER_2026-10-16 §2–§8 | `fe423f998b69` | 6,538 |
| `external_audit_2026-10-16/flyby_primary_Anderson2008_TableI.csv` | Anderson et al. PRL 100, 091102 Table I, transcribed, Eq.(1) column reproduced | PRL 100, 091102 (2008); reading copy in `C:\sdt-datalyby_2026-10-16\` | flyby tests (E21, GOM43) | `42b409bad4a7` | 1,132 |
| `external_audit_2026-10-16/flyby_horizons_asymptotes.csv` | osculating asymptote geometry for nine Earth flybys incl. Rosetta II/III and Juno | JPL Horizons API (vectors, geocentric ICRF), computed here | flyby tests | `2f2dd78b35ee` | 2,448 |
| `external_audit_2026-10-16/flyby_tracking_coverage.csv` | DSN/ESTRACK gap times: NEAR, Galileo I, Rosetta I, Juno | Antreasian & Guinn 1998; Anderson 2008; Hoffmann & Budnik 2026; Busack 2013 | flyby tracking-gap tests | `8d4439b4fd2b` | 2,430 |
| `external_audit_2026-10-16/flyby_census_Hoffmann2026_Table1.csv` | flyby census 1990–2024 incl. JUICE LEGA | Hoffmann & Budnik, ISSFD 2026, arXiv:2609.23482 Table 1 | flyby tests | `4332e632e46b` | 1,119 |
| `external_audit_2026-10-16/engine_measured_vs_CODATA2022.csv` | `measured::` constants against CODATA 2022 (edition mix) | NIST CODATA 2022 allascii listing | provenance audit of laws.hpp | `21f9249c7ce1` | 1,776 |
| `external_audit_2026-10-16/hydrogen_balmer_NIST_ASD_vacuum.csv` | H I Balmer Ritz vacuum wavelengths n=3–9 | NIST ASD lines1.pl (2026-10-16) | B01 | `be9687547bdc` | 260 |
| `external_audit_2026-10-16/alpha_chain_AME2020.csv` | ⁴He…⁴⁰Ca binding energies from the cached AME2020 file | AME2020 (IN-REPO) | α-cluster tests | `a6ae78520a83` | 793 |
| `external_audit_2026-10-16/mercury_precession_observations.csv` | Mercury excess-precession bounds and PPN parameters | Pitjeva & Pitjev 2013; Iorio 2018; Genova et al. 2018; NASA fact sheet | GOM04/B27 status | `dd1ab6310403` | 1,191 |
| `external_audit_2026-10-16/raw/horizons_gom44/` | 40 Horizons VECTORS tables (geo + helio) for 20 Earth encounters + `SHA256SUMS.txt`; input of GOM44 | JPL Horizons API 2026-10-16 (CENTER 500@399 and 500@10, ICRF, 10 min) | GOM44 | `ef66bbaa50e8` (SHA256SUMS.txt) | 3,028,980 |
