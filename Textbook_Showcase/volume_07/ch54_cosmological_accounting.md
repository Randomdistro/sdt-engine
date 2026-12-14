# Chapter 54 — Cosmological Accounting

*Volume VII. Edition of 18 November 2026. Companion and output: [`ch54_cosmological_accounting.cpp`](../examples/ch54_cosmological_accounting.cpp), [`ch54_output.txt`](../validation/ch54_output.txt).* A cosmological account must keep boundary scales, progression histories and observable chains explicit.

## 54.1 Stored scales and derived ratios

The engine stores $R_{\rm CMB}=9.527\times10^{26}$ m, so $R_{\rm CMB}/c=100.700$ Gyr. A separate stored age is 48 Gyr, or 0.4767 of that ratio. The two stored times differ by a factor of 2.10. Using the header's approximate $R=\ln(1+z)/\sigma_0$ relation gives $9.612932\times10^{26}$ m at $z=1100$ and $9.599151\times10^{26}$ m at $z=1089$, respectively 0.902% and 0.757% above the stored boundary. The formula is a scale relation with an explicit convention, not a substitute for a progression history.

Dataset accounting in the instrument distinguishes indexed rows, stored inputs and derived quantities. A history model must connect each observable to the same chosen state coordinate and transport law before multiple observables can be combined.

## 54.2 Flux and endpoint conventions

Write flux from a source with unspecified angular structure as

$$F=\frac{L}{4\pi d^2}f_Ef_R, \tag{54.1}$$

where $L$ is emitted power, $d$ the declared geometric distance, $f_E$ the per-event energy factor and $f_R$ the event-rate factor. Under the endpoint-ratio convention, both factors are $(1+z)^{-1}$, so

$$F_a=\frac{L}{4\pi d^2(1+z)^2},\qquad d_L=d(1+z). \tag{54.2}$$

If only the event energy transforms, $f_R=1$, giving $F_b=L/[4\pi d^2(1+z)]$. The magnitude difference follows from $m_1-m_2=-2.5\log_{10}(F_1/F_2)$. At fixed $d$, branch (b) is brighter than branch (a) by $2.5\log_{10}(1+z)$ magnitudes.

A hybrid convention inserts $d_L=d(1+z)$ as the geometric distance and also applies both endpoint factors. The resulting flux scales as $(1+z)^{-4}$ relative to $L/(4\pi d^2)$, one extra factor $(1+z)^{-2}$ beyond equation (54.2). Its magnitude offset is $5\log_{10}(1+z)$: 0.206963 mag at $z=0.1$, 0.880456 at $z=0.5$, 1.505150 at $z=1$, and 2.385606 at $z=2$. The algebra quantifies the effect of mixing conventions without selecting a cosmological history.

The flux comparison has a reparameterization freedom. Let $d'=d/(1+z)$ and place the luminosity distance on the hybrid branch as $d_L'=d'(1+z)=d$. Then its flux equals branch (a) exactly, although the inferred angular size $s/d'$ is larger than $s/d$ by $1+z$. At $z=1$, flux alone admits this redefinition while angular size differs by a factor of two. A joint fit at matched sources can expose a distance redefinition that a single flux observable absorbs.

## 54.3 Angular-size reciprocity

Define the dimensionless comparison

$$\eta=\frac{d_L}{(1+z)^2d_A}. \tag{54.3}$$

Under the endpoint-ratio flux convention, $d_L=d(1+z)$. If the physical size transforms as $d_A=d/(1+z)$, then $\eta=1$. If the size remains $d_A=d$, then $\eta=1/(1+z)$. Their fractional difference relative to the first convention is $z/(1+z)$, equalling 0.0909, 0.3333, 0.5 and 0.6667 at the four registered redshifts. Equation (54.3) is a bookkeeping comparison between declared ruler conventions; measured angular sizes and a distance history would determine which map applies to a data set.

## 54.4 Background scales and compatible durations

The stored boundary $R_{\rm CMB}=9.527\times10^{26}$ m gives a light-travel ratio $R_{\rm CMB}/c=100.700$ Gyr. The separately stored age is 48 Gyr, or 0.4767 of that ratio. The pair records two different stored scales; equality would require an additional relation between the boundary and the elapsed progression.

