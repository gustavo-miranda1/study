# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "marimo",
#     "numpy>=1.26",
#     "matplotlib>=3.8",
#     "scipy>=1.11",
# ]
# ///
# Numerical Linear Algebra -- WS 2026/27 -- Programming Sheet 3 -- SOLUTION
# Technische Universitaet Berlin
#
#   Lecture:                      Dr. Jan Zur
#   Exercises and this notebook:  Gregoire Pourtier
#                                 <gregoire.pourtier@tu-berlin.de>
#
# Note on tooling: Claude Opus 5.5 (Anthropic) assisted with wording,
# HTML formatting and some Python plotting code.
#
# Run me with:   marimo edit nb3_stability_sol.py
# or, with uv:   uvx marimo edit --sandbox nb3_stability_sol.py

import marimo

__generated_with = "0.26.0"
app = marimo.App(
    width="medium",
    app_title="NLA WS 26/27 - Programming Sheet 3 (solution)",
    css_file="custom.css",
)


@app.cell(hide_code=True)
def _(TU_LOGO_SVG, cards, mo):
    mo.md(f"""
    <div class="nla-banner">
      <div class="nla-banner-top">
        <div>
          <div class="nla-kicker">Winter semester 2026/27 &nbsp;&middot;&nbsp;
            Programming sheet&nbsp;3 &nbsp;&middot;&nbsp; Solution</div>
          <h1>Numerical Linear Algebra</h1>
          <p class="nla-sub">
            Cancellation &middot; the Cholesky decomposition and its backward error
            &middot; forward and back substitution
            &middot; the growth factor and iterative refinement
          </p>
          <div class="nla-people">
            <span><i>Lecturer</i><b>Dr. Jan Zur</b></span>
            <span><i>Exercises</i><b>Gr&eacute;goire Pourtier</b></span>
          </div>
        </div>
        <div class="nla-logo">{TU_LOGO_SVG}</div>
      </div>
      <div class="nla-idcard">{cards}</div>
    </div>
    """)


@app.cell
def _():
    # +----------------------------------------------------------------------------+
    # EDIT THIS CELL.  Enter your data below, then press Ctrl/Cmd + Enter (or click
    # the play button at the bottom right of this cell).
    # +----------------------------------------------------------------------------+

    student = {
        "name": "",
        "matriculation": "",
        "program": "",
    }
    return (student,)


@app.cell(hide_code=True)
def _(mo, registration_message):
    mo.md(f"""
    {registration_message}
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    This notebook contains three exercises on rounding errors in actual computations: **cancellation**, the **backward stability of the Cholesky decomposition**, and an example where **LU with partial pivoting** is unstable, together with a cheap way to repair it. Each exercise is stated first and followed by the cells you have to complete. Every cell you have to edit contains a `TODO` comment.

    Below most exercises, a **check box** tests your code automatically: <span style="color: #d97706;">orange</span> means not implemented yet, <span style="color: red;">red</span> means a check failed and <span style="color: green;">green</span> means all checks passed. If a check fails, the failing line indicates which property was not satisfied (to some extent). You are, of course, welcome to add your own tests to check the validity of your results.

    /// admonition | Please respect the names of the variables and functions
        type: warn

    The automatic checks look for the variables and functions named in the exercise statements (for example `f_stable`, `cholesky` or `results_32`). Use **exactly these names**, with the stated meaning, and do not rename or overwrite them later in the notebook. Otherwise the checks cannot find your results and stay orange (or turn red).
    ///
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec0"></a>
    ## <span class="num">Setup</span> <span class="ttl">Libraries</span>
    """)


@app.cell
def _():
    # If this cell shows a red "ModuleNotFoundError", your environment is incomplete: see Programming Sheet 0.
    import matplotlib.pyplot as plt
    import numpy as np
    from scipy.linalg import hilbert

    return hilbert, np, plt


@app.cell(hide_code=True)
def _(mo, versions_text):
    mo.md(f"""
    /// admonition | Versions in use
        type: note

    {versions_text}
    ///
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec1"></a>
    ## <span class="num">Exercise 3.1</span> <span class="ttl">Cancellation</span>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In homework sheet 03, exercise 3.3 you rewrote the expressions

    $$
    f(x) = \sqrt{x + 1} - 1, \qquad g(x) = \frac{1 - \cos(x)}{\sin(x)}
    $$

    to avoid cancellation for $x \approx 0$. Here we look at what happens in double precision if we do not.

    ### <span class="tag">3.1 &nbsp;(i)</span> <span class="ttl">Two formulas for each function</span>

    Implement

    * `f_naive(x)` and `g_naive(x)`, which evaluate the formulas above exactly as they are written, and
    * `f_stable(x)` and `g_stable(x)`, which use your reformulations from the homework.

    All four functions must work for NumPy arrays `x` (use `np.sqrt`, `np.cos`, ... and no loops) and return an array of the same shape. You do not have to treat $x = 0$ separately.
    """)


@app.cell
def _(np):
    def f_naive(x):
        """sqrt(x + 1) - 1, evaluated as written."""
        # Solution
        return np.sqrt(x + 1) - 1

    def f_stable(x):
        """sqrt(x + 1) - 1, evaluated without cancellation for x close to 0."""
        # Solution: multiply by (sqrt(x + 1) + 1) / (sqrt(x + 1) + 1).
        return x / (np.sqrt(x + 1) + 1)

    def g_naive(x):
        """(1 - cos(x)) / sin(x), evaluated as written."""
        # Solution
        return (1 - np.cos(x)) / np.sin(x)

    def g_stable(x):
        """(1 - cos(x)) / sin(x), evaluated without cancellation for x close to 0."""
        # Solution: multiply by (1 + cos x) / (1 + cos x) and use 1 - cos^2 x = sin^2 x.
        return np.sin(x) / (1 + np.cos(x))

    return f_naive, f_stable, g_naive, g_stable


