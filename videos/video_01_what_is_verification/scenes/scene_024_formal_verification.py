from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *

from common.styles.theme import *
from common.utils.base_scene import VPScene


class Scene024FormalVerification(VPScene):
    def construct(self):
        # -----------------------------------
        # Split screen
        # -----------------------------------
        divider = Line(UP * 3.3, DOWN * 3.3, color=WHITE, stroke_width=2)

        sim_title = make_title("Simulation").scale(0.65).move_to(LEFT * 3.2 + UP * 2.7)
        formal_title = make_title("Formal").scale(0.65).move_to(RIGHT * 3.2 + UP * 2.7)

        self.play(Create(divider), FadeIn(sim_title), FadeIn(formal_title), run_time=0.9)
        self.wait(0.3)

        # -----------------------------------
        # Simulation side
        # -----------------------------------
        sim_block = RoundedRectangle(
            width=2.2,
            height=1.2,
            corner_radius=0.08,
            color=WHITE,
            fill_color=BLUE,
            fill_opacity=0.2,
        ).move_to(LEFT * 3.2)

        sim_block_label = make_body("DUT").scale(0.5).move_to(sim_block)

        self.play(FadeIn(sim_block), FadeIn(sim_block_label), run_time=0.5)

        sim_dots = VGroup(*[
            Dot(
                point=LEFT * 5.2 + UP * y,
                radius=0.045,
                color=WHITE,
            )
            for y in [1.1, 0.45, -0.15, -0.8]
        ])

        sim_arrows = VGroup(*[
            Arrow(
                d.get_center(),
                sim_block.get_left() + RIGHT * 0.05 + UP * (d.get_y() * 0.35),
                buff=0.05,
                color=BLUE,
                stroke_width=3,
            )
            for d in sim_dots
        ])

        self.play(FadeIn(sim_dots), run_time=0.4)
        self.play(LaggedStart(*[Create(a) for a in sim_arrows], lag_ratio=0.1), run_time=0.8)

        sim_caption = VGroup(
            make_body("Evidence").scale(0.42),
            make_body("Sampling").scale(0.42),
            make_body("Coverage").scale(0.42),
        ).arrange(DOWN, buff=0.15).move_to(LEFT * 3.2 + DOWN * 2.2)

        self.play(FadeIn(sim_caption), run_time=0.5)

        # -----------------------------------
        # Formal side
        # -----------------------------------
        formal_block = RoundedRectangle(
            width=2.2,
            height=1.2,
            corner_radius=0.08,
            color=WHITE,
            fill_color=GOLD,
            fill_opacity=0.18,
        ).move_to(RIGHT * 3.2)

        formal_block_label = make_body("Property").scale(0.48).move_to(formal_block)

        self.play(FadeIn(formal_block), FadeIn(formal_block_label), run_time=0.5)

        prop = make_body("carry_out = 1 iff sum > MAX").scale(0.42)
        prop.move_to(RIGHT * 3.2 + UP * 1.4)

        self.play(Write(prop), run_time=0.8)
        self.play(Indicate(formal_block, color=GOLD, scale_factor=1.04), run_time=0.45)

        formal_caption = VGroup(
            make_body("Proof").scale(0.42),
            make_body("Counterexample").scale(0.42),
            make_body("Exhaustive reasoning").scale(0.42),
        ).arrange(DOWN, buff=0.15).move_to(RIGHT * 3.2 + DOWN * 2.2)

        self.play(FadeIn(formal_caption), run_time=0.5)
        self.wait(0.4)

        # -----------------------------------
        # Two outcomes on formal side
        # -----------------------------------
        proven = Text("Proven", font_size=28, color=GREEN).move_to(RIGHT * 2.3 + DOWN * 0.2)
        proven_mark = Text("✔", font_size=34, color=GREEN).next_to(proven, LEFT, buff=0.15)

        cex = Text("Counterexample Found", font_size=24, color=RED).move_to(RIGHT * 3.8 + DOWN * 0.2)
        cex_mark = Text("✖", font_size=34, color=RED).next_to(cex, LEFT, buff=0.15)

        self.play(
            FadeIn(proven_mark),
            FadeIn(proven),
            run_time=0.5,
        )
        self.wait(0.3)
        self.play(
            FadeIn(cex_mark),
            FadeIn(cex),
            run_time=0.5,
        )
        self.wait(0.4)

        # -----------------------------------
        # Scale limitation
        # -----------------------------------
        big_soc = RoundedRectangle(
            width=4.2,
            height=2.2,
            corner_radius=0.08,
            color=WHITE,
            fill_color=GOLD,
            fill_opacity=0.12,
        ).move_to(RIGHT * 3.2)

        n1 = Circle(radius=0.1, color=WHITE).move_to(big_soc.get_center() + LEFT * 1.2)
        n2 = Circle(radius=0.1, color=WHITE).move_to(big_soc.get_center())
        n3 = Circle(radius=0.1, color=WHITE).move_to(big_soc.get_center() + RIGHT * 1.2)
        l1 = Line(n1.get_right(), n2.get_left(), color=WHITE)
        l2 = Line(n2.get_right(), n3.get_left(), color=WHITE)

        limit_text = make_body("Best for small critical modules").scale(0.42).set_color(RED)
        limit_text.move_to(RIGHT * 3.2 + DOWN * 1.9)

        self.play(
            Transform(formal_block, big_soc),
            FadeOut(formal_block_label),
            FadeIn(n1), FadeIn(n2), FadeIn(n3),
            FadeIn(l1), FadeIn(l2),
            FadeIn(limit_text),
            run_time=1.0,
        )
        self.wait(0.6)

        # -----------------------------------
        # Merge together
        # -----------------------------------
        left_group = VGroup(sim_title, sim_block, sim_block_label, sim_dots, sim_arrows, sim_caption)
        right_group = VGroup(formal_title, formal_block, prop, formal_caption, proven, proven_mark, cex, cex_mark, limit_text, n1, n2, n3, l1, l2)

        self.play(
            FadeOut(divider),
            left_group.animate.shift(RIGHT * 1.6).scale(0.85),
            right_group.animate.shift(LEFT * 1.6).scale(0.85),
            run_time=0.9,
        )

        industry = make_body("Industry uses both").scale(0.6).set_color(GOLD).move_to(DOWN * 0.2)

        self.play(FadeIn(industry), run_time=0.5)
        self.wait(0.7)

        # -----------------------------------
        # Final frame
        # -----------------------------------
        final_top = make_title("Simulation + Formal").scale(0.72)
        final_bottom = make_body("Evidence + Reasoning").scale(0.58)

        final = VGroup(final_top, final_bottom).arrange(DOWN, buff=0.25)

        self.play(
            FadeOut(left_group),
            FadeOut(right_group),
            FadeOut(industry),
            FadeIn(final),
            run_time=0.9,
        )

        self.wait(1.2)