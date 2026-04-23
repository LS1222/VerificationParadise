from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *

from common.styles.theme import *
from common.utils.base_scene import VPScene


class Scene018DirectTesting(VPScene):
    def construct(self):
        # ----------------------------
        # Title
        # ----------------------------
        title = make_title("Directed Testing").scale(0.9)

        self.play(Write(title), run_time=1.0)
        self.wait(0.4)
        self.play(FadeOut(title), run_time=0.4)

        # ----------------------------
        # Partition map
        # ----------------------------
        rect_w = 8.6
        rect_h = 4.8

        domain = Rectangle(
            width=rect_w,
            height=rect_h,
            color=WHITE,
            stroke_width=3,
        )

        x0, y0, _ = domain.get_center()
        left = x0 - rect_w / 2
        right = x0 + rect_w / 2
        bottom = y0 - rect_h / 2
        top = y0 + rect_h / 2

        v1_x = x0 - 1.8
        v2_x = x0 + 0.7
        h1_y = y0 + 0.8
        h2_y = y0 - 1.0

        def cell(xl, xr, yb, yt, color):
            r = Rectangle(
                width=xr - xl,
                height=yt - yb,
                stroke_width=0,
                fill_color=color,
                fill_opacity=0.18,
            )
            r.move_to([(xl + xr) / 2, (yb + yt) / 2, 0])
            return r

        fills = VGroup(
            cell(left, v1_x, h1_y, top, BLUE),
            cell(left, v1_x, bottom, h1_y, GREEN),
            cell(v1_x, v2_x, bottom, top, GOLD),
            cell(v2_x, right, h2_y, top, RED),
            cell(v2_x, right, bottom, h2_y, PURPLE),
        )

        lines = VGroup(
            Line([v1_x, bottom, 0], [v1_x, top, 0], color=WHITE, stroke_width=2),
            Line([v2_x, bottom, 0], [v2_x, top, 0], color=WHITE, stroke_width=2),
            Line([left, h1_y, 0], [v1_x, h1_y, 0], color=WHITE, stroke_width=2),
            Line([v2_x, h2_y, 0], [right, h2_y, 0], color=WHITE, stroke_width=2),
        )

        partition_map = VGroup(domain, fills, lines)

        self.play(Create(domain), FadeIn(fills), Create(lines), run_time=1.0)
        self.wait(0.3)

        # ----------------------------
        # Directed test picks
        # ----------------------------
        test_points = [
            np.array([v1_x + 0.55, h1_y + 0.45, 0]),   # upper left
            np.array([v1_x + 1.35, y0 + 0.0, 0]),      # center band
            np.array([right - 0.55, top - 0.45, 0]),   # overflow-ish corner
            np.array([x0 - 0.2, bottom + 0.55, 0]),    # bottom band
            np.array([right - 1.0, h2_y - 0.45, 0]),   # lower right
        ]

        test_labels_text = [
            "0 + 0 = 0",
            "1 + 1 = 2",
            "MAX + 1 = 0",
            "0x7FFFFFFF + 1",
            "MIN + MAX",
        ]

        markers = VGroup()

        for p, txt in zip(test_points, test_labels_text):
            dot = Dot(point=p, radius=0.07, color=GOLD)
            ring = Circle(radius=0.16, color=GOLD, stroke_width=2).move_to(p)
            check = Text("✓", font_size=28, color=GREEN).next_to(dot, UR, buff=0.08)
            label = make_body(txt).scale(0.42).next_to(dot, RIGHT, buff=0.22)

            self.play(FadeIn(dot, scale=0.5), Create(ring), run_time=0.25)
            self.play(Indicate(dot, color=GOLD, scale_factor=1.3), run_time=0.2)
            self.play(FadeIn(label), run_time=0.25)
            self.play(FadeIn(check), run_time=0.2)
            self.wait(0.25)
            self.play(FadeOut(label), run_time=0.2)

            markers.add(dot, ring, check)

        self.wait(0.4)

        # ----------------------------
        # Zoom out + limitation
        # ----------------------------
        untouched = Rectangle(
            width=rect_w,
            height=rect_h,
            color=WHITE,
            stroke_width=0,
            fill_color=BLACK,
            fill_opacity=0.45,
        ).move_to(domain)

        untouched.set_z_index(5)
        domain.set_z_index(1)
        fills.set_z_index(2)
        lines.set_z_index(3)
        markers.set_z_index(6)

        flaw_text = make_body("Tests what you thought of").scale(0.6).set_color(RED)
        flaw_text.to_edge(DOWN).shift(UP * 0.4)
        flaw_text.set_z_index(7)

        self.play(
            FadeIn(untouched),
            partition_map.animate.scale(0.95),
            markers.animate.scale(0.95),
            run_time=0.8,
        )

        self.play(FadeIn(flaw_text), run_time=0.5)
        self.wait(0.8)

        final_text = make_body("What about everything else?").scale(0.65)
        final_text.move_to(flaw_text)
        final_text.set_z_index(7)

        self.play(Transform(flaw_text, final_text), run_time=0.5)
        self.wait()