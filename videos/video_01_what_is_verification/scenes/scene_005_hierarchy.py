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


class Scene005Hierarchy(VPScene):
    def construct(self):
        title = make_title("Layers of Engineering")

        math_box = Rectangle(width=7.0, height=0.9, color=VP_BLUE)
        math_label = make_body("Mathematics").scale(0.6).move_to(math_box)

        physics_box = Rectangle(width=3.2, height=0.9, color=BLUE_D)
        physics_label = make_body("Physics").scale(0.55).move_to(physics_box)

        cs_box = Rectangle(width=3.2, height=0.9, color=BLUE_E)
        cs_label = make_body("Computer Science").scale(0.55).move_to(cs_box)

        hardware_box = Rectangle(width=5.2, height=0.9, color=VP_GOLD)
        hardware_label = make_body("Hardware").scale(0.6).move_to(hardware_box)

        software_box = Rectangle(width=4.2, height=0.8, color=GRAY_B)
        software_label = make_body("Software").scale(0.55).move_to(software_box)

        math_group = VGroup(math_box, math_label).move_to(DOWN * 2.5)
        physics_group = VGroup(physics_box, physics_label)
        cs_group = VGroup(cs_box, cs_label)

        physics_group.next_to(math_group, UP, buff=0.5).shift(LEFT * 1.9)
        cs_group.next_to(math_group, UP, buff=0.5).shift(RIGHT * 1.9)

        hardware_group = VGroup(hardware_box, hardware_label).next_to(VGroup(physics_group, cs_group), UP, buff=0.5)
        software_group = VGroup(software_box, software_label).next_to(hardware_group, UP, buff=0.5)

        line_m_p = Line(math_box.get_top() + LEFT * 1.7, physics_box.get_bottom(), color=VP_WHITE)
        line_m_cs = Line(math_box.get_top() + RIGHT * 1.7, cs_box.get_bottom(), color=VP_WHITE)
        line_p_h = Line(physics_box.get_top(), hardware_box.get_bottom() + LEFT * 1.2, color=VP_WHITE)
        line_cs_h = Line(cs_box.get_top(), hardware_box.get_bottom() + RIGHT * 1.2, color=VP_WHITE)
        line_h_s = Line(hardware_box.get_top(), software_box.get_bottom(), color=VP_WHITE)

        self.play(Write(title), run_time=2)
        self.play(title.animate.to_edge(UP))

        self.play(Create(math_box), FadeIn(math_label))
        self.wait()

        self.play(Create(physics_box), FadeIn(physics_label), Create(cs_box), FadeIn(cs_label))
        self.play(Create(line_m_p), Create(line_m_cs))
        self.wait()

        self.play(Create(hardware_box), FadeIn(hardware_label))
        self.play(Create(line_p_h), Create(line_cs_h))
        self.wait()

        self.play(Create(software_box), FadeIn(software_label), Create(line_h_s))
        self.wait()