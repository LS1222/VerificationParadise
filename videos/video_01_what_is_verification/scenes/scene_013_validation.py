from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *


from common.styles.theme import *
from common.utils.base_scene import VPScene


class Scene013Validation(VPScene):
    def construct(self):
        verification = make_title("Verification")
        vs = make_title("vs")
        validation = make_title("Validation")

        group = VGroup(verification, vs, validation).arrange(RIGHT, buff=0.5)

        self.play(FadeIn(group), run_time=0.6)
        self.wait(0.2)

        self.play(verification.animate.scale(1.05).set_color(RED), run_time=0.5)
        self.play(verification.animate.scale(1 / 1.05).set_color(GOLD), run_time=0.5)
        self.wait(0.3)
        self.play(validation.animate.scale(1.05).set_color(RED), run_time=0.5)
        self.play(validation.animate.scale(1 / 1.05).set_color(GOLD), run_time=0.5)
        self.wait()