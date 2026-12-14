# Chapter 15 edition instrument: registered criteria

Registered 18 November 2026 before the showcase companion was copied or edited. Object: the finite-region content and momentum ledgers of the Chapter 14 two-stream model; the weighted body invariants of the engine's pair kernel; the integration order on an eccentric orbit; the equal-source triangular configuration; finite-body contact-state preservation; and the momentum flux of a dipole emitter.

The full original criteria are in `Textbook/validation/ch15_PRE_REGISTRATION.md`. The edition selects the positive closure and known-answer criteria listed below. Every generic chain, body, and emitter parameter is SYNTHETIC and is printed with that tag.

| id | check | acceptance |
| --- | --- | --- |
| V0 | Shared helper known answers | As printed |
| V1 | RK4 circular-pair return after one period | Maximum relative position error $10^{-6}$ |
| T1 | Regional content flux balance and momentum balance including reversing-agent recoil | $10^{-14}$ absolute residual |
| T2 | Engine weighted linear/angular momentum; eccentric-orbit energy order for Verlet and RK4 | Registered tolerances and order ranges |
| T3 | Equal-source equilateral configuration preserves side lengths and weighted momentum | $10^{-8}$, $10^{-12}$ |
| T4 | Contact status and exact pre-step state preservation; last accepted separation exceeds contact radius | Exact state/status checks |
| T5 | Dipole emitter momentum flux equals $\varepsilon\mathcal L/(3c)$ for four declared patterns | $10^{-13}$ absolute |

One execution evaluates each criterion with fixed tolerances. Circular-orbit energy order is informational; the registered energy order is measured on the eccentric orbit.
