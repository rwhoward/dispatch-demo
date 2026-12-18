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
# One step below BODY_SIZE, for text inside the boxes of a flow.
FLOW_STEP_SIZE = Pt(18)

# Layout.
MARGIN = Inches(0.75)
CONTENT_WIDTH = SLIDE_WIDTH - 2 * MARGIN
ACCENT_BAR_HEIGHT = Inches(0.08)
# Where the body of a titled slide starts, below its title and accent rule.
BODY_TOP = Inches(1.8)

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


def add_blank_slide(prs, title):
    """Add a slide with a title and accent rule, and an empty body to draw in.

    The body starts at BODY_TOP and ends MARGIN above the bottom edge.
    """
    slide = new_slide(prs)
    set_title(slide, MARGIN, Inches(0.5), CONTENT_WIDTH, Inches(0.9), title)
    add_bar(slide, MARGIN, Inches(1.5), Inches(1.0))
    return slide


def add_content_slide(prs, title, bullets):
    """Add a slide with a title and a list of bullet points."""
    slide = add_blank_slide(prs, title)

    top = BODY_TOP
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


def add_flow_slide(prs, title, steps, caption=None):
    """Add a titled slide with a left-to-right flow of steps and a caption.

    Returns the slide.
    """
    slide = add_blank_slide(prs, title)
    top = BODY_TOP + Inches(0.8)
    height = Inches(1.3)
    add_flow(slide, steps, top, height)
    if caption:
        add_text(slide, MARGIN, top + height + Inches(0.6), CONTENT_WIDTH,
                 Inches(0.6), caption, color=ACCENT)
    return slide


def add_flow(slide, steps, top, height=Inches(1.2), gap=Inches(0.4)):
    """Draw steps left to right as boxes joined by arrows, across the margins.

    Each box holds one step's text, centred. A right-arrow shape sits in each
    gap, pointing at the next step. Returns the step boxes, in order.
    """
    count = len(steps)
    box_width = int((CONTENT_WIDTH - gap * (count - 1)) / count)
    arrow_width = int(gap * 0.6)
    arrow_height = int(height * 0.3)

    boxes = []
    for i, step in enumerate(steps):
        left = MARGIN + i * (box_width + gap)
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top,
                                     box_width, height)
        _plain_fill(box, PRIMARY)
        _fill(box, step, size=FLOW_STEP_SIZE, color=BACKGROUND,
              font=TITLE_FONT, bold=True, align=PP_ALIGN.CENTER,
              anchor=MSO_ANCHOR.MIDDLE)
        box.text_frame.margin_left = box.text_frame.margin_right = Inches(0.05)
        boxes.append(box)

        if i < count - 1:
            arrow_left = left + box_width + int((gap - arrow_width) / 2)
            arrow_top = top + int((height - arrow_height) / 2)
            arrow = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, arrow_left,
                                           arrow_top, arrow_width,
                                           arrow_height)
            _plain_fill(arrow, MUTED)
    return boxes


def _plain_fill(shape, color):
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    shape.shadow.inherit = False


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
