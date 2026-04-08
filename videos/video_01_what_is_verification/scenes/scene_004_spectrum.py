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


class Scene004Spectrum(VPScene):
    def construct(self):
        axis = Line(LEFT * 4.5, RIGHT * 4.5, color=VP_WHITE)

        points = [
            axis.point_from_proportion(0.0),
            axis.point_from_proportion(0.25),
            axis.point_from_proportion(0.5),
            axis.point_from_proportion(0.75),
            axis.point_from_proportion(1.0),
        ]

        ticks = VGroup(*[
            Line(p + UP * 0.12, p + DOWN * 0.12, color=VP_WHITE)
            for p in points
        ])

        math_label = make_body("Mathematical proof").scale(0.5).move_to(points[0] + UP * 0.6)
        do_label = make_body("I do this all the time").scale(0.45).move_to(points[1] + DOWN * 0.6)
        know_label = make_body("I know this").scale(0.45).move_to(points[2] + UP * 0.6)
        reddit_label = make_body("I saw that on Reddit").scale(0.45).move_to(points[3] + DOWN * 0.6)
        engineer_label = make_body("Trust me,\nI'm an engineer").scale(0.5).move_to(points[4] + UP * 0.7)

        cursor = Dot(point=points[0], color=VP_GOLD)

        self.play(Create(axis), Create(ticks))
        self.play(FadeIn(math_label))
        self.play(FadeIn(cursor))
        self.play(FadeIn(do_label), cursor.animate.move_to(points[1]))
        self.play(FadeIn(know_label), cursor.animate.move_to(points[2]))
        self.play(FadeIn(reddit_label), cursor.animate.move_to(points[3]))
        self.play(FadeIn(engineer_label), cursor.animate.move_to(points[4]))
        self.wait()