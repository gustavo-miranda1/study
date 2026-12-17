# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "marimo",
#     "numpy>=1.26",
#     "matplotlib>=3.8",
# ]
# ///
# Numerical Linear Algebra -- WS 2026/27 -- Programming Sheet 1 -- SOLUTION
# Technische Universitaet Berlin
#
#   Lecture:                      Dr. Jan Zur
#   Exercises and this notebook:  Gregoire Pourtier
#                                 <gregoire.pourtier@tu-berlin.de>
#
# Note on tooling: Claude Opus 5.5 (Anthropic) assisted with wording,
# HTML formatting and some Python plotting code.
#
# Run me with:   marimo edit nb1_matrices_norms_sol.py
# or, with uv:   uvx marimo edit --sandbox nb1_matrices_norms_sol.py

import marimo

__generated_with = "0.25.2"
app = marimo.App(
    width="medium",
    app_title="NLA WS 26/27 - Programming Sheet 1 (solution)",
    css_file="custom.css",
)


@app.cell(hide_code=True)
def _(TU_LOGO_SVG, cards, mo):
    mo.md(f"""
    <div class="nla-banner">
      <div class="nla-banner-top">
        <div>
          <div class="nla-kicker">Winter semester 2026/27 &nbsp;&middot;&nbsp;
            Programming sheet&nbsp;1 &nbsp;&middot;&nbsp; Solution</div>
          <h1>Numerical Linear Algebra</h1>
          <p class="nla-sub">
            Matrices and norms &middot; NumPy and Matplotlib basics &middot; efficiency of implementation
            &middot; classical and modified Gram&ndash;Schmidt orthogonalization
          </p>
          <div class="nla-people">
            <span><i>Lecturer</i><b>Dr. Jan Zur</b></span>
            <span><i>Exercises</i><b>Gr&eacute;goire Pourtier</b></span>
          </div>
        </div>
        <div class="nla-logo">{TU_LOGO_SVG}</div>
      </div>
      <div class="nla-chips">
          Related lecture: <span class="nla-chip">Lecture 2 &middot; <b>14 Oct</b> &middot; Gram&ndash;Schmidt algorithm</span>
      </div>
      <div class="nla-idcard">{cards}</div>
    </div>
    """)
    return


@app.cell
def _():
    # +----------------------------------------------------------------------------+
    # EDIT THIS CELL.  Enter your data below, then press Ctrl/Cmd + Enter (or click
    # the play button at the bottom right of this cell).
    # +----------------------------------------------------------------------------+

    student = {
        "name":          "",
        "matriculation": "",
        "program":       "",
    }
    return (student,)


@app.cell(hide_code=True)
def _(mo, registration_message):
    mo.md(f"""
    {registration_message}
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    This notebook contains three exercises on **matrices and norms**. Each exercise is stated first and followed by the cells you have to complete. Every cell you have to edit contains a `TODO` comment.

    Below most exercises, a **check box** tests your code automatically: <span style="color: #d97706;">orange</span> means not implemented yet, <span style="color: red;">red</span> means a check failed and <span style="color: green;">green</span> means all checks passed. If a check fails, the failing line indicates which property was not satisfied (to some extent). You are, of course, welcome to add your own tests to check the validity of your results.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec0"></a>
    ## <span class="num">Setup</span> <span class="ttl">Libraries</span>
    """)
    return


@app.cell
def _():
    # If this cell shows a red "ModuleNotFoundError", your environment is incomplete: see Programming Sheet 0.
    import time

    import matplotlib.pyplot as plt
    import numpy as np

    return np, plt, time


@app.cell(hide_code=True)
def _(mo, versions_text):
    mo.md(f"""
    /// admonition | Versions in use
        type: note

    {versions_text}
    ///
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec1"></a>
    ## <span class="num">Exercise 1.1</span> <span class="ttl">NumPy and Matplotlib Basics</span>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### General note
    Unless otherwise specified, we will always use vectors and matrices with components that are standard-normal distributed.

    /// admonition | Reproducible random numbers
        type: info

    We use a random number **generator** with a fixed seed, `rng = np.random.default_rng(seed)`. Its method `rng.normal(loc=0.0, scale=1.0, size=...)` is the generator version of `numpy.random.normal`. With a fixed seed, every run of the notebook, including the HTML export, produces the same numbers.
    ///
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">1.1 &nbsp;(i)</span> <span class="ttl"> Real vectors and matrices</span>

    Using the method `numpy.random.normal`, generate a vector $x \in \mathbb{R}^{100}$ and a matrix (array) $A \in \mathbb{R}^{150 \times 100}$ with standard-normal distributed entries. Visualize the entries of $x$ with the methods `matplotlib.pyplot.plot` (as a graph) and `matplotlib.pyplot.hist` (as a histogram over $n = 30$ bins).
    """)
    return


@app.cell
def _(np, plt):
    rng_11 = np.random.default_rng(2026)

    # Solution: x in R^100 and A in R^{150 x 100} with standard-normal entries.
    x_real = rng_11.normal(size=100)
    A_real = rng_11.normal(size=(150, 100))

    fig_11, (ax_graph, ax_hist) = plt.subplots(1, 2, figsize=(9, 3.2), layout="constrained")
    # Solution: the entries of x_real as a graph and as a histogram with 30 bins.
    ax_graph.plot(x_real, "ro")
    ax_hist.hist(x_real, bins=30, color="r")

    fig_11
    return A_real, rng_11, x_real


@app.cell(hide_code=True)
def _(A_real, check, need, np, x_real):
    ok_11i, _verdict = check(
        "Exercise 1.1 (i)",
        [
            ("<code>x_real</code> is a real vector of length 100",
             lambda: need(x_real) and np.shape(x_real) == (100,) and np.isrealobj(x_real)),
            ("<code>A_real</code> is a real 150&nbsp;&times;&nbsp;100 matrix",
             lambda: need(A_real) and np.shape(A_real) == (150, 100) and np.isrealobj(A_real)),
            ("the entries of <code>A_real</code> look standard normal (mean &asymp; 0, variance &asymp; 1)",
             lambda: need(A_real) and abs(float(np.mean(A_real))) < 0.05
                     and abs(float(np.var(A_real)) - 1) < 0.08),
        ],
    )
    _verdict
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">1.1 (ii)</span> <span class="ttl">Complex vectors and matrices</span>

    Generate $x \in \mathbb{C}^{100}$ and $A \in \mathbb{C}^{150 \times 100}$ such that real and imaginary parts of each entry are standard-normally distributed. Compute the matrix-vector product $y = Ax$.
    """)
    return


@app.cell
def _(rng_11):
    # Solution: x in C^100 and A in C^{150 x 100}: real and imaginary parts standard normal
    x_cplx = rng_11.normal(size=100) + 1.j * rng_11.normal(size=100)
    A_cplx = rng_11.normal(size=(150, 100)) + 1.j * rng_11.normal(size=(150, 100))

    # Solution: the matrix-vector product y = A x.
    y_cplx = A_cplx @ x_cplx
    return A_cplx, x_cplx, y_cplx


@app.cell(hide_code=True)
def _(A_cplx, check, need, np, x_cplx, y_cplx):
    ok_11ii, _verdict = check(
        "Exercise 1.1 (ii)",
        [
            ("<code>x_cplx</code> is a complex vector of length 100",
             lambda: need(x_cplx) and np.shape(x_cplx) == (100,) and np.iscomplexobj(x_cplx)),
            ("<code>A_cplx</code> is a complex 150&nbsp;&times;&nbsp;100 matrix",
             lambda: need(A_cplx) and np.shape(A_cplx) == (150, 100) and np.iscomplexobj(A_cplx)),
            ("real and imaginary parts of <code>A_cplx</code> both look standard normal",
             lambda: need(A_cplx) and abs(float(np.var(A_cplx.real)) - 1) < 0.08
                     and abs(float(np.var(A_cplx.imag)) - 1) < 0.08),
            ("<code>y_cplx</code> is the product <i>Ax</i>",
             lambda: need(A_cplx, x_cplx, y_cplx) and np.shape(y_cplx) == (150,)
                     and np.allclose(y_cplx, A_cplx @ x_cplx)),
        ],
    )
    _verdict
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">1.1 (iii)</span> <span class="ttl">Eigenvalues of random matrices</span>

    Generate $A \in \mathbb{C}^{n \times n}$ with standard-normally distributed entries. Compute the eigenvalues with `numpy.linalg.eigvals` for several instances of $A$ for $n \in \{10, 100, 500\}$ and plot them using the method `matplotlib.pyplot.scatter`.
    """)
    return


