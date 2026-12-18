"""Section 00: the title slide."""


def build(prs, theme):
    theme.add_title_slide(
        prs,
        "Dispatch",
        "Tickets in, reviewed pull requests out",
        footer="Built by Dispatch · December 2026",
    )
