# Controls

This is a control template, not an operating control. Each row names a NIST control this repo supports and the command that shows it. "Supports" means the repo is evidence toward the control. It does not mean that any system has put the control in place or that the control works there.

<!-- controls:begin sha=a4928ff9 -->
| framework | control | control title | what this repo does | proving command |
|---|---|---|---|---|
| NIST SP 800-53 Rev 5 | SA-11 | Developer Testing and Evaluation | Runs the whole test suite, including hand-worked EOQ and safety-stock cases. | `make test` |
| NIST SP 800-53 Rev 5 | SA-11(7) | Verify Scope of Testing and Evaluation | Plants a wrong formula and exits 0 only if the simulation check catches it. | `make selftest` |
| NIST SP 800-53 Rev 5 | SI-7 | Software, Firmware, and Information Integrity | Checks the README results block equals the generated output. | `python3 -m pytest -q tests/test_readme_drift.py` |
| NIST SSDF (SP 800-218) | PW.8 | Test Executable Code to Identify Vulnerabilities | Tests EOQ and safety-stock formulas against hand-worked textbook cases. | `python3 -m pytest -q tests/test_formulas.py` |
<!-- controls:end -->

The OSCAL file [controls/assessment-results.json](controls/assessment-results.json) also holds the 3 SP 800-53 and AI RMF rows. The receipts-to-oscal tool wrote it in OSCAL 1.1.x from one run of each command. It leaves out the CSF 2.0, SSDF and AI 600-1 rows, because the tool reads only SP 800-53 and AI RMF ids. A script writes this page. To change it, edit the row source and rebuild.
