from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *

# styles

from common.styles.theme import *

# base scene
from common.utils.base_scene import VPScene


class Scene010StatisticalEvidence(VPScene):
    def construct(self):
        title = make_subtitle("Statistical Evidence!").scale(1.8)

        self.play(Write(title), run_time=1.5)
        self.wait()