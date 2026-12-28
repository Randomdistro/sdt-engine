# Prompt-neutron multiplicity per fragment, ν̄(A)

Per-fragment prompt-neutron multiplicity for three fissioning systems, from IAEA EXFOR.

| File | Reaction | EXFOR entry / subentry | Data rows | Header | Form |
|---|---|---|---|---|---|
| `Nishio1998_U235_nth_f_nuA.csv` | ²³⁵U(n_th,f) | 22464 / 004 | 66 (A = 76–154, gap near symmetry) | `MASS,DATA,ERR-S` | Author's table |
| `Nishio1998_U233_nth_f_nuA.csv` | ²³³U(n_th,f) | 22660 / 005 | 90 (A = 70–159) | `MASS,DATA,ERR-S` | Author's table |
| `BudtzJorgensen1988_Cf252_sf_nuA.csv` | ²⁵²Cf(sf) | 23175 / 008 | 106 (A = 72.9–179.15) | `MASS,DATA,DATA-ERR` | Curve digitised from Fig. 11 of the paper; carries digitising-error terms and is lower fidelity than the two tables |

The columns are fragment mass number, ν̄ (neutrons per fission), and the 1σ statistical uncertainty
(blank where the source omitted it). Row counts were re-checked 2026-12-28 and match
`../../MANIFEST.md`.

## Provenance

- **Fetched** 2026-10-01 with curl from the EXFOR `X4sGetSubent` plain-text servlet
  (`www-nds.iaea.org/exfor`, `?subID=<subentry>`). The `reqx` and `plus` parameters were left off,
  because they return HTML. EXFOR's split exponents (`.935  E-01`) were normalised by a local
  parser. No value was read from a plot by this repository.
- **Gap.** The raw X4 text was not kept. A re-fetch on 2026-10-05 returned a Cloudflare challenge.
  The values trace to the entry numbers above but cannot be byte-verified against the source
  until a raw copy is stored beside the CSVs.

## References

- K. Nishio, Y. Nakagome, H. Yamamoto, I. Kimura, *Nucl. Phys. A* **632**, 540 (1998),
  doi:10.1016/S0375-9474(98)00008-6.
- K. Nishio, M. Nakashima, I. Kimura, Y. Nakagome, *J. Nucl. Sci. Technol.* **35**, 631 (1998),
  doi:10.1080/18811248.1998.9733919.
- C. Budtz-Jørgensen, H.-H. Knitter, *Nucl. Phys. A* **490**, 307 (1988).

## Why these three

The two uranium systems are neutron-induced and were measured by the same group with the same
method (KURRI, time of flight with coincidence). Cf-252 is spontaneous fission, a different
formation route with no incident particle, so it is the held-out system. All three place their
ν̄(A) minimum near A ≈ 127–130, the N = 82 region (`magic_numbers` in `laws.hpp`). That is a
property of the literature data, independent of any fit.

## Open before use

"Unseated nucleons" has no definition on file that maps a fragment's (Z, N) to a predicted ν̄.
That mapping has to be written and pre-registered before this cache is used to fit or test
anything.
