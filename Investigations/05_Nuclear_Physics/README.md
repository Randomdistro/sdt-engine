# Nuclear Physics (05)

Nuclear structure in SDT is built from a fixed grammar: every nucleus with Z ≥ 2 is one alpha
core plus n_d deuterons and n_t tritons (n_t = A − 2Z, n_d = 3Z − A − 2; electron-capture
isotopes use a He-3 core). Contacts join unlike nucleons only, three slots each
(`ATOMICUS/rules/`, `sdt::laws::nuclear`). The NP investigations test binding, radii, moments,
decay and fission against that grammar. The NSEQ investigations build nuclei contact by contact
and check the geometry.

## Current investigation • 12 December 2026

[Proton selection at fixed neutron count](NSEQ20_Proton_Selection/NSEQ20_ASSESSMENT.md) separates inventory, stationary contacts, geometric placement and measured outcomes. Start here for the path to Sn-100. A fresh build has no parent-state input. A placement refusal describes the tested routine and order.

| Question | Active evidence | Scope |
|---|---|---|
| Which modules fit the inventory? | NSEQ20, engine alpha grammar | Exact count within the alpha domain |
| Can a lower seat carry a triton? | NSEQ18 §11, oxygen-18 variant | 13 of 15 pairs build, all six seats represented |
| Can an added proton preserve the old contacts? | NSEQ20 graph test | Local candidates exist. Fresh builds disagree with the strict one-edge update. |
| Does a completed triton shell contract? | NSEQ19, G2 | Rigid contact model misses the registered closing effect. No shell scale is applied. |
| Does a fragment curve locate a shell? | NP42 correction and round 7 | Equal-Z/A inference withdrawn. Held-out result inconclusive. |


Data status: IAEA independent fission yields for eight neutron-induced systems are cached
(`../../Datasets/nuclear/fission_yields/`). Cf-252 spontaneous-fission yields are on disk in ENDF
format (`../../Datasets/nuclear/fission_yields/endf_b8_sfy/`) and need a parser. For the N ≥ 168
requirement, see `NP35_Flay_Not_Split/DATA_REQUIREMENTS.md`.

Plain-language accounts: [`NUCLEAR_CASCADE_PLAIN_LANGUAGE_REPORT.md`](NUCLEAR_CASCADE_PLAIN_LANGUAGE_REPORT.md),
[`NUCLEAR_MODELLING_IN_MOVEMENT.md`](NUCLEAR_MODELLING_IN_MOVEMENT.md).

**Author:** James Christopher Tyndall, Melbourne (prompts after July 2026 authored as J. C. Harvey).

*Rewritten 2026-12-28 from the folders on disk. The previous index gave status lines that the
records below had overtaken.*

## How to read this folder

Each investigation folder holds its PROMPT (the pre-registration), its tools, and its record.
The record column shows the latest record on disk:

- an `*_ASSESSMENT.md` is a direct-execution record, written after the 2026-10-06 renewal
  (`../RESET_2026-10-06/STATUS.md`), and is the citable conclusion;
- a "pre-renewal record" is a `*_VERDICT*.md` from before the renewal. It is kept for history
  and is not cited as current until the investigation is re-run.

Agreement with a Standard-Model, GR or Newtonian result is recorded as convergent, and
discrimination is stated separately (`../../GATEWAY_BEHAVIOURAL.md` §3.8).

## Investigations

