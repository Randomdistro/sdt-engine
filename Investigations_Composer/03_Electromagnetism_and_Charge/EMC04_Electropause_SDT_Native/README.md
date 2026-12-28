# EMC04, SDT-native electropause (Composer run)

An attempt to derive hydrogen's electropause radius, the effective pressure P_eff and zk² = 1
along a chain that takes neither the Bohr radius nor Coulomb's law as input. The canonical EMC04
is `Investigations/03_Electromagnetism_and_Charge/EMC04_Electropause_Binding_Derivation/`.

| File | Role |
|---|---|
| `ELECTROPAUSE_DERIVATION.md` | The derivation chain |
| `electropause_native.cpp` | The tool. `measured::a_0` is not on its derivation path. |
| `electropause_results.txt` | Stored ledger: a Python replay, made because no compiler was available at the time |

## Compiled on 2026-12-28 (g++, `8b64c99`)

The compiled tool computes the same numbers as the stored replay, but grades them differently:

| Quantity | Value | Stored replay | Compiled tool |
|---|---|---|---|
| r* = ℏ/(m_e v) | 5.291772 × 10⁻¹¹ m (a₀ to 5 × 10⁻¹²) | consistent | consistent |
| P_eff from the force balance | 2.783582 × 10²⁷ Pa | PASS | inconsistent with the engine's `law_III::P_eff` = 5.227252 × 10³¹ Pa: a factor of about 1.9 × 10⁴ |
| Final line | — | PASS | inconsistent, exit status 1 |

The replay compared P_eff with nothing, and the compiled tool compares it with the engine.

z·k_H² = 1 also holds, by construction. Hydrogen's
Om, v²r/c² = 2.817940 × 10⁻¹⁵ m, equals the classical electron radius. The tool calls it
`koppa_H`. α remains an input (hydrogen's koppa rung), and the run does not derive it.

The stored ledger is not to be cited. Before any further use, establish why the balance route's P_eff
differs from the engine's by four orders of magnitude.
