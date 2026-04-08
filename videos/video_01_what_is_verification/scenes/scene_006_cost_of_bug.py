from pathlib import Path
import sys
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *

from common.styles.colors import *
from common.styles.theme import *
from common.utils.base_scene import VPScene


class Scene006BugCost(VPScene):
    def construct(self):
        title = make_title("The Cost of a Bug")

        axes = Axes(
            x_range=[0, 6, 1],
            y_range=[0, np.log10(130), 1],
            x_length=10,
            y_length=5.5,
            axis_config={"color": VP_WHITE},
            tips=False,
        )

        y_label = make_body("Cost").scale(0.45)
        y_label.next_to(axes.y_axis, LEFT, buff=0.35).rotate(PI / 2)

        stage_names = ["Architecture", "RTL", "Physical Design", "Fabrication", "Production"]
        x_vals = [1, 2, 3, 4, 5]
        y_low = [1, 4, 12, 24, 96]
        y_high = [1, 5, 15, 30, 120]

        stage_labels = VGroup(*[
            make_body(name).scale(0.35).next_to(axes.c2p(x, 0), DOWN, buff=0.25)
            for name, x in zip(stage_names, x_vals)
        ])

        points_low = [axes.c2p(x, np.log10(y)) for x, y in zip(x_vals, y_low)]
        points_high = [axes.c2p(x, np.log10(y)) for x, y in zip(x_vals, y_high)]

        low_dots = VGroup(*[
            Dot(p, color=VP_BLUE, radius=0.05) for p in points_low
        ])
        high_dots = VGroup(*[
            Dot(
                p,
                color=VP_RED if i == len(points_high) - 1 else VP_GOLD,
                radius=0.05 if i < len(points_high) - 1 else 0.07,
            )
            for i, p in enumerate(points_high)
        ])

        cost_labels = VGroup(*[
            make_body(txt).scale(0.32).next_to(axes.c2p(x, np.log10(y)), UP, buff=0.12)
            for txt, x, y in zip(["1x", "5x", "15x", "30x", "100x+"], x_vals, y_high)
        ])

        segments_low = [
            Line(points_low[i], points_low[i + 1], color=VP_BLUE, stroke_width=4)
            for i in range(len(points_low) - 1)
        ]

        segments_high = [
            Line(points_high[i], points_high[i + 1], color=VP_RED, stroke_width=4)
            for i in range(len(points_high) - 1)
        ]

        areas = [
            Polygon(
                points_low[i],
                points_low[i + 1],
                points_high[i + 1],
                points_high[i],
                color=VP_GOLD,
                fill_opacity=0.85,
                stroke_width=0,
            )
            for i in range(len(points_low) - 1)
        ]

        dotted_line = DashedLine(
            start=UP * 2.5,
            end=DOWN * 3.5,
            dash_length=0.1,
            dashed_ratio=0.5,
            color=VP_WHITE,
        )
        dotted_line.shift(RIGHT * 0.85)

        pre_label = make_body("Pre-silicon").scale(0.5).next_to(dotted_line.get_bottom(), LEFT * 0.5, buff=0.2)
        post_label = make_body("Post-silicon").scale(0.5).next_to(dotted_line.get_bottom(), RIGHT * 0.5, buff=0.2)

        y_values_ticks = [1, 5, 15, 30, 100]
        y_ticks = VGroup()
        y_tick_labels = VGroup()

        for y in y_values_ticks:
            y_pos = axes.c2p(0, np.log10(y))

            tick = Line(
                y_pos + LEFT * 0.1,
                y_pos + RIGHT * 0.1,
                color=VP_WHITE,
                stroke_width=2,
            )
            label = make_body(f"{y}x").scale(0.3).next_to(y_pos, LEFT, buff=0.15)

            y_ticks.add(tick)
            y_tick_labels.add(label)

        left_box = SurroundingRectangle(
            VGroup(stage_labels[0], stage_labels[1], pre_label),
            color=VP_GREEN,
            buff=0.18,
        )

        self.play(Write(title), run_time=2)
        self.play(title.animate.to_edge(UP))

        self.play(Create(axes), FadeIn(y_label))
        self.play(FadeIn(stage_labels), run_time=1.2)
        self.play(Create(dotted_line))
        self.play(FadeIn(pre_label), FadeIn(post_label))

        self.play(
            FadeIn(low_dots[0]),
            FadeIn(high_dots[0]),
            FadeIn(cost_labels[0]),
            FadeIn(y_ticks[0]),
            FadeIn(y_tick_labels[0]),
        )
        self.wait(0.2)

        for i in range(len(segments_low)):
            self.play(
                Create(segments_low[i]),
                Create(segments_high[i]),
                FadeIn(areas[i]),
                FadeIn(low_dots[i + 1]),
                FadeIn(high_dots[i + 1]),
                FadeIn(cost_labels[i + 1]),
                FadeIn(y_ticks[i + 1]),
                FadeIn(y_tick_labels[i + 1]),
                run_time=0.9,
            )

        self.wait()

        self.play(
            Indicate(high_dots[-1], color=VP_RED),
            Indicate(cost_labels[-1], color=VP_RED),
        )
        self.wait()

        self.play(Create(left_box))
        self.wait()