"""
================================================================================
EIGENVALUES AND EIGENVECTORS OF A 2x2 MATRIX
College Linear Algebra (M3) Educational Math Animation
================================================================================
Student Name: Prem Ludhani
Student ID:   E25B070805
Matrix:       A = [[2, 1], [1, 2]]
Video Spec:   1080p 60fps, 16:9 Aspect Ratio
Duration:     ~5 minutes 22 seconds (Strictly under 6 minutes)
Framework:    Manim Community Edition (Python)

Render Commands:
----------------
Full 5-minute Video (1080p 60fps):
    manim -pqh eigenvalues_animation.py EigenvaluesVideo

Fast Preview (480p 15fps):
    manim -pql eigenvalues_animation.py EigenvaluesVideo

Render Individual Scenes:
    manim -pqh eigenvalues_animation.py Scene1Opening
    manim -pqh eigenvalues_animation.py Scene2Concept
    manim -pqh eigenvalues_animation.py Scene3VisualIntuition
    manim -pqh eigenvalues_animation.py Scene4WorkedExample
    manim -pqh eigenvalues_animation.py Scene5GeometricInterpretation
    manim -pqh eigenvalues_animation.py Scene6SummaryCredits
================================================================================
"""

import numpy as np
from manim import *

# ------------------------------------------------------------------------------
# GLOBAL CONFIGURATION & COLOR PALETTE
# ------------------------------------------------------------------------------
config.background_color = "#0e1117"  # Elegant dark slate background
config.pixel_height = 1080
config.pixel_width = 1920
config.frame_rate = 60

# Consistent Color Coding
COLOR_A = "#3B82F6"          # Matrix A: Blue
COLOR_V = "#FBBF24"          # Eigenvector v / v1: Yellow
COLOR_LAMBDA = "#10B981"     # Eigenvalue lambda / v2: Green
COLOR_U = "#EF4444"          # Non-eigenvector u: Red/Orange
COLOR_TEXT = "#F8FAFC"       # Crisp White text
COLOR_SUBTEXT = "#94A3B8"    # Subdued Gray for labels and details
COLOR_CARD_BG = "#1e293b"    # Card background dark blue-gray


