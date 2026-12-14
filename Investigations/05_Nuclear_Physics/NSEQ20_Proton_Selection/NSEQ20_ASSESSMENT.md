# NSEQ20 • Proton selection along N = 50

12 December 2026 · Direct execution on base 2fbc3648 · [Protocol](PROMPT.md) · [Replay](RUN_LOG.md)

**COMPUTED.** A static contact construction runs from Co-77 to Sn-100 in 23 steps without moving any old centre or deleting any old contact. The independent builds of those nuclei follow a different sequence. The Fe-76 build stopped at seat 2. No complete Fe-to-Sn spatial path is claimed.

## The exchange

**DERIVED.** One alpha core gives Z = 2 + D + T and N = 2 + D + 2T. Thus

$$D+2T=N-2,\qquad (\Delta D,\Delta T)=(2\Delta Z-\Delta N,\Delta N-\Delta Z).$$

A triton contains two neutron centres and one proton. The proposed second proton uses a free contact at one neutron. The other neutron keeps the original proton. The former internal contact between the selected neutron and the old proton becomes a bridge between the two D modules. That bridge is an explicit modelling choice. Two neutron centres do not automatically constitute two available geometric seats.

| Step | ΔZ | ΔN | ΔD | ΔT | Grid edges | Listed edges |
|---|---:|---:|---:|---:|---:|---:|
| Proton | 1 | 0 | 2 | −1 | 6670 | 3038 |
| Deuteron | 1 | 1 | 1 | 0 | 6786 | 3149 |
| Neutron | 0 | 1 | −1 | 1 | 6786 | 3097 |
| Fixed A | 1 | −1 | 3 | −2 | 6555 | 2923 |

**COMPUTED.** [Integer output](output.txt) covers 6,903 nonnegative alpha inventories through Z = 118. Of 3,558 NUBASE ground-state entries, 3,214 fall in the grid. Listed edges mean both entries occur, including evaluated entries. No measured reaction, stability or production sequence follows. Within N = 50 all 25 entries from Fe-76 (0 D, 24 T) to Sn-100 (48 D, 0 T) occur. Zr-90 starts the last ten exchanges (28 D, 10 T). Controls N = 49 and 51 also terminate at T = 0 when Z = N. The endpoint alone cannot select a magic number.

## Why the earlier path disappeared

* [Family benchmark](../../../Benchmarks/nuclear_grammar.cpp), Part 2, previously skipped every ΔA outside 2 and 3 at ΔZ = 1. The corrected table adds 33 proton edges with explicit count checks. Earlier D and T rows remain available. The embedded abundance table differs from the NUBASE census.
* [Web sequencer](../../../Release/HTML_SDT_Website/js/traction-gear-engine.js), functions universalShellAllocation and buildNuclide, constructs fresh species-specific shells. The old state never enters. The schedule enters through [nuclear-inputs.js](../../../Release/HTML_SDT_Website/js/nuclear-inputs.js). The audit branch removes the former display and binding multipliers. No rim alignment follows from a centre contact.
* [Oxygen-18 variant](../NSEQ18_Universal_Interstitial_Sequencer/o18_enumerate_results.txt) reproduced byte for byte. 13 of 15 placements build. Pairs (1,2) and (2,3) stop in that order. Every seat admits at least one triton assignment. The separate NSEQ18 natural-set replay accepted 252 stable and 32 primordial rows. Neither exercise checks continuity between states.

## Static test and control

**COMPUTED.** [Independent builds](graphs.txt) cover 24 of 25 entries. In 276 tritons, 531 of 552 ends have degree below three. Every triton has at least one such end. A free degree alone does not guarantee spatial clearance. Among 23 adjacent build comparisons, six have the necessary increase of one contact. Two also match the type and degree counts of a candidate. Neither survives the follow-up neighbour-degree comparison. These invariants survive arbitrary node renumbering. Only the strict single-edge extension between those fresh builds is excluded.

**COMPUTED, exploratory.** [Frozen coordinates](frozen.txt) start from the first successful fresh build, Co-77 with 78 contacts. The construction adds a terminal proton at distance 2 Rp, keeps the old bridge and verifies exclusion, unlike contacts, connectivity, degree ≤ 3 and module membership at every step. The final state has 101 contacts versus 102 in the fresh Sn-100 build. A second calculation reconstructed all 4,950 final pair distances from the direction ledger. Minimum noncontact clearance was 0.00965318 fm. Direction and module order are conventions. No search over energies, angles of approach, wake orientation, shell membership or preferred endpoints was performed.

**PENDING.** A physical selection law must discriminate between the allowable ends, predict relaxation and a separate observable, and handle the missing Fe-76 placement. The 26-direction trial demonstrates static feasibility only. A measured radius or transition observable must remain outside selection. The original AI Studio calculation was unavailable for comparison.

## Evidence retained outside the active rules

* The [NP42 correction](../NP42_Nu_A_Closure_Reset/NP42_ASSESSMENT.md) withdraws early N assignments. The [later held-out test](../NP42_Nu_A_Closure_Reset/NP42_RESET_ASSESSMENT_2026-10-14.md) is inconclusive. A curve tolerance and the NSEQ18 neighbour sample are separate conventions.
* [NSEQ19](../NSEQ19_Contact_Closure_Stacker/NSEQ19_RESULTS_2026-10-16.md) records 250/296 at registered settings, 46 more after relaxing settings. The rigid-model tightening discrepancy remains specific to G2. No change to the original data.
* The benchmark suite printed 29 construction checks across multiple domains. I45–I50 test slots and capacity. No output row defines nuclear grammar as closure ±1. No evidence established authorship of a repeated declaration. The search covers tracked text at the base revision. No exhaustive history or independent replay of every historical investigation is claimed.
