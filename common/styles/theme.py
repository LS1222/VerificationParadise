# common/styles/theme.py

from manim import *
from common.styles.colors import *
from common.styles.typography import *

DEFAULT_STROKE_WIDTH = 2
THICK_STROKE_WIDTH   = 4

def make_title(text: str) -> Text:
    return Text(text, font=VP_FONT_PRIMARY, font_size=TITLE_SIZE, color=VP_GOLD, weight="BOLD")

def make_subtitle(text: str) -> Text:
    return Text(text, font=VP_FONT_PRIMARY, font_size=SUBTITLE_SIZE, color=VP_WHITE)

def make_body(text: str) -> Text:
    return Text(text, font=VP_FONT_PRIMARY, font_size=BODY_SIZE, color=VP_WHITE)

def make_code_text(text: str) -> Text:
    return Text(text, font=VP_FONT_MONO, font_size=BODY_SIZE, color=VP_BLUE)

def make_standard_line(start, end, color=VP_WHITE) -> Line:
    return Line(start, end, color=color, stroke_width=DEFAULT_STROKE_WIDTH)

def make_emphasis_circle(radius=1.0, color=VP_GOLD) -> Circle:
    return Circle(radius=radius, color=color, stroke_width=EMPHASIS_STROKE_WIDTH)