# ==============================================================================
# MASTER SCENE CLASS (Renders the entire ~5m 22s video sequentially)
# ==============================================================================
class EigenvaluesVideo(Scene):
    """
    Complete 6-Scene Educational Video on Eigenvalues & Eigenvectors.
    Target Duration: ~322 seconds (5 minutes 22 seconds, strictly under 6 minutes).
    Includes integrated voiceover cues in comments for precise audio syncing.
    """

    def construct(self):
        # Scene 1: Opening Frame & Hook (~40s)
        self.run_scene_1_opening()
        self.clear_scene()

        # Scene 2: Concept Intro (~45s)
        self.run_scene_2_concept()
        self.clear_scene()

        # Scene 3: Visual Intuition (~60s)
        self.run_scene_3_visual_intuition()
        self.clear_scene()

        # Scene 4: Worked Example (~102s)
        self.run_scene_4_worked_example()
        self.clear_scene()

        # Scene 5: Geometric Interpretation (~45s)
        self.run_scene_5_geometric_interpretation()
        self.clear_scene()

        # Scene 6: Summary & Credits (~30s)
        self.run_scene_6_summary_credits()

    def clear_scene(self):
        """Cleanly fade out all mobjects on screen between major scenes."""
        if len(self.mobjects) > 0:
            self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.2)
            self.wait(0.8)

    # --------------------------------------------------------------------------
    # SCENE 1: OPENING FRAME & HOOK (~40s)
    # --------------------------------------------------------------------------
    def run_scene_1_opening(self):
        # 1. Title & Student Metadata Card (~13s)
        # [VOICEOVER: "Welcome. In this video, we will explore one of the most foundational concepts in linear algebra: eigenvalues and eigenvectors of a 2x2 matrix."]
        course_tag = Text("COLLEGE LINEAR ALGEBRA (M3)", font_size=22, color=COLOR_A, weight=BOLD)
        course_tag.to_edge(UP, buff=0.8)

        main_title = Text("Eigenvalues & Eigenvectors (2x2)", font_size=40, weight=BOLD, color=COLOR_TEXT)
        main_title.next_to(course_tag, DOWN, buff=0.25)

        subtitle = Text("Geometric Transformations & Algebraic Foundations", font_size=22, color=COLOR_SUBTEXT)
        subtitle.next_to(main_title, DOWN, buff=0.2)

        # Student Information Box
        info_box = RoundedRectangle(corner_radius=0.2, width=8.6, height=1.9, color=COLOR_A, fill_color=COLOR_CARD_BG, fill_opacity=0.85)
        info_box.next_to(subtitle, DOWN, buff=0.5)

        student_name = Text("Student Name: Prem Ludhani", font_size=24, color=COLOR_V, weight=SEMIBOLD)
        student_id = Text("Student ID:   E25B070805", font_size=24, color=COLOR_LAMBDA, weight=SEMIBOLD)
        matrix_info = Text("Target Matrix: A = [[2, 1], [1, 2]]", font_size=22, color=COLOR_TEXT)

        student_info = VGroup(student_name, student_id, matrix_info).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        student_info.move_to(info_box.get_center())

        self.play(FadeIn(course_tag, shift=DOWN), Write(main_title), run_time=2.0)
        self.play(FadeIn(subtitle), FadeIn(info_box), FadeIn(student_info), run_time=1.5)
        # [VOICEOVER: "Presented by Prem Ludhani, ID E25B070805. We'll uncover how a matrix transforms 2D space and why certain directions are extraordinary."]
        self.wait(18.5)

        self.play(FadeOut(course_tag), FadeOut(main_title), FadeOut(subtitle), FadeOut(info_box), FadeOut(student_info), run_time=1.2)
        self.wait(1.8)

        # 2. Hook: 2D Grid Transformation (~27s)
        # [VOICEOVER: "When a matrix acts on 2D space, it warps the coordinate plane: scaling, shearing, and rotating vectors."]
        hook_title = Text("The Hook: What happens to vectors when space transforms?", font_size=26, color=COLOR_A, weight=SEMIBOLD)
        hook_title.to_edge(UP, buff=0.5)

        # Background fixed grid (faint reference)
        ref_plane = NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-3, 3, 1],
            background_line_style={"stroke_color": GRAY, "stroke_opacity": 0.15, "stroke_width": 1}
        )

        # Active transforming plane
        live_plane = NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-3, 3, 1],
            background_line_style={"stroke_color": BLUE_D, "stroke_opacity": 0.45, "stroke_width": 1.5},
            axis_config={"stroke_color": COLOR_SUBTEXT, "stroke_width": 2}
        )

        matrix_badge = VGroup(
            RoundedRectangle(corner_radius=0.15, width=3.2, height=1.1, color=COLOR_A, fill_color=COLOR_CARD_BG, fill_opacity=0.9),
            MathTex(r"A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}", font_size=28, color=COLOR_TEXT)
        )
        matrix_badge[1].move_to(matrix_badge[0].get_center())
        matrix_badge.to_edge(LEFT, buff=0.5).shift(UP * 2.0)

        self.play(Write(hook_title), Create(ref_plane), Create(live_plane), FadeIn(matrix_badge), run_time=2.0)
        # [VOICEOVER: "Consider several test vectors pointing in various directions on our Cartesian plane."]
        self.wait(3.0)

        # Create multiple test vectors
        test_u = Arrow(live_plane.c2p(0, 0), live_plane.c2p(1, 0), buff=0, color=COLOR_U, stroke_width=4)
        test_w = Arrow(live_plane.c2p(0, 0), live_plane.c2p(0, 1), buff=0, color=ORANGE, stroke_width=4)
        test_v1 = Arrow(live_plane.c2p(0, 0), live_plane.c2p(1, 1), buff=0, color=COLOR_V, stroke_width=5)
        test_v2 = Arrow(live_plane.c2p(0, 0), live_plane.c2p(1, -1), buff=0, color=COLOR_LAMBDA, stroke_width=5)

        self.play(GrowArrow(test_u), GrowArrow(test_w), GrowArrow(test_v1), GrowArrow(test_v2), run_time=2.0)
        # [VOICEOVER: "Now, let's apply the linear transformation defined by matrix A. Watch how each vector responds."]
        self.wait(3.5)

        # Linear transform: A = [[2, 1], [1, 2]]
        # u [1,0] -> [2,1]
        # w [0,1] -> [1,2]
        # v1 [1,1] -> [3,3]
        # v2 [1,-1] -> [1,-1]
        t_u = Arrow(live_plane.c2p(0, 0), live_plane.c2p(2, 1), buff=0, color=COLOR_U, stroke_width=4)
        t_w = Arrow(live_plane.c2p(0, 0), live_plane.c2p(1, 2), buff=0, color=ORANGE, stroke_width=4)
        t_v1 = Arrow(live_plane.c2p(0, 0), live_plane.c2p(3, 3), buff=0, color=COLOR_V, stroke_width=5)
        t_v2 = Arrow(live_plane.c2p(0, 0), live_plane.c2p(1, -1), buff=0, color=COLOR_LAMBDA, stroke_width=5)

        self.play(
            live_plane.animate.apply_matrix([[2, 1, 0], [1, 2, 0], [0, 0, 1]]),
            Transform(test_u, t_u),
            Transform(test_w, t_w),
            Transform(test_v1, t_v1),
            Transform(test_v2, t_v2),
            run_time=4.5
        )
        # [VOICEOVER: "Notice this striking phenomenon: most vectors rotate off their original line. But two special directions do not rotate at all!"]
        self.wait(4.0)

        observation_bar = RoundedRectangle(corner_radius=0.15, width=12.2, height=1.0, color=COLOR_V, fill_color=COLOR_CARD_BG, fill_opacity=0.92)
        observation_bar.to_edge(DOWN, buff=0.4)
        observation_text = Text("Observation: Most vectors rotate away. But two special directions STAY on their original line!", font_size=20, color=COLOR_TEXT)
        observation_text.move_to(observation_bar.get_center())

        self.play(FadeIn(observation_bar), Write(observation_text), run_time=1.5)
        # [VOICEOVER: "These special non-rotating directions are called the eigenvectors, and their stretch factors are the eigenvalues!"]
        self.wait(8.5)

    # --------------------------------------------------------------------------
    # SCENE 2: CONCEPT INTRO (~45s)
    # --------------------------------------------------------------------------
    def run_scene_2_concept(self):
        # [VOICEOVER: "Let's formalize this intuition. The core equation of eigenvalue problems is deceptively simple."]
        title = Text("The Fundamental Eigenvalue Equation", font_size=32, weight=BOLD, color=COLOR_A)
        title.to_edge(UP, buff=0.6)
        self.play(Write(title), run_time=1.5)
        self.wait(1.5)

        # Formal Equation: A v = lambda v
        # Split into distinct color-coded MathTex parts
        # [VOICEOVER: "A times vector v equals lambda times vector v. Let's break down each component."]
        eq_A = MathTex(r"A", font_size=56, color=COLOR_A)
        eq_v1 = MathTex(r"\mathbf{v}", font_size=56, color=COLOR_V)
        eq_equal = MathTex(r"=", font_size=56, color=COLOR_TEXT)
        eq_lambda = MathTex(r"\lambda", font_size=56, color=COLOR_LAMBDA)
        eq_v2 = MathTex(r"\mathbf{v}", font_size=56, color=COLOR_V)

        equation = VGroup(eq_A, eq_v1, eq_equal, eq_lambda, eq_v2).arrange(RIGHT, buff=0.18)
        equation.shift(UP * 1.5)

        self.play(Write(equation), run_time=2.5)
        self.wait(2.5)

        # Three Explanatory Cards
        # 1. Matrix A card
        card_A = RoundedRectangle(corner_radius=0.15, width=4.0, height=2.4, color=COLOR_A, fill_color=COLOR_CARD_BG, fill_opacity=0.9)
        txt_A_title = Text("Matrix A (2x2)", font_size=20, color=COLOR_A, weight=BOLD)
        txt_A_body = Text("Linear Transformation\nGenerally rotates & stretches\nvectors across the plane.", font_size=16, color=COLOR_SUBTEXT, line_spacing=0.8)
        content_A = VGroup(txt_A_title, txt_A_body).arrange(DOWN, buff=0.2).move_to(card_A.get_center())
        grp_A = VGroup(card_A, content_A)

        # 2. Eigenvector v card
        card_v = RoundedRectangle(corner_radius=0.15, width=4.0, height=2.4, color=COLOR_V, fill_color=COLOR_CARD_BG, fill_opacity=0.9)
        txt_v_title = Text("Eigenvector v (v ≠ 0)", font_size=20, color=COLOR_V, weight=BOLD)
        txt_v_body = Text("Directional Invariance\nA non-zero vector that\ndoes NOT rotate under A;\nit stays on its span line.", font_size=16, color=COLOR_SUBTEXT, line_spacing=0.8)
        content_v = VGroup(txt_v_title, txt_v_body).arrange(DOWN, buff=0.2).move_to(card_v.get_center())
        grp_v = VGroup(card_v, content_v)

        # 3. Eigenvalue lambda card
        card_lam = RoundedRectangle(corner_radius=0.15, width=4.0, height=2.4, color=COLOR_LAMBDA, fill_color=COLOR_CARD_BG, fill_opacity=0.9)
        txt_lam_title = Text("Eigenvalue λ (Scalar)", font_size=20, color=COLOR_LAMBDA, weight=BOLD)
        txt_lam_body = Text("Scalar Stretch Factor\nλ > 1: stretches vector\n0 < λ < 1: squishes vector\nλ < 0: flips direction.", font_size=16, color=COLOR_SUBTEXT, line_spacing=0.8)
        content_lam = VGroup(txt_lam_title, txt_lam_body).arrange(DOWN, buff=0.2).move_to(card_lam.get_center())
        grp_lam = VGroup(card_lam, content_lam)

        cards = VGroup(grp_A, grp_v, grp_lam).arrange(RIGHT, buff=0.35)
        cards.shift(DOWN * 0.5)

        # [VOICEOVER: "Matrix A represents the linear transformation in blue. Vector v in yellow is a non-zero vector whose direction remains invariant. And lambda in green is the scalar stretch factor."]
        self.play(FadeIn(grp_A, shift=UP), run_time=1.5)
        self.wait(3.5)
        self.play(FadeIn(grp_v, shift=UP), run_time=1.5)
        self.wait(3.5)
        self.play(FadeIn(grp_lam, shift=UP), run_time=1.5)
        self.wait(3.5)

        # Crucial Requirement banner
        # [VOICEOVER: "Remember: by definition, eigenvectors must be non-zero! The zero vector trivially satisfies the equation but defines no direction."]
        cond_box = RoundedRectangle(corner_radius=0.12, width=12.2, height=0.9, color=COLOR_V, fill_color=COLOR_CARD_BG, fill_opacity=0.95)
        cond_box.to_edge(DOWN, buff=0.5)
        cond_text = Text("Crucial Condition: v ≠ 0 (Non-zero vector). Matrix action Av reduces to pure scalar scaling λv!", font_size=19, color=COLOR_TEXT)
        cond_text.move_to(cond_box.get_center())

        self.play(FadeOut(cards), FadeOut(cond_box), FadeOut(cond_text), run_time=1.0)
        self.wait(4.5)

        # Objectives Card
        # [VOICEOVER: "Our learning goals today: 1. Visualize invariant span lines. 2. Calculate eigenvalues using det(A - lambda I) = 0. 3. Find the eigenvectors."]
        self.play(FadeOut(cards), FadeOut(cond_box), run_time=1.0)

        obj_card = RoundedRectangle(corner_radius=0.15, width=11.5, height=2.2, color=COLOR_A, fill_color=COLOR_CARD_BG, fill_opacity=0.95)
        obj_card.shift(DOWN * 0.5)
        obj_header = Text("Session Learning Objectives (Linear Algebra M3):", font_size=20, color=COLOR_A, weight=BOLD)
        obj_1 = Text("1. Geometric Intuition: Identify invariant span lines under transformation A.", font_size=18, color=COLOR_TEXT)
        obj_2 = Text("2. Characteristic Equation: Solve det(A - λI) = 0 to determine eigenvalues λ.", font_size=18, color=COLOR_LAMBDA)
        obj_3 = Text("3. Eigenspace Computation: Solve (A - λI)v = 0 to determine eigenvectors v.", font_size=18, color=COLOR_V)
        obj_group = VGroup(obj_header, obj_1, obj_2, obj_3).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(obj_card.get_center())

        self.play(FadeIn(obj_card), FadeIn(obj_group), run_time=1.5)
        self.wait(6.0)

    # --------------------------------------------------------------------------
    # SCENE 3: VISUAL INTUITION (~60s)
    # --------------------------------------------------------------------------
    def run_scene_3_visual_intuition(self):
        # [VOICEOVER: "Now, let's explore the geometric intuition behind span lines. A span line is the infinite 1D subspace passing through a vector."]
        header = Text("Visual Intuition: Span Lines & Directional Invariance", font_size=28, weight=BOLD, color=COLOR_A)
        header.to_edge(UP, buff=0.5)
        self.play(Write(header), run_time=1.5)

        # Coordinate plane
        plane = NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-3.5, 3.5, 1],
            background_line_style={"stroke_color": BLUE_D, "stroke_opacity": 0.35, "stroke_width": 1.2},
            axis_config={"stroke_color": COLOR_SUBTEXT, "stroke_width": 1.5}
        )

        matrix_badge = VGroup(
            RoundedRectangle(corner_radius=0.12, width=2.8, height=1.0, color=COLOR_A, fill_color=COLOR_CARD_BG, fill_opacity=0.9),
            MathTex(r"A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}", font_size=24, color=COLOR_TEXT)
        )
        matrix_badge[1].move_to(matrix_badge[0].get_center())
        matrix_badge.to_corner(UL, buff=0.5)

        self.play(Create(plane), FadeIn(matrix_badge), run_time=1.5)
        self.wait(1.5)

        # Infinite dashed span lines (reference guides that STAY fixed)
        # Line 1: span of u = [1, 0] -> x-axis
        # Line 2: span of v1 = [1, 1] -> y = x
        # Line 3: span of v2 = [1, -1] -> y = -x
        span_u = DashedLine(plane.c2p(-4, 0), plane.c2p(4, 0), color=COLOR_U, stroke_width=2.5, dash_length=0.15)
        span_v1 = DashedLine(plane.c2p(-3.5, -3.5), plane.c2p(3.5, 3.5), color=COLOR_V, stroke_width=2.5, dash_length=0.15)
        span_v2 = DashedLine(plane.c2p(-3.5, 3.5), plane.c2p(3.5, -3.5), color=COLOR_LAMBDA, stroke_width=2.5, dash_length=0.15)

        lbl_span_u = Text("Span(u): y = 0", font_size=15, color=COLOR_U).next_to(plane.c2p(3.2, 0), UP, buff=0.1)
        lbl_span_v1 = Text("Span(v₁): y = x", font_size=15, color=COLOR_V).next_to(plane.c2p(2.8, 2.8), UP, buff=0.1)
        lbl_span_v2 = Text("Span(v₂): y = -x", font_size=15, color=COLOR_LAMBDA).next_to(plane.c2p(2.8, -2.8), DOWN, buff=0.1)

        # [VOICEOVER: "Here are three dashed span lines: the horizontal span of vector u, the diagonal span y = x for vector v1, and the negative diagonal y = -x for vector v2."]
        self.play(
            Create(span_u), Create(span_v1), Create(span_v2),
            FadeIn(lbl_span_u), FadeIn(lbl_span_v1), FadeIn(lbl_span_v2),
            run_time=2.5
        )
        self.wait(2.5)

        # Initial vectors
        vec_u = Arrow(plane.c2p(0, 0), plane.c2p(1, 0), buff=0, color=COLOR_U, stroke_width=5)
        vec_v1 = Arrow(plane.c2p(0, 0), plane.c2p(1, 1), buff=0, color=COLOR_V, stroke_width=5)
        vec_v2 = Arrow(plane.c2p(0, 0), plane.c2p(1, -1), buff=0, color=COLOR_LAMBDA, stroke_width=5)

        lbl_u = MathTex(r"\mathbf{u} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}", font_size=20, color=COLOR_U).next_to(vec_u.get_end(), DOWN, buff=0.15)
        lbl_v1 = MathTex(r"\mathbf{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}", font_size=20, color=COLOR_V).next_to(vec_v1.get_end(), UR, buff=0.1)
        lbl_v2 = MathTex(r"\mathbf{v}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}", font_size=20, color=COLOR_LAMBDA).next_to(vec_v2.get_end(), DR, buff=0.1)

        # [VOICEOVER: "We place our three vectors on their respective span lines. u along [1, 0], v1 at [1, 1], and v2 at [1, -1]."]
        self.play(
            GrowArrow(vec_u), FadeIn(lbl_u),
            GrowArrow(vec_v1), FadeIn(lbl_v1),
            GrowArrow(vec_v2), FadeIn(lbl_v2),
            run_time=2.5
        )
        self.wait(3.0)

        # Animate the transformation
        # [VOICEOVER: "Now, watch closely as matrix A transforms the plane. Notice whether each vector stays on its dashed span line!"]
        t_vec_u = Arrow(plane.c2p(0, 0), plane.c2p(2, 1), buff=0, color=COLOR_U, stroke_width=5)
        t_vec_v1 = Arrow(plane.c2p(0, 0), plane.c2p(3, 3), buff=0, color=COLOR_V, stroke_width=6)
        t_vec_v2 = Arrow(plane.c2p(0, 0), plane.c2p(1, -1), buff=0, color=COLOR_LAMBDA, stroke_width=5)

        t_lbl_u = MathTex(r"A\mathbf{u} = \begin{bmatrix} 2 \\ 1 \end{bmatrix}", font_size=20, color=COLOR_U).next_to(t_vec_u.get_end(), UP, buff=0.15)
        t_lbl_v1 = MathTex(r"A\mathbf{v}_1 = \begin{bmatrix} 3 \\ 3 \end{bmatrix} = 3\mathbf{v}_1", font_size=20, color=COLOR_V).next_to(t_vec_v1.get_end(), DR, buff=0.15)
        t_lbl_v2 = MathTex(r"A\mathbf{v}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix} = 1\mathbf{v}_2", font_size=20, color=COLOR_LAMBDA).next_to(t_vec_v2.get_end(), DR, buff=0.15)

        self.play(
            plane.animate.apply_matrix([[2, 1, 0], [1, 2, 0], [0, 0, 1]]),
            Transform(vec_u, t_vec_u),
            Transform(vec_v1, t_vec_v1),
            Transform(vec_v2, t_vec_v2),
            Transform(lbl_u, t_lbl_u),
            Transform(lbl_v1, t_lbl_v1),
            Transform(lbl_v2, t_lbl_v2),
            run_time=4.5
        )
        self.wait(3.0)

        # In-depth analysis callouts
        # Step 3A: Focus on u (rotates off span)
        # [VOICEOVER: "Look at vector u. It mapped from [1, 0] to [2, 1]. It rotated off its horizontal span line! Therefore, u is NOT an eigenvector."]
        box_u = RoundedRectangle(corner_radius=0.1, width=11.5, height=0.75, color=COLOR_U, fill_color=COLOR_CARD_BG, fill_opacity=0.92)
        box_u.to_edge(DOWN, buff=0.35)
        txt_u = Text("Case 1: u = [1, 0]ᵀ → Au = [2, 1]ᵀ. Rotated off span! => NOT an eigenvector.", font_size=18, color=COLOR_U)
        txt_u.move_to(box_u.get_center())

        self.play(Circumscribe(vec_u, color=COLOR_U), FadeIn(box_u), Write(txt_u), run_time=1.5)
        self.wait(7.0)

        # Step 3B: Focus on v1 (stays on span, 3x)
        # [VOICEOVER: "Now examine v1. It mapped from [1, 1] to [3, 3]. It stayed strictly on the dashed span line y = x, stretching by a factor of 3! So lambda 1 is 3."]
        box_v1 = RoundedRectangle(corner_radius=0.1, width=11.5, height=0.75, color=COLOR_V, fill_color=COLOR_CARD_BG, fill_opacity=0.92)
        box_v1.to_edge(DOWN, buff=0.35)
        txt_v1 = Text("Case 2: v₁ = [1, 1]ᵀ → Av₁ = [3, 3]ᵀ = 3·v₁. Remained strictly on span! => Eigenvalue λ₁ = 3.", font_size=18, color=COLOR_V)
        txt_v1.move_to(box_v1.get_center())

        self.play(FadeOut(box_u), FadeOut(txt_u), Circumscribe(vec_v1, color=COLOR_V), FadeIn(box_v1), Write(txt_v1), run_time=1.5)
        self.wait(7.5)

        # Step 3C: Focus on v2 (stays on span, 1x)
        # [VOICEOVER: "Finally, examine v2. It mapped from [1, -1] to [1, -1]. It also stayed strictly on its span line y = -x, unchanged in length. So lambda 2 is 1."]
        box_v2 = RoundedRectangle(corner_radius=0.1, width=11.5, height=0.75, color=COLOR_LAMBDA, fill_color=COLOR_CARD_BG, fill_opacity=0.92)
        box_v2.to_edge(DOWN, buff=0.35)
        txt_v2 = Text("Case 3: v₂ = [1, -1]ᵀ → Av₂ = [1, -1]ᵀ = 1·v₂. Remained strictly on span! => Eigenvalue λ₂ = 1.", font_size=18, color=COLOR_LAMBDA)
        txt_v2.move_to(box_v2.get_center())

        self.play(FadeOut(box_v1), FadeOut(txt_v1), Circumscribe(vec_v2, color=COLOR_LAMBDA), FadeIn(box_v2), Write(txt_v2), run_time=1.5)
        self.wait(7.0)

    # --------------------------------------------------------------------------
    # SCENE 4: WORKED EXAMPLE (~102s)
    # --------------------------------------------------------------------------
    def run_scene_4_worked_example(self):
        # STAGE 4.1: Characteristic Equation & Eigenvalues (~35s)
        # [VOICEOVER: "Now let's compute these exact results algebraically. How do we find the eigenvalues of matrix A without guessing?"]
        s41_title = Text("Worked Example: Part 1 — Finding Eigenvalues", font_size=30, weight=BOLD, color=COLOR_A)
        s41_title.to_edge(UP, buff=0.5)
        self.play(Write(s41_title), run_time=1.5)
        self.wait(1.5)

        # [VOICEOVER: "We start from the eigenvalue equation: A v = lambda v. Rearranging terms gives (A - lambda I)v = 0."]
        step1 = MathTex(r"A \mathbf{v} = \lambda \mathbf{v} \iff (A - \lambda I)\mathbf{v} = \mathbf{0}", font_size=28, color=COLOR_TEXT)
        step1.next_to(s41_title, DOWN, buff=0.4)

        # [VOICEOVER: "For a non-zero eigenvector v to exist, the matrix (A - lambda I) must not be invertible. Its determinant must be zero."]
        step2 = MathTex(r"\text{For a non-trivial solution } (\mathbf{v} \neq \mathbf{0}): \quad \det(A - \lambda I) = 0", font_size=28, color=COLOR_LAMBDA)
        step2.next_to(step1, DOWN, buff=0.3)

        self.play(Write(step1), run_time=2.0)
        self.wait(2.5)
        self.play(Write(step2), run_time=2.0)
        self.wait(3.0)

        # [VOICEOVER: "Substitute matrix A: the determinant of [[2 - lambda, 1], [1, 2 - lambda]] equals zero."]
        step3 = MathTex(
            r"\det \begin{bmatrix} 2 - \lambda & 1 \\ 1 & 2 - \lambda \end{bmatrix} = 0",
            font_size=32, color=COLOR_A
        )
        step3.next_to(step2, DOWN, buff=0.35)

        # [VOICEOVER: "Cross-multiply the 2x2 determinant: (2 - lambda) squared minus 1 times 1 equals zero."]
        step4 = MathTex(
            r"(2 - \lambda)(2 - \lambda) - (1)(1) = 0 \implies (2 - \lambda)^2 - 1 = 0",
            font_size=30, color=COLOR_TEXT
        )
        step4.next_to(step3, DOWN, buff=0.3)

        self.play(Write(step3), run_time=2.0)
        self.wait(3.0)
        self.play(Write(step4), run_time=2.5)
        self.wait(3.5)

        # [VOICEOVER: "Expand the quadratic: lambda squared minus 4 lambda plus 4 minus 1 equals lambda squared minus 4 lambda plus 3 equals zero."]
        step5 = MathTex(
            r"\lambda^2 - 4\lambda + 4 - 1 = 0 \implies \lambda^2 - 4\lambda + 3 = 0",
            font_size=30, color=COLOR_TEXT
        )
        step5.next_to(step4, DOWN, buff=0.3)

        # [VOICEOVER: "Factoring the quadratic gives: (lambda - 3)(lambda - 1) = 0. Yielding our two eigenvalues: lambda 1 = 3, and lambda 2 = 1!"]
        step6 = MathTex(
            r"(\lambda - 3)(\lambda - 1) = 0 \implies \lambda_1 = 3, \quad \lambda_2 = 1",
            font_size=32, color=COLOR_LAMBDA
        )
        step6.next_to(step5, DOWN, buff=0.3)

        res_box = SurroundingRectangle(step6, color=COLOR_LAMBDA, buff=0.15, corner_radius=0.1)

        self.play(Write(step5), run_time=2.0)
        self.wait(2.5)
        self.play(Write(step6), Create(res_box), run_time=2.5)
        self.wait(5.0)

        # Transition to 4.2
        self.play(
            FadeOut(s41_title), FadeOut(step1), FadeOut(step2),
            FadeOut(step3), FadeOut(step4), FadeOut(step5),
            FadeOut(step6), FadeOut(res_box),
            run_time=1.0
        )
        self.wait(0.5)

        # STAGE 4.2: Finding Eigenvector v1 for lambda1 = 3 (~32s)
        # [VOICEOVER: "Now, let's find the eigenvector corresponding to lambda 1 = 3 by solving the homogeneous linear system (A - 3I)v = 0."]
        s42_title = Text("Worked Example: Part 2 — Finding Eigenvector v₁ for λ₁ = 3", font_size=28, weight=BOLD, color=COLOR_V)
        s42_title.to_edge(UP, buff=0.5)
        self.play(Write(s42_title), run_time=1.5)
        self.wait(1.5)

        s42_eq1 = MathTex(r"(A - 3I)\mathbf{v}_1 = \mathbf{0}", font_size=32, color=COLOR_TEXT)
        s42_eq1.next_to(s42_title, DOWN, buff=0.4)

        # [VOICEOVER: "Substitute lambda = 3 along the main diagonal: 2 minus 3 is -1. This yields [[-1, 1], [1, -1]] times [x, y] equals [0, 0]."]
        s42_eq2 = MathTex(
            r"\begin{bmatrix} 2 - 3 & 1 \\ 1 & 2 - 3 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}"
            r"\implies \begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}",
            font_size=28, color=COLOR_A
        )
        s42_eq2.next_to(s42_eq1, DOWN, buff=0.35)

        self.play(Write(s42_eq1), run_time=1.5)
        self.wait(2.5)
        self.play(Write(s42_eq2), run_time=2.5)
        self.wait(3.5)

        # [VOICEOVER: "Multiplying out the first row gives: -x + y = 0, which means y = x. The second row is redundant because the determinant is zero."]
        s42_eq3 = MathTex(
            r"\text{Row 1: } -x + y = 0 \implies y = x \quad \text{(Row 2 is linearly dependent)}",
            font_size=26, color=COLOR_TEXT
        )
        s42_eq3.next_to(s42_eq2, DOWN, buff=0.35)

        # [VOICEOVER: "Therefore, any vector where y = x is an eigenvector. Choosing x = 1 gives v1 = [1, 1] transpose."]
        s42_eq4 = MathTex(
            r"\mathbf{v}_1 = \begin{bmatrix} x \\ x \end{bmatrix} = x \begin{bmatrix} 1 \\ 1 \end{bmatrix} \quad \xrightarrow{\text{choose } x=1} \quad "
            r"\mathbf{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}",
            font_size=30, color=COLOR_V
        )
        s42_eq4.next_to(s42_eq3, DOWN, buff=0.35)
        box_v1_sol = SurroundingRectangle(s42_eq4, color=COLOR_V, buff=0.15, corner_radius=0.1)

        self.play(Write(s42_eq3), run_time=2.0)
        self.wait(3.0)
        self.play(Write(s42_eq4), Create(box_v1_sol), run_time=2.5)
        self.wait(3.0)

        # [VOICEOVER: "Quick check: A times [1, 1] is [3, 3], which exactly equals 3 times [1, 1]. Verified!"]
        s42_check = MathTex(
            r"\text{Verification: } A\mathbf{v}_1 = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} \begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \end{bmatrix} = 3\mathbf{v}_1 \quad \checkmark",
            font_size=26, color=COLOR_LAMBDA
        )
        s42_check.next_to(s42_eq4, DOWN, buff=0.35)

        self.play(Write(s42_check), run_time=2.0)
        self.wait(5.0)

        # Transition to 4.3
        self.play(
            FadeOut(s42_title), FadeOut(s42_eq1), FadeOut(s42_eq2),
            FadeOut(s42_eq3), FadeOut(s42_eq4), FadeOut(box_v1_sol),
            FadeOut(s42_check),
            run_time=1.0
        )
        self.wait(0.5)

        # STAGE 4.3: Finding Eigenvector v2 for lambda2 = 1 (~33s)
        # [VOICEOVER: "Next, let's find the second eigenvector corresponding to lambda 2 = 1 by solving (A - 1I)v = 0."]
        s43_title = Text("Worked Example: Part 3 — Finding Eigenvector v₂ for λ₂ = 1", font_size=28, weight=BOLD, color=COLOR_LAMBDA)
        s43_title.to_edge(UP, buff=0.5)
        self.play(Write(s43_title), run_time=1.5)
        self.wait(1.5)

        s43_eq1 = MathTex(r"(A - 1I)\mathbf{v}_2 = \mathbf{0}", font_size=32, color=COLOR_TEXT)
        s43_eq1.next_to(s43_title, DOWN, buff=0.4)

        # [VOICEOVER: "Subtracting 1 along the main diagonal: 2 minus 1 is 1. We get [[1, 1], [1, 1]] times [x, y] equals [0, 0]."]
        s43_eq2 = MathTex(
            r"\begin{bmatrix} 2 - 1 & 1 \\ 1 & 2 - 1 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}"
            r"\implies \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}",
            font_size=28, color=COLOR_A
        )
        s43_eq2.next_to(s43_eq1, DOWN, buff=0.35)

        self.play(Write(s43_eq1), run_time=1.5)
        self.wait(2.5)
        self.play(Write(s43_eq2), run_time=2.5)
        self.wait(3.5)

        # [VOICEOVER: "Row 1 yields: x + y = 0, meaning y = -x. Choosing x = 1 gives our second eigenvector v2 = [1, -1] transpose."]
        s43_eq3 = MathTex(
            r"\text{Row 1: } x + y = 0 \implies y = -x \quad \text{(Row 2 is identical)}",
            font_size=26, color=COLOR_TEXT
        )
        s43_eq3.next_to(s43_eq2, DOWN, buff=0.35)

        s43_eq4 = MathTex(
            r"\mathbf{v}_2 = \begin{bmatrix} x \\ -x \end{bmatrix} = x \begin{bmatrix} 1 \\ -1 \end{bmatrix} \quad \xrightarrow{\text{choose } x=1} \quad "
            r"\mathbf{v}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}",
            font_size=30, color=COLOR_LAMBDA
        )
        s43_eq4.next_to(s43_eq3, DOWN, buff=0.35)
        box_v2_sol = SurroundingRectangle(s43_eq4, color=COLOR_LAMBDA, buff=0.15, corner_radius=0.1)

        self.play(Write(s43_eq3), run_time=2.0)
        self.wait(3.0)
        self.play(Write(s43_eq4), Create(box_v2_sol), run_time=2.5)
        self.wait(3.0)

        # [VOICEOVER: "Verification: A times [1, -1] is [1, -1], which equals 1 times v2. Our algebraic solution is complete and exact!"]
        s43_check = MathTex(
            r"\text{Verification: } A\mathbf{v}_2 = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} \begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} 1 \\ -1 \end{bmatrix} = 1\mathbf{v}_2 \quad \checkmark",
            font_size=26, color=COLOR_V
        )
        s43_check.next_to(s43_eq4, DOWN, buff=0.35)

        self.play(Write(s43_check), run_time=2.0)
        self.wait(6.0)

    # --------------------------------------------------------------------------
    # SCENE 5: GEOMETRIC INTERPRETATION (~45s)
    # --------------------------------------------------------------------------
    def run_scene_5_geometric_interpretation(self):
        # [VOICEOVER: "Let's connect our algebraic results back to geometry. Why are eigenvalues and eigenvectors so powerful?"]
        title = Text("Geometric Interpretation: The Natural Coordinate System", font_size=28, weight=BOLD, color=COLOR_A)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title), run_time=1.5)
        self.wait(1.5)

        # Coordinate plane on the left half
        plane = NumberPlane(
            x_range=[-3.5, 3.5, 1],
            y_range=[-3.5, 3.5, 1],
            x_length=6.0,
            y_length=6.0,
            background_line_style={"stroke_color": GRAY_C, "stroke_opacity": 0.25, "stroke_width": 1}
        ).shift(LEFT * 3.3 + DOWN * 0.2)

        # Right-side explanatory cards
        panel = RoundedRectangle(corner_radius=0.15, width=6.0, height=5.8, color=COLOR_A, fill_color=COLOR_CARD_BG, fill_opacity=0.92)
        panel.shift(RIGHT * 3.5 + DOWN * 0.2)

        panel_title = Text("Decoupled Action of A", font_size=22, color=COLOR_A, weight=BOLD)
        panel_title.next_to(panel.get_top(), DOWN, buff=0.3)

        info1 = MathTex(r"\mathbf{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix} \implies \text{Stretched by } \lambda_1 = 3", font_size=22, color=COLOR_V)
        info2 = MathTex(r"\mathbf{v}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix} \implies \text{Scaled by } \lambda_2 = 1", font_size=22, color=COLOR_LAMBDA)

        # Dot product showing orthogonality
        info3 = MathTex(
            r"\mathbf{v}_1 \cdot \mathbf{v}_2 = (1)(1) + (1)(-1) = 0",
            font_size=22, color=COLOR_TEXT
        )
        info3_sub = Text("Orthogonal Eigenspaces! (Symmetric matrix)", font_size=15, color=COLOR_SUBTEXT)

        # Decomposition equation
        info4 = MathTex(
            r"\mathbf{x} = c_1 \mathbf{v}_1 + c_2 \mathbf{v}_2 \implies A\mathbf{x} = 3c_1 \mathbf{v}_1 + 1c_2 \mathbf{v}_2",
            font_size=20, color=COLOR_TEXT
        )

        panel_content = VGroup(info1, info2, info3, info3_sub, info4).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        panel_content.next_to(panel_title, DOWN, buff=0.4)

        self.play(Create(plane), FadeIn(panel), Write(panel_title), run_time=1.5)
        self.wait(1.5)

        # Plot the two orthogonal eigenspaces
        line_e1 = DashedLine(plane.c2p(-3, -3), plane.c2p(3, 3), color=COLOR_V, stroke_width=3)
        line_e2 = DashedLine(plane.c2p(-3, 3), plane.c2p(3, -3), color=COLOR_LAMBDA, stroke_width=3)

        self.play(Create(line_e1), Create(line_e2), Write(info1), Write(info2), run_time=2.0)
        # [VOICEOVER: "The eigenvectors define the natural axes of the matrix: the line y = x stretched by 3, and the line y = -x scaled by 1."]
        self.wait(3.5)

        # Notice orthogonality
        # [VOICEOVER: "Notice that v1 and v2 are completely perpendicular! Their dot product is zero. A symmetric matrix always has orthogonal eigenvectors."]
        self.play(Write(info3), FadeIn(info3_sub), run_time=2.0)
        self.wait(4.0)

        # Draw circle on plane and show transformation into ellipse
        # [VOICEOVER: "Look at what happens to a circle of unit vectors under A. It deforms into an ellipse whose major axis stretches by 3 along v1, and minor axis remains 1 along v2!"]
        unit_circle = Circle(radius=plane.c2p(1, 0)[0] - plane.c2p(0, 0)[0], color=BLUE_B, stroke_width=3).move_to(plane.c2p(0, 0))

        vec_v1 = Arrow(plane.c2p(0, 0), plane.c2p(1, 1), buff=0, color=COLOR_V, stroke_width=4)
        vec_v2 = Arrow(plane.c2p(0, 0), plane.c2p(1, -1), buff=0, color=COLOR_LAMBDA, stroke_width=4)

        self.play(Create(unit_circle), GrowArrow(vec_v1), GrowArrow(vec_v2), Write(info4), run_time=2.0)
        self.wait(2.5)

        # Stretch along v1 to 3x, keep v2 at 1x
        # Transform circle into ellipse oriented along v1 (rotated by 45 degrees = PI/4)
        # Major radius = 3 * unit, Minor radius = 1 * unit
        unit_len = plane.c2p(1, 0)[0] - plane.c2p(0, 0)[0]
        ellipse = Ellipse(width=6 * unit_len, height=2 * unit_len, color=COLOR_V, stroke_width=3.5)
        ellipse.rotate(PI / 4).move_to(plane.c2p(0, 0))

        t_vec_v1 = Arrow(plane.c2p(0, 0), plane.c2p(3, 3), buff=0, color=COLOR_V, stroke_width=5)
        
        lbl_v1_scale = MathTex(r"Av_1 = 3v_1 \; (3\times \text{ stretch})", font_size=18, color=COLOR_V)
        lbl_v1_scale.next_to(t_vec_v1.get_end(), UL, buff=0.1)

        lbl_v2_scale = MathTex(r"Av_2 = 1v_2 \; (1\times \text{ unchanged})", font_size=18, color=COLOR_LAMBDA)
        lbl_v2_scale.next_to(vec_v2.get_end(), DR, buff=0.1)

        self.play(
            Transform(unit_circle, ellipse),
            Transform(vec_v1, t_vec_v1),
            Indicate(vec_v2, color=COLOR_LAMBDA, scale_factor=1.05),
            FadeIn(lbl_v1_scale),
            FadeIn(lbl_v2_scale),
            run_time=4.0
        )
        # [VOICEOVER: "In this natural eigenbasis, matrix multiplication is just independent scaling along perpendicular axes. Complexity vanishes!"]
        self.wait(7.0)

    # --------------------------------------------------------------------------
    # SCENE 6: SUMMARY & CREDITS (~30s)
    # --------------------------------------------------------------------------
    def run_scene_6_summary_credits(self):
        # [VOICEOVER: "To summarize our findings, here are the three core takeaways of eigenvalues and eigenvectors."]
        header = Text("Key Takeaways & Academic Summary", font_size=32, weight=BOLD, color=COLOR_A)
        header.to_edge(UP, buff=0.6)
        self.play(Write(header), run_time=1.5)
        self.wait(1.5)

        # 3 Core Takeaway Cards
        card1 = RoundedRectangle(corner_radius=0.15, width=12.2, height=1.3, color=COLOR_V, fill_color=COLOR_CARD_BG, fill_opacity=0.9)
        t1_title = Text("1. Directional Invariance:", font_size=19, color=COLOR_V, weight=BOLD)
        t1_body = Text("Eigenvectors identify the unique directions that do NOT rotate under matrix A (Av = λv).", font_size=17, color=COLOR_TEXT)
        grp1 = VGroup(t1_title, t1_body).arrange(RIGHT, buff=0.25).move_to(card1.get_center())
        card1_full = VGroup(card1, grp1)

        card2 = RoundedRectangle(corner_radius=0.15, width=12.2, height=1.3, color=COLOR_LAMBDA, fill_color=COLOR_CARD_BG, fill_opacity=0.9)
        t2_title = Text("2. Algebraic Method:", font_size=19, color=COLOR_LAMBDA, weight=BOLD)
        t2_body = Text("Eigenvalues are roots of det(A - λI) = 0. Eigenvectors form null space (A - λI)v = 0.", font_size=17, color=COLOR_TEXT)
        grp2 = VGroup(t2_title, t2_body).arrange(RIGHT, buff=0.25).move_to(card2.get_center())
        card2_full = VGroup(card2, grp2)

        card3 = RoundedRectangle(corner_radius=0.15, width=12.2, height=1.3, color=COLOR_A, fill_color=COLOR_CARD_BG, fill_opacity=0.9)
        t3_title = Text("3. Diagonalization Power:", font_size=19, color=COLOR_A, weight=BOLD)
        t3_body = Text("In the eigenbasis, matrix A decouples into pure scaling (λ₁ = 3 along v₁, λ₂ = 1 along v₂).", font_size=17, color=COLOR_TEXT)
        grp3 = VGroup(t3_title, t3_body).arrange(RIGHT, buff=0.25).move_to(card3.get_center())
        card3_full = VGroup(card3, grp3)

        cards = VGroup(card1_full, card2_full, card3_full).arrange(DOWN, buff=0.28).shift(DOWN * 0.4)

        # [VOICEOVER: "1. Directional Invariance: eigenvectors define lines preserved by the transformation. 2. Systematic calculation via determinants and null spaces. 3. Power of diagonalization."]
        self.play(FadeIn(card1_full, shift=UP), run_time=1.5)
        self.wait(3.0)
        self.play(FadeIn(card2_full, shift=UP), run_time=1.5)
        self.wait(3.0)
        self.play(FadeIn(card3_full, shift=UP), run_time=1.5)
        self.wait(4.0)

        # Credits & Academic Disclosure
        # [VOICEOVER: "Thank you for watching. Animation created using Manim Community Edition with AI-assisted scripting."]
        self.play(FadeOut(cards), FadeOut(header), run_time=1.0)

        credits_card = RoundedRectangle(corner_radius=0.2, width=9.2, height=3.8, color=COLOR_A, fill_color=COLOR_CARD_BG, fill_opacity=0.95)
        credits_title = Text("Course Project & Student Credits", font_size=24, color=COLOR_A, weight=BOLD)
        cred_name = Text("Student Name: Prem Ludhani", font_size=22, color=COLOR_V, weight=SEMIBOLD)
        cred_id = Text("Student ID:   E25B070805", font_size=22, color=COLOR_LAMBDA, weight=SEMIBOLD)
        cred_course = Text("Course:       Linear Algebra (M3)", font_size=20, color=COLOR_TEXT)
        cred_tool = Text("Software:     Manim Community Edition (Python)", font_size=18, color=COLOR_SUBTEXT)
        cred_ai = Text("Disclosure:   AI-assisted coding and mathematical scripting.", font_size=17, color=GRAY_A, slant=ITALIC)

        credits_grp = VGroup(credits_title, cred_name, cred_id, cred_course, cred_tool, cred_ai).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        credits_grp.move_to(credits_card.get_center())

        full_credits = VGroup(credits_card, credits_grp)

        self.play(FadeIn(full_credits), run_time=2.0)
        self.wait(7.0)
        self.play(FadeOut(full_credits), run_time=2.0)
        self.wait(1.0)


# ==============================================================================
# INDIVIDUAL SCENE CLASSES (For Quick Previews & Modular Rendering)
# ==============================================================================
class Scene1Opening(EigenvaluesVideo):
    def construct(self):
        self.run_scene_1_opening()
        self.clear_scene()

class Scene2Concept(EigenvaluesVideo):
    def construct(self):
        self.run_scene_2_concept()

class Scene3VisualIntuition(EigenvaluesVideo):
    def construct(self):
        self.run_scene_3_visual_intuition()

class Scene4WorkedExample(EigenvaluesVideo):
    def construct(self):
        self.run_scene_4_worked_example()

class Scene5GeometricInterpretation(EigenvaluesVideo):
    def construct(self):
        self.run_scene_5_geometric_interpretation()

class Scene6SummaryCredits(EigenvaluesVideo):
    def construct(self):
        self.run_scene_6_summary_credits()
