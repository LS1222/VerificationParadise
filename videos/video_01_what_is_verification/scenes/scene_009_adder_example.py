from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *


from common.styles.theme import *
from common.utils.base_scene import VPScene


class Scene009AdderExample(VPScene):
    def construct(self):
        # Phase 1
        equation = make_body("C := A + B").scale(1.4)

        self.play(Write(equation), run_time=1.2)
        self.wait(0.8)

        # Phase 2
        a_bits = make_body("2³²").scale(0.75)
        b_bits = make_body("2³²").scale(0.75)

        a_bits.next_to(equation[-3], DOWN, buff=0.45)
        b_bits.next_to(equation[-1], DOWN, buff=0.45)

        self.play(FadeIn(a_bits), FadeIn(b_bits), run_time=0.8)
        self.wait(0.8)

        combos = make_body("2⁶⁴").scale(1.0)
        combos.next_to(equation[0], DOWN, buff=0.45)

        self.play(Write(combos), run_time=0.8)
        self.wait(0.8)

        full_number = make_body("18,446,744,073,709,551,616").scale(0.75)
        full_number.move_to(combos).shift(DOWN * 1.0)

        self.play(Transform(combos, full_number), run_time=1.0)
        self.wait(0.8)

        short_number = make_body("~18 quintillion").scale(1.0)
        short_number.move_to(combos)

        self.play(Transform(combos, short_number), run_time=0.8)
        self.wait(0.8)

        # Phase 3
        rate = make_body("1,000,000,000/sec").scale(1.0)
        rate.next_to(combos, DOWN, buff=0.9)

        self.play(FadeIn(rate), run_time=0.8)
        self.wait(0.7)

        seconds = make_body("~18,000,000,000 seconds").scale(1.0)
        seconds.move_to(rate)

        self.play(Transform(rate, seconds), run_time=1.0)
        self.wait(0.7)

        years = make_body("~584 years").scale(1.0)
        years.move_to(rate)

        self.play(Transform(rate, years), run_time=1.0)
        self.play(rate.animate.scale(1.15), run_time=0.4)
        self.wait()