| Folder | Subject | Pre-registration | Latest record |
|---|---|---|---|
| `NP01_Atomicus_Nuclear_Grammar` | — | — | no assessment on disk |
| `NP02B_Grammar_Chain_Growth` | NP02B — Grammar Chain Growth (Investigation B) | [PROMPT](NP02B_Grammar_Chain_Growth/PROMPT.md) | pre-renewal record: [NP02B_VERDICT.md](NP02B_Grammar_Chain_Growth/NP02B_VERDICT.md) |
| `NP02_Stellar_Fusion_and_Nuclear_Growth` | NP02: Stellar Fusion, Nuclear Growth, and Reciprocal Shell Mirroring — Prompt | [PROMPT](NP02_Stellar_Fusion_and_Nuclear_Growth/PROMPT.md) | no assessment on disk |
| `NP03_Nuclear_Electronic_Geometry_Mirror_Falsification` | NP03 — Independent Nuclear–Electronic Geometry Mirror Falsification Test | [PROMPT](NP03_Nuclear_Electronic_Geometry_Mirror_Falsification/PROMPT.md) | pre-renewal record: [VERDICT.md](NP03_Nuclear_Electronic_Geometry_Mirror_Falsification/VERDICT.md) |
| `NP04_Neutron_Genesis_to_Tritium` | NP04: from the neutron to tritium | — | [NP04B_Three_Neutron_Genesis_Gate/NP04B_RESET_ASSESSMENT_2026-10-10.md](NP04_Neutron_Genesis_to_Tritium/NP04B_Three_Neutron_Genesis_Gate/NP04B_RESET_ASSESSMENT_2026-10-10.md) |
| `NP06_Gear_Frequency_Binding_Functional` | NP06 — The Gear Frequency as the MOVEMENT of the Binding | [PROMPT](NP06_Gear_Frequency_Binding_Functional/PROMPT.md) | [NP06_RESET_ASSESSMENT_2026-10-06.md](NP06_Gear_Frequency_Binding_Functional/NP06_RESET_ASSESSMENT_2026-10-06.md) |
| `NP07_Primordial_Lithium_Resolution` | NP07: Primordial Lithium Resolution — Data/Prompt | [PROMPT](NP07_Primordial_Lithium_Resolution/PROMPT.md) | [NP07_RESET_ASSESSMENT_2026-10-10.md](NP07_Primordial_Lithium_Resolution/NP07_RESET_ASSESSMENT_2026-10-10.md) |
| `NP08_Triple_Alpha_Geometric_Packing` | NP08: Triple-Alpha Rate from Geometric Packing — Data/Prompt | [PROMPT](NP08_Triple_Alpha_Geometric_Packing/PROMPT.md) | [NP08_RESET_ASSESSMENT_2026-10-10.md](NP08_Triple_Alpha_Geometric_Packing/NP08_RESET_ASSESSMENT_2026-10-10.md) |
| `NP09_Deuteron_Binding_from_Occlusion` | NP09 — The deuteron's mass defect, native (specification rewritten 2026-10-10) | [PROMPT](NP09_Deuteron_Binding_from_Occlusion/PROMPT.md) | [NP09_RESET_ASSESSMENT_2026-10-10.md](NP09_Deuteron_Binding_from_Occlusion/NP09_RESET_ASSESSMENT_2026-10-10.md) |
| `NP10_Alpha_Binding_from_Tetrahedral_Occlusion` | NP10 — The alpha's mass defect and its cooperative lock (specification rewritten 2026-10-10) | [PROMPT](NP10_Alpha_Binding_from_Tetrahedral_Occlusion/PROMPT.md) | [NP10_RESET_ASSESSMENT_2026-10-09.md](NP10_Alpha_Binding_from_Tetrahedral_Occlusion/NP10_RESET_ASSESSMENT_2026-10-09.md) |
| `NP11_Neutron_Lifetime` | NP11: Neutron Lifetime from Lattice Topology — Data/Prompt | [PROMPT](NP11_Neutron_Lifetime/PROMPT.md) | [NP11_ASSESSMENT.md](NP11_Neutron_Lifetime/NP11_ASSESSMENT.md) |
| `NP12_Nuclear_Charge_Radius_Scaling` | NP12 — Nuclear boundary radius scaling (specification rewritten 2026-10-12) | [PROMPT](NP12_Nuclear_Charge_Radius_Scaling/PROMPT.md) | [NP12_RESET_ASSESSMENT_2026-10-14.md](NP12_Nuclear_Charge_Radius_Scaling/NP12_RESET_ASSESSMENT_2026-10-14.md) |
| `NP12b_ClosePack_Radius_Reproduction` | NP12b observable-admissibility audit — pre-registration | — | [NP12b_ASSESSMENT.md](NP12b_ClosePack_Radius_Reproduction/NP12b_ASSESSMENT.md) |
| `NP12c_Boundary_to_RMS_Map` | NP12c — Boundary → RMS observable map (Phase A freeze) | [PROMPT](NP12c_Boundary_to_RMS_Map/PROMPT.md) | [NP12c_ASSESSMENT.md](NP12c_Boundary_to_RMS_Map/NP12c_ASSESSMENT.md) |
| `NP12d_Topology_Charge_Second_Moment` | NP12d — Topology → second moment of the measured nuclear radius (IAEA sealed) | [PROMPT](NP12d_Topology_Charge_Second_Moment/PROMPT.md) | [NP12d_ASSESSMENT.md](NP12d_Topology_Charge_Second_Moment/NP12d_ASSESSMENT.md) |
| `NP12e_Frozen_Proton_Centres_Point_RMS` | NP12e — Frozen proton centres → point-proton RMS (IAEA sealed) | [PROMPT](NP12e_Frozen_Proton_Centres_Point_RMS/PROMPT.md) | [NP12e_ASSESSMENT.md](NP12e_Frozen_Proton_Centres_Point_RMS/NP12e_ASSESSMENT.md) |
| `NP12f_Packer_Proton_Point_RMS` | NP12f — Nuclear radii from the packing construction (specification rewritten 2026-10-11) | [PROMPT](NP12f_Packer_Proton_Point_RMS/PROMPT.md) | [NP12f_RESET_ASSESSMENT_2026-10-10.md](NP12f_Packer_Proton_Point_RMS/NP12f_RESET_ASSESSMENT_2026-10-10.md) |
| `NP13_Fe56_vs_Ni62_Grammar_Efficiency` | NP13: Fe-56 vs Ni-62 Grammar Efficiency — Data/Prompt | [PROMPT](NP13_Fe56_vs_Ni62_Grammar_Efficiency/PROMPT.md) | [NP13_RESET_ASSESSMENT_2026-10-10.md](NP13_Fe56_vs_Ni62_Grammar_Efficiency/NP13_RESET_ASSESSMENT_2026-10-10.md) |
| `NP14_Proton_Neutron_Mass_Difference` | NP14: Proton-Neutron Mass Difference from Topology — Investigation Prompt | [PROMPT](NP14_Proton_Neutron_Mass_Difference/PROMPT.md) | [NP14_RESET_ASSESSMENT_2026-10-07.md](NP14_Proton_Neutron_Mass_Difference/NP14_RESET_ASSESSMENT_2026-10-07.md) |
| `NP15_Nuclear_Magnetic_Moments_from_Vortex` | NP15: Nuclear Magnetic Moments from Vortex Geometry — Investigation Prompt | [PROMPT](NP15_Nuclear_Magnetic_Moments_from_Vortex/PROMPT.md) | no assessment on disk |
| `NP16_Atmospheric_Spallation` | — | — | [A06_Cosmogenic_Production_Rate_Prediction/NP16A06_RESET_ASSESSMENT_2026-10-10.md](NP16_Atmospheric_Spallation/A06_Cosmogenic_Production_Rate_Prediction/NP16A06_RESET_ASSESSMENT_2026-10-10.md) |
| `NP17_Nuclear_Packing_Order_Discovery` | NP17 — Nuclear binding as a mass-defect ledger on the packing construction | [PROMPT](NP17_Nuclear_Packing_Order_Discovery/PROMPT.md) | [NP17_RESET_ASSESSMENT_2026-10-10.md](NP17_Nuclear_Packing_Order_Discovery/NP17_RESET_ASSESSMENT_2026-10-10.md) |
| `NP17b_Packed_Geometry_Binding` | NP17b — Packed geometry binding (specification rewritten 2026-10-12) | [PROMPT](NP17b_Packed_Geometry_Binding/PROMPT.md) | [NP17b_RESET_ASSESSMENT_2026-10-10.md](NP17b_Packed_Geometry_Binding/NP17b_RESET_ASSESSMENT_2026-10-10.md) |
| `NP18_Be7BEC_Flux_Resonator` | NP18 — Be7BEC Flux Resonator: the rate-scaling fork | [PROMPT](NP18_Be7BEC_Flux_Resonator/PROMPT.md) | pre-renewal record: [NP18_VERDICT.md](NP18_Be7BEC_Flux_Resonator/NP18_VERDICT.md) |
| `NP19_Mass_Defect_as_Form_Resistance` | NP19: Mass-Defect as Form-Resistance + the Two-Ledger Lemma — Investigation Prompt | [PROMPT](NP19_Mass_Defect_as_Form_Resistance/PROMPT.md) | pre-renewal record: [NP19_VERDICT.md](NP19_Mass_Defect_as_Form_Resistance/NP19_VERDICT.md) |
| `NP20_Neutron_From_One_Seat` | NP20: The Neutron from One Seat — 0.782 MeV and −1.913 μ_N from one geometry | [PROMPT](NP20_Neutron_From_One_Seat/PROMPT.md) | pre-renewal record: [NP20_VERDICT.md](NP20_Neutron_From_One_Seat/NP20_VERDICT.md) |
| `NP21_AME2020_Geometric_Floor_Reproduction` | NP21 AME2020 Geometric-Floor Reproduction - Pre-Registration | — | no assessment on disk |
| `NP21_Binding_Curve_Resistance_Landscape` | NP21: The Binding Curve as a Resistance Landscape (iron at the floor) — Investigation Prompt | [PROMPT](NP21_Binding_Curve_Resistance_Landscape/PROMPT.md) | pre-renewal record: [NP21_VERDICT.md](NP21_Binding_Curve_Resistance_Landscape/NP21_VERDICT.md) |
| `NP22_Beta_Spectrum_from_Partition_Geometry` | NP22 — β-Spectrum SHAPE from Partition Geometry | [PROMPT](NP22_Beta_Spectrum_from_Partition_Geometry/PROMPT.md) | pre-renewal record: [NP22_VERDICT.md](NP22_Beta_Spectrum_from_Partition_Geometry/NP22_VERDICT.md) |
| `NP23_Monoisotopy_from_Mesh_Windows` | NP23 — Monoisotopy from Mesh Windows | [PROMPT](NP23_Monoisotopy_from_Mesh_Windows/PROMPT.md) | pre-renewal record: [NP23_VERDICT.md](NP23_Monoisotopy_from_Mesh_Windows/NP23_VERDICT.md) |
| `NP24_Grammar_Rule_Extraction` | NP24 — THE RULES: Grammar Residual Law · Stability Band · The Ionisation Ladder Scaled to H | [PROMPT](NP24_Grammar_Rule_Extraction/PROMPT.md) | [NP24_RESET_ASSESSMENT_2026-10-13.md](NP24_Grammar_Rule_Extraction/NP24_RESET_ASSESSMENT_2026-10-13.md) |
| `NP25_Fission_Geometry_Invariant` | NP25 — Binary-fission geometry forced by the grammar | — | no assessment on disk |
| `NP26_Event_Resolved_Fission_Tomography` | NP26 — Event-resolved fission tomography: rotation and entry point | — | no assessment on disk |
| `NP27_Beam_Peel_Kinematics` | NP27 — Technical Report: beam kinematics, the geometric peel, and the fine-tune that didn't land | — | no assessment on disk |
| `NP28_Spin_vs_Arrangement` | NP28 — Nuclear Magnetic Moments: Intrinsic Spin vs Arrangement | — | pre-renewal record: [NP28_VERDICT.md](NP28_Spin_vs_Arrangement/NP28_VERDICT.md) |
| `NP29_Two_Population_Moments_and_the_Recovery_Campaign` | NP29 — Two-Population Magnetic Moments + the SM-sinking recovery campaign | — | no assessment on disk |
| `NP30_Interleaved_Trefoil_Complete` | NP30 triton-contraction root audit — results | — | [NP30_ASSESSMENT.md](NP30_Interleaved_Trefoil_Complete/NP30_ASSESSMENT.md) |
| `NP31_Orbital_Reach_Binding` | NP31 — The Tour Cap: what limits the internal electron's orbit | [PROMPT](NP31_Orbital_Reach_Binding/PROMPT.md) | [NP31_ASSESSMENT.md](NP31_Orbital_Reach_Binding/NP31_ASSESSMENT.md) |
| `NP32_Scission_Surface_Selection` | NP32 — The Scission Surface: where the mesh parts, and whether the input selects it | [PROMPT](NP32_Scission_Surface_Selection/PROMPT.md) | no assessment on disk |
| `NP33_Traction_Assembly` | NP33 — Traction Assembly: building the nuclides so every contact meshes | — | no assessment on disk |
| `NP34_Triton_Parity_NUBASE_Census` | NP34 Assessment — Triton Parity NUBASE Census | — | [NP34_ASSESSMENT.md](NP34_Triton_Parity_NUBASE_Census/NP34_ASSESSMENT.md) |
| `NP34b_Complete_Natural_Misfit_Census` | NP34b Assessment — Complete Natural Misfit Census | — | [NP34b_ASSESSMENT.md](NP34b_Complete_Natural_Misfit_Census/NP34b_ASSESSMENT.md) |
| `NP35_Flay_Not_Split` | NP35 — Flay, not split | [PROMPT](NP35_Flay_Not_Split/PROMPT.md) | [NP35_SF_HOLDOUT_ASSESSMENT.md](NP35_Flay_Not_Split/NP35_SF_HOLDOUT_ASSESSMENT.md) |
| `NP36_Jacket_Z_from_Seating` | NP36 — Jacket Z from seating | [PROMPT](NP36_Jacket_Z_from_Seating/PROMPT.md) | [NP36_ASSESSMENT.md](NP36_Jacket_Z_from_Seating/NP36_ASSESSMENT.md) |
| `NP39_Monoisotopy_Pack_Staircase` | NP39 — Monoisotopy and the pack staircase (specification rewritten 2026-10-12) | [PROMPT](NP39_Monoisotopy_Pack_Staircase/PROMPT.md) | [NP39_RESET_ASSESSMENT_2026-10-10.md](NP39_Monoisotopy_Pack_Staircase/NP39_RESET_ASSESSMENT_2026-10-10.md) |
| `NP40_EC_Conversion_Accessibility_and_Capture_Clock` | NP40 — EC conversion accessibility and capture clock (specification rewritten 2026-10-12) | [PROMPT](NP40_EC_Conversion_Accessibility_and_Capture_Clock/PROMPT.md) | [NP40_RESET_ASSESSMENT_2026-10-10.md](NP40_EC_Conversion_Accessibility_and_Capture_Clock/NP40_RESET_ASSESSMENT_2026-10-10.md) |
| `NP41_Many_Contact_Energy_Emission_and_Reverse_Response` | NP41 — Many-contact energy, emission and reverse response (specification rewritten 2026-10-12) | [PROMPT](NP41_Many_Contact_Energy_Emission_and_Reverse_Response/PROMPT.md) | [NP41_RESET_ASSESSMENT_2026-10-10.md](NP41_Many_Contact_Energy_Emission_and_Reverse_Response/NP41_RESET_ASSESSMENT_2026-10-10.md) |
| `NP42_Nu_A_Closure_Reset` | NP42 — ν(A) closure-reset test (specification rewritten 2026-10-12) | [PROMPT](NP42_Nu_A_Closure_Reset/PROMPT.md) | [NP42_RESET_ASSESSMENT_2026-10-14.md](NP42_Nu_A_Closure_Reset/NP42_RESET_ASSESSMENT_2026-10-14.md) |
| `NSEQ01_Sequencer_Rules_Freeze` | NSEQ01 — Nuclear Packing Sequencer rules freeze | [PROMPT](NSEQ01_Sequencer_Rules_Freeze/PROMPT.md) | [NSEQ01_ASSESSMENT.md](NSEQ01_Sequencer_Rules_Freeze/NSEQ01_ASSESSMENT.md) |
| `NSEQ02_Triton_Shell_Orientation` | NSEQ02 — Triton shell orientation (belt nomenclature retired) | [PROMPT](NSEQ02_Triton_Shell_Orientation/PROMPT.md) | [NSEQ02_RESET_ASSESSMENT_2026-10-10.md](NSEQ02_Triton_Shell_Orientation/NSEQ02_RESET_ASSESSMENT_2026-10-10.md) |
| `NSEQ03_Dual_Tetra_Sequencer_Rewrite` | NSEQ03 — Dual-tetra triton seating applied to sequencer | [PROMPT](NSEQ03_Dual_Tetra_Sequencer_Rewrite/PROMPT.md) | [NSEQ03_RESET_ASSESSMENT_2026-10-11.md](NSEQ03_Dual_Tetra_Sequencer_Rewrite/NSEQ03_RESET_ASSESSMENT_2026-10-11.md) |
| `NSEQ04_Shadow_Union_Kappa` | NSEQ04 — Shadow-union binding: one-scale κ·ΔA | [PROMPT](NSEQ04_Shadow_Union_Kappa/PROMPT.md) | [NSEQ04_ASSESSMENT.md](NSEQ04_Shadow_Union_Kappa/NSEQ04_ASSESSMENT.md) |
| `NSEQ05_Pure_Shell_Stella_Cuboct_Relations` | NSEQ05 — Pure-shell incidence: T₈→D₁₂→T₁₀… and stella→cuboct→14 | [PROMPT](NSEQ05_Pure_Shell_Stella_Cuboct_Relations/PROMPT.md) | [NSEQ05_RESET_ASSESSMENT_2026-10-10.md](NSEQ05_Pure_Shell_Stella_Cuboct_Relations/NSEQ05_RESET_ASSESSMENT_2026-10-10.md) |
| `NSEQ06a_Independent_Stella_Cuboct_Replication` | NSEQ06a Results — Independent Stella/Cuboct Relation Replication | — | [NSEQ06a_ASSESSMENT.md](NSEQ06a_Independent_Stella_Cuboct_Replication/NSEQ06a_ASSESSMENT.md) |
| `NSEQ06b_Link_Midpoint_Direction_Doublets` | NSEQ06b Assessment — link midpoint direction doublets | — | [NSEQ06b_ASSESSMENT.md](NSEQ06b_Link_Midpoint_Direction_Doublets/NSEQ06b_ASSESSMENT.md) |
| `NSEQ07_D42_Genus1_Topology` | NSEQ07 Assessment — D₄₂ genus-1 topology | — | [NSEQ07_ASSESSMENT.md](NSEQ07_D42_Genus1_Topology/NSEQ07_ASSESSMENT.md) |
| `NSEQ08_Shared_Doublet_Invariant` | NSEQ08 Assessment — shared doublet-ray invariant | — | [NSEQ08_ASSESSMENT.md](NSEQ08_Shared_Doublet_Invariant/NSEQ08_ASSESSMENT.md) |
| `NSEQ09_Blind_Delta2n_Pure_Shell` | NSEQ09 Assessment — Blind δ₂ₙ from pure-shell schedule | — | [NSEQ09_ASSESSMENT.md](NSEQ09_Blind_Delta2n_Pure_Shell/NSEQ09_ASSESSMENT.md) |
| `NSEQ10_QQ_Branch_Selection_Rule` | NSEQ10 Assessment — Q−Q branch selection rule (corrected) | — | [NSEQ10_ASSESSMENT.md](NSEQ10_QQ_Branch_Selection_Rule/NSEQ10_ASSESSMENT.md) |
| `NSEQ11_Axis_Around_Branch_Rule` | NSEQ11 Assessment — Axis / around branch rule | — | [NSEQ11_ASSESSMENT.md](NSEQ11_Axis_Around_Branch_Rule/NSEQ11_ASSESSMENT.md) |
| `NSEQ12_Shared_vs_Matching_Surface` | NSEQ12 Assessment — Shared vs matching surface partners | — | [NSEQ12_ASSESSMENT.md](NSEQ12_Shared_vs_Matching_Surface/NSEQ12_ASSESSMENT.md) |
| `NSEQ13a_TT_Partner_Flip_Axis` | NSEQ13a Assessment — TT partner flip-axis split | — | [NSEQ13a_ASSESSMENT.md](NSEQ13a_TT_Partner_Flip_Axis/NSEQ13a_ASSESSMENT.md) |
| `NSEQ13b_Occupation_Emission_Energy` | NSEQ13b Assessment — Occupation/emission energy map | — | [NSEQ13b_ASSESSMENT.md](NSEQ13b_Occupation_Emission_Energy/NSEQ13b_ASSESSMENT.md) |
| `NSEQ14_LawIII_Contact_Energy` | NSEQ14 Assessment — Law-III contact energy | — | [NSEQ14_ASSESSMENT.md](NSEQ14_LawIII_Contact_Energy/NSEQ14_ASSESSMENT.md) |
| `NSEQ15_Packed_Contact_Energy` | NSEQ15 — Packed contact energy (specification rewritten 2026-10-12) | [PROMPT](NSEQ15_Packed_Contact_Energy/PROMPT.md) | [NSEQ15_RESET_ASSESSMENT_2026-10-10.md](NSEQ15_Packed_Contact_Energy/NSEQ15_RESET_ASSESSMENT_2026-10-10.md) |
| `NSEQ16_Perfect_Traction_Gear_Engine` | NSEQ16 — Perfect traction-gear engine (construction verification) (specification rewritten 2026-10-12) | [PROMPT](NSEQ16_Perfect_Traction_Gear_Engine/PROMPT.md) | [NSEQ16_RESET_ASSESSMENT_2026-10-14.md](NSEQ16_Perfect_Traction_Gear_Engine/NSEQ16_RESET_ASSESSMENT_2026-10-14.md) |
| `NSEQ17_Light_Nucleus_Wake_Mesh` | NSEQ17 — Light-nucleus wake mesh (specification rewritten 2026-10-12) | [PROMPT](NSEQ17_Light_Nucleus_Wake_Mesh/PROMPT.md) | [NSEQ17_RESET_ASSESSMENT_2026-10-10.md](NSEQ17_Light_Nucleus_Wake_Mesh/NSEQ17_RESET_ASSESSMENT_2026-10-10.md) |
| `NSEQ18_Universal_Interstitial_Sequencer` | NSEQ18 — Universal interstitial sequencer (specification rewritten 2026-10-12) | [PROMPT](NSEQ18_Universal_Interstitial_Sequencer/PROMPT.md) | [NSEQ18_RESET_ASSESSMENT_2026-10-14.md](NSEQ18_Universal_Interstitial_Sequencer/NSEQ18_RESET_ASSESSMENT_2026-10-14.md) |
| `NSEQ19_Contact_Closure_Stacker` | NSEQ19 — Contact-closure stacker: pack every nucleus under the three-slot rule (registration, 2026-10-15) | — | no assessment on disk |
| `NSEQ20_Proton_Selection` | NSEQ20 • Proton selection along an isotone | [PROMPT](NSEQ20_Proton_Selection/PROMPT.md) | [NSEQ20_ASSESSMENT.md](NSEQ20_Proton_Selection/NSEQ20_ASSESSMENT.md) |
