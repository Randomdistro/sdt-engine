# Chapter 47 — Clearing and Historical Anchors

*Volume VI. Edition of 18 November 2026. Companion and output: [`ch47_clearing_and_historical_anchors.cpp`](../examples/ch47_clearing_and_historical_anchors.cpp), [`ch47_output.txt`](../validation/ch47_output.txt).* The chapter separates wavelength, epoch and loading coordinates while preserving each input chain.

## 47.1 Thermal and epoch coordinates

For a Wien peak, $T=b/\lambda$, where $b=2.897771955\times10^{-3}\ \mathrm{m\,K}$ is computed from the Planck spectrum. Thus 760, 780 and 975 nm correspond to 3812.8578, 3715.0923 and 2972.0738 K. The FIRAS anchor $T_0=2.7255$ K and engine release ratio 1090 give 2970.795 K. Historical ratio 1090.8 gives 2972.9754 K. These are distinct coordinates: wavelength landmarks, a stored release ratio and historical values retain separate provenance.

For spectral assignment of a photon, $\lambda=hc/E$ and $T_{\rm eq}=b/\lambda$. At 1 MeV, $\lambda=1.239842\times10^{-12}$ m and $T_{\rm eq}=2.337211\times10^9$ K. The map $T_0/T_{\rm eq}$ is positive at every finite energy; the assignment supplies a spectral coordinate.

The conversion chain can be written as a single map. Let $x_W$ denote the positive solution used for the wavelength maximum of the Planck spectrum. The engine evaluates

$$b=\frac{hc}{k_B x_W},\qquad T_\lambda=\frac{b}{\lambda},\qquad \lambda_E=\frac{hc}{E},\qquad T_E=\frac{bE}{hc}. \tag{47.1}$$

The last equality follows by substitution, so the equivalent temperature assigned to a photon is linear in photon energy. This linearity is a property of the coordinate conversion. A photon energy does not specify a population, a spectral width, an angular distribution or a thermal state. Those quantities require independent state data.

For any two positive wavelengths, the ratio and its logarithmic coordinate are

$$\frac{T_{\lambda_2}}{T_{\lambda_1}}=\frac{\lambda_1}{\lambda_2},\qquad \log_2\!\left(\frac{T_{\lambda_2}}{T_{\lambda_1}}\right)=-\log_2\!\left(\frac{\lambda_2}{\lambda_1}\right). \tag{47.2}$$

The reciprocal relation makes octave differences independent of the numerical value of $b$. A common multiplicative change in $b$ shifts all inferred temperatures by the same factor and leaves every temperature ratio unchanged. By contrast, changing one wavelength landmark alters the ratios involving that landmark. The distinction provides a direct way to separate a shared calibration shift from a changed operational edge.

The inverse map is $\lambda=b/T$. Its differential gives

$$\frac{dT}{T}=\frac{db}{b}-\frac{d\lambda}{\lambda}. \tag{47.3}$$

For independent small uncertainties in $b$ and $\lambda$, first-order propagation therefore gives $u_T^2/T^2=u_b^2/b^2+u_\lambda^2/\lambda^2$. A shared $b$ uncertainty is correlated across every wavelength-derived temperature; treating the resulting temperatures as independent would overcount information in a joint fit. No uncertainty widths are assigned in the present instrument, so equation (47.3) specifies the propagation route without adding an unmeasured precision claim.

## 47.2 Length and thermal ratios

The stored $R_{\rm CMB}$ and $\ell_P$ give $\log_2(R_{\rm CMB}/\ell_P)=205.1970$. The CMB Wien peak to 760 nm gives 10.4501 thermal octaves. A formal quotient $b/R_{\rm CMB}=3.0416\times10^{-30}$ K follows dimensionally, while temperature interpretation belongs to a spectral peak relation.

The two logarithmic counts have the same mathematical form but different operands. For lengths $L_1,L_2$, the geometric coordinate $q_L=\log_2(L_1/L_2)$ counts binary scale ratios. For temperatures $T_1,T_2$, $q_T=\log_2(T_1/T_2)$ counts thermal ratios. The CMB wavelength peak is $\lambda_0=b/T_0$, so

