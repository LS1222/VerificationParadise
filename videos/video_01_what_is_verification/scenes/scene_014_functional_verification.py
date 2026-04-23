from pathlib import Path
import sys
import random
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *


from common.styles.theme import *
from common.utils.base_scene import VPScene


class Scene014FunctionalVerification(VPScene):
    def construct(self):
        random.seed(7)
        np.random.seed(7)

        title = make_title("Functional Verification").scale(0.9)

        self.play(Write(title), run_time=1.2)
        self.play(title.animate.to_edge(UP), run_time=0.8)

        num_nodes = 18
        node_min_r = 0.12
        node_max_r = 0.20

        x_min, x_max = -5.8, 5.8
        y_min, y_max = -3.0, 2.3

        max_edge_len = 2.5

        def generate_layout():
            positions = []
            radii = []

            tries = 0
            while len(positions) < num_nodes and tries < 10000:
                tries += 1

                r = random.uniform(node_min_r, node_max_r)
                p = np.array([
                    random.uniform(x_min + r, x_max - r),
                    random.uniform(y_min + r, y_max - r),
                    0.0,
                ])

                ok = True
                for q, rq in zip(positions, radii):
                    if np.linalg.norm(p - q) < (r + rq + 0.28):
                        ok = False
                        break

                if ok:
                    positions.append(p)
                    radii.append(r)

            if len(positions) != num_nodes:
                return None

            def segment_hits_any_other_circle(i, j):
                a = positions[i]
                b = positions[j]
                ab = b - a
                ab_norm_sq = np.dot(ab, ab)

                for k in range(num_nodes):
                    if k == i or k == j:
                        continue

                    c = positions[k]
                    t = np.dot(c - a, ab) / ab_norm_sq
                    t = np.clip(t, 0.0, 1.0)
                    proj = a + t * ab
                    dist = np.linalg.norm(c - proj)

                    if dist < radii[k] + 0.06:
                        return True

                return False

            valid_edges = []
            for i in range(num_nodes):
                for j in range(i + 1, num_nodes):
                    d = np.linalg.norm(positions[i] - positions[j])
                    if d <= max_edge_len and not segment_hits_any_other_circle(i, j):
                        valid_edges.append((d, i, j))

            if not valid_edges:
                return None

            neighbors = {i: [] for i in range(num_nodes)}
            for d, i, j in valid_edges:
                neighbors[i].append((d, j))
                neighbors[j].append((d, i))

            for i in neighbors:
                neighbors[i].sort(key=lambda t: t[0])

            # Connectivity check
            seen = set()
            stack = [0]
            while stack:
                v = stack.pop()
                if v in seen:
                    continue
                seen.add(v)
                for _, u in neighbors[v]:
                    if u not in seen:
                        stack.append(u)

            if len(seen) != num_nodes:
                return None

            return positions, radii, valid_edges, neighbors

        layout = None
        for _ in range(100):
            layout = generate_layout()
            if layout is not None:
                break

        if layout is None:
            raise ValueError("Could not generate a connected local graph.")

        positions, radii, valid_edges, neighbors = layout

        nodes = VGroup(*[
            Circle(
                radius=r,
                color=BLUE,
                stroke_width=3,
            ).move_to(p)
            for p, r in zip(positions, radii)
        ])

        self.play(
            LaggedStart(*[FadeIn(node, scale=0.8) for node in nodes], lag_ratio=0.04),
            run_time=1.3,
        )
        self.wait(0.4)

        connected = set()
        remaining = set(range(len(nodes)))

        start = random.randrange(len(nodes))
        connected.add(start)
        remaining.remove(start)

        chosen_edges = []

        while remaining:
            candidate = None

            for node in list(remaining):
                for d, nbr in neighbors[node]:
                    if nbr in connected:
                        candidate = (d, node, nbr)
                        break
                if candidate is not None:
                    break

            if candidate is None:
                cut_edges = []
                for d, i, j in valid_edges:
                    if (i in connected and j in remaining) or (j in connected and i in remaining):
                        cut_edges.append((d, i, j))

                if not cut_edges:
                    break

                candidate = min(cut_edges, key=lambda t: t[0])

            _, a, b = candidate
            chosen_edges.append((a, b))

            connected.add(a)
            connected.add(b)
            remaining.discard(a)
            remaining.discard(b)

        edge_mobjects = VGroup()

        connected_nodes = {start}
        self.play(nodes[start].animate.set_color(GOLD), run_time=0.25)

        for a, b in chosen_edges:
            line = Line(
                nodes[a].get_center(),
                nodes[b].get_center(),
                color=GOLD,
                stroke_width=3,
            )
            edge_mobjects.add(line)

            anims = [Create(line)]

            if a not in connected_nodes:
                anims.append(nodes[a].animate.set_color(GOLD))
                connected_nodes.add(a)

            if b not in connected_nodes:
                anims.append(nodes[b].animate.set_color(GOLD))
                connected_nodes.add(b)

            self.play(*anims, run_time=0.28)
        self.wait()