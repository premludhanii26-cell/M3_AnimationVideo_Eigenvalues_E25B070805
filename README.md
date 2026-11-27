# Eigenvalues & Eigenvectors of a 2x2 Matrix
## College Linear Algebra (M3) • Manim Community Edition Educational Animation

**Student Name:** Prem Ludhani  
**Student ID:** E25B070805  
**Course:** Linear Algebra (M3)  
**Target Matrix:** $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$  
**Target Video Spec:** 1080p 60fps (16:9), Dark Background, Duration: ~5 minutes 22 seconds (strictly under 6 minutes)

---

## 1. Quick Start & Terminal Render Commands

### Render Full Video (1080p 60fps, Production Quality)
```bash
manim -pqh eigenvalues_animation.py EigenvaluesVideo
```
- `-p`: Automatically preview / play the video upon completion.
- `-q`: Quality flag (`h` = 1080p 60fps).

### Fast Draft Preview (480p 15fps, Fast Iteration)
```bash
manim -pql eigenvalues_animation.py EigenvaluesVideo
```

### Render Individual Scenes (Modular)
You can render any scene independently to test animations or sync individual voiceover segments:
```bash
# Scene 1: Opening Frame & Hook (~40s)
manim -pqh eigenvalues_animation.py Scene1Opening

# Scene 2: Concept Intro (~45s)
manim -pqh eigenvalues_animation.py Scene2Concept

# Scene 3: Visual Intuition (~60s)
manim -pqh eigenvalues_animation.py Scene3VisualIntuition

# Scene 4: Worked Example (~102s)
manim -pqh eigenvalues_animation.py Scene4WorkedExample

# Scene 5: Geometric Interpretation (~45s)
manim -pqh eigenvalues_animation.py Scene5GeometricInterpretation

# Scene 6: Summary & Credits (~30s)
manim -pqh eigenvalues_animation.py Scene6SummaryCredits
```

---

## 2. Environment Prerequisites

To run and render Manim Community Edition animations:
```bash
# Install Manim Community Edition
pip install manim

# Ensure FFmpeg is installed
# macOS (via Homebrew):
brew install ffmpeg

# For LaTeX equation rendering:
# macOS (MacTeX or BasicTeX):
brew install --cask mactex-no-gui
# Or: brew install basictex && eval "$(/usr/libexec/path_helper)"
```

---

## 3. Video Structure & Exact Timing Breakdown

| Scene | Section Name | Duration | Key Mathematical & Visual Content |
|---|---|---|---|
| **Scene 1** | **Opening Frame & Hook** | **~40s** | Student ID/Name card; title; 2D plane under $A$; observation that most vectors rotate while two special lines preserve direction. |
| **Scene 2** | **Concept Intro** | **~45s** | Formal equation $A\mathbf{v} = \lambda\mathbf{v}$; color-coding: $A$ (Blue), $\mathbf{v}$ (Yellow), $\lambda$ (Green); condition $\mathbf{v} \neq \mathbf{0}$; learning objectives. |
| **Scene 3** | **Visual Intuition** | **~60s** | Fixed dashed span lines; $u=[1, 0]^T$ rotating off span to $[2, 1]^T$; $v_1=[1, 1]^T$ staying on span to $[3, 3]^T$; $v_2=[1, -1]^T$ staying on span to $[1, -1]^T$. |
| **Scene 4** | **Worked Example** | **~102s** | $\det(A - \lambda I) = 0 \to (2-\lambda)^2 - 1 = 0 \to \lambda^2 - 4\lambda + 3 = 0 \to (\lambda-3)(\lambda-1)=0$; solve $(A-3I)v=0 \to v_1=[1, 1]^T$; solve $(A-1I)v=0 \to v_2=[1, -1]^T$. |
| **Scene 5** | **Geometric Interpretation** | **~45s** | Orthogonal eigenspaces $E_3$ and $E_1$; $v_1$ stretching $3\times$; $v_2$ unchanged ($1\times$); unit circle deforming into ellipse along eigenaxes. |
| **Scene 6** | **Summary & Credits** | **~30s** | 3 core takeaways (Directional invariance, Algebraic method, Decoupled scaling); student credits & AI disclosure. |
| **Total** | **Full Feature Video** | **~322s** | **5 minutes 22 seconds (Strictly under 6:00 limit)** |

---

## 4. Complete Narration & Voice-Over Script

### Scene 1: Opening Frame & Hook (0:00 - 0:40)
- **[0:00 - 0:13]** *"Welcome to this college linear algebra video on eigenvalues and eigenvectors of a 2x2 matrix. My name is Prem Ludhani, Student ID E25B070805. In this presentation, we explore how linear transformations reshape 2D space and why certain directions behave in extraordinary ways."*
- **[0:13 - 0:25]** *"When a matrix acts on the Cartesian plane, it warps space: shifting, stretching, and rotating vectors away from their initial orientations. Consider several test vectors pointing in different directions."*
- **[0:25 - 0:40]** *"Now, let's apply the linear transformation defined by matrix A with rows [2, 1] and [1, 2]. Watch closely: most vectors rotate away from their original lines. However, two special directions do not rotate at all! These invariant lines are the eigenvectors."*

