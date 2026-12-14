# Chapter 42 Showcase pre-registration

Registered 18 November 2026 before the Showcase run. Object: exact rational rank, nullity, stored null-basis validation, relation independence, pairwise projection rank and information gain for the frozen Spaz atlas inventory. Input file: `Projects/sdt-investigations/Investigations/SDT_Spaz_Cross_Domain_Atlas_2026-10-27_2/EXACT_CONSTRAINTS2.json`; inventory shape and stored values are checked as sourced.

| ID | Registered check | Acceptance |
|---|---|---|
| V1 | Exact row-reduction on known matrices | Registered ranks and bases exactly |
| T1 | Atlas matrix rank and nullity | Exact rank 63; nullity 44 |
| T2 | Stored null basis | $AB^T=0$ exactly; basis rank 44; span equality |
| T3 | Single-row independence | Deleting each row lowers rank to 62 |
| T4 | Pairwise projection | Rank 5; 58 independent relations outside pairwise span |
| T5 | Appended information | Existing-row sum leaves rank 63; each coordinate row raises rank to 64; registered integer row raises rank to 64 |

Build line: `bash Textbook_Showcase\tools\sb_py_run.sh ch42_the_relation_hypergraph promote`
