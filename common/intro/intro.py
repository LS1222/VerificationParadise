from manim import *

class VPIntro(Scene):
    def construct(self):
        self.camera.background_color = "#0F1017"

        GOLD = "#D4A017"
        PURPLE = "#7A3FE0"
        WHITE = "#F5F5F5"

        # Logo
        logo = ImageMobject("assets/branding/logo.png")
        logo.set_height(3.6)
        logo.move_to(UP * 0.4)

        # Rings
        ring1 = Circle(radius=2.5, color=GOLD, stroke_width=8)
        ring2 = Circle(radius=3.0, color=PURPLE, stroke_width=6)
        ring3 = Circle(radius=3.4, color=WHITE, stroke_width=3)

        ring2.stretch(0.72, dim=1)
        ring3.stretch(0.48, dim=1)
        ring3.rotate(PI / 6)

        # Title
        title = Text(
            "Verification Paradise",
            font_size=36,
            color=WHITE,
            weight=BOLD
        )
        title.next_to(logo, DOWN, buff=0.7)

        subtitle = Text(
            "The Tree of Knowledge",
            font_size=22,
            color="#CCCCCC"
        )
        subtitle.next_to(title, DOWN, buff=0.2)

        # Stage 1: draw rings
        self.play(
            Create(ring1),
            Create(ring2),
            Create(ring3),
            run_time=2
        )

        # Stage 2: show logo
        self.play(
            FadeIn(logo, scale=1.1),
            run_time=1
        )

        # Stage 3: show text
        self.play(
            Write(title),
            FadeIn(subtitle, shift=0.2 * UP),
            run_time=1
        )

        # Stage 4: rotate rings
        self.play(
            Rotate(ring1, angle=PI / 3),
            Rotate(ring2, angle=-PI / 4),
            Rotate(ring3, angle=PI / 5),
            run_time=2
        )

        self.wait(1)

        # Stage 5: fade out
        self.play(
            FadeOut(subtitle),
            FadeOut(title),
            FadeOut(logo),
            FadeOut(ring1),
            FadeOut(ring2),
            FadeOut(ring3),
            run_time=1
        )