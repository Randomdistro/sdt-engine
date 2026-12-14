# Chapter 27 Showcase instrument: registered criteria

Registered 18 November 2026 before the Showcase companion was modified or run. Object: the engine fine-structure scale, its orbital-index comparison ratio, and the relative power-counting scales for fine, hyperfine and finite-size terms. Source registration and runs remain under `Textbook/validation/`.

| id | check | acceptance |
|---|---|---|
| V0 | Shared helper known answers | As printed |
| V1 | $\mathrm{Ry}\alpha^2/16$ comparison-form arithmetic | Relative tolerance `1e-4` |
| T1 | Engine fine scale $\mathrm{Ry}\alpha^2Z^4/n^3$ for registered $Z,n$ | Relative tolerance `1e-14` |
| T2 | Ratio to $l$-dependent comparison form | Equals $l(l+1)$ to `1e-14` |
| T3 | Three correction orders, two large ratios, hyperfine/finite-size ratio and $\beta^2$ values | Exact formula evaluation; scale ratio 114.7 within relative tolerance `1e-3` |

The comparison splitting is a standard formula used only as a comparison value, not as an input. No measured splitting enters the instrument.

Build line:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch27_fine_and_hyperfine_structure -Promote
```