@app.cell
def _(np, plt):
    rng_eig = np.random.default_rng(1965)
    n_values = [10, 100, 500]
    n_instances = 3          # number of random matrices per size

    fig_eig, axs_eig = plt.subplots(1, 3, figsize=(11, 3.8), layout="constrained")
    for _ax, _n in zip(axs_eig, n_values):
        for _instance in range(n_instances):
            # Solution
            _A = rng_eig.normal(size=(_n, _n)) + 1.j * rng_eig.normal(size=(_n, _n))
            _ev = np.linalg.eigvals(_A)
            _ax.scatter(_ev.real, _ev.imag, s=4)
        _ax.set_title(f"$n = {_n}$")
        _ax.set_xlabel(r"$\mathrm{Re}\,\lambda$")
        _ax.set_ylabel(r"$\mathrm{Im}\,\lambda$")
        _ax.set_aspect("equal")

    fig_eig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Do you notice anything recurring regarding the eigenvalue distribution?**
    """)
    return


@app.cell
def _():
    # Solution: answer to Exercise 1.1 (iii).
    answer_11iii = r"""
    We observe that the eigenvalues are distributed in the complex plane in a circular pattern, centred at the origin. For small $n$, it is hard to see but as $n$ increases it becomes clearer.

    The entries of $A$ are i.i.d. complex Gaussian with mean $0$ and standard deviation $1$ for both real and imaginary parts. The radius of the circle scales with the size of the matrix $\rightsquigarrow$ circular law.

    $\longrightarrow$ Circular law (outside the scope of this course): for an $n\times n$ random matrix with i.i.d. entries of mean $0$ and variance $1$, the eigenvalues, after division by $\sqrt n$, converge in distribution to the uniform distribution over the unit disk as $n\to\infty$. Thus the unscaled eigenvalues approximately fill a disk of radius $\sqrt n$.
    """
    return (answer_11iii,)


@app.cell(hide_code=True)
def _(answer_11iii, show_answer):
    show_answer(answer_11iii, "Exercise 1.1 (iii)")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec2"></a>
    ## <span class="num">Exercise 1.2</span> <span class="ttl">Efficiency of Implementation</span>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">1.2 (i)</span> <span class="ttl">Order of associativity</span>

    For $u, v, w \in \mathbb{R}^{10.000}$, compute the product $u \cdot v^T \cdot w$ in both orders of associativity, i.e., $(u \cdot v^T) \cdot w$ and $u \cdot (v^T \cdot w)$. Measure execution time for both computations with the method `time.time` from the `time` library. Validate that both computations yield the same result by computing the relative errors between them.

    *Hints.* `time.time()` returns the current time in seconds, so the difference of two calls around a computation is its execution time. For two 1-D arrays, `np.outer(u, v)` is the matrix $u v^T$ and `v @ w` is the scalar $v^T w$.
    """)
    return


@app.cell
def _(np, time):
    rng_12 = np.random.default_rng(10_000)
    n_uvw = 10_000
    u = rng_12.normal(size=(n_uvw, 1))
    v = rng_12.normal(size=(1, n_uvw))
    w = rng_12.normal(size=(n_uvw, 1))

    # Solution:
    start = time.time()
    result_outer_first = ((u @ v) @ w)
    end = time.time()
    t_outer_first = end - start

    # Solution
    start = time.time()
    result_inner_first = (u @ (v @ w))
    end = time.time()
    t_inner_first = end - start

    # Solution: the relative error between the two results.
    rel_error_uvw = np.linalg.norm(result_outer_first - result_inner_first) / np.linalg.norm(result_inner_first)
    return (
        rel_error_uvw,
        result_inner_first,
        result_outer_first,
        t_inner_first,
        t_outer_first,
        u,
        v,
        w,
    )


@app.cell(hide_code=True)
def _(
    check,
    need,
    np,
    rel_error_uvw,
    result_inner_first,
    result_outer_first,
    t_inner_first,
    t_outer_first,
    u,
    v,
    w,
):
    _expected = u * float((v @ w)[-1,-1])
    ok_12i, _verdict = check(
        "Exercise 1.2 (i)",
        [
            ("<code>result_outer_first</code> is (<i>uv</i><sup>T</sup>)<i>w</i>",
             lambda: need(result_outer_first) and np.shape(result_outer_first) == (10_000,1)
                     and np.allclose(result_outer_first, _expected)),
            ("<code>result_inner_first</code> is <i>u</i>(<i>v</i><sup>T</sup><i>w</i>)",
             lambda: need(result_inner_first) and np.shape(result_inner_first) == (10_000,1)
                     and np.allclose(result_inner_first, _expected)),
            ("both execution times are measured",
             lambda: need(t_outer_first, t_inner_first)
                     and float(t_outer_first) > 0 and float(t_inner_first) >= 0),
            ("the relative error is computed and at the level of machine precision",
             lambda: need(rel_error_uvw) and 0 <= float(rel_error_uvw) < 1e-12),
        ],
    )
    _verdict
    return (ok_12i,)


