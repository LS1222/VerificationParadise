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


class Scene016InputSpace(VPScene):
    def construct(self):
        random.seed(7)
        np.random.seed(7)

        # -------------------------------------------------
        # 1. Single bit
        # -------------------------------------------------
        bit = Dot(radius=0.045, stroke_width=0)
        bit.set_fill(BLUE, opacity=1)
        bit.move_to(ORIGIN)

        self.play(FadeIn(bit), run_time=0.5)

        for _ in range(3):
            self.play(
                bit.animate.shift(UP).set_fill(RED),
                run_time=0.5,
            )
            self.play(
                bit.animate.shift(DOWN).set_fill(BLUE),
                run_time=0.5,
            )

        self.wait(0.2)

        # -------------------------------------------------
        # 2. Expand to 32 bits
        # -------------------------------------------------
        bits = VGroup()
        NUM_OF_BITS = 32
        dx = 0.15

        for i in range(NUM_OF_BITS):
            b = Dot(radius=0.045, color=BLUE, stroke_width=0)
            b.move_to(ORIGIN)
            b.shift(RIGHT * (i + 1) * dx)

            if random.random() > 0.5:
                b.set_fill(RED, opacity=1)

            bits.add(b)

        self.play(
            ReplacementTransform(bit, bits[0]),
            LaggedStart(*[FadeIn(bits[i]) for i in range(1, NUM_OF_BITS)], lag_ratio=0.1),
            run_time=1.2,
        )

        # -------------------------------------------------
        # 3. Oscillation
        # -------------------------------------------------
        def randomize_bits():
            anims = []
            for b in bits:
                color = BLUE if random.random() < 0.5 else RED
                shift = DOWN if color == BLUE else UP

                if b.get_fill_color() != color:
                    anims.append(
                        b.animate.shift(shift).set_fill(color, opacity=1)
                    )
            return anims

        for _ in range(4):
            self.play(*randomize_bits(), run_time=0.5)

        # -------------------------------------------------
        # 4. Freeze state + binary label
        # -------------------------------------------------
        state = []
        freeze_anims = []

        for b in bits:
            v = random.randint(0, 1)
            state.append(str(v))
            color = RED if v else BLUE
            freeze_anims.append(
                b.animate.move_to(b.get_center()[0] * RIGHT + b.get_center()[1] * UP)
                .set_fill(color, opacity=1)
            )

        binary_text = Text(
            "".join(state[:16]) + "...",
            font_size=26,
            color=WHITE,
        ).next_to(bits, DOWN, buff=0.45)

        self.play(*freeze_anims, FadeIn(binary_text), run_time=0.7)
        self.wait(0.6)

        # -------------------------------------------------
        # 5. Resume + new state
        # -------------------------------------------------
        self.play(FadeOut(binary_text), run_time=0.3)

        for _ in range(3):
            self.play(*randomize_bits(), run_time=0.5)

        new_state = []
        freeze2 = []
        for b in bits:
            v = random.randint(0, 1)
            new_state.append(str(v))
            color = RED if v else BLUE
            freeze2.append(b.animate.set_fill(color, opacity=1))

        binary_text2 = Text(
            "".join(new_state[:16]) + "...",
            font_size=26,
            color=WHITE,
        ).next_to(bits, DOWN, buff=0.45)

        self.play(*freeze2, FadeIn(binary_text2), run_time=0.7)
        self.wait(1.0)