from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *

# styles
from common.styles.colors import *
from common.styles.theme import *

# base scene
from common.utils.base_scene import VPScene


class Scene002Truth(VPScene):
    def construct(self):
        title = make_title("How do we know something is true?")

        claim = Circle(radius=0.8, color=VP_BLUE)
        claim_label = make_body("Claim").scale(0.6).move_to(claim)
        claim_group = VGroup(claim, claim_label)

        deduction = VGroup(
            make_body("Deduction").scale(0.7),
            MathTex(r"\Rightarrow").scale(0.9),
        ).arrange(DOWN, buff=0.15)

        induction = VGroup(
            make_body("Induction").scale(0.7),
            MathTex(r"\propto").scale(0.9),
        ).arrange(DOWN, buff=0.15)

        counterexample = VGroup(
            make_body("Counterexample").scale(0.7),
            MathTex(r"\neg").scale(0.9),
        ).arrange(DOWN, buff=0.15)

        deduction.move_to(LEFT * 3 + DOWN * 2.5)
        counterexample.move_to(DOWN * 2.5)
        induction.move_to(RIGHT * 3 + DOWN * 2.5)

        self.play(Write(title), run_time=2)
        self.play(title.animate.to_edge(UP))
        self.wait()

        self.play(Create(claim), FadeIn(claim_label))
        self.wait()

        self.play(Write(deduction))
        self.wait()

        self.play(Write(induction))
        self.wait()

        self.play(Write(counterexample))
        self.wait()