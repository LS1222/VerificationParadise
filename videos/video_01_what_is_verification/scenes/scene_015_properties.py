from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *


from common.styles.theme import *
from common.utils.base_scene import VPScene


class Scene015Properties(VPScene):
    def construct(self):
        equation = make_body("C := A + B").scale(1.2)
        equation.to_edge(UP).shift(DOWN * 0.6)

        prop1_name = make_body("Identity").scale(0.8).set_color(GOLD)
        prop1_expr = make_body("A + 0 = A").scale(0.8)
        prop1 = VGroup(prop1_name, prop1_expr).arrange(RIGHT, buff=0.35, aligned_edge=DOWN)

        prop2_name = make_body("Commutativity").scale(0.8).set_color(GOLD)
        prop2_expr = make_body("A + B = B + A").scale(0.8)
        prop2 = VGroup(prop2_name, prop2_expr).arrange(RIGHT, buff=0.35, aligned_edge=DOWN)

        prop3_name = make_body("Monotonicity").scale(0.8).set_color(GOLD)
        prop3_expr = make_body("if B > 0 then A + B > A  (until overflow)").scale(0.8)
        prop3 = VGroup(prop3_name, prop3_expr).arrange(RIGHT, buff=0.35, aligned_edge=DOWN)

        prop4_name = make_body("Overflow").scale(0.8).set_color(GOLD)
        prop4_expr = make_body("carry out must match sum exceeding 32 bits").scale(0.8)
        prop4 = VGroup(prop4_name, prop4_expr).arrange(RIGHT, buff=0.35, aligned_edge=DOWN)

        prop5_name = make_body("Edge behavior").scale(0.8).set_color(GOLD)
        prop5_expr = make_body("max, min, signed vs unsigned").scale(0.8)
        prop5 = VGroup(prop5_name, prop5_expr).arrange(RIGHT, buff=0.35, aligned_edge=DOWN)

        grid = VGroup(
            prop1_name, prop1_expr,
            prop2_name, prop2_expr,
            prop3_name, prop3_expr,
            prop4_name, prop4_expr,
            prop5_name, prop5_expr,
        )

        grid.arrange_in_grid(
            rows=5,
            cols=2,
            buff=(0.6),
            col_alignments="ll",
        )

        grid.next_to(equation[3], DOWN, buff=1.0)
        grid.move_to(grid.get_center() + RIGHT * 1.5)

        self.play(Write(equation), run_time=1.0)
        self.wait(0.5)

        self.play(FadeIn(prop1), run_time=0.6)
        self.wait(0.3)

        self.play(FadeIn(prop2), run_time=0.6)
        self.wait(0.3)

        self.play(FadeIn(prop3), run_time=0.7)
        self.wait(0.3)

        self.play(FadeIn(prop4), run_time=0.6)
        self.wait(0.3)

        self.play(FadeIn(prop5), run_time=0.6)
        self.wait()