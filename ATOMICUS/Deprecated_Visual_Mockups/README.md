# Deprecated visual mock-ups: not evidence

`atomicus-stick-v4-CONTAMINATED.html` is an isotope navigator whose default mode places nuclear
modules in electron-shell fill order (`SUBSHELLS`, square-antiprism Aufbau). Electron-shell order
is the input, so any match it shows between nuclear and electronic geometry is that input read
back out. The file cannot support the nuclear–electronic mirror claim, and it is excluded from
every test that produces a metric (Rule 18; NP03).

The navigator's `Equilibrium` toggle uses real packing and is not contaminated. The default path is
illustration only.

**The valid route** is in
[`Investigations/05_Nuclear_Physics/NP03_Nuclear_Electronic_Geometry_Mirror_Falsification/`](../../Investigations/05_Nuclear_Physics/NP03_Nuclear_Electronic_Geometry_Mirror_Falsification/)
(formerly CQ28):

- NP03B generates nuclear geometry blind to the electrons (Tammes/Thomson packing).
- NP03E scores it against the independent electron geometry, with null models and negative
  controls.

**Rule.** Any code path that places nuclear objects in electron-shell order must be named
`contaminated_visual_mockup_only()` and must not feed a metric-producing test.
