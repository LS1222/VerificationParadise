from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *

from common.styles.theme import *
from common.utils.base_scene import VPScene


class Scene023Coverage(VPScene):
    def construct(self):
        # -----------------------------------
        # Beat 1
        # -----------------------------------
        title = make_title("Coverage").scale(1.0)

        self.play(FadeIn(title, scale=0.92), run_time=0.8)
        self.play(Indicate(title, color=GOLD, scale_factor=1.04), run_time=0.45)
        self.wait(0.6)

        self.play(
            title.animate.scale(0.72).to_edge(UP).shift(DOWN * 0.35),
            run_time=0.6,
        )

        # -----------------------------------
        # Beat 2
        # -----------------------------------
        txt1 = VGroup(
            make_body("Coverage maps"),
            make_body("what behaviors"),
            make_body("have been tested"),
        ).arrange(DOWN, buff=0.22)

        txt1.scale(0.72)

        self.play(FadeIn(txt1, shift=UP * 0.15), run_time=0.8)
        self.wait(2.0)

        # -----------------------------------
        # Beat 3
        # -----------------------------------
        txt2 = VGroup(
            make_body("Coverage does"),
            make_body("not"),
            make_body("prove correctness"),
        ).arrange(DOWN, buff=0.22)

        txt2.scale(0.76)
        txt2[1].set_color(RED)

        self.play(
            ReplacementTransform(txt1, txt2),
            run_time=0.9,
        )

        self.play(
            Indicate(txt2[1], color=RED, scale_factor=1.15),
            run_time=0.45,
        )

        self.wait(1.8)

        # -----------------------------------
        # Beat 4
        # -----------------------------------
        txt3 = VGroup(
            make_body("Verification ends"),
            make_body("with a decision,"),
            make_body("not perfection"),
        ).arrange(DOWN, buff=0.24)

        txt3.scale(0.78)
        txt3[1].set_color(GOLD)
        txt3[2].set_color(BLUE)

        self.play(
            ReplacementTransform(txt2, txt3),
            FadeOut(title),
            run_time=1.0,
        )

        self.play(
            Indicate(txt3[1], color=GOLD, scale_factor=1.06),
            Indicate(txt3[2], color=BLUE, scale_factor=1.06),
            run_time=0.55,
        )

        self.wait(2.4)

        # -----------------------------------
        # Final frame
        # -----------------------------------
        final = make_title("Decision, not perfection").scale(0.9)
        final[0:8].set_color(GOLD)  # Decision

        self.play(
            FadeOut(txt3),
            FadeIn(final, scale=0.95),
            run_time=0.9,
        )

        self.wait(1.5)