"""Check the built deck's content.

Every slide must have a title with text, and every shape on a slide must
lie inside the slide. Each problem prints one line, `slide <n>: <problem>`.
The check exits 1 if it found any, and otherwise prints
`deck OK: <n> slides` and exits 0.

Run with `python -m deck.check [path]`. The path defaults to
dispatch-demo.pptx at the repo root, wherever the command is run from.
"""

import sys
from pathlib import Path

from pptx import Presentation

# The default deck comes from this file's location, so the check finds
# the repo-root deck wherever it's run from.
REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DECK = REPO_ROOT / "dispatch-demo.pptx"


def title_problem(slide):
    """Return the slide's title problem, or None if its title is fine."""
    title = slide.shapes.title
    if title is None:
        return "no title"
    text = title.text_frame.text if title.has_text_frame else ""
    if not text.strip():
        return f"title '{title.name}' is empty"
    return None


def extents(shape):
    """Return the shape's (left, top, right, bottom), or None if unknown.

    A connector drawn right to left or bottom to top can report a negative
    width or height, so each axis is ordered before it's compared. A
    placeholder reports the position it inherits from its layout. A group
    or table is judged by its own frame, not its children or cells.
    """
    left, top, width, height = shape.left, shape.top, shape.width, shape.height
    if None in (left, top, width, height):
        return None
    x0, x1 = sorted((left, left + width))
    y0, y1 = sorted((top, top + height))
    return x0, y0, x1, y1


def bounds_problem(shape, slide_width, slide_height):
    """Return the shape's bounds problem, or None if it's inside the slide."""
    box = extents(shape)
    if box is None:
        return f"shape '{shape.name}' has no position"
    x0, y0, x1, y1 = box
    edges = []
    if x0 < 0:
        edges.append(f"left edge at {x0}")
    if y0 < 0:
        edges.append(f"top edge at {y0}")
    if x1 > slide_width:
        edges.append(f"right edge at {x1} > slide width {slide_width}")
    if y1 > slide_height:
        edges.append(f"bottom edge at {y1} > slide height {slide_height}")
    if not edges:
        return None
    return f"shape '{shape.name}' runs off the slide ({', '.join(edges)})"


def slide_problems(slide, slide_width, slide_height):
    """Return every problem on one slide, title first."""
    problems = []
    problem = title_problem(slide)
    if problem:
        problems.append(problem)
    for shape in slide.shapes:
        problem = bounds_problem(shape, slide_width, slide_height)
        if problem:
            problems.append(problem)
    return problems


def check_deck(path):
    """Check the deck at path, print what's found, and return the exit code."""
    try:
        prs = Presentation(str(path))
    except Exception as exc:
        print(f"error: cannot open {path}: {exc}", file=sys.stderr)
        return 1

    slide_width, slide_height = prs.slide_width, prs.slide_height
    failed = False
    count = 0
    for number, slide in enumerate(prs.slides, start=1):
        count = number
        for problem in slide_problems(slide, slide_width, slide_height):
            print(f"slide {number}: {problem}")
            failed = True

    if failed:
        return 1
    print(f"deck OK: {count} slides")
    return 0


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if len(args) > 1:
        print("usage: python -m deck.check [path]", file=sys.stderr)
        return 2
    path = Path(args[0]) if args else DEFAULT_DECK
    return check_deck(path)


if __name__ == "__main__":
    sys.exit(main())
