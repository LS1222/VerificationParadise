# common/utils/base_scene.py

from manim import *

class VPScene(Scene):
    def setup(self):
        self.camera.background_color = BLACK