Applying the header mapping $R=\ln(1+z)/\sigma_0$ with $\sigma_{\rm CMB}=7.285991\times10^{-27}\ {\rm m}^{-1}$ gives $9.612932\times10^{26}$ m at $z=1100$ and $9.599151\times10^{26}$ m at $z=1089$. These are 0.902% and 0.757% above the stored boundary. The explicit mapping is therefore a comparison relation with a redshift convention, not an identity for the stored value.

The stored boundary, the logarithmic redshift conversion, the light-travel ratio, and the age each have distinct provenance. A complete cosmological calculation would supply one progression law and a distance map, then derive flux, angular size, timing and background spectrum from that common history. Shared calibration inputs would enter a covariance matrix before joint parameter inference; the companion's independent scalar conversions do not supply such a joint inference.

## 54.5 Observable sensitivity and distance identifiability

Taking logarithms of branch (a) in equation (54.2) gives

$$\ln F_a=\ln L-\ln(4\pi)-2\ln d-2\ln(1+z). \tag{54.4}$$

For fixed luminosity, the local sensitivities are $\partial\ln F_a/\partial\ln d=-2$ and $\partial\ln F_a/\partial z=-2/(1+z)$. For branch (b), the redshift derivative is $-1/(1+z)$. The hybrid branch applies $-4/(1+z)$ when the geometric distance is held fixed. These derivatives give a direct discrepancy signature for convention choice: a small redshift interval $\Delta z$ changes log flux by the corresponding derivative times $\Delta z$ to first order.

The degeneracy in §54.2 can be written as a symmetry of the flux map. For any positive scale function $h(z)$, transformation $d'=h(z)d$ and $L'=h(z)^2L$ leaves the geometric factor $L/d^2$ invariant. If luminosity is independently calibrated, that freedom is removed. If luminosity is fitted freely for each source, flux alone identifies only the ratio $L/d^2$ after the redshift factors are assigned. A joint angular observation $\theta=s/d_A$ adds a second equation; known physical size $s$ then constrains the angular distance. Without an independently fixed luminosity or size scale, the extra observable adds a second ratio but leaves a rescaling freedom.

This rank statement is useful for planning a joint fit. Let parameter vector $\mathbf p=(\ln L,\ln d,z,\ln s)$ and observables $\mathbf o=(\ln F,\ln\theta)$. Under branch (a), fixed $d_A=d/(1+z)$, and small perturbations,

$$\begin{pmatrix}d\ln F\\d\ln\theta\end{pmatrix}=
\begin{pmatrix}1&-2&-2/(1+z)&0\\0&-1&1/(1+z)&1\end{pmatrix}
\begin{pmatrix}d\ln L\\d\ln d\\dz\\d\ln s\end{pmatrix}. \tag{54.5}$$

Two measured observables constrain at most two independent combinations of the four entries; calibration or population structure must supply the remaining information. If $z$ is independently measured, the first row still contains the luminosity-distance combination, while the angular row contains the size-distance combination. This linearized accounting makes the source of each inference explicit and prevents a convention choice from being mistaken for a new measured constraint.

## 54.6 Input ledger

| Quantity | Provenance | Label |
|---|---|---|
| Stored CMB boundary and age | Engine records | OBSERVED |
| $c$ and SI constants | Measurement chain | MEASURED-INPUT |
| Redshift conversions | Companion | COMPUTED |
| Cross-scale relation | Declared mapping | CONSTRUCTION |

## The next horizon

- Derive the common progression law and distance map (C, Z), then propagate measured covariance across observables.

**Implementation.** The executed instrument met all 42 registered checks. Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch54_cosmological_accounting -Promote`.

**Exercises.** (1) Convert $R_{\rm CMB}$ to a light-travel ratio. (2) Why does an approximate boundary formula not establish an age? A progression law and an observable mapping remain separate inputs.

## Results and connections

Chapter 55 separates source provenance from mathematical correspondence across framework descriptions.