@app.cell(hide_code=True)
def _(check, f_naive, f_stable, g_naive, g_stable, np):
    # Test points on both sides of 0, from 1e-20 up to 1 (f) resp. pi/2 (g).
    _small = np.logspace(-20, -1, 60)
    _xf = np.concatenate([-_small[_small < 0.5], _small, [0.5, 1.0, 3.0, 8.0]])
    _xg = np.concatenate([-_small, _small, [0.5, 1.0, np.pi / 2]])
    # Accurate reference values: sqrt(1 + x) - 1 = expm1(log1p(x) / 2) and (1 - cos x)/sin x = tan(x/2).
    _f_ref = np.expm1(0.5 * np.log1p(_xf))
    _g_ref = np.tan(_xg / 2)

    def _rel(a, b):
        return np.max(np.abs(a - b) / np.abs(b))

    ok_31, _verdict = check(
        "Exercise 3.1 (i)",
        [
            (
                "all four functions take an array and return an array of the same shape",
                lambda: all(
                    np.shape(_h(np.linspace(0.1, 1, 7))) == (7,)
                    for _h in (f_naive, f_stable, g_naive, g_stable)
                ),
            ),
            (
                "<code>f_naive</code> and <code>g_naive</code> are the formulas as written",
                lambda: (
                    np.array_equal(f_naive(_xf), np.sqrt(_xf + 1) - 1)
                    and np.array_equal(g_naive(_xg), (1 - np.cos(_xg)) / np.sin(_xg))
                ),
            ),
            (
                "<code>f_stable</code> is accurate to a few units of roundoff for all test points",
                lambda: _rel(f_stable(_xf), _f_ref) < 1e-14,
            ),
            (
                "<code>g_stable</code> is accurate to a few units of roundoff for all test points",
                lambda: _rel(g_stable(_xg), _g_ref) < 1e-14,
            ),
        ],
    )
    _verdict
    return (ok_31,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">3.1 (ii)</span> <span class="ttl">Looking at the cancellation</span>

    Once your functions pass the checks, the plots below are created automatically. The first one shows both formulas on the interval $[-\delta, \delta]$. Move the slider to zoom in towards $x = 0$ and watch when the naive formulas stop making sense. The second plot shows the relative error

    $$
    \frac{|\mathrm{naive}(x) - \mathrm{stable}(x)|}{|\mathrm{stable}(x)|}, \qquad 10^{-17} \leq x \leq 1,
    $$

    where we use the stable formula as the reference.
    """)


@app.cell
def _(mo):
    delta_slider = mo.ui.slider(
        start=0,
        stop=17,
        step=1,
        value=7,
        show_value=True,
        label=r"zoom: $\delta = 10^{-k}$ with $k =$",
    )
    return (delta_slider,)


@app.cell(hide_code=True)
def _(delta_slider, f_naive, f_stable, g_naive, g_stable, mo, np, ok_31, plt):
    mo.stop(not ok_31)
    _delta = 10.0 ** (-delta_slider.value)
    _x = np.linspace(
        -_delta, _delta, 1000
    )  # an even number of points, so x = 0 is not included

    fig_zoom, _axes = plt.subplots(1, 2, figsize=(11, 3.6), layout="constrained")
    for _ax, _naive, _stable, _name in (
        (_axes[0], f_naive, f_stable, r"$f(x) = \sqrt{x+1} - 1$"),
        (_axes[1], g_naive, g_stable, r"$g(x) = (1 - \cos x)/\sin x$"),
    ):
        _ax.plot(_x, _naive(_x), ".", ms=2.5, color="#c50e1f", label="naive formula")
        _ax.plot(_x, _stable(_x), "-", lw=1.4, color="#1f4e79", label="stable formula")
        _ax.set_title(_name)
        _ax.set_xlabel("$x$")
        _ax.ticklabel_format(axis="both", style="sci", scilimits=(-3, 3))
    _axes[0].legend(loc="upper left", fontsize=8)
    mo.vstack([delta_slider, fig_zoom])


@app.cell(hide_code=True)
def _(f_naive, f_stable, g_naive, g_stable, mo, np, ok_31, plt):
    mo.stop(not ok_31)
    _u = 2.0**-53
    _x = np.logspace(-17, 0, 500)

    def _err(naive, stable):
        # zero errors cannot be shown on a log scale, so we lift them to 1e-18
        return np.maximum(np.abs(naive(_x) - stable(_x)) / np.abs(stable(_x)), 1e-18)

    fig_err31, ax_err31 = plt.subplots(figsize=(8, 3.8), layout="constrained")
    ax_err31.loglog(
        _x,
        _err(f_naive, f_stable),
        ".",
        ms=2.5,
        color="#1f4e79",
        label="$f$, naive formula",
    )
    ax_err31.loglog(
        _x,
        _err(g_naive, g_stable),
        ".",
        ms=2.5,
        color="#d97706",
        label="$g$, naive formula",
    )
    ax_err31.loglog(
        _x,
        np.minimum(_u / _x, 1),
        "--",
        lw=1,
        color="#1f4e79",
        alpha=0.6,
        label="$u/x$",
    )
    ax_err31.loglog(
        _x,
        np.minimum(_u / _x**2, 1),
        "--",
        lw=1,
        color="#d97706",
        alpha=0.6,
        label="$u/x^2$",
    )
    ax_err31.axhline(_u, color="gray", lw=0.8, ls=":")
    ax_err31.text(2e-17, _u * 2, "$u$", color="gray", fontsize=9)
    ax_err31.set_ylim(1e-18, 10)
    ax_err31.set_xlabel("$x$")
    ax_err31.set_ylabel("relative error")
    ax_err31.legend(fontsize=8, loc="upper right")
    fig_err31


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec2"></a>
    ## <span class="num">Exercise 3.2</span> <span class="ttl">The Cholesky Decomposition</span>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">3.2 &nbsp;(i)</span> <span class="ttl">Implementation</span>

    Implement Algorithm 2 of the lecture notes as a function `cholesky(A)`, which returns the lower triangular factor $L$ of $A = LL^T$ for a real symmetric positive definite matrix $A$:

    /// admonition | Algorithm 2 (Cholesky decomposition)
        type: info

    **for** $j = 1, \ldots, n$ **do**<br>
    &emsp; $l_{jj} = \big(a_{jj} - \sum_{k=1}^{j-1} l_{jk}^2\big)^{1/2}$<br>
    &emsp; **for** $i = j+1, \ldots, n$ **do**<br>
    &emsp;&emsp; $l_{ij} = \frac{1}{l_{jj}}\big(a_{ij} - \sum_{k=1}^{j-1} l_{ik}l_{jk}\big)$<br>
    &emsp; **end for**<br>
    **end for**
    ///

    As in the MATLAB implementation in the lecture notes, raise a `ValueError` if the number under the square root is $\leq 0$, i.e. if $A$ is (numerically) not positive definite. Of course, do not use `np.linalg.cholesky`. You may replace the inner loop and the sums by slices and the `@` product, but two plain loops are fine as well.
    """)


