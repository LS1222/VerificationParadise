from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *

from common.styles.theme import *
from common.utils.base_scene import VPScene


class Scene022Assertions(VPScene):
    def construct(self):
        # -----------------------------------
        # Title
        # -----------------------------------
        title = make_title("Assertions").scale(0.9)

        self.play(Write(title), run_time=0.8)
        self.wait(0.3)
        self.play(FadeOut(title), run_time=0.35)

        # -----------------------------------
        # DUT block
        # -----------------------------------
        dut = RoundedRectangle(
            width=3.2,
            height=1.8,
            corner_radius=0.08,
            color=WHITE,
            fill_color=BLUE,
            fill_opacity=0.22,
        )

        dut_label = make_body("Adder / DUT").scale(0.62).move_to(dut)

        in_a = Arrow(LEFT * 5, dut.get_left() + UP * 0.45, buff=0.05, color=WHITE)
        in_b = Arrow(LEFT * 5, dut.get_left() + DOWN * 0.45, buff=0.05, color=WHITE)

        out_sum = Arrow(dut.get_right() + UP * 0.3, RIGHT * 5 + UP * 0.3, buff=0.05, color=WHITE)
        out_carry = Arrow(dut.get_right() + DOWN * 0.3, RIGHT * 5 + DOWN * 0.3, buff=0.05, color=WHITE)

        txt_a = make_body("A").scale(0.42).next_to(in_a, UP, buff=0.08)
        txt_b = make_body("B").scale(0.42).next_to(in_b, DOWN, buff=0.08)

        txt_sum = make_body("OUT").scale(0.42).next_to(out_sum, UP, buff=0.08)
        txt_carry = make_body("carry").scale(0.42).next_to(out_carry, DOWN, buff=0.08)

        self.play(
            FadeIn(dut),
            FadeIn(dut_label),
            Create(in_a),
            Create(in_b),
            Create(out_sum),
            Create(out_carry),
            FadeIn(txt_a),
            FadeIn(txt_b),
            FadeIn(txt_sum),
            FadeIn(txt_carry),
            run_time=1.0,
        )

        # -----------------------------------
        # Assertions appear
        # -----------------------------------
        a1 = make_body("B = 0  →  OUT = A").scale(0.42).set_color(GOLD)
        a2 = make_body("carry = overflow").scale(0.42).set_color(TEAL_A)
        a3 = make_body("stable after clk").scale(0.42).set_color(GOLD)
        a4 = make_body("no X / illegal state").scale(0.42).set_color(TEAL_A)

        a1.move_to(UP * 2.8)
        a2.move_to(RIGHT * 4.0 + UP * 0.9)
        a3.move_to(DOWN * 2.8)
        a4.move_to(LEFT * 4.0 + UP * 0.9)

        assertions = VGroup(a1, a2, a3, a4)

        self.play(
            LaggedStart(*[FadeIn(x, shift=UP * 0.1) for x in assertions], lag_ratio=0.12),
            run_time=1.0,
        )

        # -----------------------------------
        # Monitoring lines
        # -----------------------------------
        s1 = Line(a1.get_bottom(), dut.get_top(), color=GOLD, stroke_width=2)
        s2 = Line(a2.get_left(), dut.get_right(), color=TEAL_A, stroke_width=2)
        s3 = Line(a3.get_top(), dut.get_bottom(), color=GOLD, stroke_width=2)
        s4 = Line(a4.get_right(), dut.get_left(), color=TEAL_A, stroke_width=2)

        sensors = VGroup(s1, s2, s3, s4)

        self.play(Create(sensors), run_time=0.8)

        # -----------------------------------
        # Clock
        # -----------------------------------
        clk = make_body("clk").scale(0.4).to_edge(UL).shift(RIGHT * 0.6 + DOWN * 0.5)
        self.play(FadeIn(clk), run_time=0.3)

        # -----------------------------------
        # Good cycle
        # -----------------------------------
        tick1 = make_body("↑").scale(0.7).next_to(clk, RIGHT, buff=0.1)

        self.play(FadeIn(tick1), run_time=0.15)

        self.play(
            Indicate(a1, color=GREEN),
            Indicate(a2, color=GREEN),
            Indicate(a3, color=GREEN),
            Indicate(a4, color=GREEN),
            run_time=0.6,
        )

        self.play(FadeOut(tick1), run_time=0.15)

        # -----------------------------------
        # Bad cycle
        # -----------------------------------
        tick2 = make_body("↑").scale(0.7).next_to(clk, RIGHT, buff=0.1)

        self.play(FadeIn(tick2), run_time=0.15)

        fail_wire = SurroundingRectangle(out_carry, color=RED, buff=0.08)

        fail_text = Text(
            "ASSERTION FAILED",
            font_size=30,
            color=RED,
            weight=BOLD,
        ).to_edge(UP).shift(DOWN * 0.35)

        self.play(
            Indicate(a2, color=RED, scale_factor=1.15),
            Create(fail_wire),
            FadeIn(fail_text),
            run_time=0.7,
        )

        self.wait(0.4)

        # -----------------------------------
        # Localization zoom effect
        # -----------------------------------
        focus = Circle(
            radius=0.55,
            color=RED,
            stroke_width=4,
        ).move_to(out_carry.get_center())

        self.play(Create(focus), run_time=0.35)
        self.play(Indicate(out_carry, color=RED, scale_factor=1.15), run_time=0.45)
        self.wait(0.3)
        self.play(FadeOut(focus), run_time=0.25)

        # -----------------------------------
        # Scale to larger system
        # -----------------------------------
        big = RoundedRectangle(
            width=5.0,
            height=2.6,
            corner_radius=0.08,
            color=WHITE,
            fill_color=BLUE,
            fill_opacity=0.18,
        ).move_to(dut)

        node1 = Circle(radius=0.12, color=WHITE).move_to(big.get_center() + LEFT * 1.5)
        node2 = Circle(radius=0.12, color=WHITE).move_to(big.get_center())
        node3 = Circle(radius=0.12, color=WHITE).move_to(big.get_center() + RIGHT * 1.5)

        link1 = Line(node1.get_right(), node2.get_left(), color=WHITE)
        link2 = Line(node2.get_right(), node3.get_left(), color=WHITE)

        self.play(
            Transform(dut, big),
            FadeOut(dut_label),
            FadeIn(node1),
            FadeIn(node2),
            FadeIn(node3),
            FadeIn(link1),
            FadeIn(link2),
            FadeOut(fail_text),
            FadeOut(fail_wire),
            FadeOut(tick2),
            run_time=1.0,
        )

        # -----------------------------------
        # Final frame
        # -----------------------------------
        final = make_body("Embedded Truth").scale(0.62).set_color(GOLD)
        final.to_edge(DOWN).shift(UP * 0.35)

        self.play(
            assertions.animate.set_color(GREEN),
            FadeIn(final),
            run_time=0.8,
        )

        self.wait(1.0)