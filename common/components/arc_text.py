from manim import *


def arc_text(
    text: str,
    radius: float,
    angle: float = PI / 2,
    font_size: float = 24,
    color=WHITE,
    buff: float = 0.02,
):
    chars = VGroup(*[
        Text(c, font_size=font_size, color=color)
        for c in reversed(text)
    ])

    arc = Arc(radius=radius, angle=angle)

    chars.arrange(LEFT, buff=buff)
    chars.move_to(arc)

    for i, ch in enumerate(chars):
        alpha = i / max(1, len(chars) - 1)

        point = arc.point_from_proportion(alpha)

        delta = 1e-3
        p1 = arc.point_from_proportion(max(0, alpha - delta))
        p2 = arc.point_from_proportion(min(1, alpha + delta))
        tangent = p2 - p1

        ch.move_to(point)
        ch.rotate(angle_of_vector(tangent) - PI / 2)

        # keep letters upright
        if ch.get_center()[1] > arc.get_center()[1]:
            ch.rotate(PI)

    return chars