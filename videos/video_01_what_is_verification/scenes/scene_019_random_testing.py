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


class Scene019RandomTesting(VPScene):
    def construct(self):
        random.seed(12)
        np.random.seed(12)

        # -----------------------------------
        # Title
        # -----------------------------------
        title = make_title("Random Testing").scale(0.9)

        self.play(Write(title), run_time=0.8)
        self.wait(0.3)
        self.play(FadeOut(title), run_time=0.35)

        # -----------------------------------
        # Same partition map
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
                fill_opacity=0.10,
            )
            r.move_to([(xl + xr) / 2, (yb + yt) / 2, 0])
            return r

        fills = VGroup(
            cell(left, v1_x, h1_y, top, BLUE),
            cell(left, v1_x, bottom, h1_y, GREEN),
            cell(v1_x, v2_x, bottom, top, GOLD),
            cell(v2_x, right, h2_y, top, BLUE_D),
            cell(v2_x, right, bottom, h2_y, PURPLE),
        )

        lines = VGroup(
            Line([v1_x, bottom, 0], [v1_x, top, 0], color=WHITE, stroke_width=2),
            Line([v2_x, bottom, 0], [v2_x, top, 0], color=WHITE, stroke_width=2),
            Line([left, h1_y, 0], [v1_x, h1_y, 0], color=WHITE, stroke_width=2),
            Line([v2_x, h2_y, 0], [right, h2_y, 0], color=WHITE, stroke_width=2),
        )

        self.play(
            Create(domain),
            FadeIn(fills),
            Create(lines),
            run_time=0.9
        )

        # -----------------------------------
        # Regions
        # -----------------------------------
        typical_region = Ellipse(
            width=4.0,
            height=2.1,
            color=BLUE,
            fill_color=BLUE,
            fill_opacity=0.08,
            stroke_width=2,
        ).move_to([x0 - 0.2, y0 + 0.1, 0])

        rare_region = Rectangle(
            width=1.0,
            height=0.9,
            color=RED,
            stroke_width=2,
        ).move_to([right - 0.55, top - 0.45, 0])

        self.play(FadeIn(typical_region), run_time=0.3)

        # -----------------------------------
        # Random hits
        # -----------------------------------
        hits = VGroup()
        hit_anims = []

        # 85% in typical region
        for _ in range(55):
            px = np.random.normal(loc=x0 - 0.2, scale=1.0)
            py = np.random.normal(loc=y0 + 0.1, scale=0.55)

            px = np.clip(px, left + 0.08, right - 0.08)
            py = np.clip(py, bottom + 0.08, top - 0.08)

            d = Dot(
                point=[px, py, 0],
                radius=0.035,
                color=WHITE,
            )
            hits.add(d)
            hit_anims.append(FadeIn(d, scale=0.2))

        # few uniform hits
        for _ in range(12):
            px = random.uniform(left + 0.08, right - 0.08)
            py = random.uniform(bottom + 0.08, top - 0.08)

            d = Dot(
                point=[px, py, 0],
                radius=0.035,
                color=TEAL_A,
            )
            hits.add(d)
            hit_anims.append(FadeIn(d, scale=0.2))

        self.play(
            LaggedStart(*hit_anims, lag_ratio=0.03),
            run_time=2.4
        )

        self.play(
            typical_region.animate.set_fill(opacity=0.20),
            run_time=0.5
        )

        # -----------------------------------
        # Labels
        # -----------------------------------
        typical_label = make_body("Typical Region").scale(0.5)
        typical_label.next_to(typical_region, DOWN, buff=0.18)

        rare_label = make_body("Rare Behavior").scale(0.5).set_color(RED)
        rare_label.next_to(rare_region, RIGHT, buff=0.18)

        self.play(
            FadeIn(typical_label),
            Create(rare_region),
            FadeIn(rare_label),
            run_time=0.7
        )

        self.wait(0.4)

        # -----------------------------------
        # Equation
        # -----------------------------------
        eq = MathTex(r"(0.01)^5 = 10^{-10}")
        eq.scale(0.8)
        eq.to_edge(UP).shift(DOWN * 0.5)

        odds = make_body("1 in 10 billion").scale(0.55)
        odds.next_to(eq, DOWN, buff=0.18)

        self.play(Write(eq), run_time=0.7)
        self.play(FadeIn(odds), run_time=0.4)

        self.wait(0.6)

        # -----------------------------------
        # Reveal untouched bug
        # -----------------------------------
        bug = Dot(
            point=rare_region.get_center(),
            radius=0.08,
            color=RED,
        )

        glow = Circle(
            radius=0.22,
            color=RED,
            stroke_width=3,
        ).move_to(bug)

        self.play(
            FadeIn(bug),
            Create(glow),
            run_time=0.5
        )

        self.play(
            Indicate(bug, color=RED, scale_factor=1.4),
            run_time=0.6
        )

        self.wait(0.8)