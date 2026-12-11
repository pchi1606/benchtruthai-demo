"""benchtruthai demo, Streamlit version.

Shows the audit in action on the package's own bundled data.
Pick a benchmark family. The page scores the audited optima
as predictions on that family's public dev split. Then it
shows the corrected answers table: every instance whose
shipped answer the audit found materially wrong, with the
shipped optimum, the audited optimum, and the audit trail.

The score and the table come from the shipped benchtruthai
0.1.4 package, run live. Test split optima are withheld in
the shipped data, so the demo uses the dev split only.

Privacy design: the page reads only data that already ships
in the package. Nothing a visitor does is stored, written
to disk, or logged. No analytics.
"""

import streamlit as st

from demo_core import family_demo, headline_counts

TITLE = "benchtruthai, corrected answers for optimization benchmarks"

INTRO = (
    "benchtruthai audited the published answer keys of three "
    "optimization modeling benchmarks and found wrong keys in "
    "each one. This page runs the audit on the package's own "
    "bundled data. Pick a benchmark family and see the score "
    "swing. The audited optima score low against the shipped "
    "keys. They score 100% against the audited keys by "
    "construction, because they are the audited answers. The "
    "gap is the point: the shipped keys are the ones that are "
    "wrong."
)

NOTE = (
    "A wrong key means the benchmark's own published reference "
    "answer is materially wrong under the audit's reading of "
    "the problem text. A model scored against that key can "
    "be marked wrong for giving the right answer. The table "
    "shows only the instances the audit found wrong. The full "
    "release carries 109 instances."
)

FOOTER = (
    "benchtruthai 0.1.4. Code: "
    "https://github.com/pchi1606/benchtruthai. "
    "Install: https://pypi.org/project/benchtruthai/. "
    "Also live on Hugging Face Spaces: "
    "https://huggingface.co/spaces/prabhuranga/benchtruthai"
)

MAINTAINER_NOTE = (
    "Dec 2026 maintainer responses. The IndustryOR team rebuilt "
    "the flagged instances and confirmed the corrected values. "
    "The flag on industryor-15 is withdrawn, and the fractional "
    "headcount note on industryor-3 is recorded. The MAMO team "
    "published errata and confirmed the Diet family design: the "
    "whole unit restriction was left implicit in the text, so "
    "those shipped answers are the intended optima and are not "
    "counted as wrong. The dated maintainer response record "
    "ships inside the benchtruthai 0.1.4 package."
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
    total, wrong = headline_counts()
    st.write(
        f"The bundled release carries {total} instances. "
        f"The audit found {wrong} shipped answers wrong: "
        "NL4Opt 11 of 40, MAMO 1 of 35, IndustryOR 6 of 34."
    )
    family_label = st.selectbox("Benchmark family", list(FAMILIES))
    summary, rows = family_demo(FAMILIES[family_label])
    st.text(summary)
    st.write(
        f"Corrected answers in the {family_label} dev split "
        f"({len(rows)} instances):"
    )
    st.dataframe(rows, width="stretch")
    st.write(NOTE)
    st.write(MAINTAINER_NOTE)
    st.write(FOOTER)


if __name__ == "__main__":
    main()
