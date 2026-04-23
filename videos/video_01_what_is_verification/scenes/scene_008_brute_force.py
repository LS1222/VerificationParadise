from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *


from common.styles.theme import *
from common.utils.base_scene import VPScene


class Scene008BruteForce(VPScene):
    def construct(self):
        naive = make_title("Run it on all the inputs").scale(0.8)

        self.play(FadeIn(naive), run_time=1.0)
        self.wait(1.0)
        self.play(FadeOut(naive), run_time=0.8)

        human = make_title("Human Scale").scale(0.65).move_to(LEFT * 3.5 + UP * 1.5)
        computer = make_title("Computer Scale").scale(0.65).move_to(RIGHT * 3.5 + UP * 1.5)

        self.play(FadeIn(human), FadeIn(computer), run_time=0.8)
        self.wait(0.5)

        example = make_body("example").scale(0.65)
        example.move_to(human.get_center() + DOWN * 1.4)

        self.play(FadeIn(example), run_time=0.6)
        self.wait(0.4)

        target_pos = computer.get_center() + DOWN * 1.4

        self.play(
            example.animate.move_to(target_pos).scale(3.2),
            run_time=2.2,
            rate_func=smooth,
        )

        letters = Text(
            "example",
            font=example.font,
            font_size=example.font_size,
            color=example.color,
        )
        letters.move_to(example)

        self.play(ReplacementTransform(example, letters), run_time=0.2)

        scatter_targets = [
            letters[0].copy().shift(LEFT * 2.2 + UP * 1.0).rotate(-0.6).set_opacity(0),
            letters[1].copy().shift(LEFT * 1.6 + UP * 1.8).rotate(0.4).set_opacity(0),
            letters[2].copy().shift(LEFT * 0.6 + DOWN * 2.0).rotate(-0.8).set_opacity(0),
            letters[3].copy().shift(RIGHT * 0.5 + UP * 2.1).rotate(0.7).set_opacity(0),
            letters[4].copy().shift(RIGHT * 1.4 + DOWN * 1.6).rotate(-0.5).set_opacity(0),
            letters[5].copy().shift(RIGHT * 2.0 + UP * 0.8).rotate(0.9).set_opacity(0),
            letters[6].copy().shift(RIGHT * 2.4 + DOWN * 0.9).rotate(-0.7).set_opacity(0),
        ]

        self.play(
            *[Transform(letters[i], scatter_targets[i]) for i in range(len(letters))],
            run_time=1.5,
        )

        self.wait()