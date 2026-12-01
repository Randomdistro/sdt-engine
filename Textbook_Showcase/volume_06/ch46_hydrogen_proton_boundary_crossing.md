# Chapter 46 — Hydrogen–Proton Boundary Crossing

*Volume VI — Sz, Pressure History and Coupled Ratios.* Edition of 18 November 2026. $\mathrm{Om}_H=\alpha^2a_0$ is the hydrogen c-boundary; $R_{p,\rm lock}=4\hbar/(m_pc)$ is the proton lock radius; $R_p=C_gR_{p,\rm lock}$ is the stored measured proton boundary radius; $\mathcal R=\mathrm{Om}_H/R_p$; and $a_X=d\ln X/dS$. Executable companion: [`examples/ch46_hydrogen_proton_boundary_crossing.cpp`](../examples/ch46_hydrogen_proton_boundary_crossing.cpp). Output: [`validation/ch46_output.txt`](../validation/ch46_output.txt), 23 checks.

## 46.1 Contemporaneous boundary ratio

Using $a_0=\hbar/(m_ec\alpha)$,

$$\mathcal R_{\rm lock}=\frac{\mathrm{Om}_H}{R_{p,\rm lock}}=\frac\alpha4\frac{m_p}{m_e},\qquad \mathcal R=\frac{\mathrm{Om}_H}{R_p}=\frac\alpha{4C_g}\frac{m_p}{m_e}. \tag{46.1}$$

The lock and operational structural radii remain distinct through $C_g$ until an independent comparison identifies the two. Before reading the stored structural radius, computed values are $\mathrm{Om}_H=2.817940320\times10^{-15}$ m, $R_{p,\rm lock}=8.412356402\times10^{-16}$ m and $\mathcal R_{\rm lock}=3.349763355$. The independent expression in (46.1) agrees within $5.2\times10^{-12}$ relative. The stored $R_p=8.4140\times10^{-16}$ m gives $C_g=1.000195$ and $\mathcal R=3.349109$.

## 46.2 Crossing criterion

The log response is

$$d\ln\mathcal R=(a_\alpha+a_{m_p}-a_{m_e}-a_{C_g})dS=r(S)dS. \tag{46.2}$$

A crossing at $S^*$ satisfies

$$\int_0^{S^*}r(S)\,dS=-\ln\mathcal R_0. \tag{46.3}$$

For constant $r=-1$, the lock branch crosses at $S^*=1.2088897030$. For $r(S)=-1-S/2$, exact integration gives $S^*=2(\sqrt{1+\ln\mathcal R_0}-1)=0.9724667891$. The measured-radius and lock-radius branches differ in required log change by $\ln C_g=1.953599\times10^{-4}$.

Fixed-coordinate crossing holds $R_p$ constant; contemporaneous crossing lets both radii respond. Under the same net rate $r=-1$, both reach $S^*=1.2088897030$. Their end states differ: $R_p/R_{p,0}=1$ for fixed-coordinate and 0.298529 for contemporaneous response, a factor 3.349763. The ratio alone fixes the crossing coordinate, while absolute state values depend on each sector’s response.

## 46.3 Rate and progression

For constant net rate, $S^*$ scales inversely with $r$: values at $r=-0.5,-1,-2$ are 2.41777941, 1.20888970 and 0.60444485. A route coordinate does not specify elapsed duration. Duration needs a progression law such as $dS/d\tau=F_S$ and the local tick-rate response.

## 46.4 Input ledger and model contract

State: $\ln\mathrm{Om}_H$ and $\ln R_p$. Evolution: RK4 integration of declared response rates; crossing found by bisection on $\ln\mathcal R$. Ledger: lock/structural ratio, $C_g$, crossing coordinate and absolute end-state radii. Validation: exact constant and linear rates plus the action-seat identity. Domain: local response-coordinate model; no elapsed contact time or physical crossing event is computed.

| Quantity | Provenance |
|---|---|
| $\hbar,c,\alpha,m_e,m_p,a_0$ | MEASURED-INPUT: CODATA 2022 |
| $R_p$ | OBSERVED: stored proton structural radius |
| $R_{p,\rm lock}$ | DERIVED: lock coordination 4 |
| $C_g,\mathcal R$ | COMPUTED |
| Response rates | CONSTRUCTION: SYNTHETIC |

## 46.5 The next horizon

- **A:** measure relative hydrogen/proton sector response along a shared state path; replace the imposed $r(S)$.
- **N:** derive the proton’s own c-boundary from internal rotation geometry; separate proton boundary from hydrogen comparison.
- **Z:** derive the progression law and local duration; convert crossing coordinate to elapsed time.
- **K:** derive the physical contact operator at $\mathcal R=1$; establish the event associated with the ratio crossing.

## 46.6 Implementation and verification

Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch46_hydrogen_proton_boundary_crossing -Promote`. The executed instrument met all 23 registered checks. Response rates and crossing paths print `[SYNTHETIC]`.

## 46.7 Exercises with answers

1. **Derive the first relation in (46.1).** Substitute $a_0=\hbar/(m_ec\alpha)$ and divide by $4\hbar/(m_pc)$.
2. **What log change moves $\mathcal R_{\rm lock}$ to one?** $-\ln3.349763=-1.208890$.
3. **How do fixed and contemporaneous end states differ?** Both cross at the same $S^*$, while $R_p/R_{p,0}$ is 1 and 0.298529, respectively.
4. **What is the crossing for $r(S)=-1-S/2$?** 0.9724667891.
5. **Why does the ratio path give no date?** It specifies $S^*$; a progression law is required for elapsed duration.

## 46.8 Results and connections

The ratio identity separates lock geometry, measured structural radius and response-path dependence. Chapter 47 places the boundary construction alongside historical and clearing anchors.