$$q_T=\log_2\!\left(\frac{T_{760}}{T_0}\right)=\log_2\!\left(\frac{\lambda_0}{760\ {\rm nm}}\right). \tag{47.4}$$

The second equality uses equation (47.2). The 205.1970 length count and 10.4501 thermal count thus encode different chains, despite sharing the logarithm base and the word “octave”. A dimensional quotient such as $b/R_{\rm CMB}$ has units of kelvin, but dimensions alone do not confer the spectral-peak condition needed to read the quotient as a temperature. Equation (47.4) supplies that condition through a wavelength belonging to a spectrum.

The stored boundary also defines a length count $N=R_{\rm CMB}/\ell_P$. Taking a base-two logarithm gives $\log_2 N$. This is an algebraic representation of the stored ratio; it does not produce a distance progression law. A progression law would require a map from an epoch label to a distance, along with the transport history connecting the labels. Chapter 48 formulates the state-progression side of that problem.

For a general landmark table, each row can be represented by the tuple $(\lambda,T,\eta,p)$, where $\eta$ is its operational category and $p$ records provenance. The map $T=b/\lambda$ fills the temperature coordinate only when the row is a wavelength landmark. A release ratio instead uses $T=T_0(1+z)$; a loading landmark uses its calibration relation. Keeping the map attached to the row prevents an accidental substitution of one operational definition for another.

| Coordinate family | Map | Information retained |
|---|---|---|
| Wavelength landmark | $T=b/\lambda$ | Spectral peak equivalent |
| Release ratio | $T=T_0(1+z)$ | Chosen epoch ratio and temperature anchor |
| Photon energy | $T_E=bE/(hc)$ | Single-photon spectral equivalent |
| Length ratio | $q_L=\log_2(L_1/L_2)$ | Geometric scale separation |
| Thermal ratio | $q_T=\log_2(T_1/T_2)$ | Temperature scale separation |

The table is a coordinate dictionary, not a unification of mechanisms. A conversion between columns is valid only through the stated map and its inputs. In particular, a photon-equivalent temperature and a bath temperature may share units while representing distinct physical data.

### 47.2.1 Landmark separation as a resolution test

The seven recorded temperature landmarks span 1844.15 K to 3812.8578 K. Their smallest pairwise relative separation is $3.033\times10^{-4}$, between the 975 nm edge and the historical 1090.8 release; the largest-to-smallest ratio is 2.0675. These are separation measures for the registered values, not confidence intervals. A measurement program can use the same pairwise statistic after assigning uncertainty bands: each row then carries both a coordinate and a resolution interval, and two rows are resolved only when the intervals do not overlap under the adopted criterion.

The loading pair offers an internal proportionality check. The values 3073.58 K at loading 0.6 and 1844.15 K at loading 1 produce a ratio of 0.6000007, consistent with inverse-loading proportionality at the precision of the quoted landmarks. This check tests the pairwise arithmetic and rounded values. It does not independently derive the calibration curve between the two points. A continuous loading law needs either additional calibration anchors or a mechanism that fixes the functional dependence.

## 47.3 Spectral assignment and epoch progression

Equation (47.1) gives $T_E\propto E$. An epoch rule that uses the ratio $T_0/T_E$ therefore becomes a power law in the photon-energy coordinate. A convenient family is

$$\frac{c_{\rm epoch}}{c_0}=\left(\frac{T_0}{T_E}\right)^p,\qquad p>0. \tag{47.5}$$

For every finite positive $E$, equation (47.1) gives finite positive $T_E$, so each member of this family is positive. Its logarithmic slope is

$$\frac{d\ln(c_{\rm epoch}/c_0)}{d\ln E}=-p. \tag{47.6}$$

The slope, rather than positivity alone, distinguishes exponent choices. The executed instrument evaluates $T_0/T_E=1.166134\times10^{-9}$ at 1 MeV and its square as $1.359868\times10^{-18}$. Both forms remain positive across the tested energy range. The monotonicity and positivity checks establish those mathematical properties; neither property selects $p$.

