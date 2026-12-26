"""benchtruthai demo, Streamlit version.

Shows the audit in action on the package's own bundled data.
Pick a benchmark family. The page scores the audited optima
as predictions on that family's public dev split. Then it
shows the revised composite table (core, disputed, and silent
integrality, where the text does not say whether the variables
must be whole numbers) for that family, with the shipped optimum, the
audited optimum, the audit stratum, and the audit trail.
Disputed and silent integrality rows are not confirmed errors.

The score and the table are computed when the page loads,
from the installed benchtruthai 0.1.5 package. Test split optima are withheld in
the shipped data, so the demo uses the dev split only.

Privacy design: the page reads only data that already ships
in the package. The app code itself stores nothing a visitor
does, writes nothing to disk, and adds no analytics or
telemetry of its own. That is not a claim about the platform:
Streamlit (the framework) and the hosting platform may collect
their own usage telemetry and server logs under their own
policies, outside this app code; no claim is made here that
they collect nothing.
"""

import streamlit as st

from demo_core import composite_outside_dev, family_counts_line, family_demo, headline_counts

TITLE = "benchtruthai, audited answers for optimization benchmarks"

INTRO = (
    "benchtruthai audited the published answer keys of three "
    "optimization modeling benchmarks. Of 109 audited instances, "
    "13 are in the revised composite: 5 core confirmed errors, "
    "1 disputed reading, and 7 silent integrality cases (the text "
    "does not say whether the variables must be whole numbers, so "
    "those rows are unresolved and not confirmed errors), with 21 "
    "specification gaps and 1 withdrawn flag reported separately. "
    "Dec 25, 2026 reclassification: six NL4Opt records moved from "
    "core to silent integrality and industryor-11 from held up to "
    "specification gap; the composite is unchanged. "
    "IndustryOR has 0 confirmed errors in this sample. Pick a "
    "benchmark family and see the score swing and the audit trail."
)

NOTE = (
    "A core confirmed error means the published reference answer "
    "did not hold up when solved again under the audit reading of "
    "the problem text. A specification gap means the reference "
    "value follows an intended assumption the text does not state. "
    "A disputed reading is counted only as adjudication dependent. "
    "A silent integrality case is one where the text does not say "
    "whether the variables must be whole numbers; it is unresolved "
    "and not a confirmed error. The full release carries 109 instances."
)

FOOTER = (
    "benchtruthai 0.1.5, dataset v1.0.5. Composite 13 of 109: 5 core confirmed errors, 1 disputed, 7 silent integrality cases not settled and not confirmed errors. 21 specification gaps and 1 withdrawn sit outside the composite. Strict-text count 35 is not a count of confirmed errors. IndustryOR has 0 confirmed errors. Code https://github.com/pchi1606/benchtruthai and install https://pypi.org/project/benchtruthai/."
)

PRIVACY_NOTE = (
    "Privacy: this app code adds no analytics or telemetry, "
    "stores nothing a visitor does, and writes nothing to disk. "
    "Streamlit and the hosting platform may collect their own "
    "usage telemetry and server logs under their own policies; "
    "this page does not claim they collect nothing."
)

MAINTAINER_NOTE = (
    "Dec 2026 maintainer responses, summarised here in our own "
    "words. The original messages and attachments are not "
    "reproduced, and the IndustryOR team is credited as a team, "
    "with no individual named. The IndustryOR team reviewed "
    "the seven flagged instances (the six then counted under "
    "the superseded Dec 10 figure, plus industryor-15, "
    "whose flag was withdrawn) and sent a rebuild report on "
    "those seven. Readings split on some modeling assumptions, "
    "so the exchange is not presented here as confirmation of "
    "the audit values. Dec 24 correction, as reclassified Dec 25: "
    "IndustryOR 0 confirmed errors, 6 specification gaps "
    "(industryor-11 added Dec 25), 1 disputed, industryor-15 "
    "withdrawn, and the fractional headcount note on industryor-3 "
    "is recorded. As recorded in that dated maintainer response "
    "record, the MAMO team confirmed the Diet family design: "
    "the whole unit restriction was left implicit in the text, so "
    "those shipped answers are the intended optima; those records "
    "are specification gaps and are not counted in the composite. "
    "The dated maintainer response record ships inside the "
    "benchtruthai 0.1.5 package as "
    "benchtruthai/datasets/MAINTAINER-RESPONSE-RECORD.md "
    "inside the installed package (src/benchtruthai/datasets/"
    "MAINTAINER-RESPONSE-RECORD.md in the source archive)."
)

FAMILIES = {
    "NL4Opt": "nl4opt",
    "MAMO": "mamo",
    "IndustryOR": "industryor",
}


def main():
    """Render the page and run the audit on load."""
    st.set_page_config(page_title=TITLE)
    st.title(TITLE)
    st.write(INTRO)
    total, flagged = headline_counts()
    st.write(
        f"The bundled release carries {total} instances. "
        f"Of those, {flagged} shipped answers are in the revised composite "
        f"(5 core, 1 disputed, 7 silent integrality), with 21 "
        "specification gaps and 1 withdrawn reported separately. "
        + family_counts_line()
    )
    family_label = st.selectbox("Benchmark family", list(FAMILIES))
    summary, rows = family_demo(FAMILIES[family_label])
    st.text(summary)
    outside = composite_outside_dev(FAMILIES[family_label])
    st.write(
        f"Revised composite instances in the {family_label} dev split "
        f"({len(rows)} instances). The table shows the dev split only, "
        f"so it can hold fewer rows than the family composite count "
        f"above: {len(outside)} composite instance(s) of this family "
        "are in the test split, whose audited optima are withheld. "
        "Disputed and silent integrality rows are not confirmed errors:"
    )
    st.dataframe(rows, width="stretch")
    if not rows:
        if outside:
            named = ", ".join(
                f"{uid} ({stratum})" for uid, stratum in outside
            )
            st.write(
                f"No revised composite instances in the {family_label} "
                f"dev split. Its composite instance(s) outside the dev "
                f"split: {named}. Those are in the test split, whose "
                "audited optima are withheld, so they cannot be shown "
                "in this table."
            )
        else:
            st.write(
                f"No revised composite instances in the {family_label} "
                "dev split, and none in its test split either."
            )
    st.write(NOTE)
    st.write(MAINTAINER_NOTE)
    st.write(PRIVACY_NOTE)
    st.write(FOOTER)


if __name__ == "__main__":
    main()
