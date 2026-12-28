# Fission-fragment Z per mass number: Wahl evaluated tables

| | |
|---|---|
| Source | A. C. Wahl, *Atomic Data and Nuclear Data Tables* **39**, 1 (1988), as the appendices to IAEA-TECDOC-1168: `http://nds.iaea.org/public/download-endf/zv_VMS_Archive/WAHL/APP-A1.TXT` |
| Retrieved | 2026-10-05 |
| Systems in the source file | U235T, U238F, U238H, Pu239T |
| Quantity | Independent fractional yield FI for each Z at each A, after prompt-neutron emission. Values marked `*` are experimental; unmarked values are Zp-model estimates. |

## Files

| File | Bytes | SHA-256 (first 12) | What it is |
|---|---|---|---|
| `raw/exa_APP-A1_first140k.txt` | 140,091 | `29442dc6f575` | The first 140,000 characters of APP-A1.TXT, as returned by a text-extraction service. It covers U235T in full for A = 60–175. |
| `raw/exa_APP-A1_first60k.txt` | 60,091 | `8b35b3c8916a` | An earlier, shorter extraction of the same file |
| `raw/challenge_pages_not_data/` | — | — | The two Cloudflare challenge pages that direct curl returned. Kept so that they are not mistaken for data. |

**Limitation.** Direct download was blocked, so both extractions come from a third-party text
service, not a byte copy of the IAEA file. They cannot be byte-verified against the original
until a direct copy is stored. Hashes were computed 2026-12-28.

**Not in this source.** U-233(n_th,f) and Cf-252(sf). Cf-252 fractional yields are in
`UKFY2/UKFY2_6` on the same server and have not been fetched.

**Use.** `Investigations/05_Nuclear_Physics/NP42_Nu_A_Closure_Reset/np37_round5.py` parses the U235T
section of the 140k extraction.
