"""Display helpers that work in every Quarto output format."""

from __future__ import annotations

import pandas as pd
from IPython.display import Markdown

# Pandoc derives relative column widths from the length of the dashes in the
# separator row of a pipe table (when a row is wider than the page). Cap the
# length so one very long column cannot squeeze the others.
_MAX_DASHES = 40
_MIN_DASHES = 4


def _cell(value) -> str:
    if value is None or (not isinstance(value, (list, tuple)) and pd.isna(value)):
        return ""
    return str(value).replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()


def table(df: pd.DataFrame) -> Markdown:
    """Render a DataFrame as a Markdown pipe table (safe for HTML, Typst, DOCX and EPUB).

    Built without optional dependencies so it never falls back to raw HTML,
    which Typst and DOCX cannot render as a table. The separator row carries
    relative column widths so long text columns wrap sensibly.

    Give the cell a ``label: tbl-...`` and ``tbl-cap`` option to caption and
    cross-reference the table.
    """
    headers = [_cell(c) for c in df.columns]
    rows = [[_cell(v) for v in row] for row in df.itertuples(index=False, name=None)]

    widths = []
    for i, head in enumerate(headers):
        longest = max([len(head)] + [len(r[i]) for r in rows])
        widths.append(max(_MIN_DASHES, min(longest, _MAX_DASHES)))

    lines = [
        "| " + " | ".join(headers) + " |",
        "|" + "|".join("-" * (w + 2) for w in widths) + "|",
    ]
    lines += ["| " + " | ".join(r) + " |" for r in rows]
    return Markdown("\n".join(lines))


def _num(value: float) -> str:
    return "" if pd.isna(value) else f"{value:g}"


def _year(value) -> str:
    return "" if pd.isna(value) else str(int(value))


def works_table(df: pd.DataFrame) -> pd.DataFrame:
    """Compact presentation of a ``cps.works()`` result."""
    return pd.DataFrame(
        {
            "ID": df["qid"],
            "Title": df["label"],
            "Year": [_year(y) for y in df["year"]],
            "Materials": df["materials"].where(df["materials"] != "", df["materialsStated"]),
            "Size (cm)": [
                " × ".join(x for x in (_num(h), _num(w), _num(d)) if x)
                for h, w, d in zip(df["height"], df["width"], df["depth"])
            ],
        }
    )