### Scene 2: Concept Intro (0:40 - 1:25)
- **[0:40 - 0:55]** *"Let's formalize this intuition. The core eigenvalue equation is: A times vector v equals lambda times vector v."*
- **[0:55 - 1:12]** *"Notice the color coding: Matrix A in blue is our linear operator. Vector v in yellow is our eigenvector, which by definition must be non-zero. And lambda in green is a scalar called the eigenvalue."*
- **[1:12 - 1:25]** *"This equation tells us that matrix multiplication—which normally rotates and distorts vectors—collapses into simple scalar stretching along these special directions. Today, we will learn how to find both lambda and v systematically."*

### Scene 3: Visual Intuition (1:25 - 2:25)
- **[1:25 - 1:40]** *"Let's define a span line as the infinite one-dimensional subspace passing through a vector. Here are three dashed span lines: the horizontal axis for vector u, the diagonal line y = x for vector v1, and the line y = -x for vector v2."*
- **[1:40 - 2:00]** *"Now we apply matrix A. Notice the fate of each vector! Vector u, initially at [1, 0], transforms to [2, 1]. It rotates off its horizontal span line. Because its direction changed, u is NOT an eigenvector."*
- **[2:00 - 2:15]** *"In contrast, look at vector v1 at [1, 1]. It transforms to [3, 3]. It remains strictly on the line y = x, stretching to three times its original length! Thus, v1 is an eigenvector with eigenvalue lambda equals 3."*
- **[2:15 - 2:25]** *"Finally, examine vector v2 at [1, -1]. It transforms to [1, -1]. It stays on its span line y = -x, and its length is completely unchanged. Its eigenvalue is 1."*

### Scene 4: Worked Example (2:25 - 4:07)
- **[2:25 - 2:45]** *"Now let's compute these values algebraically. Starting from A v = lambda v, we rewrite it as (A - lambda I)v = 0. For non-zero eigenvectors to exist, the matrix (A - lambda I) must have a determinant of zero."*
- **[2:45 - 3:05]** *"Setting the determinant of [[2 - lambda, 1], [1, 2 - lambda]] to zero gives (2 - lambda) squared minus 1 equals zero. Expanding this yields lambda squared minus 4 lambda plus 3 equals zero."*
- **[3:05 - 3:20]** *"Factoring the quadratic gives (lambda - 3)(lambda - 1) = 0. This reveals our two eigenvalues: lambda 1 = 3, and lambda 2 = 1!"*
- **[3:20 - 3:45]** *"To find the eigenvector for lambda 1 = 3, substitute 3 into (A - 3I)v = 0. This gives the system [[-1, 1], [1, -1]] times [x, y] equals zero. From row one, -x + y = 0, so y = x. Choosing x = 1 gives eigenvector v1 = [1, 1]. Checking A times [1, 1] gives [3, 3], which is 3 times v1!"*
- **[3:45 - 4:07]** *"To find the eigenvector for lambda 2 = 1, substitute 1 into (A - 1I)v = 0. This gives [[1, 1], [1, 1]] times [x, y] equals zero. Row one gives x + y = 0, so y = -x. Choosing x = 1 gives eigenvector v2 = [1, -1]. Checking A times [1, -1] gives [1, -1], verifying our eigenvalue of 1."*

### Scene 5: Geometric Interpretation (4:07 - 4:52)
- **[4:07 - 4:25]** *"Let's connect our algebra back to geometry. Our two eigenvectors define two perpendicular lines: y = x and y = -x. Because matrix A is symmetric, its eigenspaces are guaranteed to be orthogonal."*
- **[4:25 - 4:40]** *"Along line y = x, space stretches by a factor of 3. Along line y = -x, space is scaled by 1, remaining unchanged. If we decompose any arbitrary vector into this eigenbasis, matrix A simply scales each coordinate independently."*
- **[4:40 - 4:52]** *"Watch what happens to a unit circle under A: it stretches into an ellipse whose major axis aligns with v1 with radius 3, and minor axis aligns with v2 with radius 1. The eigenvectors are the natural principal axes of the transformation!"*

### Scene 6: Summary & Credits (4:52 - 5:22)
- **[4:52 - 5:10]** *"To summarize: 1. Eigenvectors represent directions that experience zero rotation under a matrix transformation. 2. Eigenvalues are the scalar factors found by solving the characteristic equation det(A - lambda I) = 0. 3. In the eigenbasis, matrix operations decouple into simple coordinate scaling."*
- **[5:10 - 5:22]** *"Thank you for watching this presentation for College Linear Algebra M3. Scripted and animated using Manim Community Edition with AI assistance. Goodbye!"*
