from manim import *

class VPScene(Scene):
    def construct(self):
        self.camera.background_color = "#0B0D18"

        GOLD   = "#D4A017"
        PURPLE = "#7A3FE0"
        BLUE   = "#6C7CFF"
        WHITE  = "#F5F5F5"
        LIGHT  = "#D8D8D8"

        # ---------- Title ----------
        title = Text(
            "Three Types of Knowledge",
            font_size=22,
            color=WHITE,
            weight=BOLD
        ).to_edge(UP, buff=0.35)

        # ---------- Circle system ----------
        center = LEFT * 3.2 + DOWN * 0.2

        outer  = Circle(radius=4, color=BLUE, stroke_width=5).move_to(center)
        middle = Circle(radius=2, color=BLUE, stroke_width=5).move_to(center)
        inner  = Circle(radius=1, color=BLUE, stroke_width=5).move_to(center)

        # ---------- Labels inside circles ----------
        inner_label = Text(
            "Known",
            font_size=22,
            color=WHITE,
            weight=BOLD
        ).move_to(center)

        middle_label = Text(
            "Known Unknowns",
            font_size=20,
            color=WHITE,
            line_spacing=0.85
        ).move_to(center + UP * 1.22)

        outer_label = Text(
            "Unknown Unknowns",
            font_size=20,
            color=WHITE,
            line_spacing=0.85
        ).move_to(center + UP * 2.05)

        # ---------- Callout anchors ----------
        inner_anchor = inner.point_at_angle(20 * DEGREES)
        middle_anchor = middle.point_at_angle(8 * DEGREES)
        outer_anchor = outer.point_at_angle(-18 * DEGREES)

        # ---------- Callout targets ----------
        inner_target = RIGHT * 3.0 + UP * 1.55
        middle_target = RIGHT * 4.1 + UP * 0.30
        outer_target = RIGHT * 4.2 + DOWN * 1.75

        arrow1 = Arrow(inner_anchor, inner_target, buff=0.08, color=GOLD, stroke_width=4)
        arrow2 = Arrow(middle_anchor, middle_target, buff=0.08, color=PURPLE, stroke_width=4)
        arrow3 = Arrow(outer_anchor, outer_target, buff=0.08, color=BLUE, stroke_width=4)

        ex1 = Text(
            "Your name\n2 + 2 = 4",
            font_size=22,
            color=LIGHT,
            line_spacing=0.85
        ).next_to(arrow1.get_end(), RIGHT, buff=0.18)

        ex2 = Text(
            "Nuclear codes\n314th digit of pi",
            font_size=22,
            color=LIGHT,
            line_spacing=0.85
        ).next_to(arrow2.get_end(), RIGHT, buff=0.18)

        ex3 = Text(
            "Undiscovered laws\nA hidden bug",
            font_size=22,
            color=LIGHT,
            line_spacing=0.85
        ).next_to(arrow3.get_end(), RIGHT, buff=0.18)

        # Slight nudge left to avoid right-edge clipping
        right_group = VGroup(ex1, ex2, ex3)
        right_group.shift(LEFT * 0.55)

        # ---------- Animation ----------
        self.play(Write(title), run_time=0.8)

        self.play(
            Create(outer),
            Create(middle),
            Create(inner),
            run_time=1.6
        )

        self.play(FadeIn(inner_label), run_time=0.5)
        self.play(FadeIn(middle_label), run_time=0.5)
        self.play(FadeIn(outer_label), run_time=0.5)

        self.play(
            GrowArrow(arrow1),
            FadeIn(ex1, shift=0.1 * RIGHT),
            run_time=0.8
        )
        self.play(
            GrowArrow(arrow2),
            FadeIn(ex2, shift=0.1 * RIGHT),
            run_time=0.8
        )
        self.play(
            GrowArrow(arrow3),
            FadeIn(ex3, shift=0.1 * RIGHT),
            run_time=0.8
        )

        self.wait(1.2)