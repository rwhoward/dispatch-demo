"""Section 20: the loop, from writing a ticket to a merged pull request."""

STEPS = ["Write tickets", "Mark ready", "Build", "Check", "Open PR", "Review",
         "Merge"]

DETAIL_SLIDES = [
    (
        "Write and mark ready",
        [
            "/dispatch:write-tickets turns an idea into tickets with a PRD "
            "and an Eval",
            "Every open question is answered before a ticket is finished",
            "New tickets start as dispatch-draft",
            "Only a person moves a ticket to dispatch-ready",
        ],
        "Point out that a ticket carries its own test: the Eval lists the "
        "checks that prove it is done. "
        "Writing tickets is where the open questions get answered, so the "
        "build never has to guess. "
        "Stress that marking a ticket ready is a human decision and no agent "
        "makes it.",
    ),
    (
        "Build and check",
        [
            "The router picks up ready tickets whose blockers are closed",
            "A worker builds each ticket in its own git worktree",
            "A merger updates the branch and opens the PR",
            "A checker re-runs the Eval from a clean checkout",
        ],
        "Walk through the hand-offs: router, worker, merger, then checker. "
        "Each worker has its own worktree, so parallel tickets never step on "
        "each other. "
        "The checker starts from a clean checkout, so a pass does not depend "
        "on anything left behind on the worker's machine.",
    ),
    (
        "Review and land",
        [
            "An agent reviewer reads the PR against the ticket and repo rules",
            "Approve: it merges itself once CI passes",
            "Changes: it goes back to the worker",
            "Escalate: a person merges it or comments",
        ],
        "The reviewer reads the code against the ticket and the rules the "
        "repo has written down. "
        "Explain the three verdicts and where each one sends the pull "
        "request. "
        "Escalation is the second place a person steps in.",
    ),
]

GUARDRAILS = [
    "Every ticket builds in its own worktree and branch",
    "Only a person marks a ticket ready",
    "Pipeline and decision changes always go to a person",
    "Three rounds of fixes, then the ticket stops and asks",
]

FLOW_NOTES = (
    "This is the whole loop on one slide, read left to right. "
    "Agents do the building, checking and reviewing in the middle. "
    "Point at the caption: a person decides what is ready, and anything the "
    "reviewer escalates."
)

GUARDRAILS_NOTES = (
    "These are the limits that keep the loop safe to leave running. "
    "Isolation means one bad ticket cannot break another, and people keep the "
    "decisions that matter. "
    "The fix limit stops a ticket from looping forever and hands it back to "
    "a person."
)


def build(prs, theme):
    _flow_slide(prs, theme)
    for title, bullets, notes in DETAIL_SLIDES:
        _notes(theme.add_content_slide(prs, title, bullets), notes)
    _notes(theme.add_content_slide(prs, "Guardrails", GUARDRAILS),
           GUARDRAILS_NOTES)


def _flow_slide(prs, theme):
    slide = theme.add_flow_slide(
        prs, "The loop", STEPS,
        "A person decides twice: what's ready, and anything escalated.")
    _notes(slide, FLOW_NOTES)


def _notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text
