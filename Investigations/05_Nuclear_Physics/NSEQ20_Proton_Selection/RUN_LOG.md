# NSEQ20 • Proton selection along an isotone

2026-12-12. Operator hypothesis, reconstructed independently of the unavailable AI Studio record. The tin endpoint and the exchange are known in advance. No blind discovery claim.

Starting from one alpha and nonnegative D and T counts, enumerate all module pairs to Z = 118, N = 236. Cross-check by inversion of Z and N, then compare adjacent ground-state records in the repository NUBASE2020 table. Report chart coverage separately from mathematical coverage. No stability cut. Check N = 50 from the lowest admissible Z through Sn-100. Keep proton addition, D addition, neutron addition and fixed-A conversion separate. Reject any mismatch in integer counts. Controls include alpha, Li-6, Li-7, an invalid proton step from zero T and an intentionally wrong deuteron increment.

A station requires persistent geometry. Check whether the live sequencer supplies a persistent mapping. Test a strict version on N = 50 if possible. Require a single T to become two D, retaining the old two neutrons and proton, preserving all spectator modules and adding exactly one proton. A count match alone cannot pass. Distinguish missing observables from contrary results. No target shell list may select the endpoint in the arithmetic. Test a neighbouring N as a specificity control. No prediction of kinetics, stability or magic numbers from a supplied N.

Before inspecting N=50 graphs, specify an additional strict static test. Preserve every old contact, leave one old p–n bond as an intermodule bridge and add one proton with one bond to an unsaturated triton end. Require degree at most three and connectedness. Count both end choices. Compare edge counts with fresh builds as a necessary condition. No new coordinates inferred. No choice of proton trajectory. Retain alternative contact rearrangements as open.

Follow-up after degree comparison. Two transitions retained matching degree counts. Compare the multiset of neighbour degrees per node type and degree, a necessary condition under arbitrary relabelling. No change to the registered criterion. Replay using both stored graphs and live builds.

Exploratory extension after the graph comparison. Start with the first available N=50 build (Co-77). Freeze every existing centre, choose tritons in module order and ends in node order. Try directions from the 26 nonzero triples in {-1,0,1}^3, lexicographic order, normalized. Require one new unlike contact at 2 Rp, all other distances above 2 Rp by more than 1e-7 fm. Check the entire graph from distances at every step, tolerance 1e-7 fm. Stop at first obstruction. The selection order is a reproducibility convention. A stall cannot exclude other trajectories. No energy or dynamics criterion.

## Execution record

Base 2fbc3648fbfbe2929e08be40c36f10d32d3b23b8. NUBASE2020 repository copy SHA-256 1585a5eea86c5e17e90307c7e6e786d060049c4039e392a261ff6db977df9859. Ground state selected by isomer index zero. Known tin endpoint and operator hypothesis supplied before registration. The first Fe placement exception was captured and the whole range then run with explicit placement error reporting.

Run from the repository root with Node 24 and C++20.

```sh
set -eu
d=Investigations/05_Nuclear_Physics/NSEQ20_Proton_Selection
tmp=$(mktemp -d)
g++ -std=c++20 -IEngine/include "$d/nseq20.cpp" -o "$tmp/n20"
"$tmp/n20" > "$tmp/output.txt"
node "$d/stations.cjs" > "$tmp/graphs.txt"
node "$d/frozen.cjs" > "$tmp/frozen.txt"
node "$d/verify_frozen.cjs"
for name in output graphs frozen
do
    diff -u "$d/$name.txt" "$tmp/$name.txt"
done
g++ -std=c++20 -IEngine/include Benchmarks/nuclear_grammar.cpp -o "$tmp/grammar"
"$tmp/grammar" > "$tmp/grammar.txt"
diff -u Benchmarks/nuclear_grammar_output.txt "$tmp/grammar.txt"
```

Also compiled Benchmarks/nuclear_grammar_heavy.cpp and Benchmarks/B01_B25/benchmarks_suite.cpp. Suite reported 59/62 within tolerance with three B11 planetary J2 entries pending. Replayed NSEQ18 nseq18_natural_1.js in scratch with each input set split by index modulo eight, preserving the original test and collecting 284 distinct rows. Ran o18_enumerate.js against nseq18_variants. Independent scratch adjacency reconstruction from stored parent graphs reproduced 531 candidates and zero neighbourhood matches.