@app.cell(hide_code=True)
def _(fmt_duration, mo, ok_12i, rel_error_uvw, t_inner_first, t_outer_first):
    mo.stop(not ok_12i)
    mo.md(rf"""
    <div class="nla-grid">
      <div class="nla-stat bad">
        <div class="v">{fmt_duration(t_outer_first)}</div>
        <div class="l">(u v<sup>T</sup>) w</div>
      </div>
      <div class="nla-stat">
        <div class="v">{fmt_duration(t_inner_first)}</div>
        <div class="l">u (v<sup>T</sup> w)</div>
      </div>
      <div class="nla-stat">
        <div class="v">{rel_error_uvw:.1e}</div>
        <div class="l">relative error between the two results</div>
      </div>
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">1.2 (ii)</span> <span class="ttl">Givens rotations</span>

    Let $n \in \mathbb{N}$. For indices $1 \leq i < j \leq n$ and $\theta \in [0, 2\pi)$, a Givens rotation matrix is defined as

    $$
    G_{i,j}(\theta) =
    \begin{bmatrix}
        I_{i-1} & & & & 0 \\
        & c & 0 & -s & \\
        & 0 & I_{j-i-1} & 0 & \\
        & s & 0 & c & \\
        0 & & & & I_{n-j}
    \end{bmatrix},
    $$

    where $c = \cos(\theta)$ and $s = \sin(\theta)$. Implement the effective left action $G_{i,j}(\theta) \cdot A$ of a Givens rotation on a matrix $A \in \mathbb{R}^{n \times n}$ and validate the result by explicit matrix multiplication.

    In Python, indices start at $0$: the condition $1 \le i < j \le n$ above becomes `0 <= i < j <= n-1`, so $G_{i,j}(\theta)$ has the entries $c$ at `[i, i]` and `[j, j]`, $-s$ at `[i, j]` and $s$ at `[j, i]`, and coincides with the identity everywhere else.

    Implement two functions:

    * `givens_matrix(n, i, j, theta)` builds the full matrix $G_{i,j}(\theta) \in \mathbb{R}^{n \times n}$, for the validation by explicit matrix multiplication;
    * `givens_left(A, i, j, theta)` returns $G_{i,j}(\theta) \cdot A$ **without** forming $G_{i,j}(\theta)$. Look at which rows of $A$ change.
    """)
    return


@app.cell
def _(np):
    def givens_matrix(n, i, j, theta):
        """The n-by-n Givens rotation matrix G_{i,j}(theta), 0-based indices i < j."""
        # Solution
        assert i < j

        G = np.eye(n)
        G[i, i] = np.cos(theta)
        G[j, j] = np.cos(theta)
        G[i, j] = -np.sin(theta)
        G[j, i] = np.sin(theta)

        return G


    def givens_left(A, i, j, theta):
        """The product G_{i,j}(theta) @ A, computed without forming G_{i,j}(theta)."""
        # Solution: only rows i and j change; A is overwritten in place.
        assert i < j

        rows = A[[i, j], :]
        rows = np.array([[np.cos(theta), -np.sin(theta)], [np.sin(theta), np.cos(theta)]]) @ rows

        A[[i, j], :] = rows
        return A

    return givens_left, givens_matrix


@app.cell(hide_code=True)
def _(check, givens_left, givens_matrix, np):
    def _A(n, seed=4):
        return np.random.default_rng(seed).normal(size=(n, n))


    def _agrees(n, i, j, theta):
        _M = _A(n)
        return np.allclose(givens_left(_M.copy(), i, j, theta), givens_matrix(n, i, j, theta) @ _M)


    def _only_rows_i_j(n, i, j, theta):
        _M = _A(n)
        _changed = ~np.isclose(givens_left(_M.copy(), i, j, theta), _M).all(axis=1)
        return set(np.flatnonzero(_changed).tolist()) <= {i, j}


    ok_12ii, _verdict = check(
        "Exercise 1.2 (ii)",
        [
            ("<code>givens_matrix</code> is orthogonal: G<sup>T</sup>G = I",
             lambda: np.allclose(givens_matrix(30, 4, 17, 0.7).T @ givens_matrix(30, 4, 17, 0.7),
                                 np.eye(30))),
            ("<code>givens_matrix</code> has c, &minus;s, s, c at the positions (i,i), (i,j), (j,i), (j,j)",
             lambda: np.allclose(givens_matrix(5, 1, 3, 0.1)[np.ix_([1, 3], [1, 3])],
                                 [[np.cos(0.1), -np.sin(0.1)], [np.sin(0.1), np.cos(0.1)]])),
            ("<code>givens_left</code> agrees with the explicit product, for several i, j and &theta;",
             lambda: all(_agrees(60, _i, _j, _t) for _i, _j, _t in ((0, 1, 0.1), (3, 57, 2.0), (10, 11, 5.5)))),
            ("<code>givens_left</code> changes only rows i and j of A",
             lambda: _only_rows_i_j(60, 7, 41, 0.1)),
        ],
    )
    _verdict
    return (ok_12ii,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Measure execution time for $n \in \{100, 1000, 10.000\}$ and $\theta = 0.1$.

    /// admonition | A warning about n = 10.000
        type: warn

    At $n = 10.000$, the explicit matrix $G_{i,j}(\theta)$ alone takes **800 MB** of memory, and so do $A$ and the product. The explicit multiplication then takes from several seconds to minutes, depending on your machine. This is why the experiment only runs after you set `GIVENS_RUN = True` in the cell below; start with `GIVENS_NS = [100, 1000]` and add `10_000` once everything works.
    ///
    """)
    return


@app.cell
def _():
    # Settings for the timing experiment.
    GIVENS_RUN = True              # <-- set to True to run the experiment
    GIVENS_NS = [100, 1000, 10_000]
    return GIVENS_NS, GIVENS_RUN


@app.cell
def _(
    GIVENS_NS,
    GIVENS_RUN,
    givens_left,
    givens_matrix,
    mo,
    np,
    ok_12ii,
    time,
):
    mo.stop(not ok_12ii, mo.md("*Finish `givens_matrix` and `givens_left` first.*").callout("warn"))
    mo.stop(not GIVENS_RUN, mo.md("*Set `GIVENS_RUN = True` in the cell above to run this experiment.*").callout("neutral"))

    theta = 0.1
    t_explicit = []
    t_effective = []
    for _n in GIVENS_NS:
        _A = np.random.default_rng(_n).normal(size=(_n, _n))
        _i, _j = 0, _n - 1

        # Solution
        _start = time.time()
        _res2 = givens_matrix(_n, _i, _j, theta) @ _A
        _end = time.time()
        t_explicit.append(_end - _start)

        _start = time.time()
        _res1 = givens_left(_A, _i, _j, theta)      # overwrites _A, so it runs second
        _end = time.time()
        t_effective.append(_end - _start)

        _rel_err = np.linalg.norm(_res1 - _res2) / np.linalg.norm(_res2)
        assert _rel_err < 1e-14
        del _res1, _res2

    t_explicit, t_effective
    return t_effective, t_explicit


@app.cell(hide_code=True)
def _(GIVENS_NS, fmt_duration, mo, t_effective, t_explicit):
    mo.stop(len(t_explicit) != len(GIVENS_NS) or len(t_effective) != len(GIVENS_NS))
    mo.md(
        "| $n$ | explicit $G_{i,j}(\\theta) \\cdot A$ | effective left action | ratio |\n|---|---|---|---|\n"
        + "\n".join(
            f"| {_n:,} | {fmt_duration(_a)} | {fmt_duration(_b)} | {_a / max(_b, 1e-12):,.0f}&times; |"
            for _n, _a, _b in zip(GIVENS_NS, t_explicit, t_effective)
        )
    ).center()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec3"></a>
    ## <span class="num">Exercise 1.3</span> <span class="ttl">Gram&ndash;Schmidt Orthogonalization</span>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We explore the differences between the classical and the modified Gram–Schmidt algorithm.

    Given linearly independent vectors $v_1, \ldots, v_k \in \mathbb{C}^n$, both algorithms compute orthonormal vectors $q_1, \ldots, q_k \in \mathbb{C}^n$ satisfying

    $$
    \operatorname{span}\{v_1, \ldots, v_j\} = \operatorname{span}\{q_1, \ldots, q_j\}, \quad j = 1, \ldots, k.
    $$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    _classical = mo.md(r"""
    **Classical Gram–Schmidt algorithm**

    **for** $j = 1, \ldots, k$ **do**<br>
    &emsp;$\widehat{q}_j = v_j$<br>
    &emsp;**for** $i = 1, \ldots, j-1$ **do**<br>
    &emsp;&emsp;$\widehat{q}_j = \widehat{q}_j - (v_j, q_i)\, q_i$<br>
    &emsp;**end for**<br>
    &emsp;$q_j = \widehat{q}_j \,/\, \|\widehat{q}_j\|_2$<br>
    **end for**
    """)

    _modified = mo.md(r"""
    **Modified Gram–Schmidt algorithm**

    **for** $j = 1, \ldots, k$ **do**<br>
    &emsp;$\widehat{q}_j = v_j$<br>
    &emsp;**for** $i = 1, \ldots, j-1$ **do**<br>
    &emsp;&emsp;$\widehat{q}_j = \widehat{q}_j - (\widehat{q}_j, q_i)\, q_i$<br>
    &emsp;**end for**<br>
    &emsp;$q_j = \widehat{q}_j \,/\, \|\widehat{q}_j\|_2$<br>
    **end for**
    """)

    mo.hstack([_classical.callout("neutral"), _modified.callout("neutral")], widths="equal", gap=1.5)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The classical and the modified Gram–Schmidt algorithms are mathematically equivalent, i.e., they compute the same orthonormal vectors in *exact* arithmetic.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">1.3</span> <span class="ttl">Classical and modified Gram–Schmidt</span>

    Implement both algorithms. Both functions take $V \in \mathbb{C}^{n \times k}$ with linearly independent columns $v_1, \dots, v_k$ and return $Q = [q_1, \dots, q_k]$, following the pseudo code above. They must **not** modify $V$.

    /// admonition | A common mistake: views instead of copies
        type: danger

    In NumPy, `q_hat = V[:, j]` does **not** copy the column, it creates a *view* into `V`. A subsequent in-place update `q_hat -= c * Q[:, i]` then changes column $j$ of `V` itself, and the classical algorithm, which keeps reading `V[:, j]`, silently becomes the modified one.

    Write `q_hat = V[:, j].copy()`, or use updates that create a new array (`q_hat = q_hat - c * Q[:, i]`). The checks below test for this.
    ///

    *Hints.* `np.vdot(a, b)` computes $a^H b$, so the inner product $(x, y) = y^H x$ is `np.vdot(y, x)`. Allocate the output with `Q = np.zeros(V.shape, dtype=complex)`.
    """)
    return


