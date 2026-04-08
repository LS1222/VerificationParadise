# common/utils/base_scene.py

from manim import *
from common.styles.colors import BG_DARK

class VPScene(Scene):
    def setup(self):
        self.camera.background_color = BG_DARK