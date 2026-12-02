# Chapter 63 Showcase edition addendum — executed-record manifest

Registered 18 November 2026, before `ch63_executed_record.py` was written or run. The inherited source registration concerns historical failed-model preservation and does not define the reader edition's record contract; this addendum governs the Showcase instrument.

Object: inventory Showcase reader chapters, companion files, promoted outputs, registrations and preserved runs. The run manifest contains one SHA-256 row per captured run. Checks: SHA-256 known-answer for `abc`; nonempty reader and companion inventories; every promoted output contains `ALL CRITERIA MET`; manifest row count equals captured run count. Duplicate digests are reported without a uniqueness requirement because deterministic repeat runs may be byte-identical. Generated CSV is `Textbook_Showcase_Record/SHOWCASE_RUN_MANIFEST.csv`.

Run: `python -I Textbook_Showcase/examples/ch63_executed_record.py`. Run records stay in the Showcase working record.

## Record of edition runs

Run 1 evaluated the manifest criteria but the PowerShell capture used UTF-16 output, so the promoted-output marker search treated the valid Chapter 64 output as a nonmatch. The capture path was changed to UTF-8 before the next execution. Run 2 met all criteria with 63 promoted chapter outputs. The final pass reruns the manifest against 64 promoted outputs and the accumulated run captures.
