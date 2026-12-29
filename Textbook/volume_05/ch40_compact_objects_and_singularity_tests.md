# Chapter 40 — Compact Objects and Singularity Tests

*Volume V — Bodies, Fields and Propagation.*
Draft of 10 November 2026. Notation: $\mathrm{Om}$ is the source length of the object; $z=\mathrm{Om}/r$ a defined geometric ratio (author's ruling of 2026-11-03); $c_{\rm far}=c\,e^{-2z}$ the engine's far-frame relay speed and $C=e^{-z}$ the tick-rate ratio of the same closure (`depth_closure`). Executable companion: `Textbook/examples/ch40_compact_objects_and_singularity_tests.cpp`; pre-registration and captured output in `Textbook/validation/`. The chapter establishes the structure of the strong-depth branch under stated premises. It does not establish an interior law, a finite stress or a continuation, and no measured compact object is compared.

## 40.1 The exterior branch is not an interior solution

The circular law $v=c\sqrt{\mathrm{Om}/r}$ (`depth_closure::v_bound`) reaches $v=c$ at $r=\mathrm{Om}$, and its extrapolation exceeds $c$ for $r<\mathrm{Om}$. **Executed (T1).** $v/c=1$ at $r=\mathrm{Om}$ and $2$ at $r=\mathrm{Om}/4$ exactly (to round-off), $v/c>1$ at $r/\mathrm{Om}=0.9,0.5,0.1,0.01$, and the engine's function equals $c\sqrt{\mathrm{Om}/r}$ to $2.2\times10^{-16}$. The calculation marks a boundary of the circular branch. Inside it the actual construction may change route topology, cease circular propagation, exchange angular impulse or admit a different interior response. An axial line can have vanishing transverse motion even where a circular extrapolation diverges.

**A conditionally regular interior.** An extended symmetric source whose enclosed source length scales as $\varpi_{\rm enc}(r)=\varpi(r/R)^3$ has the radial acceleration $c^2\varpi r/R^3$: linear in $r$ near and through the centre, finite everywhere. **Executed (T2).** A radial oscillation through the centre with $\omega^2=c^2\varpi/R^3$, started at rest at $r=R$ and integrated over three periods by RK4, has period $2\pi/\omega$ to $1.6\times10^{-12}$ and speed $\omega R$ at the centre to $9\times10^{-15}$; the acceleration at $r=10^{-2}R$ is $10^{-6}$ of the point-source value there. The result is a conditional interior regularity: it depends on the assumed $r^3$ scaling of the enclosed source and is not a derivation of any density profile.

## 40.2 Radial approach

For $c_{\rm far}=c\,e^{-2\mathrm{Om}/r}$ and radial propagation $dr/dt=-c_{\rm far}$, the remote coordinate time from $r_0$ inward to $r$ is

$$ct=\int_r^{r_0}e^{2\mathrm{Om}/r'}\,dr'=\Big[r'e^{2\mathrm{Om}/r'}-2\,\mathrm{Om}\,\mathrm{Ei}(2\,\mathrm{Om}/r')\Big]_{r}^{r_0}, \tag{40.1}$$

with $\mathrm{Ei}$ the exponential integral. It is finite for every $r>0$. The radius $r=\mathrm{Om}$, where the circular branch reaches $c$, is passed at the relay speed $e^{-2}c=0.1353\,c$. **Executed (V1, T3).** The derivative of the bracket equals $e^{2\mathrm{Om}/r}$ to $10^{-7}$. With $c=\mathrm{Om}=1$ and $r_0=1.5$, direct integration agrees with (40.1) to $2\times10^{-14}$:

| $r/\mathrm{Om}$ | coordinate time $ct/\mathrm{Om}$ | local duration $c\tau/\mathrm{Om}$ |
|---|---|---|
| $1$ | $2.5782$ | $1.1301$ |
| $0.5$ | $12.0215$ | $3.2130$ |
| $0.2$ | $579.224$ | $12.456$ |
| $0.1$ | $2.71479\times10^{6}$ | $291.536$ |

For $r\ll\mathrm{Om}$ the time tends to $ct\simeq(r^2/2\mathrm{Om})\,e^{2\mathrm{Om}/r}$ (the ratio is $1.119,\ 1.054,\ 1.021$ at $r/\mathrm{Om}=0.1,0.05,0.02$). The centre of a point source is not reached in finite coordinate time, and no finite radius is a barrier.

**Local duration.** The tick-rate ratio is $C=e^{-\mathrm{Om}/r}$, $0.3679$ at $r=\mathrm{Om}$, and the local duration accumulated along this assumed path is

$$c\tau=\int_r^{r_0}e^{\mathrm{Om}/r'}\,dr'=\Big[r'e^{\mathrm{Om}/r'}-\mathrm{Om}\,\mathrm{Ei}(\mathrm{Om}/r')\Big]_{r}^{r_0}\simeq\frac{r^2}{\mathrm{Om}}\,e^{\mathrm{Om}/r}\quad(r\ll\mathrm{Om}). \tag{40.2}$$

Both durations diverge exponentially in $\mathrm{Om}/r$, the local one with half the exponent, so that $\tau\simeq r\sqrt{2t/(c\,\mathrm{Om})}$ at small $r$. The result holds for a point source under the stated propagation law. A source of radius $R$ has $z\le\mathrm{Om}/R$ at its surface and the interior of Section 40.1 inside it, so it presents no divergence at all. It does not establish bounded local stress, and the clock and path premises must be retained: another body trajectory or relay-event law can give another cycle count.

## 40.3 Torque and continuation

For the circular family the specific angular momentum is $h=c\sqrt{\mathrm{Om}\,r}$, so $h=c\,\mathrm{Om}$ at $r=\mathrm{Om}$. A subsequent zero-angular-momentum axial state requires the transfer of the difference into the source circulation, the medium deformation or an outgoing transport; the total angular-impulse ledger supplies the test. A central orbit cannot lose nonzero angular momentum merely by relabelling the path as axial. **Executed (T4, printed).** The specific angular momentum that a continuation would have to transfer is $c\,\mathrm{Om}=4.4281\times10^{11}$ m$^2$/s for the source length of the Sun and $2.2893\times10^{22}$ m$^2$/s for the Milky Way's baryonic total (`milky_way::koppa_mw_m`). No continuation law, no exchange partner and no transport is supplied, so the ledger is stated and not closed.

## 40.4 The determining closure

A complete treatment needs an interior contact law with finite stress, explicit angular exchange and an admissible continuation or a justified arrest boundary. A finite numerical refusal (the engine's refusal of a step at contact, Chapter 15) or a vanishing coordinate speed alone completes neither proof: the first is a property of an integrator and the second of a coordinate time. The strong-depth fork of Chapter 39 ($c_{\rm far}=c\,e^{-2z}$ against $c(1-2z)$) enters here as well: the active branch has no stopping radius, while the alternative branch stops at $r=2\,\mathrm{Om}$, with a coordinate time that diverges as $2\,\mathrm{Om}\ln[1/(r-2\,\mathrm{Om})]$. The presence or absence of a wall at $2\,\mathrm{Om}$ separates the two.

## 40.5 Input ledger and residuals

| quantity | value | label |
|---|---|---|
| $v=c\sqrt{\mathrm{Om}/r}$, $c_{\rm far}$, $C$ | `depth_closure` | the engine's relations (repaired, GOM22) |
| (40.1), $\tau$, interior oscillation | Sections 40.1–40.2 | DERIVED (exact), checked by integration |
| $\mathrm{Om}_\odot$, $\varpi_{\rm bar}$ | `bridge::koppa_Sun`, `milky_way::koppa_mw_m` | MEASURED-INPUT (stored $R_\odot/k_\odot^2$, $k_\odot=686.3$; Chapter 39 ledger) / the engine's stored total |
| $c\,\mathrm{Om}$ values | Section 40.3 | COMPUTED |

**Residuals.**

* **R40.1 — the interior law.** No interior contact law is supplied; the $r^3$ scaling of the enclosed source in Section 40.1 is an assumption.
* **R40.2 — stress.** Finite stress at the boundary is not shown; only the coordinate time under the stated propagation law is.
* **R40.3 — angular exchange.** The partner and mechanism of the angular-impulse transfer are not specified.
* **R40.4 — premises.** The radial path, the null-speed propagation and the tick-rate ratio $e^{-z}$ are premises; other trajectories or event laws can give other cycle counts.
* **R40.5 — the branch.** The result is stated for the active profile; only the stopping radius of the alternative branch is given.
* **R40.6 — observables.** No observable of a compact object (a shadow, a ringdown, an accretion luminosity) is computed or compared.

## 40.6 Implementation and verification

```
powershell -File Textbook\tools\tb_run.ps1 -Stem ch40_compact_objects_and_singularity_tests
```

Criteria were registered in `Textbook/validation/ch40_PRE_REGISTRATION.md` before the instrument existed; T3 and V1 were re-registered there for the closure $e^{-z}$. Run 4 (`ch40_run4_output.txt`) is the run of record and met every criterion; runs 1 to 3 are kept.

## 40.7 Exercises and answers

**Exercise 1.** Verify (40.1) by differentiation.

*Answer.* $\dfrac{d}{dr}\mathrm{Ei}(2\mathrm{Om}/r)=-e^{2\mathrm{Om}/r}/r$, so $\dfrac{d}{dr}\big[re^{2\mathrm{Om}/r}-2\mathrm{Om}\,\mathrm{Ei}(2\mathrm{Om}/r)\big]=e^{2\mathrm{Om}/r}\big(1-2\mathrm{Om}/r+2\mathrm{Om}/r\big)=e^{2\mathrm{Om}/r}$.

**Exercise 2.** Derive (40.2).

*Answer.* $C\,dt=e^{-\mathrm{Om}/r}\,e^{2\mathrm{Om}/r}\,dr/c=e^{\mathrm{Om}/r}\,dr/c$, which integrates as in Exercise 1 with $2\mathrm{Om}$ replaced by $\mathrm{Om}$.

**Exercise 3.** What is the speed at the centre of the uniform-density interior?

*Answer.* $\omega R=\sqrt{c^2\varpi/R}$: the circular speed at the surface.

**Exercise 4.** By what factor does the coordinate time grow between $r=0.2\,\mathrm{Om}$ and $r=0.1\,\mathrm{Om}$?

*Answer.* By $2.71479\times10^{6}/579.224\approx4700$, while the local duration grows by $291.5/12.46\approx23$.

**Exercise 5.** Compute $c\,\mathrm{Om}$ for $\mathrm{Om}=1477.0$ m.

*Answer.* $2.998\times10^8\times1477.0=4.43\times10^{11}$ m$^2$/s.

**Exercise 6.** Why does a vanishing coordinate speed not prove a finite stress?

*Answer.* The coordinate speed is a property of the chosen time; the stress is a property of the interior contact law, which is not supplied.

## 40.8 Scope

Established: the circular branch reaches $c$ at $r=\mathrm{Om}$ and its extrapolation exceeds $c$ inside; a symmetric extended source with enclosed length $\propto r^3$ is regular through the centre; under $c_{\rm far}=c\,e^{-2\mathrm{Om}/r}$ every radius $r>0$, including $r=\mathrm{Om}$, is reached in finite coordinate time and finite local duration (exact integrals), both diverging only toward the centre of a point source; and the angular-impulse ledger at $r=\mathrm{Om}$ is $c\,\mathrm{Om}$.

Not established: an interior contact law and finite stress (R40.1, R40.2), the angular exchange (R40.3), the premises (R40.4), the alternative branch (R40.5) and any observable of a compact object (R40.6).

*Where it leads.* Volume VI turns to coupled ratios and pressure history: the state coordinate and its relations, thermal recurrence and its octaves, the pressure-origin redshift, the Clearing landmarks and elapsed recurrence (Chapters 41 to 48).
