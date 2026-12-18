"""Colors, fonts, sizes and layout helpers shared by every slide.

Slide modules use these instead of hard-coded colors and sizes.
"""

from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

# Slide size: 16:9.
SLIDE_WIDTH = Emu(12192000)
SLIDE_HEIGHT = Emu(6858000)

# Palette.
BACKGROUND = RGBColor(0x0F, 0x17, 0x2A)
PRIMARY = RGBColor(0x38, 0xBD, 0xF8)
ACCENT = RGBColor(0xF5, 0x9E, 0x0B)
TEXT = RGBColor(0xF1, 0xF5, 0xF9)
MUTED = RGBColor(0x94, 0xA3, 0xB8)

# Fonts.
TITLE_FONT = "Segoe UI Semibold"
BODY_FONT = "Segoe UI"

# Sizes.
TITLE_SLIDE_TITLE_SIZE = Pt(60)
TITLE_SLIDE_SUBTITLE_SIZE = Pt(28)
SMALL_SIZE = Pt(16)
SLIDE_TITLE_SIZE = Pt(36)
BODY_SIZE = Pt(22)

# Layout.
MARGIN = Inches(0.75)
CONTENT_WIDTH = SLIDE_WIDTH - 2 * MARGIN
ACCENT_BAR_HEIGHT = Inches(0.08)

# The default template's "Title Only" layout: one title placeholder, so every
# slide has a real title (slide.shapes.title) for outlines and screen readers.
_TITLE_ONLY_LAYOUT = 5


def new_slide(prs):
    """Add a slide with an empty title placeholder and the theme background."""
    slide = prs.slides.add_slide(prs.slide_layouts[_TITLE_ONLY_LAYOUT])
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = BACKGROUND
    return slide


def set_title(slide, left, top, width, height, text, *,
              size=SLIDE_TITLE_SIZE, anchor=MSO_ANCHOR.BOTTOM):
    """Place the slide's title placeholder and fill it with the title."""
    title = slide.shapes.title
    title.left, title.top, title.width, title.height = left, top, width, height
    _fill(title, text, size=size, color=TEXT, font=TITLE_FONT, bold=True,
          align=PP_ALIGN.LEFT, anchor=anchor)
    return title


def add_text(slide, left, top, width, height, text, *, size=BODY_SIZE,
             color=TEXT, font=BODY_FONT, bold=False, align=PP_ALIGN.LEFT,
             anchor=MSO_ANCHOR.TOP):
    """Add a text box holding one paragraph and return it."""
    box = slide.shapes.add_textbox(left, top, width, height)
    _fill(box, text, size=size, color=color, font=font, bold=bold,
          align=align, anchor=anchor)
    return box


def add_bar(slide, left, top, width, height=ACCENT_BAR_HEIGHT, color=ACCENT):
    """Add a solid rectangle with no outline, used as an accent rule."""
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    bar.fill.solid()
    bar.fill.fore_color.rgb = color
    bar.line.fill.background()
    bar.shadow.inherit = False
    return bar


def add_title_slide(prs, title, subtitle, footer=None):
    """Add a title slide: a large title, a subtitle and an optional small line."""
    slide = new_slide(prs)
    set_title(slide, MARGIN, Inches(2.1), CONTENT_WIDTH, Inches(1.2), title,
              size=TITLE_SLIDE_TITLE_SIZE)
    add_bar(slide, MARGIN, Inches(3.45), Inches(1.5))
    add_text(slide, MARGIN, Inches(3.7), CONTENT_WIDTH, Inches(0.8), subtitle,
             size=TITLE_SLIDE_SUBTITLE_SIZE, color=PRIMARY)
    if footer:
        add_text(slide, MARGIN, SLIDE_HEIGHT - MARGIN - Inches(0.5),
                 CONTENT_WIDTH, Inches(0.5), footer, size=SMALL_SIZE,
                 color=MUTED, anchor=MSO_ANCHOR.BOTTOM)
    return slide


def add_content_slide(prs, title, bullets):
    """Add a slide with a title and a list of bullet points."""
    slide = new_slide(prs)
    set_title(slide, MARGIN, Inches(0.5), CONTENT_WIDTH, Inches(0.9), title)
    add_bar(slide, MARGIN, Inches(1.5), Inches(1.0))

    top = Inches(1.8)
    box = slide.shapes.add_textbox(MARGIN, top, CONTENT_WIDTH,
                                   SLIDE_HEIGHT - top - MARGIN)
    frame = box.text_frame
    frame.word_wrap = True
    frame.margin_left = frame.margin_right = 0
    for i, bullet in enumerate(bullets):
        paragraph = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
        paragraph.space_after = Pt(12)
        _style_run(paragraph.add_run(), f"•  {bullet}", BODY_SIZE, TEXT,
                   BODY_FONT, False)
    return slide


def _fill(shape, text, *, size, color, font, bold, align, anchor):
    frame = shape.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.vertical_anchor = anchor
    frame.margin_left = frame.margin_right = 0
    paragraph = frame.paragraphs[0]
    paragraph.alignment = align
    _style_run(paragraph.add_run(), text, size, color, font, bold)


def _style_run(run, text, size, color, font, bold):
    run.text = text
    run.font.size = size
    run.font.name = font
    run.font.bold = bold
    run.font.color.rgb = color
