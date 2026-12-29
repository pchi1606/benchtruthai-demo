# benchtruthai demo

## What it shows

Run the benchtruthai audit on the package's own bundled data.
Pick a benchmark family and see the score swing between the
shipped ground truth and the audited ground truth, with the
revised composite table (core, disputed, and silent
integrality, where the text does not say whether the variables
must be whole numbers) for that family. Disputed and silent
rows are not confirmed errors.

Demo link: https://benchtruthai-demo.streamlit.app/ Live on benchtruthai 0.1.5, dataset v1.0.5, composite 13 of 109, IndustryOR 0 confirmed errors. Verified live on Dec 26, 2026.

## Links

Package: https://github.com/pchi1606/benchtruthai
Install: https://pypi.org/project/benchtruthai/

## Run it locally

Install the pinned requirements, then start the app:

    pip install -r requirements.txt
    streamlit run streamlit_app.py

## Correction record

Correction Dec 24, 2026, following review by the IndustryOR team, as reclassified Dec 25, 2026: composite 13 of 109 (5 core confirmed errors, 1 disputed industryor-23 counted only as adjudication dependent, and 7 silent integrality cases, where the text does not say whether the variables must be whole numbers, so those rows are unresolved and not confirmed errors), 21 specification gaps, 1 withdrawn.

Family composite counts: NL4Opt 11 of 40 composite (4 core confirmed errors, 0 disputed, 7 silent integrality; 0 specification gaps, 0 withdrawn, 29 held up), MAMO 1 of 35 composite (1 core confirmed error, 0 disputed, 0 silent integrality; 15 specification gaps, 0 withdrawn, 19 held up), IndustryOR 1 of 34 composite, disputed only (0 core confirmed errors, 1 disputed, 0 silent integrality; 6 specification gaps, 1 withdrawn, 26 held up). Dataset cleaned release v1.0.5, package 0.1.5.

Earlier composite figures are superseded by this correction and are not current claims.

Reclassification Dec 25, 2026 (author decision; dataset v1.0.5): six NL4Opt records (nl4opt-prob_3, nl4opt-prob_17, nl4opt-prob_19, nl4opt-prob_24, nl4opt-prob_36, nl4opt-prob_47) move from core confirmed errors to silent integrality unresolved, because their problem texts do not declare an LP and do not state whether the variables must be whole numbers; the former notes claiming the text declared an LP were wrong and are removed. Those rows are unresolved, not confirmed errors.

industryor-11 moves from held up (clean) to specification gap by author decision, pending maintainer confirmation: the text declares a linear programming model maximizing weekly profit and also lists goal targets, and the shipped answer 3867 is a whole unit goal programming value, not the LP optimum (about 4273) and not the whole unit maximum profit, so which reading the shipped answer encodes is not settled by the text alone; the shipped answer stands as the scoring key and it is not a confirmed error. Its audit_stratum value specification_gap_confirmed is the shared stratum name for specification gaps and does not mean the IndustryOR team confirmed this row.

The blind second pass had flagged industryor-11 material_error against the shipped value. Composite is unchanged at 13 of 109 (5 core, 1 disputed, 7 silent integrality); NL4Opt confirmed errors fall from 10 to 4 (11 of 40 composite unchanged); IndustryOR stays 0 confirmed errors with 6 specification gaps, 1 withdrawn, and 26 held up.

Specification gaps total 21, so strict-text sensitivity is 35 (13 composite + 21 specification gaps + 1 withdrawn). No optimum, problem text, split, or commitment changed.

Strict-text sensitivity is 35, defined as 13 composite + 21 specification gaps + 1 withdrawn: every record that flags under the problem text alone, ignoring maintainer intent. It is not a count of confirmed errors.

Demo counts come from the shipped package. The requirements pin is benchtruthai==0.1.5, which is live on PyPI. Demo verified live Dec 26, 2026.
