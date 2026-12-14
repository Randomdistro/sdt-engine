# Chapter 42 — The Relation Hypergraph

*Volume VI — Sz, Pressure History and Coupled Ratios.* Edition of 18 November 2026. $A$ is the rational exponent matrix of monomial relations; $x_i=\ln(Q_i/Q_{i,0})$; nullity is the dimension of $\ker A$. Executable companion: [`examples/ch42_the_relation_hypergraph.py`](../examples/ch42_the_relation_hypergraph.py). Output: [`validation/ch42_output.txt`](../validation/ch42_output.txt), 20 checks. Input: frozen `EXACT_CONSTRAINTS2.json` from the Spaz atlas.

## 42.1 Exact monomial structure

A monomial relation $\prod_iQ_i^{A_{ji}}=C_j$ becomes $Ax=0$ for matched states and fixed coefficients. When $C_j$ varies, the coefficient state must enter the vector. Exact rational elimination gives rank and null basis without pivot tolerances. If $B$ stores basis rows, admissible log changes satisfy $x=B^Tp$.

The frozen inventory has 107 quantity columns and 63 monomial relations. Exact elimination gives

$$\operatorname{rank}(A)=63,\qquad \dim\ker A=107-63=44. \tag{42.1}$$

The stored $44\times107$ null basis satisfies $AB^T=0$ exactly, has rank 44, and spans the instrument’s independently computed null space. Small-matrix controls reproduce rank 2 for a $3\times3$ dependent matrix, rank 1 for a rational $2\times2$ matrix, and expected nullities for $3\times5$ cases.

Nullity counts free coordinates in this particular inventory. Contributions include unlinked quantities, unit-rescaling directions and response freedom. The number 44 is not a count of physical dimensions and has no relation to the octave count of Chapter 44 from integer coincidence alone.

## 42.2 Hyperedges and independent information

Removing each relation in turn lowers rank from 63 to 62. Every row therefore contributes independent information within this inventory. Exactly five rows contain two nonzero exponents; 58 contain three or more, with a maximum arity of five. The pairwise submatrix has rank five, leaving 58 independent relations outside its span. A graph projection discards most of the inventory’s relation structure; the hypergraph representation preserves each multi-quantity constraint.

A vector $w$ orthogonal to every admissible change, $w^TB=0$, defines an invariant product across the full null space. Such vectors form the row space of $A$, dimension 63. Along a selected route with tangent $a(S)$, the weaker condition $w^Ta(S)=0$ can hold only along that route. Algebraic invariance becomes physical conservation only with a specified reservoir and flux law.

## 42.3 Information gain

Appending a sum of two existing rows leaves rank 63 and adds no independent information. Appending any coordinate row $x_j=0$ raises rank to 64, for every one of the 107 columns. Thus every individual coordinate remains free in the existing inventory. A new integer row with repeating coefficients 1 through 7 also raises rank to 64. In general, a new relation adds rank exactly when the new row lies outside the existing row space.

## 42.4 Input ledger and implementation contract

State: 107 log-quantity coordinates and 63 exact rational constraints. Solver: fraction-based row reduction, null-space construction, rank deletion, pairwise projection and row-augmentation checks. Ledger: rank, nullity, basis discrepancy, row independence, hyperedge arity and rank increments. Validation uses exact small matrices and exact span identities. Domain: the frozen inventory as supplied; physical source provenance and nonlinear operators require separate examination.

| Quantity | Provenance |
|---|---|
| Exponent matrix and stored basis | CONSTRUCTION: frozen atlas inventory |
| Rank, nullity and row independence | COMPUTED: exact rational arithmetic |
| Null basis identity and span | COMPUTED: exact |
| Physical meaning of null directions | PENDING: dimensional and constitutive classification |

## 42.5 The next horizon

- **Z:** classify null directions into units, unlinked quantities and physical response freedom; interpret each of the 44 coordinates.
- **Z:** examine the 28 nonlinear operators and Jacobian rank changes; extend beyond the monomial matrix.
- **Z:** map source provenance for all 63 relations; distinguish algebraic independence from physical independence.
- **A:** add independently sourced measurements and recompute rank; measure actual information gained.

## 42.6 Implementation and verification

Build: `python -I Textbook_Showcase\examples\ch42_the_relation_hypergraph.py`. The Showcase execution met 20/20 checks using exact rational arithmetic.
## 42.7 Exercises with answers

1. **What are rank and nullity of $\begin{pmatrix}1&1&0\\0&1&1\\1&2&1\end{pmatrix}$?** Rank 2; nullity 1, with null vector $(1,-1,1)$.
2. **Why is the inventory nullity 44?** 107 columns minus rank 63.
3. **What does deleting any single row establish?** Each row is independent of the remaining 62 in this matrix.
4. **How many relation directions lie outside pairwise span?** 58.
5. **When does a new measurement add algebraic information?** When its row increases rank beyond 63.

## 42.8 Results and connections

Exact rank distinguishes independent algebraic constraints from redundant rows; hyperedges preserve multi-quantity structure. Chapter 43 asks which constitutive operator selects a route through the admissible relation manifold.