@app.cell
def _(np):
    def classical_gs(V):
        """Classical Gram-Schmidt.  V: (n, k) array with linearly independent columns.
        Returns Q: (n, k) array with orthonormal columns.  Does not modify V."""
        # Solution
        k = V.shape[1]
        Q = np.zeros_like(V, dtype=complex)
        for j in range(k):
            q_hat = V[:, j].copy()          # .copy(): V[:, j] alone is a view into V
            for i in range(j):
                q_i = Q[:, i]
                q_hat = q_hat - np.dot(V[:, j], q_i.conj()) * q_i      # (v_j, q_i) q_i
            Q[:, j] = q_hat / np.linalg.norm(q_hat)
        return Q

    def modified_gs(V):
        """Modified Gram-Schmidt.  Same interface as classical_gs."""
        # Solution
        k = V.shape[1]
        Q = np.zeros_like(V, dtype=complex)
        for j in range(k):
            q_hat = V[:, j].copy()          # .copy(): V[:, j] alone is a view into V
            for i in range(j):
                q_i = Q[:, i]
                q_hat = q_hat - np.dot(q_hat, q_i.conj()) * q_i        # (q_hat_j, q_i) q_i
            Q[:, j] = q_hat / np.linalg.norm(q_hat)
        return Q

    return classical_gs, modified_gs


@app.cell(hide_code=True)
def _(
    check,
    classical_gs,
    gs_testcase,
    is_orthonormal,
    modified_gs,
    np,
    orthogonality_error,
):
    def _structural(fn, label):
        return [
            (label + ": Q has the same shape as V",
             lambda: np.shape(fn(gs_testcase())) == (120, 14)),
            (label + ": the columns of Q are orthonormal",
             lambda: is_orthonormal(fn(gs_testcase()))),
            (label + ": V itself is not modified",
             lambda: (lambda _V: (fn(_V), np.array_equal(_V, gs_testcase()))[1])(gs_testcase())),
            (label + ": the spans are preserved, i.e. Q<sup>H</sup>V is upper triangular",
             lambda: (lambda _R: float(np.linalg.norm(np.tril(_R, -1))) < 1e-10 * float(np.linalg.norm(_R)))(
                 np.asarray(fn(gs_testcase())).conj().T @ gs_testcase())),
            (label + ": it also works on real input",
             lambda: is_orthonormal(fn(np.random.default_rng(3).normal(size=(60, 8))))),
        ]


    def _genuinely_different():
        """On an ill-conditioned V, the classical algorithm loses much more orthogonality."""
        _V = gs_testcase(kappa=1e8)
        return orthogonality_error(classical_gs(_V)) > 100 * orthogonality_error(modified_gs(_V))


    ok_13gs, _verdict = check(
        "Exercise 1.3 &mdash; <code>classical_gs</code> and <code>modified_gs</code>",
        _structural(classical_gs, "classical")
        + _structural(modified_gs, "modified")
        + [
            ("the two implementations really differ in floating-point arithmetic "
             "(if this fails, check the box about views above)",
             _genuinely_different),
        ],
    )
    _verdict
    return (ok_13gs,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">1.3</span> <span class="ttl">Extension: modified Gram–Schmidt with reorthogonalization</span>

    *Not part of the exercise.* Due to rounding errors, the vector obtained after subtracting the projections may not be exactly perpendicular to \(q_1,\dots,q_{j-1}\). Repeating the projection loop before normalizing can reduce this error.
    """)
    return


@app.cell
def _(np):
    def modified_gs_reorth(V):
        """Modified Gram-Schmidt with reorthogonalization.  Same interface as classical_gs."""

        k = V.shape[1]
        Q = np.zeros_like(V, dtype=complex)
        for j in range(k):
            q_hat = V[:, j].copy()          # .copy(): V[:, j] alone is a view into V
            for i in range(j):              # first pass
                q_i = Q[:, i]
                q_hat = q_hat - np.dot(q_hat, q_i.conj()) * q_i        # (q_hat_j, q_i) q_i
            for i in range(j):              # second pass
                q_i = Q[:, i]
                q_hat = q_hat - np.dot(q_hat, q_i.conj()) * q_i
            Q[:, j] = q_hat / np.linalg.norm(q_hat)
        return Q

    return (modified_gs_reorth,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">1.3</span> <span class="ttl">The orthogonality measure $F(A)$</span>

    The quantity $F(A) = \|I_k - A^H A\|_F$ for $A \in \mathbb{C}^{n \times k}$ (you can also take any other norm) measures how far $A$ is from having orthonormal columns. Write a function that computes this quantity.

    *Note.* $A^H$ is the conjugate transpose, `A.conj().T` in NumPy.
    """)
    return


