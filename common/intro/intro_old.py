from manim import *
import numpy as np

class VPIntro(Scene):
    def construct(self):
        self.camera.background_color = "#0f0f14"

        # ---------- Colors ----------
        GOLD = "#d9a21b"
        PURPLE = "#6d3ccf"
        LIGHT_PURPLE = "#9b6cff"
        WHITE = "#f3f3f3"
        RED_EYE = "#d94b4b"

        # ---------- Logo ----------
        logo = ImageMobject("/mnt/data/Logo.png")
        logo.set_height(3.6)
        logo.set_z_index(10)

        # ---------- Glow behind logo ----------
        glow = Circle(radius=1.6)
        glow.set_fill(PURPLE, opacity=0.18)
        glow.set_stroke(width=0)
        glow.set_z_index(1)

        glow2 = Circle(radius=2.15)
        glow2.set_fill(GOLD, opacity=0.08)
        glow2.set_stroke(width=0)
        glow2.set_z_index(0)

        # ---------- Ophanim rings ----------
        rings = VGroup()
        ring_radii = [2.2, 2.8, 3.45]

        for r in ring_radii:
            ring = Circle(radius=r)
            ring.set_stroke(color=WHITE, width=2, opacity=0.55)
            rings.add(ring)

        # Slight tilt illusion by scaling different axes
        rings[0].stretch(0.72, dim=1)
        rings[1].stretch(0.50, dim=1).rotate(PI / 5)
        rings[2].stretch(0.34, dim=1).rotate(-PI / 4)

        rings.set_z_index(3)

        # ---------- Eyes / orbiting nodes ----------
        orbiters = VGroup()
        orbit_data = [
            (rings[0], 0.10, WHITE),
            (rings[0], 2.30, RED_EYE),
            (rings[1], 1.20, WHITE),
            (rings[1], 3.90, RED_EYE),
            (rings[2], 0.60, WHITE),
            (rings[2], 2.70, RED_EYE),
        ]

        for ring, alpha, color in orbit_data:
            p = ring.point_from_proportion(alpha / TAU)
            eye = Dot(point=p, radius=0.055, color=color)
            eye.set_z_index(6)
            orbiters.add(eye)

        # ---------- Title ----------
        title = Text(
            "Verification Paradise",
            font_size=40,
            color=WHITE,
            weight=BOLD,
        ).next_to(logo, DOWN, buff=0.55)
        title.set_z_index(12)

        subtitle = Text(
            "Episode 1 • What is Verification?",
            font_size=24,
            color=LIGHT_GREY,
        ).next_to(title, DOWN, buff=0.18)
        subtitle.set_z_index(12)

        # ---------- Initial state ----------
        logo.scale(0.85)
        logo.set_opacity(0)
        glow.scale(0.7).set_opacity(0)
        glow2.scale(0.7).set_opacity(0)
        rings.set_opacity(0)
        orbiters.set_opacity(0)
        title.set_opacity(0)
        subtitle.set_opacity(0)

        # ---------- Appear ----------
        self.play(
            FadeIn(glow, scale=1.4),
            FadeIn(glow2, scale=1.6),
            run_time=1.2,
        )

        self.play(
            LaggedStart(*[Create(r) for r in rings], lag_ratio=0.18),
            run_time=2.0
        )

        self.play(
            FadeIn(orbiters, shift=0.1 * UP),
            FadeIn(logo, scale=1.08),
            logo.animate.scale(1 / 0.85),
            run_time=1.5
        )

        # ---------- Orbit animation ----------
        def make_orbit_updater(ring, speed):
            def updater(mob, dt):
                mob.rotate(speed * dt, about_point=ORIGIN)
            return updater

        # Instead of moving dots independently on parametric paths,
        # attach them visually to rotating ring groups by rotating around center.
        # Use mixed speeds for subtle sacred-machine feeling.
        rings[0].add_updater(make_orbit_updater(rings[0], 0.18))
        rings[1].add_updater(make_orbit_updater(rings[1], -0.11))
        rings[2].add_updater(make_orbit_updater(rings[2], 0.08))

        orbiters[0].add_updater(make_orbit_updater(orbiters[0], 0.18))
        orbiters[1].add_updater(make_orbit_updater(orbiters[1], 0.18))
        orbiters[2].add_updater(make_orbit_updater(orbiters[2], -0.11))
        orbiters[3].add_updater(make_orbit_updater(orbiters[3], -0.11))
        orbiters[4].add_updater(make_orbit_updater(orbiters[4], 0.08))
        orbiters[5].add_updater(make_orbit_updater(orbiters[5], 0.08))

        # ---------- Lock / alignment pulse ----------
        pulse_ring = Circle(radius=3.7)
        pulse_ring.set_stroke(GOLD, width=4, opacity=0.85)
        pulse_ring.set_z_index(8)

        self.play(
            FadeIn(title, shift=0.2 * UP),
            FadeIn(subtitle, shift=0.15 * UP),
            run_time=1.0
        )

        self.wait(0.8)

        self.play(
            ShowPassingFlash(pulse_ring.copy().scale(0.95), time_width=0.45),
            logo.animate.scale(1.03),
            glow.animate.set_opacity(0.24),
            run_time=0.7
        )
        self.play(
            logo.animate.scale(1 / 1.03),
            glow.animate.set_opacity(0.18),
            run_time=0.4
        )

        self.wait(1.5)

        # ---------- Transition out ----------
        self.play(
            FadeOut(title, shift=0.15 * DOWN),
            FadeOut(subtitle, shift=0.15 * DOWN),
            FadeOut(orbiters, scale=0.9),
            FadeOut(rings, scale=0.95),
            FadeOut(glow, scale=1.1),
            FadeOut(glow2, scale=1.15),
            logo.animate.scale(1.08).set_opacity(0),
            run_time=1.4
        )