@app.cell
def _(np):
    def cholesky(A):
        """Cholesky factor L (lower triangular, positive diagonal) with A = L L^T, by Algorithm 2.
        Raises ValueError if A is (numerically) not positive definite."""
        # Solution:
        n = A.shape[0]
        L = np.zeros((n, n))
        for j in range(n):
            d = A[j, j] - L[j, :j] @ L[j, :j]
            if d <= 0:
                raise ValueError("The matrix is (numerically) not positive definite")
            L[j, j] = np.sqrt(d)
            L[j + 1 :, j] = (A[j + 1 :, j] - L[j + 1 :, :j] @ L[j, :j]) / L[j, j]
        return L

    return (cholesky,)


@app.cell(hide_code=True)
def _(check, cholesky, np):
    _r = np.random.default_rng(321)
    _B = _r.normal(size=(30, 30))
    _A = _B @ _B.T + 0.1 * np.eye(30)

    def _raises_value_error(M):
        try:
            cholesky(M)
        except ValueError:
            return True
        return False

    ok_32i, _verdict = check(
        "Exercise 3.2 (i) &mdash; <code>cholesky</code>",
        [
            (
                "returns a lower triangular matrix with positive diagonal",
                lambda: (
                    lambda L: (
                        np.shape(L) == (30, 30)
                        and np.allclose(np.triu(L, 1), 0)
                        and np.all(np.diag(L) > 0)
                    )
                )(cholesky(_A.copy())),
            ),
            (
                "L L<sup>T</sup> = A",
                lambda: (lambda L: np.allclose(L @ L.T, _A))(cholesky(_A.copy())),
            ),
            (
                "agrees with <code>np.linalg.cholesky</code>",
                lambda: np.allclose(cholesky(_A.copy()), np.linalg.cholesky(_A)),
            ),
            (
                "does not change its argument",
                lambda: (lambda M: (cholesky(M), np.array_equal(M, _A))[1])(_A.copy()),
            ),
            (
                "works for 1&nbsp;&times;&nbsp;1 and 2&nbsp;&times;&nbsp;2 matrices",
                lambda: (
                    np.allclose(cholesky(np.array([[4.0]])), [[2.0]])
                    and np.allclose(
                        cholesky(np.array([[4.0, 2.0], [2.0, 5.0]])),
                        [[2.0, 0.0], [1.0, 2.0]],
                    )
                ),
            ),
            (
                "raises a <code>ValueError</code> for symmetric matrices that are not positive definite",
                lambda: (
                    _raises_value_error(np.array([[1.0, 2.0], [2.0, 1.0]]))
                    and _raises_value_error(np.array([[-1.0, 0.0], [0.0, 1.0]]))
                ),
            ),
        ],
    )
    _verdict
    return (ok_32i,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">3.2 (ii)</span> <span class="ttl">The backward error in practice</span>

    By Corollary 3.15, the computed Cholesky factor $\widehat L$ satisfies

    $$
    A + \Delta A = \widehat L \widehat L^T, \qquad \frac{\|\Delta A\|_2}{\|A\|_2} \leq \frac{n\gamma_{n+1}}{1 - n\gamma_{n+1}} = n^2 u + \mathcal{O}(n^3u^2), \qquad \gamma_k = \frac{ku}{1 - ku}.
    $$

    We now repeat the experiment of Example 3.16 in the lecture notes and compare the relative backward error $\|\widehat L\widehat L^T - A\|_2/\|A\|_2$ with this bound for

    * random SPD matrices $A = BB^T$, where $B$ is an $n \times n$ matrix with standard normal entries (`rng_32.normal(size=(n, n))`), for $n = 10, 11, \ldots, 100$;
    * the Hilbert matrices $H_n = [1/(i + j - 1)]$ (Example 3.12), for $n = 2, 3, \ldots, 12$. They are available as `hilbert(n)` (imported from `scipy.linalg` in the setup cell).

    Use your function `cholesky`. For each matrix, append a dictionary with the following keys to the list `results_32`:

    | key | content |
    |---|---|
    | `"matrix"` | `"random"` or `"hilbert"` |
    | `"n"` | $n$ |
    | `"cond"` | $\kappa_2(A)$ |
    | `"backward error"` | $\|\widehat L\widehat L^T - A\|_2/\|A\|_2$ |
    | `"bound"` | the bound $n\gamma_{n+1}/(1 - n\gamma_{n+1})$ of Corollary 3.15 |

    (The product $\widehat L\widehat L^T$ and the difference are themselves computed in floating point, so we see the backward error only up to errors of order $u$. This is good enough here.)
    """)


@app.cell
def _():
    unit_roundoff = 2.0**-53
    return (unit_roundoff,)


@app.cell
def _(cholesky, hilbert, mo, np, ok_32i, unit_roundoff):
    mo.stop(not ok_32i, mo.md("*Finish `cholesky` first.*").callout("warn"))

    rng_32 = np.random.default_rng(32)
    ns_random_32 = list(range(10, 101))
    ns_hilbert_32 = list(range(2, 13))

    # Solution
    def _gamma(k):
        return k * unit_roundoff / (1 - k * unit_roundoff)

    results_32 = []
    _matrices = [
        ("random", _n, (lambda B: B @ B.T)(rng_32.normal(size=(_n, _n))))
        for _n in ns_random_32
    ] + [("hilbert", _n, hilbert(_n)) for _n in ns_hilbert_32]
    for _kind, _n, _A in _matrices:
        _L = cholesky(_A)
        results_32.append(
            {
                "matrix": _kind,
                "n": _n,
                "cond": np.linalg.cond(_A),
                "backward error": np.linalg.norm(_L @ _L.T - _A, 2)
                / np.linalg.norm(_A, 2),
                "bound": _n * _gamma(_n + 1) / (1 - _n * _gamma(_n + 1)),
            }
        )
    return ns_hilbert_32, ns_random_32, results_32


@app.cell(hide_code=True)
def _(check, hilbert, need, np, ns_hilbert_32, ns_random_32, results_32):
    _keys = {"matrix", "n", "cond", "backward error", "bound"}
    _u = 2.0**-53

    def _rows(kind):
        return [_d for _d in results_32 if _d["matrix"] == kind]

    def _bound(n):
        _g = (n + 1) * _u / (1 - (n + 1) * _u)
        return n * _g / (1 - n * _g)

    ok_32ii, _verdict = check(
        "Exercise 3.2 (ii)",
        [
            (
                "<code>results_32</code> has one entry with all keys for each matrix",
                lambda: (
                    need(results_32 or None)
                    and all(_keys <= set(_d) for _d in results_32)
                    and [_d["n"] for _d in _rows("random")] == ns_random_32
                    and [_d["n"] for _d in _rows("hilbert")] == ns_hilbert_32
                ),
            ),
            (
                "<code>bound</code> is n&gamma;<sub>n+1</sub>/(1 &minus; n&gamma;<sub>n+1</sub>)",
                lambda: (
                    need(results_32 or None)
                    and all(
                        np.isclose(_d["bound"], _bound(_d["n"])) for _d in results_32
                    )
                ),
            ),
            (
                "the condition numbers of the Hilbert matrices are correct",
                lambda: (
                    need(results_32 or None)
                    and all(
                        np.isclose(
                            _d["cond"], np.linalg.cond(hilbert(_d["n"])), rtol=1e-2
                        )
                        for _d in _rows("hilbert")
                    )
                ),
            ),
            (
                "the random matrices are of the form BB<sup>T</sup> with n&nbsp;&times;&nbsp;n matrices B (condition numbers &gt; 10)",
                lambda: (
                    need(results_32 or None)
                    and all(10 < _d["cond"] < 1e16 for _d in _rows("random"))
                ),
            ),
            (
                "the backward errors are the relative 2-norm errors, between 0 and 10<sup>&minus;14</sup>",
                lambda: (
                    need(results_32 or None)
                    and all(0 <= _d["backward error"] < 1e-14 for _d in results_32)
                    and any(_d["backward error"] > 1e-18 for _d in results_32)
                ),
            ),
        ],
    )
    _verdict
    return (ok_32ii,)


@app.cell(hide_code=True)
def _(mo, ok_32ii, plt, results_32, unit_roundoff):
    mo.stop(not ok_32ii)
    fig_32, _axes = plt.subplots(1, 2, figsize=(11, 3.8), layout="constrained")
    for _ax, _kind, _title in (
        (_axes[0], "random", "random SPD matrices $BB^T$"),
        (_axes[1], "hilbert", "Hilbert matrices $H_n$"),
    ):
        _rows = [_d for _d in results_32 if _d["matrix"] == _kind]
        _ns = [_d["n"] for _d in _rows]
        # backward errors equal to 0 (they occur for small Hilbert matrices) are not shown
        _ax.semilogy(
            _ns,
            [
                _d["backward error"] if _d["backward error"] > 0 else float("nan")
                for _d in _rows
            ],
            "o",
            ms=3.5,
            color="#1f4e79",
            label=r"$\|\widehat L\widehat L^T - A\|_2/\|A\|_2$",
        )
        _ax.semilogy(
            _ns,
            [_d["bound"] for _d in _rows],
            "-",
            color="#c50e1f",
            label="bound of Corollary 3.15",
        )
        _ax.axhline(unit_roundoff, color="gray", lw=0.8, ls=":")
        _ax.text(_ns[0], unit_roundoff * 1.6, "$u$", color="gray", fontsize=9)
        _ax.set_xlabel("$n$")
        _ax.set_title(_title)
        if _kind == "hilbert":
            _twin = _ax.twinx()
            _twin.semilogy(
                _ns,
                [_d["cond"] for _d in _rows],
                "s--",
                ms=3,
                color="#d97706",
                alpha=0.7,
            )
            _twin.set_ylabel(r"$\kappa_2(H_n)$", color="#d97706")
            _twin.tick_params(axis="y", colors="#d97706")
    _axes[0].legend(fontsize=8, loc="center right")
    fig_32


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">3.2 (iii)</span> <span class="ttl">Solving Ax = b</span>

    Given $A = LL^T$, we solve $Ax = b$ by solving the two triangular systems $Ly = b$ and $L^Tx = y$. The first one is solved by **forward substitution**,

    $$
    y_j = \frac{1}{l_{jj}}\Big(b_j - \sum_{k=1}^{j-1} l_{jk}\,y_k\Big), \qquad j = 1, \ldots, n,
    $$

    and the second one, analogously, by **back substitution**, running from $j = n$ down to $j = 1$.

    Implement `forward_substitution(L, b)` for a lower triangular $L$ and `back_substitution(U, y)` for an upper triangular $U$ (for us, $U = L^T$). Use one loop over $j$ and do not call `np.linalg.solve`.
    """)


