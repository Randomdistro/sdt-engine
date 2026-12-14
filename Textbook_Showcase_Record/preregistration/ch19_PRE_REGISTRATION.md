# Chapter 19 Showcase instrument: registered criteria

Registered 18 November 2026 before the Showcase companion was modified or run. Object: free neutron conversion energy-momentum ledger, sensitivity to convention-only open-winding channel mass values, and contact reconstruction as a degree-constrained bipartite graph problem. Criteria and final numeric evaluation method follow the source registration and its final run-of-record method. Source registration and earlier runs remain in `Textbook/validation/`.

| id | check | acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Stored neutron, proton and electron masses converted to MeV | Relative error at most `1e-8` |
| V2 | Max-flow solver versus `min(3Z,3N,ZN)` for `1 <= Z,N <= 12` | Exact integers |
| T1 | Free conversion endpoint and momentum-conserving phase-space sampler | Energy residual at most `1e-12 MeV`; endpoint ordering and sampled endpoint gap as registered; both accepted and rejected cases |
| T2 | Endpoint sensitivity for channel convention values `0.02`, `0.029`, `0.06 eV` | Relative formula error at most `1e-7` of shift; each shift below `1e-7 Q` |
| T3 | Lost, surviving, maximum daughter and re-formed contacts in four registered parent graphs | Exact registered integer tuples |
| T4 | Engine contact-capacity formula versus exact degree-capped bipartite maximum | Exact equality domain and four registered low-degree pairs |

The T1 phase-space draws use a fixed seed and are SYNTHETIC numerical fixtures. The three T2 channel masses are engine convention values, not measured inputs. No lifetime or transition rate is claimed.

Build line:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch19_neutron_and_conversion -Promote
```
