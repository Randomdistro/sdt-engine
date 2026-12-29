# Chapter 13 edition instrument: registered criteria

Registered 18 November 2026, before the showcase companion was copied or run. Object: implementation arithmetic for the native movement budget, recurrence timing, kinetic-energy forms, directional response, variable parameters, depth response, and endpoint construction.

The edition instrument will use the previously registered Chapter 13 instrument unchanged in its numerical criteria. The source registration is `Textbook/validation/ch13_PRE_REGISTRATION.md`; this edition registration selects the positive derivation checks as follows:

| id | check | acceptance |
| --- | --- | --- |
| V0 | Shared helper known answers | As printed |
| T1 | $\chi^2+\beta^2=1$, $\gamma=1/\chi$, energy, momentum and invariant over the registered speed grid | Registered tolerances |
| T2 | Round-trip relay time and longitudinal contraction | Registered tolerances |
| T3 | Stable kinetic-energy form against direct form at moderate speeds, and series remainder at low speed | Registered tolerances |
| T4 | Spherical directional-response magnitudes, headings, and parallel/perpendicular factors | Registered tolerances |
| T5 | Momentum derivative and $d\gamma/d\beta=\beta\gamma^3$ | Registered tolerances |
| T6 | Engine depth identity, clock ratio, far-speed relation and complementary squared loading | Registered tolerances |
| T7 | Variable-$c$ derivative of $\gamma$ | Registered tolerances |
| T8 | Finite-energy endpoint family $E=E_*$ and $pc/E_*=\beta$ | Exact registered values |
| T9 | Worked directional response headings at $\beta=0.6$ and $0.8$ | Registered tolerances |

This registration omits source-comparison clauses and earlier-run history. Every selected criterion is computed by one edition execution. The output is the only source for quoted evaluated values in the showcase chapter.

## Amendment, 2026-12-29: the closure $e^{-z}$

The author replaced the closure $1-z$ by $e^{-z}$ on 2026-12-28 (`laws.hpp:2866–2871`), so the criteria that tested $1-z$ no longer describe the engine. T6 compares the engine with $e^{-z}$ and $e^{-2z}$, and the loading is $1-e^{-2z}$; tolerances unchanged. Every other criterion is unchanged. The expected values are algebra of the new closure, fixed before the run was read as a result. Run 6 (`ch13_run6_output.txt`), compiled with GCC, met every criterion and is the run of record; the earlier runs are kept.