At fixed $T_0$, changing the exponent from $p_1$ to $p_2$ changes the ratio by

$$\frac{r_{p_2}}{r_{p_1}}=\left(\frac{T_0}{T_E}\right)^{p_2-p_1}. \tag{47.7}$$

When $T_E\gg T_0$, even a unit change in exponent produces a large change in the assigned progression ratio. A coefficient fit over a narrow energy interval can therefore absorb an exponent difference if normalization is also allowed to vary. A discriminating derivation or data set should span enough energy range to identify the slope in equation (47.6), while keeping the temperature-equivalent construction separate from independently measured epoch variables.

The limit follows directly: for $p>0$, $c_{\rm epoch}/c_0\to0$ as $E\to\infty$, while the ratio stays positive for every finite $E$. This is a limit of the selected coordinate law. A finite-energy table cannot demonstrate attainment of the zero limit, and the photon-equivalent coordinate by itself does not define an elapsed chronology. A chronology also requires a progression variable and a rule linking progression increments to oscillator counts.

The useful separation is therefore threefold: equation (47.1) maps spectral energy to a peak-equivalent temperature; equation (47.5) assigns an epoch ratio to that temperature; a chronology model must then relate that ratio to accumulated progression. Each step has a different input chain. Collapsing the three into one conversion would hide which assumptions determine a prediction.

### 47.3.1 What an exponent measurement would require

If an independent observable supplies ratios $r_i=c_i/c_0$ at associated energy coordinates $E_i$, equation (47.5) predicts

$$\ln r_i=p\ln(T_0/T_{E_i}). \tag{47.8}$$

With a fixed normalization and exact coordinate map, a through-origin regression in logarithmic coordinates estimates $p$. If the normalization is also free, the fit becomes $\ln r_i=a+p\ln(T_0/T_{E_i})$ and the intercept $a$ must be interpreted as a separate calibration factor. The distinction prevents an adjustable normalization from being silently folded into the exponent.

For two energy anchors, the ideal slope is

$$p=\frac{\ln(r_2/r_1)}{\ln(E_1/E_2)}, \tag{47.9}$$

because $T_E$ is linear in $E$. This ratio removes $T_0$ and $b$ when the same conversion applies to both anchors. The cancellation is useful for diagnosing shared calibration errors, but does not eliminate uncertainty in the measured ratios or in the premise connecting each observable to $c_{\rm epoch}$. Those uncertainties belong in the input ledger of a later instrument.

No epoch-ratio observations are loaded in the Chapter 47 instrument. The section therefore supplies the parameterized identification route and the tested coordinate arithmetic, while a physical exponent remains a derivation target. Chapter 48 develops progression variables and the bookkeeping needed to connect state changes to chronology.

## 47.4 Input ledger

| Quantity | Provenance | Label |
|---|---|---|
| FIRAS temperature and CODATA constants | Measurement chain | MEASURED-INPUT |
| CMB boundary | Stored scale | OBSERVED |
| Planck length | Stored scale | CALIBRATED(1) |
| Wien constant and converted coordinates | Planck relation | DERIVED / COMPUTED |
| Wavelength and loading landmarks | Operational definitions | OBSERVED |

## The next horizon

- Derive the release-coordinate mechanism (Z), epoch exponent (C), and photon ancestry (P).

**Implementation.** The executed instrument met all 26 registered checks. Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch47_clearing_and_historical_anchors -Promote`.

**Exercises.** (1) Find the temperature at 760 nm: $b/760$ nm $=3812.86$ K. (2) Why do the two octave counts differ? Their arguments are a distance ratio and a wavelength ratio. (3) For an epoch law with exponent $p=2$, what is the logarithmic energy slope? Equation (47.6) gives $-2$. (4) Which part of equation (47.2) depends on the Wien constant? Neither side's ratio depends on $b$; $b$ cancels between the two temperatures.

## Results and connections

Chapter 48 adds progression laws to state coordinates and uses the wavelength and epoch anchors defined here.
