from pathlib import Path
import sys
import numpy as np
import random

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *


from common.styles.theme import *
from common.utils.base_scene import VPScene


class Scene012Confidence(VPScene):
    def construct(self):
        random.seed(7)
        np.random.seed(7)

        # ---------------------------
        # Phase 1: Coverage graph
        # ---------------------------
        title = make_title("Coverage Builds Confidence").scale(0.85)

        axes = Axes(
            x_range=[0, 10, 1],
            y_range=[0, 10, 1],
            x_length=8.5,
            y_length=4.8,
            axis_config={"color": WHITE},
            tips=False,
        )
        axes.shift(DOWN * 0.4)

        x_label = make_body("Tests / Time").scale(0.45).next_to(axes.x_axis, DOWN, buff=0.35)
        y_label = make_body("Coverage").scale(0.45).rotate(PI / 2).next_to(axes.y_axis, LEFT, buff=0.35)

        def coverage_func(x):
            return 8.2 * (1 - np.exp(-0.42 * x))

        sample_x = [0.8, 1.3, 1.9, 2.6, 3.2, 4.0, 4.9, 5.9, 7.1, 8.3]
        xs = [0] + sample_x
        ys = [0] + [coverage_func(x) for x in sample_x]

        step_points = []
        for i in range(len(xs) - 1):
            x0, y0 = xs[i], ys[i]
            x1, y1 = xs[i + 1], ys[i + 1]

            p0 = axes.c2p(x0, y0)
            p1 = axes.c2p(x1, y0)  # horizontal
            p2 = axes.c2p(x1, y1)  # vertical

            step_points.extend([p0, p1, p2])

        graph = VMobject(color=GOLD, stroke_width=5)
        graph.set_points_as_corners(step_points)
        # graph.make_smooth()

        dots = VGroup(*[
            Dot(
                axes.c2p(x, coverage_func(x)),
                radius=0.05,
                color=BLUE,
            )
            for x in sample_x
        ])

        plateau_hint = DashedLine(
            start=axes.c2p(0, 9),
            end=axes.c2p(9.2, 9),
            color=GRAY_B,
            dash_length=0.12,
            dashed_ratio=0.5,
            stroke_width=2,
        )

        self.play(Write(title), run_time=1.5)
        self.play(title.animate.to_edge(UP), run_time=0.8)

        self.play(Create(axes), FadeIn(x_label), FadeIn(y_label), run_time=1.0)
        self.play(FadeIn(plateau_hint), run_time=0.5)
        self.play(Create(graph), run_time=2.0)

        for dot in dots:
            self.play(FadeIn(dot, scale=0.7), run_time=0.12)
        self.wait(0.8)

        # ---------------------------
        # Transition
        # ---------------------------
        graph_group = VGroup(axes, x_label, y_label, graph, dots, plateau_hint)
        self.play(
            graph_group.animate.scale(0.55).to_corner(UL).shift(DOWN * 0.3 + RIGHT * 0.2),
            run_time=1.0,
        )

        # ---------------------------
        # Phase 2: Puzzle / missing piece
        # ---------------------------
        rows = 4
        cols = 5
        tile_size = 0.75
        gap = 0.08

        positions = []
        tiles = []

        grid_width = cols * tile_size + (cols - 1) * gap
        grid_height = rows * tile_size + (rows - 1) * gap
        grid_origin = RIGHT * 1.7 + DOWN * 0.2

        missing_rc = (3, 4)

        for r in range(rows):
            for c in range(cols):
                x = (c - (cols - 1) / 2) * (tile_size + gap)
                y = ((rows - 1) / 2 - r) * (tile_size + gap)
                pos = grid_origin + RIGHT * x + UP * y
                positions.append((r, c, pos))

        filled_tiles = VGroup()
        outlines = VGroup()

        for r, c, pos in positions:
            outline = Square(side_length=tile_size, color=GRAY_B, stroke_width=2)
            outline.move_to(pos)
            outlines.add(outline)

            if (r, c) != missing_rc:
                tile = Square(
                    side_length=tile_size,
                    color=GOLD,
                    fill_color=GOLD,
                    fill_opacity=0.9,
                    stroke_width=1.5,
                )
                tile.move_to(pos)
                tiles.append(tile)
                filled_tiles.add(tile)

        missing_pos = [pos for r, c, pos in positions if (r, c) == missing_rc][0]

        missing_outline = Square(
            side_length=tile_size,
            color=RED,
            stroke_width=3,
        ).move_to(missing_pos)

        glow = Square(
            side_length=tile_size * 1.08,
            color=RED,
            stroke_width=6,
        ).move_to(missing_pos).set_opacity(0.25)

        self.play(FadeIn(outlines), run_time=0.8)

        fill_order = list(range(len(filled_tiles)))
        random.shuffle(fill_order)

        for idx in fill_order:
            self.play(FadeIn(filled_tiles[idx], scale=0.8), run_time=0.08)

        self.wait(0.5)

        self.play(
            Create(missing_outline),
            FadeIn(glow),
            run_time=0.6,
        )
        self.play(
            Indicate(missing_outline, color=RED, scale_factor=1.08),
            run_time=0.8,
        )

        self.wait(1.5)

        late_piece = Square(
            side_length=tile_size,
            color=BLUE,
            fill_color=BLUE,
            fill_opacity=0.9,
            stroke_width=1.5,
        )
        late_piece.move_to(RIGHT * 5 + DOWN * 2)

        self.play(FadeIn(late_piece), run_time=0.4)
        self.play(late_piece.animate.move_to(missing_pos).scale(1.1), run_time=0.8, rate_func=rush_from)
        self.play(late_piece.animate.scale(1/1.1).set_color(GOLD), run_time=0.1)
        self.wait(0.3)