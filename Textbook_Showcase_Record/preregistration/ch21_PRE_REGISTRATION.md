# Chapter 21 Showcase instrument: registered criteria

Registered 18 November 2026 before the Showcase companion was modified or run. Object: degree-capped unlike-contact capacity, module internal-edge fit, frozen sphere geometry, and engine capacity domain. Criteria follow the source registration; source registration and run remain under `Textbook/validation/`.

| id | check | acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | Hand-checkable max-flow cases | Exact values |
| V2 | Geometric checker on unlike contact, like contact and overlap pairs | Exact classifications |
| T1 | Max-flow capacity and read-back graph for all `1 <= Z,N <= 40` | Exact capacity; degree at most 3; no repeated edge |
| T2 | Module internal contacts and capacity fit across the alpha wedge; isotope slack and six named nuclei | Exact integers |
| T3 | Alpha ring, tetrahedron, bent triton, four-neighbour star, twelve-around-one shell | Registered classifications; geometric length tolerance `1e-6` |
| T4 | Engine `contact_capacity` domain and slot constants | Exact domain |

All sphere coordinates and normalized lengths are SYNTHETIC geometric fixtures. The slot cap and unlike-pair rule are construction inputs, not outputs of the geometric checker.

Build line:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch21_three_slot_contact_capacity -Promote
```
