from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *

from common.styles.theme import *
from common.utils.base_scene import VPScene


class Scene021ReferenceModel(VPScene):
    def construct(self):
        # -----------------------------------
        # Title
        # -----------------------------------
        title = make_title("Reference Model").scale(0.9)

        self.play(Write(title), run_time=0.8)
        self.wait(0.3)
        self.play(FadeOut(title), run_time=0.35)

        # -----------------------------------
        # Input tokens
        # -----------------------------------
        token_a = Circle(radius=0.23, color=WHITE, stroke_width=2)
        token_a.set_fill(BLUE, opacity=0.25)
        token_a.move_to(LEFT * 5 + UP * 0.45)

        token_b = Circle(radius=0.23, color=WHITE, stroke_width=2)
        token_b.set_fill(GREEN, opacity=0.25)
        token_b.move_to(LEFT * 5 + DOWN * 0.45)

        txt_a = make_body("A").scale(0.45).move_to(token_a)
        txt_b = make_body("B").scale(0.45).move_to(token_b)

        merge = RoundedRectangle(
            width=0.9,
            height=1.1,
            corner_radius=0.08,
            color=WHITE,
        ).move_to(LEFT * 3.5)

        self.play(FadeIn(token_a), FadeIn(token_b), FadeIn(txt_a), FadeIn(txt_b))
        self.play(Create(merge), run_time=0.4)

        self.play(
            token_a.animate.move_to(merge.get_center() + UP * 0.22),
            txt_a.animate.move_to(merge.get_center() + UP * 0.22),
            token_b.animate.move_to(merge.get_center() + DOWN * 0.22),
            txt_b.animate.move_to(merge.get_center() + DOWN * 0.22),
            run_time=0.6,
        )

        # -----------------------------------
        # DUT / REF blocks
        # -----------------------------------
        dut = RoundedRectangle(
            width=2.2,
            height=1.0,
            corner_radius=0.08,
            color=WHITE,
            fill_color=BLUE,
            fill_opacity=0.22,
        ).move_to(UP * 1.8)

        ref = RoundedRectangle(
            width=2.2,
            height=1.0,
            corner_radius=0.08,
            color=WHITE,
            fill_color=GOLD,
            fill_opacity=0.22,
        ).move_to(DOWN * 1.8)

        dut_t = make_body("DUT").scale(0.62).move_to(dut)
        ref_t = make_body("REF").scale(0.62).move_to(ref)

        split_top = Arrow(
            merge.get_right(),
            dut.get_left(),
            buff=0.15,
            stroke_width=4,
            color=WHITE,
        )

        split_bot = Arrow(
            merge.get_right(),
            ref.get_left(),
            buff=0.15,
            stroke_width=4,
            color=WHITE,
        )

        self.play(
            Create(split_top),
            Create(split_bot),
            FadeIn(dut),
            FadeIn(ref),
            FadeIn(dut_t),
            FadeIn(ref_t),
            run_time=0.8,
        )

        # -----------------------------------
        # Comparator
        # -----------------------------------
        comp = Circle(radius=0.42, color=WHITE, stroke_width=3)
        comp.move_to(RIGHT * 4)

        comp_t = MathTex("=").scale(1.0).move_to(comp)

        out_top = Arrow(dut.get_right(), comp.get_left(), buff=0.12, color=WHITE)
        out_bot = Arrow(ref.get_right(), comp.get_left(), buff=0.12, color=WHITE)

        self.play(
            Create(out_top),
            Create(out_bot),
            FadeIn(comp),
            FadeIn(comp_t),
            run_time=0.7,
        )

        # -----------------------------------
        # Atomic comparison line
        # -----------------------------------
        atomic = make_body("Atomic operation of verification").scale(0.42)
        atomic.to_edge(DOWN).shift(UP * 0.35)

        self.play(FadeIn(atomic), run_time=0.4)
        self.wait(0.4)
        self.play(FadeOut(atomic), run_time=0.25)

        # -----------------------------------
        # Output labels
        # -----------------------------------
        dut_sum = make_body("sum").scale(0.38).next_to(out_top, UP, buff=0.05)
        ref_sum = make_body("sum").scale(0.38).next_to(out_bot, DOWN, buff=0.05)

        self.play(FadeIn(dut_sum), FadeIn(ref_sum), run_time=0.35)

        # -----------------------------------
        # Example loop
        # -----------------------------------
        result = Text("✔", font_size=44, color=GREEN).move_to(comp.get_center())

        self.play(
            Transform(comp_t, result),
            Indicate(comp, color=GREEN),
            run_time=0.45,
        )

        self.play(
            token_a.animate.set_fill(PURPLE, opacity=0.35),
            token_b.animate.set_fill(TEAL, opacity=0.35),
            run_time=0.35,
        )

        self.play(
            Indicate(comp, color=GREEN),
            run_time=0.35,
        )

        # mismatch
        bad = Text("✖", font_size=42, color=RED).move_to(comp.get_center())

        self.play(
            token_a.animate.set_fill(RED, opacity=0.35),
            token_b.animate.set_fill(RED, opacity=0.35),
            run_time=0.35,
        )

        self.play(
            Transform(comp_t, bad),
            Indicate(comp, color=RED),
            Indicate(out_top, color=RED),
            run_time=0.55,
        )

        # -----------------------------------
        # Counterexample
        # -----------------------------------
        glow = Circle(radius=0.36, color=GOLD, stroke_width=3)
        glow.move_to(merge)

        cex = make_body("Counterexample").scale(0.52).set_color(GOLD)
        cex.next_to(merge, DOWN, buff=0.35)

        self.play(
            Create(glow),
            FadeIn(cex),
            run_time=0.55,
        )

        self.wait(0.6)

        # -----------------------------------
        # Real systems harder
        # -----------------------------------
        complex_dut = RoundedRectangle(
            width=3.0,
            height=1.6,
            corner_radius=0.08,
            color=WHITE,
            fill_color=BLUE,
            fill_opacity=0.22,
        ).move_to(dut)

        sm1 = Circle(radius=0.13, color=WHITE).move_to(complex_dut.get_center() + LEFT * 0.7)
        sm2 = Circle(radius=0.13, color=WHITE).move_to(complex_dut.get_center())
        sm3 = Circle(radius=0.13, color=WHITE).move_to(complex_dut.get_center() + RIGHT * 0.7)

        l1 = Line(sm1.get_right(), sm2.get_left(), color=WHITE)
        l2 = Line(sm2.get_right(), sm3.get_left(), color=WHITE)

        fuzzy_ref = RoundedRectangle(
            width=2.6,
            height=1.2,
            corner_radius=0.08,
            color=WHITE,
            fill_color=GOLD,
            fill_opacity=0.12,
        ).move_to(ref)

        question = Text("?", font_size=34, color=WHITE).move_to(fuzzy_ref)

        hard = make_body("Real systems are harder").scale(0.48)
        hard.to_edge(DOWN).shift(UP * 0.35)

        self.play(
            Transform(dut, complex_dut),
            FadeIn(sm1), FadeIn(sm2), FadeIn(sm3),
            FadeIn(l1), FadeIn(l2),
            Transform(ref, fuzzy_ref),
            FadeIn(question),
            FadeIn(hard),
            run_time=1.0,
        )

        # -----------------------------------
        # Final line
        # -----------------------------------
        final = make_body("Evidence is comparison").scale(0.58).set_color(GOLD)
        final.to_edge(DOWN).shift(UP * 0.35)

        self.play(Transform(hard, final), run_time=0.5)
        self.wait(1.0)