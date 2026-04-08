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


class Scene021ConstraintRandomTesting(VPScene):
    def construct(self):
        title = make_subtitle("Absence of evidence\n\t\t\tis not\nevidence of absence")

        self.play(Write(title), run_time=3)
        self.wait()