@app.cell
def _(np):
    def orthogonality_error(A):
        """F(A) = || I_k - A^H A ||_F for A of shape (n, k), real or complex.  Returns a float."""
        # Solution
        k = A.shape[1]
        return float(np.linalg.norm(A.conj().T @ A - np.eye(k)))

    return (orthogonality_error,)


@app.cell(hide_code=True)
def _(check, np, orthogonality_error, orthonormal_sample):
    ok_13F, _verdict = check(
        "Exercise 1.3 &mdash; <code>orthogonality_error</code>",
        [
            ("returns a float",
             lambda: isinstance(orthogonality_error(orthonormal_sample()), float)),
            ("F(Q) &asymp; 0 for a real matrix with orthonormal columns",
             lambda: orthogonality_error(orthonormal_sample(complex_valued=False)) < 1e-12),
            ("F(Q) &asymp; 0 for a complex one, i.e. you used <i>A</i><sup>H</sup> and not <i>A</i><sup>T</sup>",
             lambda: orthogonality_error(orthonormal_sample(complex_valued=True)) < 1e-12),
            ("F(0) = &radic;k, the Frobenius norm of the identity I<sub>k</sub>",
             lambda: abs(orthogonality_error(np.zeros((40, 9))) - 3.0) < 1e-12),
        ],
    )
    _verdict
    return (ok_13F,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">1.3</span> <span class="ttl">The experiment</span>

    Perform the following experiment: For each $j = 1, 2, \ldots, 10$, generate $V \in \mathbb{C}^{1000 \times 100j}$, run both algorithms on $V$ and compare the errors.

    Plot the error as a function of $j$ (or the matrix size) to quickly get an impression of the qualitative behaviour. Then take a look at the precise numbers. A semilog plot shows the order of magnitude (much better than a normal plot). This is particularly useful for plotting errors.

    /// admonition | Run time
        type: warn

    For $j = 10$, the loops run about $500{,}000$ times per algorithm, so the full experiment takes some time. It only runs after you set `GS_RUN = True` in the cell below.
    ///
    """)
    return


@app.cell
def _():
    GS_RUN = True       # <-- set to True to run the experiment
    GS_J_MAX = 10       # <-- largest j; reduce it while you test your code
    return GS_J_MAX, GS_RUN


@app.cell
def _(
    GS_J_MAX,
    GS_RUN,
    classical_gs,
    mo,
    modified_gs,
    modified_gs_reorth,
    np,
    ok_13F,
    ok_13gs,
    orthogonality_error,
    plt,
):
    mo.stop(not (ok_13F and ok_13gs), mo.md("*Finish `classical_gs`, `modified_gs` and `orthogonality_error` first.*").callout("warn"))
    mo.stop(not GS_RUN, mo.md("*Set `GS_RUN = True` in the cell above to run the experiment.*").callout("neutral"))

    rng_13 = np.random.default_rng(1000)
    js = np.arange(1, GS_J_MAX + 1)
    errors_classical = np.zeros(js.size)
    errors_modified = np.zeros(js.size)
    errors_reorth = np.zeros(js.size)

    for _idx, _j in enumerate(mo.status.progress_bar(list(js), title="Gram-Schmidt")):
        # Solution
        _s = (1000, 100 * _j)
        _V = rng_13.normal(size=_s) + 1.j * rng_13.normal(size=_s)
        errors_classical[_idx] = orthogonality_error(classical_gs(_V))
        errors_modified[_idx] = orthogonality_error(modified_gs(_V))
        errors_reorth[_idx] = orthogonality_error(modified_gs_reorth(_V))

    fig_gs, ax_gs = plt.subplots(figsize=(8, 3.8), layout="constrained")
    # Solution
    ax_gs.plot(js, errors_classical, label="Classical GS")
    ax_gs.plot(js, errors_modified, label="Modified GS")
    ax_gs.plot(js, errors_reorth, label="Modified GS with reorthogonalization")
    ax_gs.set_yscale("log")
    ax_gs.legend()
    ax_gs.set_xlabel("$j$")
    ax_gs.set_ylabel("Error")

    fig_gs
    return errors_classical, errors_modified, errors_reorth, js


@app.cell(hide_code=True)
def _(GS_RUN, errors_classical, errors_modified, errors_reorth, js, mo):
    mo.stop(not GS_RUN)
    mo.md(
        "| $j$ | $V \\in \\mathbb{C}^{1000 \\times 100j}$ | $F(Q)$ classical | $F(Q)$ modified | $F(Q)$ modified, reorth. |\n|---|---|---|---|---|\n"
        + "\n".join(
            f"| {_j} | $1000 \\times {100 * _j}$ | {_c:.3e} | {_m:.3e} | {_r:.3e} |"
            for _j, _c, _m, _r in zip(js, errors_classical, errors_modified, errors_reorth)
        )
    ).center()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">1.3</span> <span class="ttl">Extension: an ill-conditioned example</span>

    *Not part of the exercise.* Random Gaussian matrices are well conditioned, so the experiment above only shows the beginning of the effect. We repeat it with matrices $V = U \Sigma W^H \in \mathbb{C}^{1000 \times 100j}$, where $U$ has orthonormal columns, $W$ is unitary and the singular values in $\Sigma$ are logarithmically spaced between $1$ and $10^{-8}$, so that $\kappa_2(V) = 10^{8}$ for every $j$.
    """)
    return


@app.cell
def _(
    GS_J_MAX,
    GS_RUN,
    classical_gs,
    gs_testcase,
    mo,
    modified_gs,
    modified_gs_reorth,
    np,
    ok_13F,
    ok_13gs,
    orthogonality_error,
    plt,
):
    mo.stop(not (ok_13F and ok_13gs), mo.md("*Finish `classical_gs`, `modified_gs` and `orthogonality_error` first.*").callout("warn"))
    mo.stop(not GS_RUN, mo.md("*Set `GS_RUN = True` in the cell above to run the experiment.*").callout("neutral"))

    js_ill = np.arange(1, GS_J_MAX + 1)
    errors_classical_ill = np.zeros(js_ill.size)
    errors_modified_ill = np.zeros(js_ill.size)
    errors_reorth_ill = np.zeros(js_ill.size)

    for _idx, _j in enumerate(mo.status.progress_bar(list(js_ill), title="Gram-Schmidt, kappa = 1e8")):
        _V = gs_testcase(n=1000, k=100 * _j, seed=1000 + _j, kappa=1e8)
        errors_classical_ill[_idx] = orthogonality_error(classical_gs(_V))
        errors_modified_ill[_idx] = orthogonality_error(modified_gs(_V))
        errors_reorth_ill[_idx] = orthogonality_error(modified_gs_reorth(_V))

    fig_gs_ill, ax_gs_ill = plt.subplots(figsize=(8, 3.8), layout="constrained")
    ax_gs_ill.plot(js_ill, errors_classical_ill, label="Classical GS")
    ax_gs_ill.plot(js_ill, errors_modified_ill, label="Modified GS")
    ax_gs_ill.plot(js_ill, errors_reorth_ill, label="Modified GS with reorthogonalization")
    ax_gs_ill.set_yscale("log")
    ax_gs_ill.legend(loc="center left", bbox_to_anchor=(1.02, 0.5))
    ax_gs_ill.set_xlabel("$j$")
    ax_gs_ill.set_ylabel("Error")
    ax_gs_ill.set_title(r"$\kappa_2(V) = 10^8$")

    fig_gs_ill
    return errors_classical_ill, errors_modified_ill, errors_reorth_ill, js_ill


