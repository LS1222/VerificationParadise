from pathlib import Path
import sys
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *


from common.styles.theme import *
from common.utils.base_scene import VPScene


class Scene007IPO(VPScene):
    def construct(self):
        np.random.seed(7)

        # --- phase 1: IPO chain ---
        circle_radius = 0.7

        input_circle = Circle(radius=circle_radius, color=BLUE)
        process_circle = Circle(radius=circle_radius, color=BLUE)
        output_circle = Circle(radius=circle_radius, color=BLUE)

        ipo_circles = VGroup(input_circle, process_circle, output_circle).arrange(RIGHT, buff=1.6)

        input_label = make_body("Input").scale(0.55).move_to(input_circle)
        process_label = make_body("Process").scale(0.55).move_to(process_circle)
        output_label = make_body("Output").scale(0.55).move_to(output_circle)

        arrow_1 = Arrow(
            input_circle.get_right(),
            process_circle.get_left(),
            buff=0.15,
            color=WHITE,
            stroke_width=4,
        )
        arrow_2 = Arrow(
            process_circle.get_right(),
            output_circle.get_left(),
            buff=0.15,
            color=WHITE,
            stroke_width=4,
        )

        self.play(Create(input_circle))
        self.play(Create(process_circle))
        self.play(Create(output_circle))

        self.play(Create(arrow_1))
        self.play(Create(arrow_2))
        self.play(FadeIn(input_label), FadeIn(process_label), FadeIn(output_label))
        self.wait()

        ipo_group = VGroup(
            input_circle, process_circle, output_circle,
            input_label, process_label, output_label,
            arrow_1, arrow_2,
        )

        self.play(output_circle.animate.set_color(GOLD), run_time=0.8)
        self.wait(1.5)
        self.play(output_circle.animate.set_color(BLUE), process_circle.animate.set_color(GOLD), arrow_2.animate.flip(UP), run_time=0.8)
        self.wait(1.5)
        self.play(input_circle.animate.set_color(GOLD), process_circle.animate.set_color(BLUE), arrow_1.animate.flip(UP), run_time=0.8)
        self.wait(1.5)
        self.play(input_circle.animate.set_color(BLUE))
        
        self.play(FadeOut(ipo_group), run_time=0.8)

        # --- phase 2: function abstraction ---
        func_tex = MathTex(r"f:\mathbb{R}\to\mathbb{R}")
        func_tex.scale(1.4)

        self.play(Write(func_tex))
        self.wait()

        left_ellipse = Ellipse(width=2.1, height=4.6, color=BLUE)
        right_ellipse = Ellipse(width=2.1, height=4.6, color=RED)

        ellipses = VGroup(left_ellipse, right_ellipse).arrange(RIGHT, buff=4.5)

        input_space_label = make_body("Input").scale(0.45).next_to(left_ellipse, DOWN, buff=0.3)
        output_space_label = make_body("Output").scale(0.45).next_to(right_ellipse, DOWN, buff=0.3)

        self.play(func_tex.animate.to_edge(UP))
        self.play(
            FadeIn(left_ellipse),
            FadeIn(right_ellipse),
            FadeIn(input_space_label),
            FadeIn(output_space_label),
        )

        # points inside ellipses
        n = 8
        input_points = VGroup()
        output_points = VGroup()

        for _ in range(n):
            ly = np.random.uniform(-1.6, 1.6)
            ry = np.random.uniform(-1.6, 1.6)

            lp = left_ellipse.get_center() + np.array([
                np.random.uniform(-0.35, 0.35),
                ly,
                0,
            ])
            rp = right_ellipse.get_center() + np.array([
                np.random.uniform(-0.35, 0.35),
                ry,
                0,
            ])

            input_points.add(Dot(lp, radius=0.04, color=WHITE))
            output_points.add(Dot(rp, radius=0.04, color=WHITE))

        arrows = VGroup(*[
            Arrow(
                input_points[i].get_center(),
                output_points[i].get_center(),
                buff=0.06,
                color=GOLD,
                stroke_width=3,
                max_tip_length_to_length_ratio=0.12,
            )
            for i in range(n)
        ])

        for i in range(n):
            self.play(FadeIn(input_points[i]), FadeIn(output_points[i]), run_time=0.1)
            self.play(Create(arrows[i]), run_time=0.2)

        self.wait()