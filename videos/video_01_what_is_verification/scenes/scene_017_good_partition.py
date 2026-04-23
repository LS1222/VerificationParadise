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


class Scene017GoodPartition(VPScene):
    def construct(self):
        random.seed(7)
        np.random.seed(7)

        rect_w = 8.6
        rect_h = 4.8

        domain = Rectangle(
            width=rect_w,
            height=rect_h,
            color=WHITE,
            stroke_width=3,
        )

        domain_fill = Rectangle(
            width=rect_w,
            height=rect_h,
            fill_opacity=0,
            stroke_width=0,
        )

        x0, y0, _ = domain.get_center()
        left = x0 - rect_w / 2
        right = x0 + rect_w / 2
        bottom = y0 - rect_h / 2
        top = y0 + rect_h / 2
        bug = Dot(point=[x0 + 1.7, y0 + 0.8, 0], radius=0.045, color=BLACK)

        omega = MathTex(r"\Omega").scale(0.9)
        omega.next_to(domain, UP + LEFT, buff=0.12)
        self.play(Create(domain), FadeIn(omega), run_time=0.9)
        self.play(FadeIn(domain_fill), FadeIn(bug), run_time=0.5)
        self.wait(0.4)

        x0, y0, _ = domain.get_center()
        left = x0 - rect_w / 2
        right = x0 + rect_w / 2
        bottom = y0 - rect_h / 2
        top = y0 + rect_h / 2

        def make_scheme_lr():
            left_fill = Rectangle(
                width=rect_w / 2,
                height=rect_h,
                stroke_width=0,
                fill_opacity=0,
            ).move_to([(left + x0) / 2, y0, 0])

            right_fill = Rectangle(
                width=rect_w / 2,
                height=rect_h,
                stroke_width=0,
                fill_opacity=0,
            ).move_to([(x0 + right) / 2, y0, 0])

            fills = VGroup(left_fill, right_fill)

            lines = VGroup(
                Line([x0, bottom, 0], [x0, top, 0], color=WHITE, stroke_width=2),
            )

            neg_text = make_body("negative").scale(0.55).move_to(left_fill)
            pos_text = make_body("positive").scale(0.55).move_to(right_fill)

            labels = VGroup(neg_text, pos_text)

            return VGroup(fills, lines, labels)

        def make_scheme_ud():
            top_fill = Rectangle(
                width=rect_w,
                height=rect_h / 2,
                stroke_width=0,
                fill_opacity=0,
            ).move_to([x0, (y0 + top) / 2, 0])

            bottom_fill = Rectangle(
                width=rect_w,
                height=rect_h / 2,
                stroke_width=0,
                fill_opacity=0,
            ).move_to([x0, (bottom + y0) / 2, 0])

            fills = VGroup(top_fill, bottom_fill)

            lines = VGroup(
                Line([left, y0, 0], [right, y0, 0], color=WHITE, stroke_width=2),
            )

            even_text = make_body("even").scale(0.55).move_to(top_fill)
            odd_text = make_body("odd").scale(0.55).move_to(bottom_fill)

            labels = VGroup(even_text, odd_text)

            return VGroup(fills, lines, labels)

        def make_scheme_center():
            outer = Rectangle(
                width=rect_w,
                height=rect_h,
                stroke_width=0,
                fill_opacity=0,
            ).move_to(domain)

            inner = Rectangle(
                width=4.2,
                height=2.2,
                stroke_width=0,
                fill_opacity=0,
            ).move_to(domain)

            fills = VGroup(outer, inner)

            lines = VGroup(
                inner.copy().set_fill(opacity=0).set_stroke(WHITE, width=2),
            )

            overflow_text = make_body("overflow").scale(0.55).move_to([x0, top - 0.45, 0])
            no_overflow_text = make_body("no overflow").scale(0.55).move_to(inner)

            labels = VGroup(overflow_text, no_overflow_text)

            return VGroup(fills, lines, labels)

        def make_scheme_multi():
            v1_x = x0 - 1.8
            v2_x = x0 + 0.7
            h1_y = y0 + 0.8
            h2_y = y0 - 1.0

            def cell(xl, xr, yb, yt):
                r = Rectangle(
                    width=xr - xl,
                    height=yt - yb,
                    stroke_width=0,
                    fill_opacity=0,
                )
                r.move_to([(xl + xr) / 2, (yb + yt) / 2, 0])
                return r

            fills = VGroup(
                cell(left, v1_x, h1_y, top),
                cell(left, v1_x, bottom, h1_y),
                cell(v1_x, v2_x, bottom, top),
                cell(v2_x, right, h2_y, top),
                cell(v2_x, right, bottom, h2_y),
            )

            lines = VGroup(
                Line([v1_x, bottom, 0], [v1_x, top, 0], color=WHITE, stroke_width=2),
                Line([v2_x, bottom, 0], [v2_x, top, 0], color=WHITE, stroke_width=2),
                Line([left, h1_y, 0], [v1_x, h1_y, 0], color=WHITE, stroke_width=2),
                Line([v2_x, h2_y, 0], [right, h2_y, 0], color=WHITE, stroke_width=2),
            )

            return VGroup(fills, lines)

        scheme_lr = make_scheme_lr()
        scheme_ud = make_scheme_ud()
        scheme_center = make_scheme_center()
        scheme_multi = make_scheme_multi()

        current_scheme = scheme_lr
        self.play(FadeIn(current_scheme), run_time=0.7)
        self.wait(0.5)

        self.play(current_scheme[0][0].animate.set_fill(RED, opacity=0.55), current_scheme[0][1].animate.set_fill(BLUE, opacity=0.55), bug.animate.set_color(WHITE), run_time=0.5)
        self.play(current_scheme[0][0].animate.set_fill(RED, opacity=0), current_scheme[0][1].animate.set_fill(BLUE, opacity=0), bug.animate.set_color(BLACK), run_time=0.5)
        self.wait(0.3)
        self.play(ReplacementTransform(current_scheme, scheme_ud), run_time=0.8)
        current_scheme = scheme_ud
        self.wait(0.5)

        self.play(current_scheme[0][0].animate.set_fill(RED, opacity=0.55), current_scheme[0][1].animate.set_fill(BLUE, opacity=0.55), bug.animate.set_color(WHITE), run_time=0.5)
        self.play(current_scheme[0][0].animate.set_fill(RED, opacity=0), current_scheme[0][1].animate.set_fill(BLUE, opacity=0), bug.animate.set_color(BLACK), run_time=0.5)
        self.wait(0.3)
        self.play(ReplacementTransform(current_scheme, scheme_center), run_time=0.8)
        current_scheme = scheme_center
        self.wait(0.5)

        self.play(current_scheme[0][0].animate.set_fill(RED, opacity=0.55), current_scheme[0][1].animate.set_fill(BLUE, opacity=0.55), bug.animate.set_color(WHITE), run_time=0.5)
        self.play(current_scheme[0][0].animate.set_fill(RED, opacity=0), current_scheme[0][1].animate.set_fill(BLUE, opacity=0), bug.animate.set_color(BLACK), run_time=0.5)
        self.wait(0.3)
        self.play(ReplacementTransform(current_scheme, scheme_multi), run_time=0.9)
        current_scheme = scheme_multi
        self.wait(0.5)

        self.play(
            current_scheme[0][0].animate.set_fill(RED, opacity=0.55),
            current_scheme[0][1].animate.set_fill(BLUE, opacity=0.55),
            current_scheme[0][2].animate.set_fill(YELLOW, opacity=0.55),
            current_scheme[0][3].animate.set_fill(GREEN, opacity=0.55),
            current_scheme[0][4].animate.set_fill(PURPLE, opacity=0.55),
        run_time=0.5)
        self.play(
            current_scheme[0][0].animate.set_fill(RED, opacity=0),
            current_scheme[0][1].animate.set_fill(BLUE, opacity=0),
            current_scheme[0][2].animate.set_fill(YELLOW, opacity=0),
            current_scheme[0][3].animate.set_fill(GREEN, opacity=0),
            current_scheme[0][4].animate.set_fill(PURPLE, opacity=0),
        run_time=0.5)
        v1_x = x0 - 1.8
        v2_x = x0 + 0.7
        h1_y = y0 + 0.8
        h2_y = y0 - 1.0

        dots = {RED:VGroup(), BLUE:VGroup(), GOLD:VGroup(), GREEN:VGroup(), PURPLE:VGroup()}
        for _ in range(55):
            px = random.uniform(left + 0.2, right - 0.2)
            py = random.uniform(bottom + 0.2, top - 0.2)

            if px < v1_x:
                color = RED if py > h1_y else BLUE
            elif px < v2_x:
                color = GOLD
            else:
                color = GREEN if py > h2_y else PURPLE

            dots[color].add(Dot(point=[px, py, 0], radius=0.045, color=color))

        self.play(
            FadeOut(current_scheme),
            FadeIn(dots[RED]),
            FadeIn(dots[BLUE]),
            FadeIn(dots[GOLD]),
            FadeIn(dots[GREEN]),
            FadeIn(dots[PURPLE]),
            bug.animate.set_color(WHITE),
            run_time=0.9,
        )
        self.wait()

        self.play(Indicate(dots[GOLD], scale_factor=1.1), run_time=0.25)
        self.wait()

        self.play(Indicate(dots[BLUE], scale_factor=1.1), run_time=0.25)
        self.wait()

        self.play(Indicate(dots[PURPLE], scale_factor=1.1), run_time=0.25)
        self.wait()