@app.cell(hide_code=True)
def _(
    GS_RUN,
    errors_classical_ill,
    errors_modified_ill,
    errors_reorth_ill,
    js_ill,
    mo,
):
    mo.stop(not GS_RUN)
    mo.md(
        "| $j$ | $V \\in \\mathbb{C}^{1000 \\times 100j}$, $\\kappa_2(V) = 10^8$ | $F(Q)$ classical | $F(Q)$ modified | $F(Q)$ modified, reorth. |\n|---|---|---|---|---|\n"
        + "\n".join(
            f"| {_j} | $1000 \\times {100 * _j}$ | {_c:.3e} | {_m:.3e} | {_r:.3e} |"
            for _j, _c, _m, _r in zip(js_ill, errors_classical_ill, errors_modified_ill, errors_reorth_ill)
        )
    ).center()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Discuss the results.**
    """)
    return


@app.cell
def _():
    # Solution: discussion of the experiment in Exercise 1.3.
    answer_13 = r"""
    The algorithms are mathematically equivalent, but not numerically. 

    The classical Gram-Schmidt algorithm is numerically unstable, especially for ill-conditioned matrices. As the size of the matrix increases (i.e., as j increases), the error in the orthogonality measure F(Q) grows significantly for the classical GS method. 

    For the modified GS methods, the error remains much smaller. This is due to the fact that the modified GS algorithm is more numerically stable, as it reduces the accumulation of rounding errors by orthogonalizing against all previously computed vectors in a more stable manner.
    """
    return (answer_13,)


@app.cell(hide_code=True)
def _(answer_13, show_answer):
    show_answer(answer_13, "Exercise 1.3")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec4"></a>
    ## <span class="num">Submission</span> <span class="ttl">Submission instructions</span>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    1. Fill in the `student` cell
    2. set `GIVENS_RUN = True` and `GS_RUN = True` so that both experiments are part of your submission
    3. **export the notebook to HTML** and upload the HTML file to ISIS:

    ```bash
    marimo export html nb1_matrices_norms.py -o nb1_matrices_norms.html
    ```

    (or use the HTML export option in the editor menu).

    /// admonition | Why we ask for the HTML export specifically
        type: tip

    `marimo export html` **runs the notebook from scratch, top to bottom, in a fresh kernel**, and writes down what comes out. So an export that completes without red cells is a proof that your notebook reproduces.
    ///
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    /// details | Sources and further reading

    * marimo documentation: <https://docs.marimo.io>.

    ///
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="helpers"></a>
    # <span class="num">Utilities</span> <span class="ttl">Helper functions for the notebook</span>
    """)
    return


@app.cell
def _():
    import marimo as mo # import marimo to format text and create interactive controls

    return (mo,)


@app.cell(hide_code=True)
def _():
    from pathlib import Path

    TU_LOGO_SVG = (
        Path(__file__).resolve().parent / "assets" / "Logo_der_Technischen_Universität_Berlin.svg"
    ).read_text(encoding="utf-8")
    return (TU_LOGO_SVG,)


