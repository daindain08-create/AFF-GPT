# AFF_GPT R3 — English technical report / derivative evidence package

Author: dinastand, Independent Researcher, IHATOV RESEARCH LAB, Japan.
Version: R3, manuscript dated 9 December 2026.
DOI: https://doi.org/10.5281/zenodo.25013919 (reserved during deposit preparation; registered upon publication).

This package contains the R3 technical report, revised after five AI-assisted critical reviews of R2. It is not a journal-peer-reviewed report. Public distribution is designated CC BY 4.0 for the author-controlled report, derivative evidence and associated documentation, and MIT for the original verifier; see LICENSE.txt and LICENSE-MIT.txt. The foundation phase remains limited-closed. This package does not authorize any live operation.

## Contents and verification

- `Technical_Report_R3_EN.pdf`: English report.
- `Technical_Report_R3_EN.md`: editable report source (UTF-8, with HTML diagram markup).
- `Offline_Audit.py`: Python 3.9+ standard-library verifier. It reads the included evidence and writes no files. No credentials or network access are required.
- `Audit_Result.txt`: output from a successful local run.
- `evidence/`: five derived data files and their SHA-256 manifest. See the report's Appendix B for the transformation and scope.
- `LICENSE.txt` and `LICENSE-MIT.txt`: license scope and full MIT notice.
- `PACKAGE_SHA256SUMS.txt`: distribution manifest (all other packaged files).

Extract the ZIP and execute `python Offline_Audit.py` from the extracted package. Success prints `PUBLIC_DATA_SHA256=5/5 PASS`, the exact 195-byte public answer result, and selected record-linkage and interval checks. An inconsistency produces a nonzero exit code. The manifest covers only the five derivative data files; it is not a digital signature. The distribution-level manifest, `PACKAGE_SHA256SUMS.txt`, covers the other packaged files but not itself.

## What the verifier does not establish

The five data files are transformed synthetic content and selected normalized record excerpts, produced after the trials. They are not raw provider logs or a complete redacted copy of all eleven private artifacts. The aliases are not real provider IDs. The historical private audit (11/11, archive manifest 14/14, original answer 288 bytes) is a separate result. The new public checks cannot authenticate the historical observations, recover missing provider records, establish authorization enforcement, prove exactly-once execution or cancellation, or reproduce the live cloud workflow. Original private files and access identifiers are withheld.

## Authorship and AI assistance

The author is dinastand. AI tools supported implementation, observations, verification, literature discovery, critical review, writing and translation, as disclosed in Section 9.3. The author is responsible for the research and materials. Historical service and exact model identifiers are not consistently available in the retained records. The verifier and evidence are retained byte-for-byte from R2, including the verifier’s original version comment. This is an archival technical report, not a live deployment or journal peer review.
