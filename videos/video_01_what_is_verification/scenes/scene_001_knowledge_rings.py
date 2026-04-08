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


class Scene001Knowledge(VPScene):
    def construct(self):
        title = make_title("Types of Knowledge")

        circles = VGroup(
            Circle(radius=1.0, color=VP_BLUE),
            Circle(radius=1.8, color=BLUE_E),
            Circle(radius=2.6, color=BLUE_D),
        )

        circles[0].shift(DOWN * 1.0)
        circles[1].shift(DOWN * 0.5)

        labels = VGroup(
            Text("Knowns").scale(0.4),
            Text("Known Unknowns").scale(0.4),
            Text("Unknown Unknowns").scale(0.4),
        )

        examples = VGroup(
            Text("2+2=4").scale(0.6),
            Text("Your name").scale(0.6),
            Text("Future jobs").scale(0.6),
            Text("Bug in code").scale(0.6),
            Text("Law of physics").scale(0.6),
            Text("Coca Cola recipe").scale(0.6),
            Text("314th digit of π").scale(0.6),
            Text("The powerhouse of the cell").scale(0.6),
            Text("Number of stars in the galaxy").scale(0.6),
        )

        labels[0].move_to(circles[0].get_center())
        labels[1].move_to(circles[1].get_top()).shift(DOWN * 0.75)
        labels[2].move_to(circles[2].get_top()).shift(DOWN * 0.75)

        # Scatter examples around the outer circle.
        examples[0].move_to(circles[2].get_center()).shift(LEFT  * 5.0).shift(UP   * 1.2)
        examples[1].move_to(circles[1].get_center()).shift(LEFT  * 4.0).shift(DOWN * 1.0)
        examples[2].move_to(circles[0].get_top   ()).shift(LEFT  * 6.0)
        examples[3].move_to(circles[2].get_center()).shift(RIGHT * 4.0).shift(DOWN * 1.1)
        examples[4].move_to(circles[1].get_center()).shift(RIGHT * 5.0).shift(UP   * 1.25)
        examples[5].move_to(circles[2].get_top   ()).shift(RIGHT * 4.6).shift(DOWN * 0.8)
        examples[6].move_to(circles[2].get_bottom()).shift(LEFT  * 5.0)
        examples[7].move_to(circles[2].get_top   ()).shift(LEFT  * 4.5).shift(DOWN * 0.5)
        examples[8].move_to(circles[2].get_bottom()).shift(RIGHT * 4.2)

        self.play(Write(title), run_time=2)
        self.play(title.animate.to_edge(UP))
        self.wait()

        self.play(Create(circles))
        self.play(Write(labels))
        self.wait()

        self.play(FadeIn(examples[1]))
        self.play(FadeIn(examples[0]))
        self.play(FadeIn(examples[7]))
        self.play(FadeIn(examples[5]))
        self.play(FadeIn(examples[8]))
        self.play(FadeIn(examples[6]))
        self.play(FadeIn(examples[4]))
        self.play(FadeIn(examples[2]))
        self.play(FadeIn(examples[3]))
        self.wait()