@app.cell(hide_code=True)
def _(mo):
    mo.Html(
        """
    <style>
    /* ===== NLA WS 26/27 -- homework sheet styling ==========================
       Palette: TU Berlin red #c50e1f (brand), deep red #8a0a16 / #5c0710,
       navy #1f4e79 and amber #d97706 for the figures.                      */
    .nla-banner {
      position: relative; overflow: hidden;
      background:
        radial-gradient(135% 155% at 90% -30%, rgba(255,255,255,.20) 0%,
                        rgba(255,255,255,0) 58%),
        linear-gradient(135deg, #4a0509 0%, #8a0a16 46%, #c50e1f 100%);
      color: #fff3f4;
      border-radius: 16px;
      padding: 1.7rem 1.9rem 1.45rem;
      box-shadow: 0 14px 34px -16px rgba(74,5,9,.65);
    }
    .nla-banner-top { display: flex; justify-content: space-between;
                      align-items: flex-start; gap: 1.4rem; }
    .nla-banner h1 {
      margin: .25rem 0 .1rem; font-size: 2.1rem; line-height: 1.08;
      letter-spacing: -.022em; color: #ffffff; font-weight: 750; border: none;
    }
    .nla-logo { flex: 0 0 auto; background: #ffffff; border-radius: 9px;
                padding: .55rem .7rem; width: 118px; height: 66px;
                box-shadow: 0 3px 12px -4px rgba(0,0,0,.35); }
    .nla-logo svg { display: block; width: 100%; height: 100%; }
    .nla-kicker {
      font-size: .70rem; font-weight: 700; letter-spacing: .17em;
      text-transform: uppercase; color: #ffd0d5;
    }
    .nla-sub { margin: .6rem 0 0; font-size: .94rem; line-height: 1.5;
               color: #f6dadd; max-width: 70ch; }
    .nla-people { display: flex; flex-wrap: wrap; gap: .3rem 1.6rem;
                  margin-top: .95rem; font-size: .8rem; color: #f6dadd; }
    .nla-people span { white-space: nowrap; }
    .nla-people i { font-style: normal; font-size: .64rem; letter-spacing: .11em;
                    text-transform: uppercase; color: #e59aa2;
                    margin-right: .4rem; }
    .nla-people b { color: #ffffff; font-weight: 620; }
    .nla-chips { display: flex; flex-wrap: wrap; gap: .4rem; margin-top: 1rem; }
    .nla-chip  { font-size: .715rem; padding: .25rem .62rem; border-radius: 999px;
                 background: rgba(255,255,255,.14); border: 1px solid rgba(255,255,255,.22);
                 color: #fbe4e6; white-space: nowrap; }
    .nla-chip b { color: #ffffff; font-weight: 650; }
    .nla-idcard { margin-top: 1.15rem; display: flex; flex-wrap: wrap;
                  gap: .85rem 2.1rem; padding: .8rem 1rem; border-radius: 11px;
                  background: rgba(255,255,255,.11); border: 1px solid rgba(255,255,255,.2); }
    .nla-field { display: flex; flex-direction: column; gap: .12rem; }
    .nla-field span { font-size: .635rem; text-transform: uppercase;
                      letter-spacing: .11em; color: #e8aeb4; }
    .nla-field b { font-size: .93rem; color: #ffffff; font-weight: 600; }
    .nla-field b.todo { color: #ffd166; font-style: italic; font-weight: 500; }

    /* ---------- section ribbons ------------------------------------------
       These are real <h2> markdown headings, so that marimo's outline panel
       (and the table of contents below) can find them.  :has() turns them
       back into the ribbon design.                                         */
    h1:has(> .num) {
        display: flex;
        align-items: baseline;
        gap: .7rem;
        flex-wrap: wrap;
        border-top: 2px solid rgba(197,14,31,.38);
        border-bottom: 2px solid rgba(197,14,31,.38);
        padding: .4rem 0;
        margin: 2.4rem 0 .2rem;
        font-size: 1.8rem;
        font-weight: 700;
        letter-spacing: -.015em;
    }
    h2:has(> .num) { display: flex; align-items: baseline; gap: .7rem;
                     flex-wrap: wrap;
                     border-bottom: 2px solid rgba(197,14,31,.38);
                     padding-bottom: .4rem; margin: 2.4rem 0 .2rem;
                     font-size: 1.42rem; font-weight: 700; letter-spacing: -.015em; }
    .num { font-size: .70rem; font-weight: 800; letter-spacing: .14em;
           text-transform: uppercase; color: #c50e1f;
           background: rgba(197,14,31,.11); border-radius: 6px;
           padding: .2rem .5rem; white-space: nowrap; }
    h2 > .ttl { font-size: 1.42rem; font-weight: 700; letter-spacing: -.015em; }

    /* ---------- exercise header ------------------------------------------- */
    h3:has(> .tag) { display: flex; align-items: center; gap: .65rem;
                     flex-wrap: wrap; margin: 1.9rem 0 .5rem;
                     font-size: 1.05rem; font-weight: 680; }
    /* a fading red line from the end of the title to the right margin */
    h3:has(> .tag)::after { content: ""; flex: 1 1 3rem; height: 2px; border-radius: 2px;
                            background: linear-gradient(90deg, rgba(197,14,31,.5), rgba(197,14,31,0)); }
    .tag { background: linear-gradient(135deg,#c50e1f,#8a0a16); color: #fff;
           font-weight: 750; font-size: .76rem; letter-spacing: .04em;
           border-radius: 7px; padding: .22rem .55rem; white-space: nowrap; }
    h3 > .ttl { font-weight: 680; font-size: 1.05rem; }
    .pts { font-size: .70rem; color: #64748b; border: 1px dashed rgba(100,116,139,.5);
           border-radius: 999px; padding: .12rem .5rem; font-weight: 500; }

    /* ---------- table of contents ----------------------------------------- */
    .nla-toc { display: grid; grid-template-columns: repeat(auto-fit, minmax(265px,1fr));
               gap: 1.1rem 1.8rem; border: 1px solid rgba(197,14,31,.25);
               border-radius: 12px; padding: 1rem 1.2rem; margin: 1rem 0 1.3rem;
               background: rgba(197,14,31,.035); }
    .nla-toc .h { font-size: .66rem; font-weight: 800; letter-spacing: .14em;
                  text-transform: uppercase; color: #c50e1f;
                  padding-bottom: .35rem; margin-bottom: .3rem;
                  border-bottom: 1px solid rgba(197,14,31,.2); }
    .nla-toc a { display: flex; gap: .55rem; align-items: baseline;
                 text-decoration: none; color: inherit; padding: .17rem .3rem;
                 border-radius: 5px; font-size: .855rem; line-height: 1.4; }
    .nla-toc a:hover { background: rgba(197,14,31,.09); }
    .nla-toc a .n { flex: 0 0 1.45rem; font-weight: 750; color: #c50e1f;
                    font-variant-numeric: tabular-nums; }
    .nla-toc a .d { color: #64748b; font-size: .78rem; }

    /* ---------- small cards ------------------------------------------------ */
    .nla-cite { border-left: 4px solid #c50e1f; background: rgba(197,14,31,.065);
                border-radius: 0 9px 9px 0; padding: .8rem 1rem;
                font-size: .9rem; line-height: 1.5; }
    .nla-cite .t { font-weight: 680; }
    .nla-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(165px,1fr));
                gap: .6rem; margin: .8rem 0; }
    .nla-stat { border: 1px solid rgba(100,116,139,.28); border-radius: 11px;
                padding: .7rem .85rem; background: rgba(100,116,139,.055); }
    .nla-stat .v { font-size: 1.52rem; font-weight: 760; letter-spacing: -.02em;
                   line-height: 1.1; color: #1f4e79; }
    .nla-stat .l { font-size: .74rem; color: #64748b; margin-top: .18rem; line-height: 1.35; }
    .nla-stat.bad .v { color: #c50e1f; }

    /* ---------- verdict boxes --------------------------------------------- */
    .nla-verdict { border: 1px solid rgba(100,116,139,.28); border-left-width: 4px;
                   border-radius: 0 11px 11px 0; padding: .65rem .9rem;
                   margin: .35rem 0 1.1rem; background: rgba(100,116,139,.05); }
    .nla-verdict.pass { border-left-color: #15803d; background: rgba(21,128,61,.07); }
    .nla-verdict.fail { border-left-color: #c50e1f; background: rgba(197,14,31,.06); }
    .nla-verdict.todo { border-left-color: #d97706; background: rgba(217,119,6,.055); }
    .nla-verdict .hd { display: flex; justify-content: space-between; gap: 1rem;
                       align-items: baseline; font-weight: 680; font-size: .92rem;
                       margin-bottom: .1rem; }
    .nla-verdict .hd .sc { font-size: .78rem; font-weight: 600; color: #64748b;
                           font-variant-numeric: tabular-nums; white-space: nowrap; }
    .nla-verdict code { font-size: .8rem; }

    /* ---------- check rows / dashboard ------------------------------------ */
    .nla-checks { font-size: .875rem; line-height: 1.55; }
    .nla-checks div { padding: .08rem 0; }
    .nla-checks .ok   { color: #15803d; }
    .nla-checks .bad  { color: #b0101f; }
    .nla-checks .todo { color: #a16207; }
    .nla-dash { width: 100%; border-collapse: collapse; font-size: .875rem; }
    .nla-dash th { text-align: left; font-size: .68rem; text-transform: uppercase;
                   letter-spacing: .1em; color: #64748b; padding: .3rem .5rem;
                   border-bottom: 1px solid rgba(100,116,139,.3); }
    .nla-dash td { padding: .34rem .5rem; border-bottom: 1px solid rgba(100,116,139,.14); }
    .nla-dash td.s { width: 2.2rem; font-size: 1rem; text-align: center; }
    .nla-bar { height: 9px; border-radius: 999px; background: rgba(100,116,139,.2);
               overflow: hidden; margin: .55rem 0 .15rem; }
    .nla-bar > i { display: block; height: 100%;
                   background: linear-gradient(90deg,#8a0a16,#c50e1f); }

    /* ---------- footer ---------------------------------------------------- */
    .nla-foot { margin: 2.6rem 0 1rem; padding-top: .8rem;
                border-top: 2px solid rgba(197,14,31,.3);
                font-size: .78rem; color: #64748b; line-height: 1.65; }
    .nla-foot b { color: #c50e1f; }
    .nla-foot .ai { display: block; margin-top: .7rem; padding: .55rem .75rem;
                    border-radius: 8px; background: rgba(100,116,139,.08);
                    border: 1px dashed rgba(100,116,139,.35); font-size: .75rem; }

    @media (prefers-color-scheme: dark) {
      .nla-stat { border-color: rgba(148,163,184,.26); background: rgba(148,163,184,.08); }
      .nla-stat .v { color: #7dd3fc; }
      .nla-stat.bad .v { color: #fca5a5; }
      .nla-checks .ok { color: #4ade80; } .nla-checks .bad { color: #fca5a5; }
      .nla-checks .todo { color: #fcd34d; }
      .num { color: #ff8e9b; background: rgba(197,14,31,.22); }
      .nla-toc { border-color: rgba(255,142,155,.3); background: rgba(197,14,31,.07); }
      .nla-toc .h, .nla-toc a .n { color: #ff8e9b; }
      .nla-toc a:hover { background: rgba(255,142,155,.14); }
      .nla-verdict.fail { border-left-color: #ef4444; }
      .nla-foot b { color: #ff8e9b; }
    }
    </style>
    """
    )
    return


