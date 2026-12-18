"""Section 10: how Dispatch works.

Two slides: a diagram of Dispatch's agents, drawn from native shapes so it
stays editable and themed, and a table of the ticket status markers.
"""

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

DIAGRAM_NOTES = (
    "Start in the middle: the router coordinates everything, picking up "
    "ready tickets from GitHub Issues and handing each step to another agent. "
    "Each worker builds one ticket in its own git worktree, so tickets never "
    "step on each other, and calls a tester for end-to-end checks. "
    "Once the merger opens the pull request and the checker verifies it, the "
    "reviewer decides whether it merges automatically or goes to a person."
)

MARKERS_NOTES = (
    "Every ticket carries exactly one of these markers, and the router moves "
    "it along as the work progresses. "
    "Point out that only a person sets dispatch-ready, which is the human "
    "gate that no agent ever crosses on its own. "
    "A ticket is done when its pull request merges and the ticket closes."
)

MARKERS_HEADER = ("Marker", "Meaning", "Set by")
MARKERS = (
    ("dispatch-draft", "Still being written", "write-tickets"),
    ("dispatch-ready", "Cleared to build", "A person"),
    ("dispatch-building", "A worker has it", "Router"),
    ("dispatch-needs-decision", "Waiting on a person's answer", "Router"),
    ("dispatch-in-review", "PR open, checker passed", "Router"),
    ("dispatch-needs-human", "A person merges or comments", "Router"),
)


def build(prs, theme):
    _diagram_slide(prs, theme)
    _markers_slide(prs, theme)


def _diagram_slide(prs, theme):
    slide = theme.add_blank_slide(prs, "How Dispatch works")

    # Four columns: people and issues, the router, the agents it runs, and
    # what those agents produce.
    width, height = Inches(2.3), Inches(0.75)
    col_a = theme.MARGIN
    col_b = col_a + width + Inches(0.5)
    col_c = col_b + width + Inches(1.2)
    col_d = col_c + width + Inches(0.7)

    # Column C's four rows fill the body; the router sits level with their
    # middle.
    row_gap = Inches(0.6)
    rows = [Inches(1.95) + i * (height + row_gap) for i in range(4)]
    middle = (rows[0] + rows[-1] + height) // 2 - height // 2

    def agent(left, top, text):
        return theme.add_box(slide, left, top, width, height, text)

    def outside(left, top, text):
        return theme.add_box(slide, left, top, width, height, text,
                             fill=theme.BACKGROUND, color=theme.TEXT,
                             outline=theme.MUTED)

    you = outside(col_a, rows[0], "You")
    issues = outside(col_a, middle, "GitHub Issues")
    watchdog = agent(col_b, rows[0], "Watchdog")
    router = theme.add_box(slide, col_b, middle, width, height, "Router",
                           fill=theme.ACCENT)
    worker = agent(col_c, rows[0], "Worker")
    merger = agent(col_c, rows[1], "Merger")
    checker = agent(col_c, rows[2], "Checker")
    reviewer = agent(col_c, rows[3], "Reviewer")
    tester = agent(col_d, rows[0], "Tester")
    pull_request = outside(col_d, rows[1], "Pull request")

    caption_width = Inches(3.0)
    theme.add_text(slide, col_c + (width - caption_width) // 2,
                   rows[0] + height + Inches(0.05), caption_width,
                   Inches(0.4), "one git worktree per ticket",
                   size=theme.SMALL_SIZE, color=theme.MUTED,
                   align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.TOP)

    for start, end in [
        (you, issues),
        (issues, router),
        (watchdog, router),
        (router, worker),
        (router, merger),
        (router, checker),
        (router, reviewer),
        (worker, tester),
        (merger, pull_request),
    ]:
        theme.add_arrow(slide, start, end)

    slide.notes_slide.notes_text_frame.text = DIAGRAM_NOTES


def _markers_slide(prs, theme):
    slide = theme.add_blank_slide(prs, "Status markers")
    # The widest text in each column sets its share of the content width.
    marker_width, set_by_width = Inches(4.0), Inches(2.6)
    meaning_width = theme.CONTENT_WIDTH - marker_width - set_by_width
    theme.add_table(slide, theme.MARGIN, theme.BODY_TOP,
                    [marker_width, meaning_width, set_by_width],
                    MARKERS_HEADER, MARKERS)
    slide.notes_slide.notes_text_frame.text = MARKERS_NOTES
