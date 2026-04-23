from pathlib import Path
import sys
import random
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *

from common.styles.theme import *
from common.utils.base_scene import VPScene


class Scene020ConstraintRandomTesting(VPScene):
    def construct(self):
        random.seed(20)
        np.random.seed(20)

        # -----------------------------------
        # Title
        # -----------------------------------
        title = make_title("Constraint Random Testing").scale(0.9)

        self.play(Write(title), run_time=0.8)
        self.wait(0.3)
        self.play(FadeOut(title), run_time=0.35)

        # -----------------------------------
        # Shared input-space map
        # -----------------------------------
        rect_w = 8.6
        rect_h = 4.8

        domain = Rectangle(
            width=rect_w,
            height=rect_h,
            color=WHITE,
            stroke_width=3,
        )

        x0, y0, _ = domain.get_center()
        left = x0 - rect_w / 2
        right = x0 + rect_w / 2
        bottom = y0 - rect_h / 2
        top = y0 + rect_h / 2

        v1_x = x0 - 1.8
        v2_x = x0 + 0.7
        h1_y = y0 + 0.8
        h2_y = y0 - 1.0

        def cell(xl, xr, yb, yt, color):
            r = Rectangle(
                width=xr - xl,
                height=yt - yb,
                stroke_width=0,
                fill_color=color,
                fill_opacity=0.08,
            )
            r.move_to([(xl + xr) / 2, (yb + yt) / 2, 0])
            return r

        fills = VGroup(
            cell(left, v1_x, h1_y, top, BLUE),
            cell(left, v1_x, bottom, h1_y, GREEN),
            cell(v1_x, v2_x, bottom, top, GOLD),
            cell(v2_x, right, h2_y, top, RED),
            cell(v2_x, right, bottom, h2_y, PURPLE),
        )

        lines = VGroup(
            Line([v1_x, bottom, 0], [v1_x, top, 0], color=WHITE, stroke_width=2),
            Line([v2_x, bottom, 0], [v2_x, top, 0], color=WHITE, stroke_width=2),
            Line([left, h1_y, 0], [v1_x, h1_y, 0], color=WHITE, stroke_width=2),
            Line([v2_x, h2_y, 0], [right, h2_y, 0], color=WHITE, stroke_width=2),
        )

        self.play(Create(domain), FadeIn(fills), Create(lines), run_time=0.9)

        # -----------------------------------
        # Raw random reminder
        # -----------------------------------
        reminder_hits = VGroup()
        reminder_anims = []

        for _ in range(18):
            px = np.random.normal(loc=x0 - 0.2, scale=1.1)
            py = np.random.normal(loc=y0 + 0.1, scale=0.65)
            px = np.clip(px, left + 0.08, right - 0.08)
            py = np.clip(py, bottom + 0.08, top - 0.08)

            d = Dot([px, py, 0], radius=0.032, color=WHITE)
            reminder_hits.add(d)
            reminder_anims.append(FadeIn(d, scale=0.2))

        self.play(LaggedStart(*reminder_anims, lag_ratio=0.03), run_time=1.0)
        self.wait(0.25)

        # -----------------------------------
        # Constraint zones + labels
        # -----------------------------------
        zone_center = Rectangle(
            width=v2_x - v1_x,
            height=rect_h,
            color=GOLD,
            stroke_width=3,
        ).move_to([(v1_x + v2_x) / 2, y0, 0])

        zone_corner = Rectangle(
            width=1.1,
            height=0.95,
            color=RED,
            stroke_width=3,
        ).move_to([right - 0.6, top - 0.5, 0])

        zone_bottom = Rectangle(
            width=2.0,
            height=1.0,
            color=PURPLE,
            stroke_width=3,
        ).move_to([right - 1.1, bottom + 0.7, 0])

        constraint_1 = make_body("carry_chain = long").scale(0.42).set_color(GOLD).move_to(LEFT * 4.7 + UP * 2.8)
        constraint_2 = make_body("A = MAX").scale(0.42).set_color(RED).move_to(RIGHT * 4.0 + UP * 2.8)
        constraint_3 = make_body("signed_mix = true").scale(0.42).set_color(BLUE).move_to(LEFT * 4.7 + DOWN * 2.8)
        constraint_4 = make_body("boundary_case = on").scale(0.42).set_color(PURPLE).move_to(RIGHT * 4.0 + DOWN * 2.8)

        constraints = VGroup(constraint_1, constraint_2, constraint_3, constraint_4)

        self.play(
            Create(zone_center),
            Create(zone_corner),
            Create(zone_bottom),
            FadeIn(constraints),
            run_time=1.0,
        )
        self.wait(0.3)

        # -----------------------------------
        # Smart sampling
        # -----------------------------------
        guided_hits = VGroup()
        guided_anims = []

        # center constrained region
        for _ in range(18):
            px = random.uniform(v1_x + 0.1, v2_x - 0.1)
            py = random.uniform(bottom + 0.15, top - 0.15)
            d = Dot([px, py, 0], radius=0.036, color=GOLD)
            guided_hits.add(d)
            guided_anims.append(FadeIn(d, scale=0.2))

        # rare upper-right corner
        for _ in range(12):
            px = random.uniform(right - 1.05, right - 0.15)
            py = random.uniform(top - 0.9, top - 0.12)
            d = Dot([px, py, 0], radius=0.036, color=RED)
            guided_hits.add(d)
            guided_anims.append(FadeIn(d, scale=0.2))

        # bottom-right targeted region
        for _ in range(10):
            px = random.uniform(right - 2.0, right - 0.25)
            py = random.uniform(bottom + 0.18, bottom + 1.1)
            d = Dot([px, py, 0], radius=0.036, color=PURPLE)
            guided_hits.add(d)
            guided_anims.append(FadeIn(d, scale=0.2))

        # some broad exploration
        for _ in range(10):
            px = random.uniform(left + 0.12, right - 0.12)
            py = random.uniform(bottom + 0.12, top - 0.12)
            d = Dot([px, py, 0], radius=0.03, color=TEAL_A)
            guided_hits.add(d)
            guided_anims.append(FadeIn(d, scale=0.2))

        self.play(LaggedStart(*guided_anims, lag_ratio=0.02), run_time=2.2)

        self.play(
            zone_center.animate.set_stroke(opacity=0.5),
            zone_corner.animate.set_stroke(opacity=0.7),
            zone_bottom.animate.set_stroke(opacity=0.6),
            run_time=0.4,
        )

        # -----------------------------------
        # before Steer the dice section
        # fade clutter out first
        # -----------------------------------
        self.play(
            FadeOut(reminder_hits),
            FadeOut(constraints),
            run_time=0.45
        )

        # -----------------------------------
        # Steer the dice (single die appears)
        # -----------------------------------
        die = Square(side_length=0.35, color=WHITE, stroke_width=2)
        die.move_to(LEFT * 5.2 + UP * 1.8)

        pip = Dot(
            die.get_center(),
            radius=0.035,
            color=WHITE,
        )

        die_group = VGroup(die, pip)

        self.play(FadeIn(die_group, scale=0.4), run_time=0.35)

        arrow_1 = Arrow(
            die.get_right(),
            zone_center.get_left(),
            buff=0.1,
            color=GOLD,
            stroke_width=3,
        )

        arrow_2 = Arrow(
            zone_center.get_right(),
            zone_corner.get_left(),
            buff=0.1,
            color=RED,
            stroke_width=3,
        )

        self.play(Create(arrow_1), run_time=0.35)

        target1 = zone_center.get_center() + UP * 1.2
        self.play(
            die_group.animate.move_to(target1),
            run_time=0.45
        )

        self.play(Create(arrow_2), run_time=0.35)

        target2 = zone_corner.get_center() + LEFT * 0.7 + DOWN * 0.5
        self.play(
            die_group.animate.move_to(target2),
            run_time=0.45
        )

        self.play(
            FadeOut(die_group),
            FadeOut(arrow_1),
            FadeOut(arrow_2),
            run_time=0.3
        )

        # -----------------------------------
        # Coverage bar
        # -----------------------------------
        coverage_text = make_body("Coverage").scale(0.45)
        coverage_text.to_edge(RIGHT).shift(LEFT * 1.2 + UP * 2.6)

        bar_outline = Rectangle(width=2.2, height=0.28, color=WHITE, stroke_width=2)
        bar_outline.next_to(coverage_text, DOWN, buff=0.2)

        fill_1 = Rectangle(width=0.92, height=0.24, stroke_width=0, fill_color=GREEN, fill_opacity=1)
        fill_1.align_to(bar_outline, LEFT).move_to(bar_outline.get_left() + RIGHT * (fill_1.width / 2) + UP * 0)

        fill_2 = Rectangle(width=1.56, height=0.24, stroke_width=0, fill_color=GREEN, fill_opacity=1)
        fill_2.align_to(bar_outline, LEFT).move_to(bar_outline.get_left() + RIGHT * (fill_2.width / 2) + UP * 0)

        fill_3 = Rectangle(width=1.96, height=0.24, stroke_width=0, fill_color=GREEN, fill_opacity=1)
        fill_3.align_to(bar_outline, LEFT).move_to(bar_outline.get_left() + RIGHT * (fill_3.width / 2) + UP * 0)

        pct = make_body("42%").scale(0.42).next_to(bar_outline, DOWN, buff=0.15)

        self.play(FadeIn(coverage_text), Create(bar_outline), FadeIn(fill_1), FadeIn(pct), run_time=0.5)
        self.wait(0.15)

        pct2 = make_body("71%").scale(0.42).move_to(pct)
        self.play(Transform(fill_1, fill_2), Transform(pct, pct2), run_time=0.45)

        pct3 = make_body("89%").scale(0.42).move_to(pct)
        self.play(Transform(fill_1, fill_3), Transform(pct, pct3), run_time=0.45)

        # -----------------------------------
        # Final frame
        # -----------------------------------
        final_text = make_body("Randomness + Structure").scale(0.6).set_color(GOLD)
        final_text.to_edge(DOWN).shift(UP * 0.35)

        self.play(FadeIn(final_text), run_time=0.5)
        self.wait(1.0)