@app.cell(hide_code=True)
def _(student):
    _fields = [
        ("submitted by", "name"),
        ("matriculation no.", "matriculation"),
        ("study program", "program"),
    ]


    def _esc(text):
        """Escape special characters before inserting text into HTML."""
        return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


    cards = ""
    for _label, _key in _fields:
        _val = str(student.get(_key, "")).strip()
        _missing = _val == ""
        _cls = "todo" if _missing else ""
        _shown = "not filled in" if _missing else _esc(_val)
        cards += (
            '<div class="nla-field"><span>' + _label + '</span>'
            '<b class="' + _cls + '">' + _shown + "</b></div>"
        )
    return (cards,)


@app.cell(hide_code=True)
def _(mo, student):
    missing_keys = [
        _k
        for _k in ("name", "matriculation", "program")
        if not str(student.get(_k, "")).strip()
    ]

    still = "`" + "`, `".join(missing_keys) + "`" if missing_keys else ""

    if missing_keys:
        registration_message = mo.md(f"""
    **Please fill in the cell above.** Still missing: {still}.""").callout(kind="danger")
    else:
        registration_message = mo.md(f"""Thanks, **{student["name"]}** — you are registered as `{student["matriculation"]}` ({student["program"]}).""").callout(kind="success")
    return (registration_message,)


@app.cell(hide_code=True)
def _(mo, np):
    vers = {
        "marimo": mo.__version__,
        "numpy": np.__version__,
        "matplotlib": __import__("matplotlib").__version__,
        "Python": __import__("platform").python_version(),
    }

    versions_text = " · ".join(f"**{_k}** `{_v}`" for _k, _v in vers.items())
    return (versions_text,)


@app.cell(hide_code=True)
def _(mo):
    def check(title, tests):
        """Run (label, predicate) pairs and render a verdict box.

        Returns (everything_passed, html).  A predicate that raises
        NotImplementedError counts as 'not implemented yet' rather than 'wrong'.
        """
        rows, n_ok, n_todo = [], 0, 0
        for label, predicate in tests:
            try:
                passed = bool(predicate())
            except NotImplementedError:
                n_todo += 1
                rows.append('<div class="todo">&#9744; ' + label + " &mdash; not implemented yet</div>")
                continue
            except Exception as exc:  # noqa: BLE001
                rows.append('<div class="bad">&#10060; ' + label + " &mdash; raised <code>"
                            + type(exc).__name__ + ": " + str(exc).replace("<", "&lt;")[:180]
                            + "</code></div>")
                continue
            if passed:
                n_ok += 1
                rows.append('<div class="ok">&#9989; ' + label + "</div>")
            else:
                rows.append('<div class="bad">&#10060; ' + label + "</div>")

        n = len(tests)
        n_fail = n - n_ok - n_todo
        state = "pass" if n_ok == n else ("todo" if n_fail == 0 else "fail")
        note = {"pass": "all checks passed", "todo": "not implemented yet", "fail": "not there yet"}[state]
        html = (
            '<div class="nla-verdict ' + state + '">'
            '<div class="hd"><span>' + title + "</span>"
            '<span class="sc">' + f"{n_ok}/{n} &middot; {note}" + "</span></div>"
            '<div class="nla-bar"><i style="width:' + f"{100 * n_ok / n:.0f}" + '%"></i></div>'
            '<div class="nla-checks">' + "".join(rows) + "</div></div>"
        )
        return n_ok == n, mo.Html(html)


    def need(*values):
        """Raise NotImplementedError while one of the values is still None (a TODO)."""
        if any(_v is None for _v in values):
            raise NotImplementedError
        return True


    def show_answer(text, label):
        """Display a written answer, or a reminder while it is still empty."""
        if "replace this text" in text or not text.strip():
            return mo.md(f"**Your answer to {label} is still missing.**").callout("warn")
        return mo.md(text).callout("success")

    return check, need, show_answer


@app.cell(hide_code=True)
def _(np):
    def fmt_duration(seconds):
        """A wall-clock duration in words."""
        _s = float(seconds)
        if _s < 1e-6:
            return f"{_s * 1e9:.3g} ns"
        if _s < 1e-3:
            return f"{_s * 1e6:.3g} µs"
        if _s < 1.0:
            return f"{_s * 1e3:.3g} ms"
        if _s < 60:
            return f"{_s:.3g} s"
        return f"{_s / 60:.3g} min"


    def is_orthonormal(Q, tol=1e-10):
        """Q^H Q = I, i.e. the columns of Q are orthonormal."""
        Q = np.asarray(Q)
        return bool(np.allclose(Q.conj().T @ Q, np.eye(Q.shape[1]), atol=tol))


    def orthonormal_sample(n=80, k=12, seed=2, complex_valued=True):
        """A matrix with orthonormal columns, for testing."""
        _r = np.random.default_rng(seed)
        _M = _r.normal(size=(n, k))
        if complex_valued:
            _M = _M + 1j * _r.normal(size=(n, k))
        return np.linalg.qr(_M)[0]


    def gs_testcase(n=120, k=14, seed=8, kappa=None):
        """A complex test matrix: Gaussian by default, or with condition number kappa."""
        _r = np.random.default_rng(seed)
        if kappa is None:
            return _r.normal(size=(n, k)) + 1j * _r.normal(size=(n, k))
        _U = np.linalg.qr(_r.normal(size=(n, k)) + 1j * _r.normal(size=(n, k)))[0]
        _W = np.linalg.qr(_r.normal(size=(k, k)) + 1j * _r.normal(size=(k, k)))[0]
        return (_U * np.logspace(0.0, -np.log10(kappa), k)) @ _W.conj().T

    return fmt_duration, gs_testcase, is_orthonormal, orthonormal_sample


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <div class="nla-foot">
      <b>Numerical Linear Algebra</b> · Technische Universität Berlin
      · Winter Semester 2026/27 · Programming sheet&nbsp;1.<br>
      Lecture: <b>Dr. Jan Zur</b>. Exercises:
      <b>Grégoire Pourtier</b>.
      Built with <a href="https://marimo.io">marimo</a>.<br>
      Found a mistake or a typo? Please send an email to
      <b><a href="mailto:gregoire.pourtier@tu-berlin.de">gregoire.pourtier@tu-berlin.de</a></b>
      <span class="ai">
        <b>Note on tooling.</b> Claude Opus 5.5 (Anthropic) assisted with wording, HTML formatting and some Python plotting code.
      </span>
    </div>
    """)
    return


if __name__ == "__main__":
    app.run()
