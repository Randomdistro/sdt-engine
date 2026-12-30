# CH10 — assessment (direct execution, 2026-12-30)

**Result.** Electrons on closure orbits under the handed force bind H₂ and give the reaction barrier, but the bond is 21% short and 39% weak, and the one-electron bond fails.
Output `results.txt`; gates registered in commit fa164d2.

| Gate | Model | Measured | Result |
|---|---|---|---|
| V0 H, H₂ reproduction | −0.5; 1.100 a₀, 0.1005 | −0.5; 1.10, 0.100 (published for this model) | PASS |
| P1 H₂ length | 1.100 a₀ | 1.401 a₀ | FAIL (−21.5%) |
| P1 H₂ energy | 2.734 eV | 4.478 eV gate; 4.745 eV well depth | FAIL (−38.9%; −42% against the well) |
| P2 H₂⁺ | unbound by 0.27 eV | bound by 2.79 eV | FAIL |
| P3 H + H₂ barrier | +47.8 kJ/mol; lowest pass on a 0.2 a₀ grid +47.3 | about +40 | PASS |
| P4 He₂ | unbound | unbound to within 1 kJ/mol | PASS |

- **CH01:** this improves on the prototype (43% and 52%) with no 2a₀ or Ry/2 put in. The H₂ part is Bohr's 1913 molecule, not a new result.
- **CH05:** its missing three-centre cost appears without a new term. Pairwise wells gave 0 or −191 kJ/mol; letting three electrons and three protons settle together gives a barrier of the right sign and size.
  H₂ itself is 39% off, so the closeness to 40 may be partly luck. The sign is the firmer result.
- **Where it breaks:** one electron must circle the axis at the same radius for both protons. Far apart it should close around one proton. The closure rule for an electron shared between two centres is the missing law.
- **HCN/HNC not attempted:** the registration requires P1 to pass first.
