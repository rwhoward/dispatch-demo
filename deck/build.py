"""Build dispatch-demo.pptx from the section modules in deck/slides/.

Every file in deck/slides/ named NN_name.py is loaded and its
build(prs, theme) called, in number order and then by name. Other files
there are ignored, so adding a section never changes this file.

Run from the repo root with `python -m deck.build`.
"""

import importlib.util
import re
import sys
import traceback
from pathlib import Path

from pptx import Presentation

# Paths come from this file's location, so the build writes to the repo
# root wherever it's run from.
DECK_DIR = Path(__file__).resolve().parent
SLIDES_DIR = DECK_DIR / "slides"
REPO_ROOT = DECK_DIR.parent
OUTPUT = REPO_ROOT / "dispatch-demo.pptx"

if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from deck import theme  # noqa: E402

SECTION_NAME = re.compile(r"^(\d{2})_[a-z0-9_]+\.py$")


class SectionError(Exception):
    """A section module couldn't be loaded or its build failed."""


def find_sections(slides_dir=SLIDES_DIR):
    """Return the section module paths, in number order and then by name."""
    sections = []
    for path in slides_dir.iterdir():
        match = SECTION_NAME.match(path.name)
        if path.is_file() and match:
            sections.append((int(match.group(1)), path.name, path))
    return [path for _, _, path in sorted(sections)]


def run_section(path, prs):
    """Load one section module and call its build(prs, theme)."""
    name = path.stem
    try:
        spec = importlib.util.spec_from_file_location(
            f"deck.slides.{name}", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    except Exception as exc:
        raise SectionError(f"section {name} failed to load: {exc!r}") from exc

    build = getattr(module, "build", None)
    if not callable(build):
        raise SectionError(f"section {name} has no build(prs, theme) function")

    try:
        build(prs, theme)
    except Exception as exc:
        raise SectionError(f"section {name} raised: {exc!r}") from exc


def build_deck(output=OUTPUT):
    """Build the deck, save it, and return the presentation."""
    prs = Presentation()
    prs.slide_width = theme.SLIDE_WIDTH
    prs.slide_height = theme.SLIDE_HEIGHT
    for path in find_sections():
        run_section(path, prs)
    prs.save(output)
    return prs


def main():
    try:
        prs = build_deck()
    except SectionError as exc:
        if exc.__cause__ is not None:
            traceback.print_exception(exc.__cause__, file=sys.stderr)
        print(f"error: {exc}", file=sys.stderr)
        return 1
    count = len(prs.slides)
    print(f"Wrote {OUTPUT} ({count} slide{'' if count == 1 else 's'})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