@app.cell
def _(np):
    def forward_substitution(L, b):
        """Solve L y = b for a nonsingular lower triangular L.  Returns y."""
        # Solution
        n = len(b)
        y = np.zeros(n)
        for j in range(n):
            y[j] = (b[j] - L[j, :j] @ y[:j]) / L[j, j]
        return y

    def back_substitution(U, y):
        """Solve U x = y for a nonsingular upper triangular U.  Returns x."""
        # Solution
        n = len(y)
        x = np.zeros(n)
        for j in range(n - 1, -1, -1):
            x[j] = (y[j] - U[j, j + 1 :] @ x[j + 1 :]) / U[j, j]
        return x

    return back_substitution, forward_substitution


@app.cell(hide_code=True)
def _(back_substitution, check, forward_substitution, np):
    _r = np.random.default_rng(323)
    _L = np.tril(_r.normal(size=(20, 20))) + 5 * np.eye(20)
    _U = np.triu(_r.normal(size=(20, 20))) + 5 * np.eye(20)
    _b = _r.normal(size=20)

    ok_32fun, _verdict = check(
        "Exercise 3.2 (iii) &mdash; <code>forward_substitution</code> and <code>back_substitution</code>",
        [
            (
                "<code>forward_substitution</code> solves Ly = b",
                lambda: np.allclose(
                    forward_substitution(_L, _b.copy()), np.linalg.solve(_L, _b)
                ),
            ),
            (
                "<code>back_substitution</code> solves Ux = y",
                lambda: np.allclose(
                    back_substitution(_U, _b.copy()), np.linalg.solve(_U, _b)
                ),
            ),
            (
                "both only use the triangular part of the matrix",
                lambda: (
                    np.allclose(
                        forward_substitution(
                            _L + np.triu(np.ones((20, 20)), 1), _b.copy()
                        ),
                        np.linalg.solve(_L, _b),
                    )
                    and np.allclose(
                        back_substitution(
                            _U + np.tril(np.ones((20, 20)), -1), _b.copy()
                        ),
                        np.linalg.solve(_U, _b),
                    )
                ),
            ),
            (
                "neither changes the right-hand side",
                lambda: (
                    lambda c: (
                        forward_substitution(_L, c),
                        back_substitution(_U, c),
                        np.array_equal(c, _b),
                    )[2]
                )(_b.copy()),
            ),
            (
                "both work for n = 1",
                lambda: (
                    np.allclose(
                        forward_substitution(np.array([[2.0]]), np.array([4.0])), [2.0]
                    )
                    and np.allclose(
                        back_substitution(np.array([[2.0]]), np.array([4.0])), [2.0]
                    )
                ),
            ),
        ],
    )
    _verdict
    return (ok_32fun,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now let $H = H_{12}$ be the $12 \times 12$ Hilbert matrix, $x = (1, \ldots, 1)^T$ and $b = Hx$ (computed in floating point; these three are given in the next cell). Solve $Hx = b$ with `cholesky`, `forward_substitution` and `back_substitution`, and store the computed solution in `x_hat_32`. Then compute

    * the relative forward error `rfe_32` $= \|x - \widehat x\|_2/\|x\|_2$,
    * the normwise relative backward error `eta_32` $= \eta_{H,b}(\widehat x) = \dfrac{\|b - H\widehat x\|_2}{\|H\|_2\|\widehat x\|_2 + \|b\|_2}$,
    * the condition number `cond_32` $= \kappa_2(H)$.

    **Check the rule of thumb (2.2).**
    """)


@app.cell
def _(
    back_substitution,
    cholesky,
    forward_substitution,
    hilbert,
    mo,
    np,
    ok_32fun,
    ok_32i,
):
    mo.stop(
        not (ok_32i and ok_32fun),
        mo.md("*Finish `cholesky` and the two substitutions first.*").callout("warn"),
    )

    H_32 = hilbert(12)
    x_32 = np.ones(12)
    b_32 = H_32 @ x_32

    # Solution
    _L = cholesky(H_32)
    x_hat_32 = back_substitution(_L.T, forward_substitution(_L, b_32))
    rfe_32 = np.linalg.norm(x_32 - x_hat_32) / np.linalg.norm(x_32)
    eta_32 = np.linalg.norm(b_32 - H_32 @ x_hat_32) / (
        np.linalg.norm(H_32, 2) * np.linalg.norm(x_hat_32) + np.linalg.norm(b_32)
    )
    cond_32 = np.linalg.cond(H_32)
    return H_32, b_32, cond_32, eta_32, rfe_32, x_32, x_hat_32


@app.cell(hide_code=True)
def _(H_32, b_32, check, cond_32, eta_32, need, np, rfe_32, x_32, x_hat_32):
    ok_32iii, _verdict = check(
        "Exercise 3.2 (iii) &mdash; the Hilbert matrix",
        [
            (
                "<code>x_hat_32</code> is a computed solution: backward error at the level of u, but not exact",
                lambda: (
                    need(x_hat_32)
                    and np.shape(x_hat_32) == (12,)
                    and np.linalg.norm(b_32 - H_32 @ x_hat_32)
                    < 1e-14 * np.linalg.norm(b_32)
                    and 1e-8
                    < np.linalg.norm(x_hat_32 - x_32) / np.linalg.norm(x_32)
                    < 1
                ),
            ),
            (
                "<code>rfe_32</code> is the relative forward error",
                lambda: (
                    need(rfe_32)
                    and np.isclose(
                        rfe_32, np.linalg.norm(x_32 - x_hat_32) / np.linalg.norm(x_32)
                    )
                ),
            ),
            (
                "<code>eta_32</code> is the normwise relative backward error",
                lambda: (
                    need(eta_32)
                    and np.isclose(
                        eta_32,
                        np.linalg.norm(b_32 - H_32 @ x_hat_32)
                        / (
                            np.linalg.norm(H_32, 2) * np.linalg.norm(x_hat_32)
                            + np.linalg.norm(b_32)
                        ),
                    )
                ),
            ),
            (
                "<code>cond_32</code> is &kappa;<sub>2</sub>(H)",
                lambda: (
                    need(cond_32)
                    and np.isclose(cond_32, np.linalg.cond(H_32), rtol=1e-2)
                ),
            ),
        ],
    )
    _verdict
    return (ok_32iii,)


@app.cell(hide_code=True)
def _(cond_32, eta_32, fmt_sci, mo, ok_32iii, rfe_32, unit_roundoff):
    mo.stop(not ok_32iii)
    mo.md(rf"""
    <div class="nla-grid">
      <div class="nla-stat bad"><div class="v">{fmt_sci(rfe_32)}</div>
        <div class="l">relative forward error rfe(x&#770;)</div></div>
      <div class="nla-stat"><div class="v">{fmt_sci(eta_32)}</div>
        <div class="l">relative backward error &eta;<sub>H,b</sub>(x&#770;)</div></div>
      <div class="nla-stat bad"><div class="v">{fmt_sci(cond_32)}</div>
        <div class="l">&kappa;<sub>2</sub>(H)</div></div>
      <div class="nla-stat"><div class="v">{fmt_sci(cond_32 * eta_32)}</div>
        <div class="l">&kappa;<sub>2</sub>(H) &middot; &eta;<sub>H,b</sub>(x&#770;), the rule-of-thumb bound</div></div>
      <div class="nla-stat"><div class="v">{fmt_sci(unit_roundoff)}</div>
        <div class="l">unit roundoff u</div></div>
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec3"></a>
    ## <span class="num">Exercise 3.3</span> <span class="ttl">Growth Factor and Iterative Refinement</span>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We consider a simple iterative method proposed by Wilkinson to solve $Ax = b$ for a nonsingular $A \in \mathbb{C}^{n \times n}$ and $b \in \mathbb{C}^n$. Starting from an approximate solution $\widehat x_1 \in \mathbb{C}^n \setminus \{0\}$, we successively compute a sequence of approximations $(\widehat x_k)_k$ using the following algorithm.

    /// admonition | Iterative refinement
        type: info

    **Input:** $A \in \mathbb{C}^{n \times n}$ nonsingular, $b \in \mathbb{C}^n$, initial approximation $\widehat x_1 \in \mathbb{C}^n \setminus \{0\}$ to $x = A^{-1}b$<br>
    **Output:** $\widehat x_{m+1} \in \mathbb{C}^n$<br>
    **for** $k = 1, \ldots, m$ **do**<br>
    &emsp; $r_k = b - A\widehat x_k$<br>
    &emsp; **solve** $Ac_k = r_k$ for $c_k$<br>
    &emsp; $\widehat x_{k+1} = \widehat x_k + c_k$<br>
    **end for**
    ///

    ### <span class="tag">3.3 &nbsp;(i)</span> <span class="ttl">Wilkinson's example</span>

    Consider Wilkinson's example (see the lecture notes after Definition 3.20)

    $$
    A = \left[\begin{array}{cccc|c}
        1 & & & & 1 \\
        -1 & 1 & & & 1 \\
        \vdots & \ddots & \ddots & & \vdots \\
        -1 & \cdots & -1 & 1 & 1 \\ \hline
        -1 & \cdots & \cdots & -1 & 1
    \end{array}\right] \in \mathbb{R}^{n \times n},
    $$

    which has the maximum growth factor when computing an LU decomposition with partial pivoting, i.e. $\rho_n = 2^{n-1}$. For this reason, `np.linalg.solve` leads already for $n = 60$ to a relative forward error of the approximate solution $\widehat x$ (with respect to $\|\cdot\|_2$) of about $10^{-1}$, although $\kappa_2(A) \approx 27$ is rather moderate.

    First, implement

    * `growth_matrix(n)`, which returns the $n \times n$ matrix $A$ above (`np.eye` and `np.tril` are useful), and
    * `iterative_refinement(A, b, x1, m)`, which performs $m$ steps of the algorithm above and returns $\widehat x_{m+1}$. Solve $Ac_k = r_k$ with `np.linalg.solve`. Careful: `x1 += c` would change the argument `x1` in place.
    """)


@app.cell
def _(np):
    def growth_matrix(n):
        """Wilkinson's n x n matrix with growth factor 2^(n-1) for partial pivoting."""
        # Solution
        A = np.eye(n) - np.tril(np.ones((n, n)), -1)
        A[:, -1] = 1
        return A

    def iterative_refinement(A, b, x1, m):
        """m steps of iterative refinement for A x = b, starting from x1.  Returns x_{m+1}."""
        # Solution
        x = x1.copy()
        for _ in range(m):
            r = b - A @ x
            c = np.linalg.solve(A, r)
            x = x + c
        return x

    return growth_matrix, iterative_refinement


@app.cell(hide_code=True)
def _(check, growth_matrix, iterative_refinement, np):
    _A4 = np.array([[1.0, 0, 0, 1], [-1, 1, 0, 1], [-1, -1, 1, 1], [-1, -1, -1, 1]])
    _r = np.random.default_rng(333)
    _A = _r.normal(size=(15, 15)) + 8 * np.eye(15)
    _x = _r.normal(size=15)
    _b = _A @ _x
    _x1 = _x + 1e-3 * _r.normal(size=15)

    ok_33fun, _verdict = check(
        "Exercise 3.3 (i) &mdash; <code>growth_matrix</code> and <code>iterative_refinement</code>",
        [
            (
                "<code>growth_matrix(4)</code> is the 4&nbsp;&times;&nbsp;4 example of the lecture notes",
                lambda: np.array_equal(growth_matrix(4), _A4),
            ),
            (
                "<code>growth_matrix</code> works for other n (n = 2 and n = 30)",
                lambda: (
                    np.shape(growth_matrix(30)) == (30, 30)
                    and np.array_equal(growth_matrix(2), [[1.0, 1.0], [-1.0, 1.0]])
                    and np.array_equal(growth_matrix(30)[:, -1], np.ones(30))
                    and np.array_equal(
                        np.tril(growth_matrix(30), -1), -np.tril(np.ones((30, 30)), -1)
                    )
                    and np.count_nonzero(np.triu(growth_matrix(30), 1)) == 29
                ),
            ),
            (
                "<code>iterative_refinement</code> with m = 0 returns x<sub>1</sub>",
                lambda: np.array_equal(
                    iterative_refinement(_A, _b, _x1.copy(), 0), _x1
                ),
            ),
            (
                "one step is computed correctly",
                lambda: np.allclose(
                    iterative_refinement(_A, _b, _x1.copy(), 1),
                    _x1 + np.linalg.solve(_A, _b - _A @ _x1),
                    rtol=1e-12,
                    atol=0,
                ),
            ),
            (
                "the iterates converge to the solution",
                lambda: (
                    np.linalg.norm(iterative_refinement(_A, _b, _x1.copy(), 3) - _x)
                    < 1e-13 * np.linalg.norm(_x)
                ),
            ),
            (
                "the argument <code>x1</code> is not changed",
                lambda: (
                    lambda v: (
                        iterative_refinement(_A, _b, v, 2),
                        np.array_equal(v, _x1),
                    )[1]
                )(_x1.copy()),
            ),
        ],
    )
    _verdict
    return (ok_33fun,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now, for $n = 2, 3, \ldots, 60$, let $A$ be the matrix above, $x$ a random vector with standard normal entries (`rng_33.normal(size=n)`), $b = Ax$, and $\widehat x$ = `np.linalg.solve(A, b)`. Apply one step of iterative refinement with $\widehat x_1 = \widehat x$. For each $n$, append a dictionary with the following keys to the list `results_33`:

    | key | content |
    |---|---|
    | `"n"` | $n$ |
    | `"cond"` | $\kappa_2(A)$ |
    | `"rfe"` | the relative forward error $\|x - \widehat x\|_2/\|x\|_2$ of $\widehat x$ |
    | `"rfe refined"` | the relative forward error of $\widehat x_2$, after one step of iterative refinement |
    | `"eta"` | the normwise relative backward error $\eta_{A,b}(\widehat x)$ of $\widehat x$, as in 3.2 (iii) |

    The plot below is then created automatically. **Compare with the rule of thumb.**
    """)


@app.cell
def _(growth_matrix, iterative_refinement, mo, np, ok_33fun):
    mo.stop(
        not ok_33fun,
        mo.md("*Finish `growth_matrix` and `iterative_refinement` first.*").callout(
            "warn"
        ),
    )

    rng_33 = np.random.default_rng(33)
    ns_33 = list(range(2, 61))

    # Solution
    results_33 = []
    for _n in ns_33:
        _A = growth_matrix(_n)
        _x = rng_33.normal(size=_n)
        _b = _A @ _x
        _x_hat = np.linalg.solve(_A, _b)
        _x_ref = iterative_refinement(_A, _b, _x_hat, 1)
        results_33.append(
            {
                "n": _n,
                "cond": np.linalg.cond(_A),
                "rfe": np.linalg.norm(_x - _x_hat) / np.linalg.norm(_x),
                "rfe refined": np.linalg.norm(_x - _x_ref) / np.linalg.norm(_x),
                "eta": np.linalg.norm(_b - _A @ _x_hat)
                / (np.linalg.norm(_A, 2) * np.linalg.norm(_x_hat) + np.linalg.norm(_b)),
            }
        )
    return ns_33, results_33


@app.cell(hide_code=True)
def _(check, growth_matrix, need, np, ns_33, results_33):
    _keys = {"n", "cond", "rfe", "rfe refined", "eta"}

    def _row(n):
        return next(_d for _d in results_33 if _d["n"] == n)

    ok_33, _verdict = check(
        "Exercise 3.3 (i) &mdash; the experiment",
        [
            (
                "<code>results_33</code> has one entry with all keys for each n = 2, &hellip;, 60",
                lambda: (
                    need(results_33 or None)
                    and [_d["n"] for _d in results_33] == ns_33
                    and all(_keys <= set(_d) for _d in results_33)
                ),
            ),
            (
                "the condition numbers are correct",
                lambda: (
                    need(results_33 or None)
                    and all(
                        np.isclose(_row(_n)["cond"], np.linalg.cond(growth_matrix(_n)))
                        for _n in (2, 20, 60)
                    )
                ),
            ),
            (
                "for small n, <code>np.linalg.solve</code> is accurate (rfe &lt; 10<sup>&minus;12</sup> for n &le; 10)",
                lambda: (
                    need(results_33 or None)
                    and all(_d["rfe"] < 1e-12 for _d in results_33 if _d["n"] <= 10)
                ),
            ),
            (
                "for n = 60, the forward error of <code>np.linalg.solve</code> is large (&gt; 10<sup>&minus;3</sup>)",
                lambda: need(results_33 or None) and _row(60)["rfe"] > 1e-3,
            ),
            (
                "after one step of iterative refinement, the forward error is small for all n (&lt; 10<sup>&minus;13</sup>)",
                lambda: (
                    need(results_33 or None)
                    and all(_d["rfe refined"] < 1e-13 for _d in results_33)
                ),
            ),
            (
                "<code>eta</code> is the backward error of x&#770; (not of x&#770;<sub>2</sub>)",
                lambda: (
                    need(results_33 or None)
                    and all(0 <= _d["eta"] < 1 for _d in results_33)
                    and _row(60)["eta"] > 1e-8
                ),
            ),
        ],
    )
    _verdict
    return (ok_33,)


@app.cell(hide_code=True)
def _(mo, ok_33, plt, results_33, unit_roundoff):
    mo.stop(not ok_33)
    _ns = [_d["n"] for _d in results_33]
    fig_33, ax_33 = plt.subplots(figsize=(8, 3.8), layout="constrained")
    ax_33.semilogy(
        _ns,
        [_d["rfe"] for _d in results_33],
        "o-",
        ms=3,
        color="#c50e1f",
        label=r"rel. forward error of $\widehat x$",
    )
    ax_33.semilogy(
        _ns,
        [_d["rfe refined"] for _d in results_33],
        "o-",
        ms=3,
        color="#1f4e79",
        label=r"rel. forward error after one step of iterative refinement",
    )
    ax_33.semilogy(
        _ns,
        [_d["cond"] * _d["eta"] for _d in results_33],
        "--",
        color="#d97706",
        label=r"$\kappa_2(A)\,\eta_{A,b}(\widehat x)$ (rule of thumb)",
    )
    ax_33.semilogy(
        _ns,
        [_d["cond"] * unit_roundoff for _d in results_33],
        ":",
        color="gray",
        label=r"$u\,\kappa_2(A)$",
    )
    ax_33.set_xlabel("$n$")
    ax_33.legend(fontsize=8, loc="upper left")
    fig_33


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">3.3 (ii)</span> <span class="ttl">Costs</span>

    **What are the (additional) computational costs of one iteration of iterative refinement if we computed $\widehat x_1$ using an LU decomposition of $A$?**
    """)


@app.cell(hide_code=True)
def _():
    # Solution: answer to Exercise 3.3 (ii).
    answer_33ii = r"""
    If the factors $P, L, U$ of $PA = LU$ are kept, one iteration costs: the residual $r_k = b - A\widehat x_k$ (a matrix-vector product and a subtraction, about $2n^2$ flops), the solution of $Ac_k = r_k$ via $LUc_k = Pr_k$ with one forward and one back substitution ($n^2$ flops each, i.e. $2n^2$), and the update $\widehat x_k + c_k$ ($n$ flops). In total about $4n^2$ flops, which is negligible compared with the $\frac{2}{3}n^3$ flops of the LU decomposition for large $n$.

    (`np.linalg.solve`, as used above, computes a new LU decomposition in every call. To get the cheap version, keep the factors with `scipy.linalg.lu_factor` and solve with `scipy.linalg.lu_solve`.)
    """
    return (answer_33ii,)


@app.cell(hide_code=True)
def _(answer_33ii, show_answer):
    show_answer(answer_33ii, "Exercise 3.3 (ii)")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec6"></a>
    ## <span class="num">Submission</span> <span class="ttl">Submission instructions</span>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    1. Fill in the `student` cell
    2. **export the notebook to HTML** and upload the HTML file to ISIS:

    ```bash
    marimo export html nb3_stability_sol.py -o nb3_stability_sol.html
    ```

    (or use the HTML export option in the editor menu).

    /// admonition | Why we ask for the HTML export specifically
        type: tip

    `marimo export html` **runs the notebook from scratch, top to bottom, in a fresh kernel**, and writes down what comes out. So an export that completes without red cells is a proof that your notebook reproduces.
    ///
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    /// details | Sources and further reading

    * Lecture notes, Chapter 3.
    * N. J. Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd ed., SIAM, 2002: Chapter 1 (cancellation), Chapter 10 (Cholesky), Chapter 12 (iterative refinement).
    * marimo documentation: <https://docs.marimo.io>.

    ///
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="helpers"></a>
    # <span class="num">Utilities</span> <span class="ttl">Helper functions for the notebook</span>
    """)


@app.cell
def _():
    import marimo as mo  # import marimo to format text and create interactive controls

    return (mo,)


@app.cell(hide_code=True)
def _():
    from pathlib import Path

    TU_LOGO_SVG = (
        Path(__file__).resolve().parent
        / "assets"
        / "Logo_der_Technischen_Universität_Berlin.svg"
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
                 color: #fbe4e6; white-space: normal; line-height: 1.45; }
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
            '<div class="nla-field"><span>' + _label + "</span>"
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
    **Please fill in the cell above.** Still missing: {still}.""").callout(
            kind="danger"
        )
    else:
        registration_message = mo.md(
            f"""Thanks, **{student["name"]}** — you are registered as `{student["matriculation"]}` ({student["program"]})."""
        ).callout(kind="success")
    return (registration_message,)


@app.cell(hide_code=True)
def _(mo, np):
    vers = {
        "marimo": mo.__version__,
        "numpy": np.__version__,
        "matplotlib": __import__("matplotlib").__version__,
        "scipy": __import__("scipy").__version__,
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
            except (
                NotImplementedError,
                NameError,
            ):  # NameError: the variable is not defined yet
                n_todo += 1
                rows.append(
                    '<div class="todo">&#9744; '
                    + label
                    + " &mdash; not implemented yet</div>"
                )
                continue
            except Exception as exc:  # noqa: BLE001
                rows.append(
                    '<div class="bad">&#10060; '
                    + label
                    + " &mdash; raised <code>"
                    + type(exc).__name__
                    + ": "
                    + str(exc).replace("<", "&lt;")[:180]
                    + "</code></div>"
                )
                continue
            if passed:
                n_ok += 1
                rows.append('<div class="ok">&#9989; ' + label + "</div>")
            else:
                rows.append('<div class="bad">&#10060; ' + label + "</div>")

        n = len(tests)
        n_fail = n - n_ok - n_todo
        state = "pass" if n_ok == n else ("todo" if n_fail == 0 else "fail")
        note = {
            "pass": "all checks passed",
            "todo": "not implemented yet",
            "fail": "not there yet",
        }[state]
        html = (
            '<div class="nla-verdict ' + state + '">'
            '<div class="hd"><span>' + title + "</span>"
            '<span class="sc">' + f"{n_ok}/{n} &middot; {note}" + "</span></div>"
            '<div class="nla-bar"><i style="width:'
            + f"{100 * n_ok / n:.0f}"
            + '%"></i></div>'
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
            return mo.md(f"**Your answer to {label} is still missing.**").callout(
                "warn"
            )
        return mo.md(text).callout("success")

    return check, need, show_answer


@app.cell(hide_code=True)
def _(np):
    def fmt_sci(value, digits=2):
        """A number in scientific notation, as HTML: 2.21 x 10^26."""
        _v = float(value)
        if _v == 0 or not np.isfinite(_v):
            return str(_v)
        _e = int(np.floor(np.log10(abs(_v))))
        if -2 <= _e <= 3:
            return f"{_v:.{digits + 1}g}"
        return f"{_v / 10**_e:.{digits}f}&thinsp;&times;&thinsp;10<sup>{_e}</sup>"

    return (fmt_sci,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <div class="nla-foot">
      <b>Numerical Linear Algebra</b> · Technische Universität Berlin
      · Winter Semester 2026/27 · Programming sheet&nbsp;3.<br>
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


if __name__ == "__main__":
    app.run()
