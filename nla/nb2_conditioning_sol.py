# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "marimo",
#     "numpy>=1.26",
#     "matplotlib>=3.8",
# ]
# ///
# Numerical Linear Algebra -- WS 2026/27 -- Programming Sheet 2 -- SOLUTION
# Technische Universitaet Berlin
#
#   Lecture:                      Dr. Jan Zur
#   Exercises and this notebook:  Gregoire Pourtier
#                                 <gregoire.pourtier@tu-berlin.de>
#
# Note on tooling: Claude Opus 5.5 (Anthropic) assisted with wording,
# HTML formatting and some Python plotting code.
#
# Run me with:   marimo edit nb2_conditioning_sol.py
# or, with uv:   uvx marimo edit --sandbox nb2_conditioning_sol.py

import marimo

__generated_with = "0.25.2"
app = marimo.App(
    width="medium",
    app_title="NLA WS 26/27 - Programming Sheet 2 (solution)",
    css_file="../custom.css",
)


@app.cell(hide_code=True)
def _(TU_LOGO_SVG, cards, mo):
    mo.md(f"""
    <div class="nla-banner">
      <div class="nla-banner-top">
        <div>
          <div class="nla-kicker">Winter semester 2026/27 &nbsp;&middot;&nbsp;
            Programming sheet&nbsp;2 &nbsp;&middot;&nbsp; Solution</div>
          <h1>Numerical Linear Algebra</h1>
          <p class="nla-sub">
            Conditioning &middot; forward and backward errors
            &middot; perturbation of the inverse &middot; normal equations and the Cholesky decomposition
            &middot; dual norms and the theorem of Rigal&ndash;Gaches
          </p>
          <div class="nla-people">
            <span><i>Lecturer</i><b>Dr. Jan Zur</b></span>
            <span><i>Exercises</i><b>Gr&eacute;goire Pourtier</b></span>
          </div>
        </div>
        <div class="nla-logo">{TU_LOGO_SVG}</div>
      </div>
      <div class="nla-chips">
          Related lectures:
          <span class="nla-chip">Lecture 4 &middot; <b>20 Oct</b> &middot; forward and backward error, condition number, rule of thumb, condition number of a matrix</span>
          <span class="nla-chip">Lecture 5 &middot; <b>27 Oct</b> &middot; forward error bound for the inversion of matrices, distance to singularity</span>
          <span class="nla-chip">Lecture 6 &middot; <b>28 Oct</b> &middot; dual norm, dual vector, Theorem of Rigal&ndash;Gaches</span>
          <span class="nla-chip">Lecture 7 &middot; <b>03 Nov</b> &middot; normwise relative backward error for <i>Ax</i>&nbsp;=&nbsp;<i>b</i>, forward and backward stability</span>
          <span class="nla-chip">Lecture 8 &middot; <b>04 Nov</b> &middot; unit roundoff</span>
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
    This notebook contains four exercises on **conditioning** and **perturbation theory**. Each exercise is stated first and followed by the cells you have to complete. Every cell you have to edit contains a `TODO` comment.

    Below most exercises, a **check box** tests your code automatically: <span style="color: #d97706;">orange</span> means not implemented yet, <span style="color: red;">red</span> means a check failed and <span style="color: green;">green</span> means all checks passed. If a check fails, the failing line indicates which property was not satisfied (to some extent). You are, of course, welcome to add your own tests to check the validity of your results.

    /// admonition | Please respect the names of the variables and functions
        type: warn

    The automatic checks look for the variables and functions named in the exercise statements (for example `A_wilk`, `results_22` or `dual_vector`). Use **exactly these names**, with the stated meaning, and do not rename or overwrite them later in the notebook. Otherwise the checks cannot find your results and stay orange (or turn red).
    ///

    Unless stated otherwise, all norms and condition numbers in this notebook are taken with respect to the **2-norm**: `np.linalg.norm(A, 2)` for a matrix (careful: `np.linalg.norm(A)` without the `2` is the Frobenius norm), `np.linalg.norm(x)` for a vector and `np.linalg.cond(A)` for $\kappa_2(A)$.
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
    import matplotlib.pyplot as plt
    import numpy as np

    return np, plt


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
    ## <span class="num">Exercise 2.1</span> <span class="ttl">Condition Numbers</span>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">2.1 &nbsp;(i)</span> <span class="ttl">The Wilkinson matrix</span>

    Construct the following matrix due to Wilkinson:

    $$
    A = \begin{bmatrix}
        0.501 & 1 & & & \\
        & 0.502 & 1 & & \\
        & & \ddots & \ddots & \\
        & & & 0.599 & 1 \\
        & & & & 0.600
    \end{bmatrix}
    \in \mathbb{R}^{100 \times 100}
    $$

    using `numpy.eye`, `numpy.linspace` and `numpy.diag`. Store it in `A_wilk`.
    """)
    return


@app.cell
def _(np):
    n_wilk = 100

    # Solution
    A_wilk = np.diag(np.linspace(0.501, 0.600, n_wilk)) + np.eye(n_wilk, k=1)
    return A_wilk, n_wilk


@app.cell(hide_code=True)
def _(A_wilk, check, need, np):
    ok_21a, _verdict = check(
        "Exercise 2.1 (i) &mdash; the matrix",
        [
            ("<code>A_wilk</code> is a real 100&nbsp;&times;&nbsp;100 matrix",
             lambda: need(A_wilk) and np.shape(A_wilk) == (100, 100) and np.isrealobj(A_wilk)),
            ("the diagonal is 0.501, 0.502, &hellip;, 0.600",
             lambda: need(A_wilk) and np.allclose(np.diag(A_wilk), 0.501 + 0.001 * np.arange(100))),
            ("the first superdiagonal consists of ones",
             lambda: need(A_wilk) and np.allclose(np.diag(A_wilk, 1), 1.0)),
            ("all other entries are zero",
             lambda: need(A_wilk) and np.count_nonzero(A_wilk) == 199),
        ],
    )
    _verdict
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Compute the singular values $\sigma_1 \geq \dots \geq \sigma_n$ of $A$ using `numpy.linalg.svd` and compare the result of the condition number implementation `numpy.linalg.cond` with

    * $\sigma_1 / \sigma_n$, and
    * $\|A\|_2 \cdot \|A^{-1}\|_2$, where you obtain $A^{-1}$ by `numpy.linalg.inv`.

    Also compare the "local" condition number of $g(x) = A^{-1}x$ at $x = e_1$ and $x = e_n$ (see Examples 2.6 and 2.9 in the lecture notes),

    $$
    \kappa_g(x) = \frac{\|A^{-1}\|_2 \, \|x\|_2}{\|A^{-1} x\|_2}.
    $$

    Store the singular values in `sigma_wilk`, the inverse in `A_wilk_inv`, the three values of $\kappa_2(A)$ in `cond_numpy` (`numpy.linalg.cond`), `cond_sigma` ($\sigma_1/\sigma_n$) and `cond_norms` ($\|A\|_2\|A^{-1}\|_2$), and $\kappa_g(e_1)$, $\kappa_g(e_n)$ in `kappa_e1`, `kappa_en`.
    """)
    return


@app.cell
def _(A_wilk, n_wilk, np):
    # Solution: the singular values of A, in decreasing order.
    sigma_wilk = np.linalg.svd(A_wilk, compute_uv=False)

    # Solution: three ways of computing kappa_2(A).
    cond_numpy = np.linalg.cond(A_wilk)
    cond_sigma = sigma_wilk[0] / sigma_wilk[-1]
    A_wilk_inv = np.linalg.inv(A_wilk)
    cond_norms = np.linalg.norm(A_wilk, 2) * np.linalg.norm(A_wilk_inv, 2)

    # Solution: the local condition number of g(x) = A^{-1} x at e_1 and at e_n.
    e_first = np.eye(n_wilk)[0]
    e_last = np.eye(n_wilk)[-1]
    kappa_e1 = np.linalg.norm(A_wilk_inv, 2) * np.linalg.norm(e_first) / np.linalg.norm(A_wilk_inv @ e_first)
    kappa_en = np.linalg.norm(A_wilk_inv, 2) * np.linalg.norm(e_last) / np.linalg.norm(A_wilk_inv @ e_last)
    return (
        A_wilk_inv,
        cond_norms,
        cond_numpy,
        cond_sigma,
        kappa_e1,
        kappa_en,
        sigma_wilk,
    )


@app.cell(hide_code=True)
def _(
    A_wilk,
    A_wilk_inv,
    check,
    cond_norms,
    cond_numpy,
    cond_sigma,
    kappa_e1,
    kappa_en,
    need,
    np,
    sigma_wilk,
):
    def _close(value, reference, rtol=1e-3):
        return abs(float(value) - reference) <= rtol * abs(reference)


    def _ref():
        _Ai = np.linalg.inv(A_wilk)
        _nAi = np.linalg.norm(_Ai, 2)
        return _nAi, _nAi / np.linalg.norm(_Ai[:, 0]), _nAi / np.linalg.norm(_Ai[:, -1])


    ok_21b, _verdict = check(
        "Exercise 2.1 (i) &mdash; condition numbers",
        [
            ("<code>sigma_wilk</code> contains the 100 singular values in decreasing order",
             lambda: need(A_wilk, sigma_wilk) and np.shape(sigma_wilk) == (100,)
                     and np.all(np.diff(sigma_wilk) <= 0)
                     and np.allclose(sigma_wilk[:5], np.linalg.svd(A_wilk, compute_uv=False)[:5])),
            ("<code>A_wilk_inv</code> is the inverse of <i>A</i>",
             lambda: need(A_wilk, A_wilk_inv) and np.shape(A_wilk_inv) == (100, 100)
                     and np.allclose(A_wilk_inv[-5:, -5:], np.linalg.inv(A_wilk)[-5:, -5:])),
            ("<code>cond_numpy</code> is computed with <code>np.linalg.cond</code>",
             lambda: need(A_wilk, cond_numpy) and _close(cond_numpy, np.linalg.cond(A_wilk))),
            ("<code>cond_sigma</code> is &sigma;<sub>1</sub>/&sigma;<sub>n</sub>",
             lambda: need(cond_sigma, sigma_wilk) and _close(cond_sigma, sigma_wilk[0] / sigma_wilk[-1])),
            ("<code>cond_norms</code> is &Vert;A&Vert;<sub>2</sub>&Vert;A<sup>&minus;1</sup>&Vert;<sub>2</sub> "
             "(the matrix 2-norm, not the Frobenius norm)",
             lambda: need(A_wilk, cond_norms) and _close(cond_norms, np.linalg.norm(A_wilk, 2) * _ref()[0])),
            ("<code>kappa_e1</code> and <code>kappa_en</code> are &kappa;<sub>g</sub>(e<sub>1</sub>) "
             "and &kappa;<sub>g</sub>(e<sub>n</sub>)",
             lambda: need(kappa_e1, kappa_en) and _close(kappa_e1, _ref()[1]) and _close(kappa_en, _ref()[2])),
        ],
    )
    _verdict
    return (ok_21b,)


@app.cell(hide_code=True)
def _(
    A_wilk,
    A_wilk_inv,
    cond_norms,
    cond_numpy,
    cond_sigma,
    fmt_sci,
    kappa_e1,
    kappa_en,
    mo,
    np,
    ok_21b,
    sigma_wilk,
):
    mo.stop(not ok_21b)
    mo.md(rf"""
    <div class="nla-grid">
      <div class="nla-stat"><div class="v">{fmt_sci(sigma_wilk[0])}</div>
        <div class="l">&sigma;<sub>1</sub> = &sigma;<sub>max</sub>, largest singular value</div></div>
      <div class="nla-stat bad"><div class="v">{fmt_sci(sigma_wilk[-1])}</div>
        <div class="l">&sigma;<sub>n</sub> = &sigma;<sub>min</sub>, smallest singular value</div></div>
    </div>
    <div class="nla-grid">
      <div class="nla-stat bad"><div class="v">{fmt_sci(cond_numpy)}</div>
        <div class="l"><code>np.linalg.cond(A)</code></div></div>
      <div class="nla-stat bad"><div class="v">{fmt_sci(cond_sigma)}</div>
        <div class="l">&sigma;<sub>1</sub> / &sigma;<sub>n</sub></div></div>
      <div class="nla-stat bad"><div class="v">{fmt_sci(cond_norms)}</div>
        <div class="l">&Vert;A&Vert;<sub>2</sub> &middot; &Vert;A<sup>&minus;1</sup>&Vert;<sub>2</sub></div></div>
    </div>
    <div class="nla-grid">
      <div class="nla-stat"><div class="v">{fmt_sci(np.linalg.norm(A_wilk, 2))}</div>
        <div class="l">&Vert;A&Vert;<sub>2</sub></div></div>
      <div class="nla-stat bad"><div class="v">{fmt_sci(np.linalg.norm(A_wilk_inv, 2))}</div>
        <div class="l">&Vert;A<sup>&minus;1</sup>&Vert;<sub>2</sub></div></div>
      <div class="nla-stat bad"><div class="v">{fmt_sci(kappa_e1)}</div>
        <div class="l">&kappa;<sub>g</sub>(e<sub>1</sub>), local condition number of A<sup>&minus;1</sup> at e<sub>1</sub></div></div>
      <div class="nla-stat"><div class="v">{fmt_sci(kappa_en)}</div>
        <div class="l">&kappa;<sub>g</sub>(e<sub>n</sub>), local condition number of A<sup>&minus;1</sup> at e<sub>n</sub></div></div>
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(mo, ok_21b, plt, sigma_wilk):
    mo.stop(not ok_21b)
    fig_sigma, ax_sigma = plt.subplots(figsize=(8, 3.2), layout="constrained")
    ax_sigma.semilogy(range(1, sigma_wilk.size + 1), sigma_wilk, "o", ms=3, color="#c50e1f")
    ax_sigma.set_xlabel("$k$")
    ax_sigma.set_ylabel(r"$\sigma_k$")
    ax_sigma.set_title("Singular values of the Wilkinson matrix")
    fig_sigma
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **What do you observe?**
    """)
    return


@app.cell
def _():
    # Solution: answer to Exercise 2.1 (i).
    answer_21i = r"""
    The three different ways of computing the condition number $\kappa_2(A)$ all agree (up to rounding), as expected.

    The norm of the matrix $A$ is small and its eigenvalues lie in $[0.501, 0.6]$ so this is not the problem. The huge condition number comes from $\|A^{-1}\|_2$, i.e. from the smallest singular value $\sigma_{\min} = \sigma_n$; all other singular values have a reasonable magnitude (see the plot). Once again, we note that the eigenvalues say nothing about the conditioning of a non-normal matrix.

    The local condition numbers differ by $25$ orders of magnitude. $g(x) = A^{-1}x$ is ill-conditioned at $e_1$ but well-conditioned at $e_n$: $\kappa_2(A)$ is only a **global upper bound** for the local condition numbers, and it can be very pessimistic for a particular $x$.
    """
    return (answer_21i,)


@app.cell(hide_code=True)
def _(answer_21i, show_answer):
    show_answer(answer_21i, "Exercise 2.1 (i)")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">2.1 (ii)</span> <span class="ttl">Forward and backward error</span>

    For an approximate solution $\widehat{x}$ of $Ax = b$, we define the **relative forward error** and, following the theorem of Rigal and Gaches (Theorem 2.26 in the lecture notes, with $E = A$ and $f = b$), the **normwise relative backward error**

    $$
    \mathrm{rfe}(\widehat{x}) = \frac{\|x - \widehat{x}\|_2}{\|x\|_2},
    \qquad
    \eta_{A,b}(\widehat{x}) = \frac{\|r\|_2}{\|A\|_2 \, \|\widehat{x}\|_2 + \|b\|_2},
    \qquad r = b - A\widehat{x}.
    $$

    First, write two functions computing these quantities. You will reuse them in Exercise 2.2.
    """)
    return


@app.cell
def _(np):
    def rel_forward_error(x, x_hat):
        """|| x - x_hat ||_2 / || x ||_2.  Returns a float."""
        # Solution
        return float(np.linalg.norm(x - x_hat) / np.linalg.norm(x))


    def rel_backward_error(A, b, x_hat):
        """eta_{A,b}(x_hat) = || b - A x_hat ||_2 / (|| A ||_2 || x_hat ||_2 + || b ||_2).  Returns a float."""
        # Solution
        r = b - A @ x_hat
        return float(np.linalg.norm(r) / (np.linalg.norm(A, 2) * np.linalg.norm(x_hat) + np.linalg.norm(b)))

    return rel_backward_error, rel_forward_error


@app.cell(hide_code=True)
def _(check, np, rel_backward_error, rel_forward_error):
    _r = np.random.default_rng(22)
    _A = _r.normal(size=(30, 30)) + 1j * _r.normal(size=(30, 30))
    _x = _r.normal(size=30) + 1j * _r.normal(size=30)
    _xh = _x + 1e-3 * _r.normal(size=30)
    _b = _A @ _x


    def _eta_ref(A, b, xh):
        return np.linalg.norm(b - A @ xh) / (np.linalg.norm(A, 2) * np.linalg.norm(xh) + np.linalg.norm(b))


    ok_21fun, _verdict = check(
        "Exercise 2.1 (ii) &mdash; <code>rel_forward_error</code> and <code>rel_backward_error</code>",
        [
            ("both return a float",
             lambda: isinstance(rel_forward_error(_x, _xh), float)
                     and isinstance(rel_backward_error(_A, _b, _xh), float)),
            ("<code>rel_forward_error</code> is correct (also for complex vectors)",
             lambda: np.isclose(rel_forward_error(_x, _xh), np.linalg.norm(_x - _xh) / np.linalg.norm(_x))),
            ("<code>rel_forward_error</code> divides by &Vert;x&Vert;, the norm of the exact solution",
             lambda: np.isclose(rel_forward_error(np.ones(4), np.array([2.0, 1, 1, 1])), 0.5)),
            ("<code>rel_backward_error</code> vanishes for the exact solution",
             lambda: rel_backward_error(_A, _b, _x) < 1e-14),
            ("<code>rel_backward_error</code> is correct (with the matrix 2-norm of <i>A</i>)",
             lambda: np.isclose(rel_backward_error(_A, _b, _xh), _eta_ref(_A, _b, _xh))),
        ],
    )
    _verdict
    return (ok_21fun,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now let $x = (1, \ldots, 1)^T \in \mathbb{R}^{100}$ be the exact solution, $b := A x$ with the Wilkinson matrix $A$ from (i), and $\widehat{x}$ the numerical solution `numpy.linalg.solve(A, b)`. Compute the relative forward error $\mathrm{rfe}(\widehat{x})$ and the relative backward error $\eta_{A,b}(\widehat{x})$. Store $x$, $b$ and $\widehat{x}$ in `x_wilk`, `b_wilk` and `x_hat_wilk`, and the two errors in `rfe_wilk` and `eta_wilk`.

    **Does the "rule of thumb" (2.2) from the lecture notes apply?**

    $$
    \text{(relative) forward error} \;\lesssim\; \text{(relative) condition number} \times \text{(relative) backward error}.
    $$
    """)
    return


@app.cell
def _(A_wilk, n_wilk, np, rel_backward_error, rel_forward_error):
    # Solution: exact solution, right-hand side and numerical solution.
    x_wilk = np.ones(n_wilk)
    b_wilk = A_wilk @ x_wilk
    x_hat_wilk = np.linalg.solve(A_wilk, b_wilk)

    # Solution: the two errors, with the functions from above.
    rfe_wilk = rel_forward_error(x_wilk, x_hat_wilk)
    eta_wilk = rel_backward_error(A_wilk, b_wilk, x_hat_wilk)
    return b_wilk, eta_wilk, rfe_wilk, x_hat_wilk, x_wilk


@app.cell(hide_code=True)
def _(
    A_wilk,
    b_wilk,
    check,
    eta_wilk,
    need,
    np,
    ok_21fun,
    rfe_wilk,
    x_hat_wilk,
    x_wilk,
):
    ok_21ii, _verdict = check(
        "Exercise 2.1 (ii) &mdash; the experiment",
        [
            ("the two error functions above pass their checks",
             lambda: need(rfe_wilk) and ok_21fun),
            ("<code>x_wilk</code> is the all-ones vector of length 100",
             lambda: need(x_wilk) and np.shape(x_wilk) == (100,) and np.all(x_wilk == 1)),
            ("<code>b_wilk</code> = <i>Ax</i>",
             lambda: need(A_wilk, x_wilk, b_wilk) and np.allclose(b_wilk, A_wilk @ x_wilk)),
            ("<code>x_hat_wilk</code> comes from <code>np.linalg.solve</code>",
             lambda: need(x_hat_wilk, b_wilk) and np.allclose(x_hat_wilk, np.linalg.solve(A_wilk, b_wilk))),
            ("<code>rfe_wilk</code> and <code>eta_wilk</code> are computed",
             lambda: need(rfe_wilk, eta_wilk)
                     and np.isclose(rfe_wilk, np.linalg.norm(x_wilk - x_hat_wilk) / np.linalg.norm(x_wilk))
                     and np.isclose(eta_wilk, np.linalg.norm(b_wilk - A_wilk @ x_hat_wilk)
                                    / (np.linalg.norm(A_wilk, 2) * np.linalg.norm(x_hat_wilk) + np.linalg.norm(b_wilk)))),
        ],
    )
    _verdict
    return (ok_21ii,)


@app.cell(hide_code=True)
def _(A_wilk, eta_wilk, fmt_sci, mo, np, ok_21ii, rfe_wilk):
    mo.stop(not ok_21ii)
    _kappa = np.linalg.cond(A_wilk)
    mo.md(rf"""
    <div class="nla-grid">
      <div class="nla-stat bad"><div class="v">{fmt_sci(rfe_wilk)}</div>
        <div class="l">relative forward error rfe(x&#770;)</div></div>
      <div class="nla-stat"><div class="v">{fmt_sci(eta_wilk)}</div>
        <div class="l">relative backward error &eta;<sub>A,b</sub>(x&#770;)</div></div>
      <div class="nla-stat"><div class="v">{fmt_sci(_kappa * eta_wilk)}</div>
        <div class="l">&kappa;<sub>2</sub>(A) &middot; &eta;<sub>A,b</sub>(x&#770;), the rule-of-thumb bound</div></div>
      <div class="nla-stat"><div class="v">{fmt_sci(np.finfo(float).eps / 2)}</div>
        <div class="l">unit roundoff u of double precision</div></div>
    </div>
    """)
    return


@app.cell
def _():
    # Solution: answer to Exercise 2.1 (ii).
    answer_21ii = r"""
    The backward error $\eta_{A,b}(\widehat{x})$ is of the order of the unit roundoff $u$, hence $\widehat{x}$ is the exact solution of a system that is a small relative perturbation of $Ax = b$.

    Nevertheless, the forward error $\mathrm{rfe}(\widehat{x})$ is huge.

    The rule of thumb applies (the upper bound is only one order of magnitude above it). The large forward error is not the fault of the algorithm, but of the problem: it is the ill-conditioning of $A$ that amplifies the rounding errors.
    """
    return (answer_21ii,)


@app.cell(hide_code=True)
def _(answer_21ii, show_answer):
    show_answer(answer_21ii, "Exercise 2.1 (ii)")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">2.1 (iii)</span> <span class="ttl">Perturbation of the inverse</span>

    For any real or complex $\varepsilon \neq 0$, let

    $$
    A = \begin{bmatrix}
        1 + \varepsilon & 1 \\
        1 & 1
    \end{bmatrix}, \qquad
    A^{-1} = \begin{bmatrix}
        1/\varepsilon & -1/\varepsilon \\
        -1/\varepsilon & 1 + 1/\varepsilon
    \end{bmatrix}, \qquad
    E = \begin{bmatrix}
        10^{-7} & 0 \\ 0 & 0
    \end{bmatrix}.
    $$

    The matrix $A$ is nonsingular with its exact inverse given by $A^{-1}$. For $\varepsilon = 10^{-6}$, compare the perturbation bounds from Theorem 2.10 in the lecture notes for $\widehat{A} = A + E$ (take $\Delta A = E$ and the 2-norm).

    /// admonition | Theorem 2.10 (lecture notes)
        type: info

    Let $A, \widehat{A} = A + \Delta A \in \mathbb{C}^{n \times n}$ be nonsingular. Then for any consistent norm,

    $$
    \frac{\|\widehat{A}^{-1} - A^{-1}\|}{\|\widehat{A}^{-1}\|} \;\leq\; \|A^{-1}\Delta A\| \;\leq\; \kappa(A)\,\frac{\|\Delta A\|}{\|A\|}. \tag{2.5}
    $$

    Moreover, if $\kappa(A)\,\frac{\|\Delta A\|}{\|A\|} < 1$, then

    $$
    \frac{\|\widehat{A}^{-1} - A^{-1}\|}{\|A^{-1}\|} \;\leq\; \frac{\kappa(A)\,\frac{\|\Delta A\|}{\|A\|}}{1 - \kappa(A)\,\frac{\|\Delta A\|}{\|A\|}}. \tag{2.6}
    $$
    ///

    Use the exact formula for $A^{-1}$ and compute $\widehat{A}^{-1}$ with `numpy.linalg.inv`. Note the denominators: in (2.5) it is $\|\widehat{A}^{-1}\|$, in (2.6) it is $\|A^{-1}\|$.

    The value $\varepsilon = 10^{-6}$ is given as `eps_pert`. Store $A$, $A^{-1}$, $E$, $\widehat{A}$ and $\widehat{A}^{-1}$ in `A_small`, `A_small_inv`, `E_small`, `A_small_hat` and `A_small_hat_inv`, the three quantities in (2.5) (left, middle, right) in `lhs_25`, `mid_25`, `rhs_25`, and the two quantities in (2.6) in `lhs_26`, `rhs_26`.
    """)
    return


@app.cell
def _(np):
    eps_pert = 1e-6

    # Solution: A, its exact inverse, E and the perturbed matrix A_hat = A + E.
    A_small = np.array([[1 + eps_pert, 1.0], [1.0, 1.0]])
    A_small_inv = np.array([[1 / eps_pert, -1 / eps_pert], [-1 / eps_pert, 1 + 1 / eps_pert]])
    E_small = np.array([[1e-7, 0.0], [0.0, 0.0]])
    A_small_hat = A_small + E_small
    A_small_hat_inv = np.linalg.inv(A_small_hat)

    # Solution: the quantities in (2.5): left-hand side, middle and right-hand side.
    _diff = np.linalg.norm(A_small_hat_inv - A_small_inv, 2)
    _kappa_rel = np.linalg.cond(A_small) * np.linalg.norm(E_small, 2) / np.linalg.norm(A_small, 2)
    lhs_25 = _diff / np.linalg.norm(A_small_hat_inv, 2)
    mid_25 = np.linalg.norm(A_small_inv @ E_small, 2)
    rhs_25 = _kappa_rel

    # Solution: the quantities in (2.6): left-hand side and right-hand side.
    lhs_26 = _diff / np.linalg.norm(A_small_inv, 2)
    rhs_26 = _kappa_rel / (1 - _kappa_rel)
    return (
        A_small,
        A_small_hat,
        A_small_hat_inv,
        A_small_inv,
        E_small,
        eps_pert,
        lhs_25,
        lhs_26,
        mid_25,
        rhs_25,
        rhs_26,
    )


@app.cell(hide_code=True)
def _(
    A_small,
    A_small_hat,
    A_small_hat_inv,
    A_small_inv,
    E_small,
    check,
    eps_pert,
    lhs_25,
    lhs_26,
    mid_25,
    need,
    np,
    rhs_25,
    rhs_26,
):
    _A = np.array([[1 + eps_pert, 1.0], [1.0, 1.0]])
    _Ai = np.array([[1 / eps_pert, -1 / eps_pert], [-1 / eps_pert, 1 + 1 / eps_pert]])
    _E = np.array([[1e-7, 0.0], [0.0, 0.0]])
    _Ahi = np.linalg.inv(_A + _E)
    _d = np.linalg.norm(_Ahi - _Ai, 2)
    _k = np.linalg.cond(_A) * 1e-7 / np.linalg.norm(_A, 2)

    ok_21iii, _verdict = check(
        "Exercise 2.1 (iii)",
        [
            ("<code>A_small</code>, <code>A_small_inv</code> and <code>E_small</code> are as stated, "
             "with &epsilon; = 10<sup>&minus;6</sup>",
             lambda: need(A_small, A_small_inv, E_small) and np.allclose(A_small, _A, rtol=0, atol=1e-15)
                     and np.allclose(A_small_inv, _Ai) and np.allclose(E_small, _E, rtol=0, atol=1e-20)),
            ("<code>A_small_inv</code> really is the inverse of <code>A_small</code>",
             lambda: need(A_small, A_small_inv) and np.allclose(A_small_inv @ A_small, np.eye(2), atol=1e-8)),
            ("<code>A_small_hat</code> = A + E and <code>A_small_hat_inv</code> is its inverse",
             lambda: need(A_small_hat, A_small_hat_inv) and np.allclose(A_small_hat, _A + _E, rtol=0, atol=1e-15)
                     and np.allclose(A_small_hat_inv, _Ahi)),
            ("the three quantities in (2.5) are correct",
             lambda: need(lhs_25, mid_25, rhs_25) and np.isclose(lhs_25, _d / np.linalg.norm(_Ahi, 2), rtol=1e-4)
                     and np.isclose(mid_25, np.linalg.norm(_Ai @ _E, 2), rtol=1e-4)
                     and np.isclose(rhs_25, _k, rtol=1e-4)),
            ("the two quantities in (2.6) are correct",
             lambda: need(lhs_26, rhs_26) and np.isclose(lhs_26, _d / np.linalg.norm(_Ai, 2), rtol=1e-4)
                     and np.isclose(rhs_26, _k / (1 - _k), rtol=1e-4)),
        ],
    )
    _verdict
    return (ok_21iii,)


@app.cell(hide_code=True)
def _(lhs_25, lhs_26, mid_25, mo, ok_21iii, rhs_25, rhs_26):
    mo.stop(not ok_21iii)
    mo.md(
        "| bound | left-hand side | | middle | | right-hand side |\n|---|---|---|---|---|---|\n"
        f"| (2.5) | $\\dfrac{{\\|\\widehat A^{{-1}} - A^{{-1}}\\|_2}}{{\\|\\widehat A^{{-1}}\\|_2}} = {lhs_25:.4f}$ | $\\leq$ "
        f"| $\\|A^{{-1}}E\\|_2 = {mid_25:.4f}$ | $\\leq$ | $\\kappa_2(A)\\dfrac{{\\|E\\|_2}}{{\\|A\\|_2}} = {rhs_25:.4f}$ |\n"
        f"| (2.6) | $\\dfrac{{\\|\\widehat A^{{-1}} - A^{{-1}}\\|_2}}{{\\|A^{{-1}}\\|_2}} = {lhs_26:.4f}$ | $\\leq$ "
        f"| | | $\\dfrac{{\\kappa_2(A)\\|E\\|_2/\\|A\\|_2}}{{1 - \\kappa_2(A)\\|E\\|_2/\\|A\\|_2}} = {rhs_26:.4f}$ |"
    ).center()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec2"></a>
    ## <span class="num">Exercise 2.2</span> <span class="ttl">Normal Equations</span>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Let $A \in \mathbb{C}^{n \times n}$ be nonsingular. Then $Ax = b$ and the **normal equation** $A^H A x = A^H b$ are equivalent, i.e. they have the same solution in exact arithmetic. We compare three ways of computing this solution:

    1. solve $Ax = b$ directly, with `numpy.linalg.solve`;
    2. solve the normal equation $A^H A x = A^H b$ with `numpy.linalg.solve`;
    3. compute a Cholesky decomposition $A^H A = L L^H$ with `numpy.linalg.cholesky`, then solve the triangular systems $L y = A^H b$ and $L^H x = y$.

    ### <span class="tag">2.2</span> <span class="ttl">Three ways of solving Ax = b</span>

    Implement the function `solve_three_ways(A, b)`, which returns the three solutions `x1`, `x2`, `x3` (in this order) and the Cholesky factor `L`.
    """)
    return


@app.cell
def _(np):
    def solve_three_ways(A, b):
        """Solve A x = b (1) directly, (2) via the normal equation, (3) via Cholesky of A^H A.
        Returns x1, x2, x3, L."""
        # Solution
        AH = A.conj().T
        x1 = np.linalg.solve(A, b)                  # (1)  A x = b
        x2 = np.linalg.solve(AH @ A, AH @ b)        # (2)  A^H A x = A^H b
        L = np.linalg.cholesky(AH @ A)              # (3)  A^H A = L L^H
        y = np.linalg.solve(L, AH @ b)              #      L y = A^H b
        x3 = np.linalg.solve(L.conj().T, y)         #      L^H x = y
        return x1, x2, x3, L

    return (solve_three_ways,)


@app.cell(hide_code=True)
def _(check, np, solve_three_ways):
    _r = np.random.default_rng(2)
    _A = _r.normal(size=(12, 12)) + 1j * _r.normal(size=(12, 12)) + 6 * np.eye(12)
    _x = _r.normal(size=12) + 1j * _r.normal(size=12)
    _b = _A @ _x


    def _out():
        return solve_three_ways(_A.copy(), _b.copy())


    ok_22fun, _verdict = check(
        "Exercise 2.2 &mdash; <code>solve_three_ways</code>",
        [
            ("returns four arrays of the right shapes",
             lambda: (lambda o: len(o) == 4 and all(np.shape(v) == (12,) for v in o[:3])
                                and np.shape(o[3]) == (12, 12))(_out())),
            ("<code>x1</code> solves <i>Ax = b</i>",
             lambda: np.allclose(_out()[0], _x)),
            ("<code>x2</code> solves the normal equation",
             lambda: np.allclose(_out()[1], _x)),
            ("<code>L</code> is lower triangular with L L<sup>H</sup> = A<sup>H</sup>A "
             "(with <i>A</i><sup>H</sup>, not <i>A</i><sup>T</sup>)",
             lambda: (lambda L: np.allclose(np.triu(L, 1), 0)
                                and np.allclose(L @ L.conj().T, _A.conj().T @ _A))(_out()[3])),
            ("<code>x3</code> is the solution obtained via the Cholesky factor",
             lambda: np.allclose(_out()[2], _x)),
            ("it also works for a real matrix",
             lambda: np.allclose(solve_three_ways(_A.real.copy(), _A.real @ _x.real)[2], _x.real)),
        ],
    )
    _verdict
    return (ok_22fun,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">2.2</span> <span class="ttl">The experiment</span>

    Perform the following experiment for $n = 5, \dots, 10$:

    * `A = np.vander(np.arange(1, n+1))` returns the $n \times n$ Vandermonde matrix with points $1, 2, \ldots, n$.
    * `x = np.ones(n)` is the all-ones vector and `b = A @ x` the right-hand side, such that `x` is the exact solution of $Ax = b$.
    * Solve the system in the three ways above.

    For each $n$, append a dictionary with the following keys to the list `results_22`:

    | key | content |
    |---|---|
    | `"n"` | $n$ |
    | `"cond(A)"`, `"cond(A^H)"`, `"cond(A^H A)"`, `"cond(L)"` | $\kappa_2$ of $A$, $A^H$, $A^H A$ and $L$, computed with `np.linalg.cond` |
    | `"rfe (1)"`, `"rfe (2)"`, `"rfe (3)"` | the relative forward errors of the three solutions |
    | `"eta (1)"`, `"eta (2)"`, `"eta (3)"` | the relative backward errors of the three solutions, each with respect to the system that was actually solved (see below) |

    For the backward errors, use `rel_backward_error` from Exercise 2.1 (ii):

    * (1): $\eta_{A,b}(x_1)$, for the system $Ax = b$;
    * (2): $\eta_{A^HA,\,A^Hb}(x_2)$, for the normal equation $A^HAx = A^Hb$;
    * (3): $\eta_{LL^H,\,A^Hb}(x_3)$, for the normal equation with the computed Cholesky factor, $LL^Hx = A^Hb$.

    The table and the plot below are then created automatically. They show, for each approach, the relative forward error, the relative backward error and the condition number of the respective system matrix ($A$ for (1), $A^HA$ for (2), and $L$ and $L^H$ for (3); we also show $\kappa_2(L)^2$ for comparison with $\kappa_2(A^HA)$).
    """)
    return


@app.cell
def _(
    mo,
    np,
    ok_22fun,
    rel_backward_error,
    rel_forward_error,
    solve_three_ways,
):
    mo.stop(not ok_22fun, mo.md("*Finish `solve_three_ways` first.*").callout("warn"))

    ns_22 = list(range(5, 11))
    results_22 = []
    for _n in ns_22:
        # Solution
        _A = np.vander(np.arange(1, _n + 1)).astype(float)
        _x = np.ones(_n)
        _b = _A @ _x
        _x1, _x2, _x3, _L = solve_three_ways(_A, _b)
        _AH = _A.conj().T
        results_22.append({
            "n": _n,
            "cond(A)": np.linalg.cond(_A),
            "cond(A^H)": np.linalg.cond(_AH),
            "cond(A^H A)": np.linalg.cond(_AH @ _A),
            "cond(L)": np.linalg.cond(_L),
            "rfe (1)": rel_forward_error(_x, _x1),
            "rfe (2)": rel_forward_error(_x, _x2),
            "rfe (3)": rel_forward_error(_x, _x3),
            "eta (1)": rel_backward_error(_A, _b, _x1),                       # w.r.t. A x = b
            "eta (2)": rel_backward_error(_AH @ _A, _AH @ _b, _x2),           # w.r.t. A^H A x = A^H b
            "eta (3)": rel_backward_error(_L @ _L.conj().T, _AH @ _b, _x3),   # w.r.t. L L^H x = A^H b
            # backward errors of x2, x3 w.r.t. the original A x = b.
            "eta_Ab (2)": rel_backward_error(_A, _b, _x2),
            "eta_Ab (3)": rel_backward_error(_A, _b, _x3),
        })
    return ns_22, results_22


@app.cell(hide_code=True)
def _(check, need, np, ns_22, results_22):
    _keys = ["n", "cond(A)", "cond(A^H)", "cond(A^H A)", "cond(L)", "rfe (1)", "rfe (2)", "rfe (3)",
             "eta (1)", "eta (2)", "eta (3)"]


    def _row(n):
        return next(_d for _d in results_22 if _d["n"] == n)


    def _cond_ok(n):
        _A = np.vander(np.arange(1, n + 1)).astype(float)
        _c = np.linalg.cond(_A)
        _d = _row(n)
        return (np.isclose(_d["cond(A)"], _c, rtol=1e-3) and np.isclose(_d["cond(A^H)"], _c, rtol=1e-3)
                and 0.1 < _d["cond(A^H A)"] / _c**2 < 10 and np.isclose(_d["cond(L)"], _c, rtol=1e-2))


    ok_22, _verdict = check(
        "Exercise 2.2 &mdash; the experiment",
        [
            ("<code>results_22</code> has one entry for each n = 5, &hellip;, 10",
             lambda: need(results_22 or None) and sorted(_d["n"] for _d in results_22) == list(ns_22)),
            ("every entry has all the required keys",
             lambda: need(results_22 or None) and all(set(_keys) <= set(_d) for _d in results_22)),
            ("the condition numbers are correct (2-norm)",
             lambda: need(results_22 or None) and all(_cond_ok(_n) for _n in ns_22)),
            ("approach (1) is accurate: rfe (1) &lt; 10<sup>&minus;6</sup> for all n",
             lambda: need(results_22 or None) and all(_d["rfe (1)"] < 1e-6 for _d in results_22)),
            ("approaches (2) and (3) lose accuracy: rfe &gt; 10<sup>&minus;3</sup> at n = 10",
             lambda: need(results_22 or None) and _row(10)["rfe (2)"] > 1e-3 and _row(10)["rfe (3)"] > 1e-3),
            ("the backward errors are at the level of the unit roundoff, i.e. each one is taken "
             "with respect to the system that was actually solved",
             lambda: need(results_22 or None)
                     and all(0 <= _d[_k] < 1e-14 for _d in results_22 for _k in ("eta (1)", "eta (2)", "eta (3)"))),
        ],
    )
    _verdict
    return (ok_22,)


@app.cell(hide_code=True)
def _(mo, ok_22, results_22):
    mo.stop(not ok_22)
    _rows = [dict(_d, **{"cond(L)^2": _d["cond(L)"] ** 2}) for _d in results_22]
    # Columns grouped by approach, as in last year's table.
    _cols = [("n", "$n$", "{}"),
             ("cond(A)", r"$\kappa_2(A)$", "{:.1e}"),
             ("cond(A^H)", r"$\kappa_2(A^H)$", "{:.1e}"),
             ("rfe (1)", "rfe (1)", "{:.1e}"),
             ("eta (1)", r"$\eta$ (1)", "{:.1e}"),
             ("cond(A^H A)", r"$\kappa_2(A^HA)$", "{:.1e}"),
             ("rfe (2)", "rfe (2)", "{:.1e}"),
             ("eta (2)", r"$\eta$ (2)", "{:.1e}"),
             ("cond(L)", r"$\kappa_2(L)$", "{:.1e}"),
             ("cond(L)^2", r"$\kappa_2(L)^2$", "{:.1e}"),
             ("rfe (3)", "rfe (3)", "{:.1e}"),
             ("eta (3)", r"$\eta$ (3)", "{:.1e}")]
    mo.md(
        "| " + " | ".join(_h for _, _h, _ in _cols) + " |\n|" + "---|" * len(_cols) + "\n"
        + "\n".join("| " + " | ".join(_f.format(_d[_k]) for _k, _, _f in _cols) + " |" for _d in _rows)
        + "\n\n*(1): $Ax = b$, &nbsp; (2): $A^HAx = A^Hb$, &nbsp; (3): Cholesky $A^HA = LL^H$. "
        + r"The backward errors $\eta$ are taken with respect to the system that was actually solved.*"
    ).center()
    return


@app.cell(hide_code=True)
def _(mo, ok_22, plt, results_22):
    mo.stop(not ok_22)
    _ns = [_d["n"] for _d in results_22]
    _u = 2.0**-53
    fig_22, (ax_rfe, ax_bound) = plt.subplots(1, 2, figsize=(11, 3.8), layout="constrained")

    for _k, _lab, _c, _m in (("rfe (1)", "(1) $Ax = b$", "#1f4e79", "o"),
                             ("rfe (2)", "(2) $A^HAx = A^Hb$", "#c50e1f", "s"),
                             ("rfe (3)", "(3) Cholesky", "#d97706", "^")):
        ax_rfe.semilogy(_ns, [_d[_k] for _d in results_22], _m + "-", color=_c, label=_lab)
    ax_rfe.set_xlabel("$n$")
    ax_rfe.set_ylabel("relative forward error")
    ax_rfe.legend()

    ax_bound.semilogy(_ns, [_d["cond(A)"] for _d in results_22], "o-", color="#1f4e79", label=r"$\kappa_2(A)$")
    ax_bound.semilogy(_ns, [_d["cond(A^H A)"] for _d in results_22], "s-", color="#c50e1f", label=r"$\kappa_2(A^HA)$")
    ax_bound.semilogy(_ns, [_u * _d["cond(A)"] for _d in results_22], "o--", color="#1f4e79", alpha=.5,
                      label=r"$u\,\kappa_2(A)$")
    ax_bound.semilogy(_ns, [_u * _d["cond(A^H A)"] for _d in results_22], "s--", color="#c50e1f", alpha=.5,
                      label=r"$u\,\kappa_2(A^HA)$")
    ax_bound.axhline(1 / _u, color="gray", lw=.8, ls=":")
    ax_bound.text(_ns[0], 1 / _u * 3, "$1/u$", color="gray", fontsize=9)
    ax_bound.set_xlabel("$n$")
    ax_bound.set_ylabel("condition number")
    ax_bound.legend(loc="center left", bbox_to_anchor=(1.02, 0.5))

    fig_22
    return


@app.cell(hide_code=True)
def _(mo, ok_22, results_22):
    mo.stop(not ok_22)
    mo.md(
        "| $n$ | $\\eta_{A,b}(x_1)$ | $\\eta_{A,b}(x_2)$ | $\\eta_{A,b}(x_3)$ |\n|---|---|---|---|\n"
        + "\n".join(f"| {_d['n']} | {_d['eta (1)']:.2e} | {_d['eta_Ab (2)']:.2e} | {_d['eta_Ab (3)']:.2e} |"
                    for _d in results_22)
    ).center()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec3"></a>
    ## <span class="num">Exercise 2.3</span> <span class="ttl">The Theorem of Rigal&ndash;Gaches</span>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    So far, we have only evaluated the formula for the backward error, and only in the 2-norm. In this exercise, we construct the perturbations of the theorem of Rigal and Gaches explicitly, in the $1$-, $2$- and $\infty$-norm, and check that they are really optimal.

    /// admonition | Theorem 2.26 (Rigal and Gaches) with $E = A$, $f = b$
        type: info

    Let $\|\cdot\|$ be a norm on $\mathbb{C}^n$ as well as the induced matrix norm, $A \in \mathbb{C}^{n \times n}$, $b \in \mathbb{C}^n$, $\widehat{x} \in \mathbb{C}^n \setminus \{0\}$ and $r = b - A\widehat{x}$. Then

    $$
    \eta_{A,b}(\widehat{x}) := \min\big\{\varepsilon \geq 0 : (A + \Delta A)\widehat{x} = b + \Delta b,\ \|\Delta A\| \leq \varepsilon\|A\|,\ \|\Delta b\| \leq \varepsilon\|b\|\big\}
    = \frac{\|r\|}{\|A\|\,\|\widehat{x}\| + \|b\|},
    $$

    and the minimum is attained by

    $$
    \Delta A_{\min} = \frac{\|A\|\,\|\widehat{x}\|}{\|A\|\,\|\widehat{x}\| + \|b\|}\; r y^H,
    \qquad
    \Delta b_{\min} = -\frac{\|b\|}{\|A\|\,\|\widehat{x}\| + \|b\|}\; r,
    $$

    where $y$ is a **dual vector** of $\widehat{x}$, i.e. $y^H\widehat{x} = \|\widehat{x}\|\,\|y\|_D = 1$ (Corollary 2.24).
    ///
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">2.3 &nbsp;(i)</span> <span class="ttl">Dual vectors</span>

    The dual norm of $\|\cdot\|$ is $\|y\|_D = \max_{\|z\| = 1} |y^H z|$. By Example 2.21, the dual norm of $\|\cdot\|_1$ is $\|\cdot\|_\infty$, the dual norm of $\|\cdot\|_2$ is $\|\cdot\|_2$, and the dual norm of $\|\cdot\|_\infty$ is $\|\cdot\|_1$. The dictionary `DUAL_P` below encodes this.

    Implement `dual_vector(x, p)` for $p \in \{1, 2, \infty\}$ (`p = 1, 2, np.inf`). It returns a dual vector $y$ of $x \neq 0$ with respect to the $p$-norm:

    $$
    y^H x = 1 \qquad\text{and}\qquad \|x\|_p\, \|y\|_{D} = 1.
    $$

    Your function must work for real and complex vectors.
    """)
    return


@app.cell
def _(np):
    DUAL_P = {1: np.inf, 2: 2, np.inf: 1}     # the dual norm of the p-norm is the DUAL_P[p]-norm


    def dual_vector(x, p):
        """A dual vector y of x != 0 w.r.t. the p-norm, p in {1, 2, np.inf}, i.e.
        y^H x = ||x||_p ||y||_{DUAL_P[p]} = 1.  Returns an array of the same shape as x."""
        # Solution
        x = np.asarray(x)
        y = np.zeros(x.shape, dtype=np.result_type(x.dtype, float))
        if p == 2:
            y = x / np.linalg.norm(x) ** 2
        elif p == np.inf:
            k = np.argmax(np.abs(x))                # an entry of maximal modulus
            y[k] = 1 / np.conj(x[k])
        elif p == 1:
            nz = x != 0
            y[nz] = x[nz] / (np.abs(x[nz]) * np.linalg.norm(x, 1))
        else:
            raise ValueError("p must be 1, 2 or np.inf")
        return y

    return DUAL_P, dual_vector


@app.cell(hide_code=True)
def _(DUAL_P, check, dual_vector, np):
    _r = np.random.default_rng(23)
    _xr = _r.normal(size=12)
    _xc = _r.normal(size=12) + 1j * _r.normal(size=12)
    _x0 = np.array([3.0, 0.0, -1.0, 0.0, 2.0])


    def _is_dual(x, p):
        _y = dual_vector(x, p)
        return (np.shape(_y) == np.shape(x) and np.all(np.isfinite(_y))
                and np.isclose(np.vdot(_y, x), 1.0)
                and np.isclose(np.linalg.norm(x, p) * np.linalg.norm(_y, DUAL_P[p]), 1.0))


    ok_23i, _verdict = check(
        "Exercise 2.3 (i) &mdash; <code>dual_vector</code>",
        [
            ("2-norm: y<sup>H</sup>x = &Vert;x&Vert;<sub>2</sub>&Vert;y&Vert;<sub>2</sub> = 1 (real and complex x)",
             lambda: _is_dual(_xr, 2) and _is_dual(_xc, 2)),
            ("&infin;-norm: y<sup>H</sup>x = &Vert;x&Vert;<sub>&infin;</sub>&Vert;y&Vert;<sub>1</sub> = 1 (real and complex x)",
             lambda: _is_dual(_xr, np.inf) and _is_dual(_xc, np.inf)),
            ("1-norm: y<sup>H</sup>x = &Vert;x&Vert;<sub>1</sub>&Vert;y&Vert;<sub>&infin;</sub> = 1 (real and complex x)",
             lambda: _is_dual(_xr, 1) and _is_dual(_xc, 1)),
            ("it also works for a vector with zero entries (no division by zero)",
             lambda: all(_is_dual(_x0, _p) for _p in (1, 2, np.inf))),
        ],
    )
    _verdict
    return (ok_23i,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">2.3 (ii)</span> <span class="ttl">The optimal perturbations</span>

    Implement `rigal_gaches(A, b, x_hat, p)`, which returns the triple `(eta, dA_min, db_min)` of Theorem 2.26 (with $E = A$, $f = b$) for the vector $p$-norm and the induced matrix norm, $p \in \{1, 2, \infty\}$.
    """)
    return


@app.cell
def _(dual_vector, np):
    def rigal_gaches(A, b, x_hat, p):
        """Theorem of Rigal and Gaches with E = A, f = b in the p-norm.
        Returns (eta, dA_min, db_min) with eta a float."""
        # Solution
        r = b - A @ x_hat
        nA, nx, nb = np.linalg.norm(A, p), np.linalg.norm(x_hat, p), np.linalg.norm(b, p)
        denom = nA * nx + nb
        y = dual_vector(x_hat, p)
        eta = float(np.linalg.norm(r, p) / denom)
        dA_min = (nA * nx / denom) * np.outer(r, y.conj())
        db_min = -(nb / denom) * r
        return eta, dA_min, db_min

    return (rigal_gaches,)


@app.cell(hide_code=True)
def _(check, need, np, ok_23i, rel_backward_error, rigal_gaches):
    _r = np.random.default_rng(232)
    _A = _r.normal(size=(8, 8)) + 1j * _r.normal(size=(8, 8))
    _x = _r.normal(size=8) + 1j * _r.normal(size=8)
    _b = _A @ _x
    _xh = _x + 1e-4 * (_r.normal(size=8) + 1j * _r.normal(size=8))


    def _props(p):
        _eta, _dA, _db = rigal_gaches(_A, _b, _xh, p)
        _nA, _nb = np.linalg.norm(_A, p), np.linalg.norm(_b, p)
        _ref = np.linalg.norm(_b - _A @ _xh, p) / (_nA * np.linalg.norm(_xh, p) + _nb)
        return {
            "eta": isinstance(_eta, float) and np.isclose(_eta, _ref),
            "solves": np.linalg.norm((_A + _dA) @ _xh - (_b + _db)) < 1e-12 * _nb,
            "norms": np.isclose(np.linalg.norm(_dA, p), _eta * _nA) and np.isclose(np.linalg.norm(_db, p), _eta * _nb),
            "rank": np.linalg.matrix_rank(_dA) == 1,
        }


    def _all(key):
        return all(_props(_p)[key] for _p in (1, 2, np.inf))


    ok_23ii, _verdict = check(
        "Exercise 2.3 (ii) &mdash; <code>rigal_gaches</code>",
        [
            ("<code>dual_vector</code> passes its checks", lambda: ok_23i or need(None)),
            ("<code>eta</code> is a float and equals &Vert;r&Vert;/(&Vert;A&Vert;&Vert;x&#770;&Vert; + &Vert;b&Vert;) in all three norms",
             lambda: _all("eta")),
            ("x&#770; solves the perturbed system: (A + &Delta;A<sub>min</sub>)x&#770; = b + &Delta;b<sub>min</sub>",
             lambda: _all("solves")),
            ("&Vert;&Delta;A<sub>min</sub>&Vert; = &eta;&Vert;A&Vert; and &Vert;&Delta;b<sub>min</sub>&Vert; = &eta;&Vert;b&Vert;",
             lambda: _all("norms")),
            ("&Delta;A<sub>min</sub> has rank one", lambda: _all("rank")),
            ("in the 2-norm, <code>eta</code> agrees with <code>rel_backward_error</code> from Exercise 2.1 (ii)",
             lambda: np.isclose(rigal_gaches(_A, _b, _xh, 2)[0], rel_backward_error(_A, _b, _xh))),
        ],
    )
    _verdict
    return (ok_23ii,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We now apply the theorem to a computed solution. Let $H \in \mathbb{R}^{6 \times 6}$ be the Hilbert matrix, $h_{ij} = 1/(i + j - 1)$, let $x = (1, \ldots, 1)^T$ and $b = Hx$. To get a visible backward error, we solve the system in **single precision** (unit roundoff $u_{\mathrm{single}} = 2^{-24} \approx 6 \cdot 10^{-8}$) and convert the result back to double precision. This is done for you in the next cell.

    For each $p \in \{1, 2, \infty\}$, compute $\eta$, $\Delta A_{\min}$ and $\Delta b_{\min}$ with your function, and append a dictionary with the following keys to `rg_rows_23`:

    | key | content |
    |---|---|
    | `"p"` | $p$ |
    | `"eta"` | $\eta_{A,b}(\widehat{x})$ in the $p$-norm |
    | `"eq_error"` | $\|(H + \Delta A_{\min})\widehat{x} - (b + \Delta b_{\min})\|_p \,/\, \|b\|_p$, which should be at the level of the double precision unit roundoff |
    | `"ratio_A"`, `"ratio_b"` | $\|\Delta A_{\min}\|_p / (\eta\|H\|_p)$ and $\|\Delta b_{\min}\|_p / (\eta\|b\|_p)$, which should both be $1$ |
    | `"rfe"` | the relative forward error $\|x - \widehat{x}\|_p / \|x\|_p$ |
    | `"cond"` | $\kappa_p(H)$, with `np.linalg.cond(H, p)` |
    """)
    return


@app.cell
def _(np):
    n_23 = 6
    H_23 = 1.0 / (np.arange(n_23)[:, None] + np.arange(n_23)[None, :] + 1)    # Hilbert matrix
    x_23 = np.ones(n_23)
    b_23 = H_23 @ x_23
    x_hat_23 = np.linalg.solve(H_23.astype(np.float32), b_23.astype(np.float32)).astype(float)
    u_single = 2.0**-24
    return H_23, b_23, u_single, x_23, x_hat_23


@app.cell
def _(H_23, b_23, mo, np, ok_23ii, rigal_gaches, x_23, x_hat_23):
    mo.stop(not ok_23ii, mo.md("*Finish `dual_vector` and `rigal_gaches` first.*").callout("warn"))

    rg_rows_23 = []
    for _p in (1, 2, np.inf):
        # Solution
        _eta, _dA, _db = rigal_gaches(H_23, b_23, x_hat_23, _p)
        _nb = np.linalg.norm(b_23, _p)
        rg_rows_23.append({
            "p": _p,
            "eta": _eta,
            "eq_error": np.linalg.norm((H_23 + _dA) @ x_hat_23 - (b_23 + _db), _p) / _nb,
            "ratio_A": np.linalg.norm(_dA, _p) / (_eta * np.linalg.norm(H_23, _p)),
            "ratio_b": np.linalg.norm(_db, _p) / (_eta * _nb),
            "rfe": np.linalg.norm(x_23 - x_hat_23, _p) / np.linalg.norm(x_23, _p),
            "cond": np.linalg.cond(H_23, _p),
        })
    return (rg_rows_23,)


@app.cell(hide_code=True)
def _(H_23, b_23, check, need, np, rg_rows_23, x_hat_23):
    _keys = {"p", "eta", "eq_error", "ratio_A", "ratio_b", "rfe", "cond"}


    def _row(p):
        return next(_d for _d in rg_rows_23 if _d["p"] == p)


    def _eta_ok(p):
        _ref = (np.linalg.norm(b_23 - H_23 @ x_hat_23, p)
                / (np.linalg.norm(H_23, p) * np.linalg.norm(x_hat_23, p) + np.linalg.norm(b_23, p)))
        return np.isclose(_row(p)["eta"], _ref)


    ok_23app, _verdict = check(
        "Exercise 2.3 (ii) &mdash; the Hilbert matrix",
        [
            ("<code>rg_rows_23</code> has one entry with all keys for each p = 1, 2, &infin;",
             lambda: need(rg_rows_23 or None) and len(rg_rows_23) == 3
                     and all(_keys <= set(_d) for _d in rg_rows_23)),
            ("the backward errors are correct", lambda: need(rg_rows_23 or None) and all(_eta_ok(_p) for _p in (1, 2, np.inf))),
            ("the perturbed equation holds up to rounding: <code>eq_error</code> &lt; 10<sup>&minus;14</sup>",
             lambda: need(rg_rows_23 or None) and all(_d["eq_error"] < 1e-14 for _d in rg_rows_23)),
            ("<code>ratio_A</code> = <code>ratio_b</code> = 1",
             lambda: need(rg_rows_23 or None) and all(np.isclose(_d["ratio_A"], 1) and np.isclose(_d["ratio_b"], 1)
                                                     for _d in rg_rows_23)),
            ("<code>rfe</code> and <code>cond</code> are correct",
             lambda: need(rg_rows_23 or None) and all(
                 np.isclose(_row(_p)["cond"], np.linalg.cond(H_23, _p))
                 and np.isclose(_row(_p)["rfe"], np.linalg.norm(1 - x_hat_23, _p) / np.linalg.norm(np.ones(6), _p))
                 for _p in (1, 2, np.inf))),
        ],
    )
    _verdict
    return (ok_23app,)


@app.cell(hide_code=True)
def _(mo, ok_23app, rg_rows_23, u_single):
    mo.stop(not ok_23app)
    _name = {1: "1", 2: "2", float("inf"): "&infin;"}
    mo.md(
        "| $p$ | $\\eta_{A,b}(\\widehat x)$ | $\\eta / u_{\\mathrm{single}}$ | eq. error | ratio A | ratio b "
        "| rfe | $\\kappa_p(H)$ | $\\kappa_p(H)\\,\\eta$ |\n|---|---|---|---|---|---|---|---|---|\n"
        + "\n".join(
            f"| {_name[float(_d['p'])]} | {_d['eta']:.2e} | {_d['eta'] / u_single:.2f} | {_d['eq_error']:.1e} "
            f"| {_d['ratio_A']:.6f} | {_d['ratio_b']:.6f} | {_d['rfe']:.2e} | {_d['cond']:.2e} | {_d['cond'] * _d['eta']:.2e} |"
            for _d in rg_rows_23
        )
    ).center()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">2.3 (iii)</span> <span class="ttl">From backward to forward error: Theorem 2.27</span>

    /// admonition | Theorem 2.27 (lecture notes)
        type: info

    Let $A$ be nonsingular, $x \neq 0$, $b = Ax$, and $(A + \Delta A)\widehat x = b + \Delta b$ with $\|\Delta A\| \leq \varepsilon\|A\|$, $\|\Delta b\| \leq \varepsilon\|b\|$. If $\varepsilon\,\kappa(A) < 1$, then for consistent norms

    $$
    \frac{\|\widehat x - x\|}{\|x\|} \;\leq\; \frac{2\varepsilon\,\kappa(A)}{1 - \varepsilon\,\kappa(A)}.
    $$
    ///

    With $\varepsilon = \eta_{A,b}(\widehat x)$, the theorem turns a backward error into a forward error bound. We test it in the 2-norm on matrices $A \in \mathbb{R}^{50 \times 50}$ with prescribed condition numbers $\kappa_2(A) = 10^k$, $k = 0, 1, \ldots, 9$, created by the function `matrix_with_cond` below. As in (ii), let $x = (1, \ldots, 1)^T$, $b = Ax$, and compute $\widehat{x}$ in **single precision**.

    For each $k$, append a dictionary with the keys `"k"`, `"cond"` ($\kappa_2(A)$), `"rfe"`, `"eta"` ($\eta_{A,b}(\widehat x)$ in the 2-norm, e.g. with `rel_backward_error`) and `"bound"` (the bound of Theorem 2.27 with $\varepsilon = \eta$, or `np.nan` if $\eta\,\kappa_2(A) \geq 1$) to `results_23`.
    """)
    return


@app.cell
def _(np):
    def matrix_with_cond(n, kappa, seed=0):
        """A real n x n matrix U diag(s) V^T with random orthogonal U, V and singular values
        logarithmically spaced between 1 and 1/kappa, so that cond_2 = kappa."""
        _r = np.random.default_rng(seed)
        _U = np.linalg.qr(_r.normal(size=(n, n)))[0]
        _V = np.linalg.qr(_r.normal(size=(n, n)))[0]
        return (_U * np.logspace(0.0, -np.log10(kappa), n)) @ _V.T

    return (matrix_with_cond,)


@app.cell
def _(
    matrix_with_cond,
    mo,
    np,
    ok_21fun,
    rel_backward_error,
    rel_forward_error,
):
    mo.stop(not ok_21fun, mo.md("*Finish `rel_forward_error` and `rel_backward_error` (Exercise 2.1 (ii)) first.*").callout("warn"))

    ks_23 = list(range(10))
    results_23 = []
    for _k in ks_23:
        _A = matrix_with_cond(50, 10.0**_k, seed=_k)
        _x = np.ones(50)
        _b = _A @ _x
        _x_hat = np.linalg.solve(_A.astype(np.float32), _b.astype(np.float32)).astype(float)
        # Solution
        _kappa = np.linalg.cond(_A)
        _eta = rel_backward_error(_A, _b, _x_hat)
        results_23.append({
            "k": _k,
            "cond": _kappa,
            "rfe": rel_forward_error(_x, _x_hat),
            "eta": _eta,
            "bound": 2 * _eta * _kappa / (1 - _eta * _kappa) if _eta * _kappa < 1 else np.nan,
        })
    return ks_23, results_23


@app.cell(hide_code=True)
def _(check, ks_23, need, np, results_23):
    _keys = {"k", "cond", "rfe", "eta", "bound"}


    def _bound_ok(d):
        _ek = d["eta"] * d["cond"]
        if _ek >= 1:
            return bool(np.isnan(d["bound"]))
        return np.isclose(d["bound"], 2 * _ek / (1 - _ek))


    ok_23iv, _verdict = check(
        "Exercise 2.3 (iii)",
        [
            ("<code>results_23</code> has one entry with all keys for each k = 0, &hellip;, 9",
             lambda: need(results_23 or None) and [_d["k"] for _d in results_23] == ks_23
                     and all(_keys <= set(_d) for _d in results_23)),
            ("the condition numbers are 10<sup>k</sup>",
             lambda: need(results_23 or None) and all(np.isclose(_d["cond"], 10.0 ** _d["k"], rtol=1e-3) for _d in results_23)),
            ("the backward errors are at the level of the single precision unit roundoff",
             lambda: need(results_23 or None) and all(1e-10 < _d["eta"] < 2.0**-24 for _d in results_23)),
            ("<code>bound</code> is 2&eta;&kappa;/(1 &minus; &eta;&kappa;), or NaN if &eta;&kappa; &ge; 1",
             lambda: need(results_23 or None) and all(_bound_ok(_d) for _d in results_23)),
            ("Theorem 2.27 holds: rfe &le; bound whenever the bound exists",
             lambda: need(results_23 or None) and all(np.isnan(_d["bound"]) or _d["rfe"] <= _d["bound"] for _d in results_23)),
        ],
    )
    _verdict
    return (ok_23iv,)


@app.cell(hide_code=True)
def _(mo, ok_23iv, plt, results_23, u_single):
    mo.stop(not ok_23iv)
    _table = mo.md(
        "| $k$ | $\\kappa_2(A)$ | $\\eta_{A,b}(\\widehat x)$ | $\\eta\\,\\kappa_2(A)$ | rfe | bound of Thm 2.27 |\n|---|---|---|---|---|---|\n"
        + "\n".join(
            f"| {_d['k']} | {_d['cond']:.1e} | {_d['eta']:.1e} | {_d['eta'] * _d['cond']:.1e} | {_d['rfe']:.1e} | "
            + ("&mdash;" if _d["bound"] != _d["bound"] else f"{_d['bound']:.1e}") + " |"
            for _d in results_23
        )
    ).center()

    _c = [_d["cond"] for _d in results_23]
    fig_23iv, ax_23iv = plt.subplots(figsize=(7, 3.6), layout="constrained")
    ax_23iv.loglog(_c, [_d["rfe"] for _d in results_23], "o-", color="#1f4e79", label="relative forward error")
    ax_23iv.loglog(_c, [_d["bound"] for _d in results_23], "s--", color="#c50e1f", label="bound of Theorem 2.27")
    ax_23iv.loglog(_c, [u_single * _k for _k in _c], ":", color="gray", label=r"$u_{\mathrm{single}}\,\kappa_2(A)$")
    ax_23iv.set_xlabel(r"$\kappa_2(A)$")
    ax_23iv.legend(fontsize=8)
    mo.hstack([_table, fig_23iv], widths=[1, 1.1], align="center")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec4"></a>
    ## <span class="num">Exercise 2.4</span> <span class="ttl">Distance to Singularity</span>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    /// admonition | Theorem 2.13 and Example 2.14 (lecture notes)
        type: info

    If $A \in \mathbb{C}^{n \times n}$ is nonsingular and $A + \Delta A$ is singular, then for any consistent norm

    $$
    \frac{\|\Delta A\|}{\|A\|} \;\geq\; \frac{1}{\kappa(A)}.
    $$

    In the 2-norm, the bound is attained: if $A = U\Sigma V^H$ is an SVD, then $\Delta A = -\sigma_n u_n v_n^H$ satisfies $\|\Delta A\|_2 = \sigma_n$, and $A + \Delta A$ has rank $n - 1$.
    ///

    "Well-conditioned matrices are far from singular", and ill-conditioned matrices are close to singular ones.

    ### <span class="tag">2.4 &nbsp;(i)</span> <span class="ttl">The nearest singular matrix</span>

    Implement `nearest_singular(A)`, which returns the perturbation $\Delta A = -\sigma_n u_n v_n^H$ of Example 2.14.
    """)
    return


@app.cell
def _(np):
    def nearest_singular(A):
        """The perturbation dA = -sigma_n u_n v_n^H of minimal 2-norm that makes A + dA singular."""
        # Solution
        U, s, Vh = np.linalg.svd(A)
        return -s[-1] * np.outer(U[:, -1], Vh[-1])

    return (nearest_singular,)


@app.cell(hide_code=True)
def _(check, nearest_singular, np):
    _r = np.random.default_rng(24)
    _A = _r.normal(size=(10, 10)) + 1j * _r.normal(size=(10, 10))
    _s = np.linalg.svd(_A, compute_uv=False)


    def _dA():
        return nearest_singular(_A.copy())


    ok_24i, _verdict = check(
        "Exercise 2.4 (i) &mdash; <code>nearest_singular</code>",
        [
            ("&Delta;A has the shape of A and &Vert;&Delta;A&Vert;<sub>2</sub> = &sigma;<sub>n</sub>",
             lambda: np.shape(_dA()) == (10, 10) and np.isclose(np.linalg.norm(_dA(), 2), _s[-1])),
            ("&Delta;A has rank one", lambda: np.linalg.matrix_rank(_dA()) == 1),
            ("A + &Delta;A is singular: its smallest singular value is at rounding level",
             lambda: np.linalg.svd(_A + _dA(), compute_uv=False)[-1] < 1e-12 * _s[0]),
            ("the other singular values are unchanged",
             lambda: np.allclose(np.linalg.svd(_A + _dA(), compute_uv=False)[:-1], _s[:-1])),
        ],
    )
    _verdict
    return (ok_24i,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">2.4 (ii)</span> <span class="ttl">A 2&nbsp;&times;&nbsp;2 example</span>

    Consider again the matrix of Exercise 2.1 (iii) (Example 2.11 in the lecture notes),

    $$
    A = \begin{bmatrix} 1 + \varepsilon & 1 \\ 1 & 1 \end{bmatrix}, \qquad \varepsilon = 10^{-6}.
    $$

    An obvious way to make $A$ singular is to remove $\varepsilon$, i.e. $\Delta A_{\mathrm{naive}} = \begin{bmatrix} -\varepsilon & 0 \\ 0 & 0 \end{bmatrix}$. Compute `dA_24` $= \Delta A$ from (i) and `dA_naive_24`. The table below then compares $\|\Delta A\|_p / \|A\|_p$ for both perturbations with the lower bound $1/\kappa_p(A)$ of Theorem 2.13, for $p = 1, 2, \infty$.
    """)
    return


@app.cell
def _(mo, nearest_singular, np, ok_24i):
    mo.stop(not ok_24i, mo.md("*Finish `nearest_singular` first.*").callout("warn"))

    eps_24 = 1e-6
    A_24 = np.array([[1 + eps_24, 1.0], [1.0, 1.0]])
    # Solution
    dA_24 = nearest_singular(A_24)
    dA_naive_24 = np.array([[-eps_24, 0.0], [0.0, 0.0]])
    return A_24, dA_24, dA_naive_24


@app.cell(hide_code=True)
def _(A_24, check, dA_24, dA_naive_24, need, np):
    ok_24ii, _verdict = check(
        "Exercise 2.4 (ii)",
        [
            ("<code>dA_24</code> is the optimal perturbation &minus;&sigma;<sub>2</sub>u<sub>2</sub>v<sub>2</sub><sup>H</sup>",
             lambda: need(dA_24) and np.allclose(dA_24, -2.5e-7 * np.array([[1, -1], [-1, 1]]), rtol=1e-5, atol=0)),
            ("<code>dA_naive_24</code> removes &epsilon;",
             lambda: need(dA_naive_24) and np.allclose(A_24 + dA_naive_24, np.ones((2, 2)), rtol=0, atol=1e-15)),
            ("both perturbed matrices are singular",
             lambda: need(dA_24, dA_naive_24) and all(
                 np.linalg.svd(A_24 + _d, compute_uv=False)[-1] < 1e-14 for _d in (dA_24, dA_naive_24))),
        ],
    )
    _verdict
    return (ok_24ii,)


@app.cell(hide_code=True)
def _(A_24, dA_24, dA_naive_24, mo, np, ok_24ii):
    mo.stop(not ok_24ii)
    _name = {1: "1", 2: "2", float("inf"): "&infin;"}

    def _tex(v):
        """A number in LaTeX scientific notation, e.g. -2.5 \\cdot 10^{-7}."""
        if v == 0:
            return "0"
        _m, _e = f"{v:.4e}".split("e")
        return f"{float(_m):g} \\cdot 10^{{{int(_e)}}}"

    mo.md(
        "| $p$ | $\\|\\Delta A\\|_p / \\|A\\|_p$ | $\\|\\Delta A_{\\mathrm{naive}}\\|_p / \\|A\\|_p$ | $1/\\kappa_p(A)$ |\n|---|---|---|---|\n"
        + "\n".join(
            f"| {_name[float(_p)]} | {np.linalg.norm(dA_24, _p) / np.linalg.norm(A_24, _p):.8e} "
            f"| {np.linalg.norm(dA_naive_24, _p) / np.linalg.norm(A_24, _p):.8e} | {1 / np.linalg.cond(A_24, _p):.8e} |"
            for _p in (1, 2, np.inf)
        )
        + "\n\n$$\\Delta A = \\begin{bmatrix} "
        + r" \\ ".join(" & ".join(_tex(_v) for _v in _row) for _row in dA_24)
        + r" \end{bmatrix}$$"
    ).center()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### <span class="tag">2.4 (iii)</span> <span class="ttl">The Wilkinson matrix is numerically singular</span>

    Compute `dA_wilk_24` $= \Delta A$ from (i) for the Wilkinson matrix `A_wilk` of Exercise 2.1 and its relative size `rel_dist_wilk_24` $= \|\Delta A\|_2 / \|A\|_2$. Compare it with $1/\kappa_2(A)$ and with the unit roundoff $u = 2^{-53} \approx 1.1 \cdot 10^{-16}$ of double precision.

    **What does this mean for computations with $A$ in double precision? Relate your answer to Exercise 2.1 (ii).**
    """)
    return


@app.cell
def _(A_wilk, nearest_singular, np):
    # Solution
    dA_wilk_24 = nearest_singular(A_wilk)
    rel_dist_wilk_24 = np.linalg.norm(dA_wilk_24, 2) / np.linalg.norm(A_wilk, 2)
    return dA_wilk_24, rel_dist_wilk_24


@app.cell(hide_code=True)
def _(A_wilk, check, dA_wilk_24, need, np, ok_24i, rel_dist_wilk_24):
    ok_24iii, _verdict = check(
        "Exercise 2.4 (iii)",
        [
            ("<code>nearest_singular</code> passes its checks", lambda: ok_24i or need(None)),
            ("<code>dA_wilk_24</code> is the optimal perturbation for the Wilkinson matrix",
             lambda: need(A_wilk, dA_wilk_24) and np.shape(dA_wilk_24) == (100, 100)
                     and np.isclose(np.linalg.norm(dA_wilk_24, 2), np.linalg.svd(A_wilk, compute_uv=False)[-1], rtol=1e-6)),
            ("<code>rel_dist_wilk_24</code> = &Vert;&Delta;A&Vert;<sub>2</sub>/&Vert;A&Vert;<sub>2</sub> = 1/&kappa;<sub>2</sub>(A)",
             lambda: need(rel_dist_wilk_24) and np.isclose(rel_dist_wilk_24, 1 / np.linalg.cond(A_wilk), rtol=1e-6)),
        ],
    )
    _verdict
    return (ok_24iii,)


@app.cell(hide_code=True)
def _(A_wilk, dA_wilk_24, fmt_sci, mo, np, ok_24iii, rel_dist_wilk_24):
    mo.stop(not ok_24iii)
    _smin_pert = np.linalg.svd(A_wilk + dA_wilk_24, compute_uv=False)[-1]
    mo.md(rf"""
    <div class="nla-grid">
      <div class="nla-stat bad"><div class="v">{fmt_sci(rel_dist_wilk_24)}</div>
        <div class="l">&Vert;&Delta;A&Vert;<sub>2</sub> / &Vert;A&Vert;<sub>2</sub>, relative distance to the nearest singular matrix</div></div>
      <div class="nla-stat"><div class="v">{fmt_sci(1 / np.linalg.cond(A_wilk))}</div>
        <div class="l">1 / &kappa;<sub>2</sub>(A)</div></div>
      <div class="nla-stat"><div class="v">{fmt_sci(2.0**-53)}</div>
        <div class="l">unit roundoff u of double precision</div></div>
      <div class="nla-stat"><div class="v">{fmt_sci(_smin_pert)}</div>
        <div class="l">&sigma;<sub>n</sub>(A + &Delta;A), computed</div></div>
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <a id="sec6"></a>
    ## <span class="num">Submission</span> <span class="ttl">Submission instructions</span>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    1. Fill in the `student` cell
    2. **export the notebook to HTML** and upload the HTML file to ISIS:

    ```bash
    marimo export html nb2_conditioning.py -o nb2_conditioning.html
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

    * Lecture notes, Chapter 2 (Perturbation theory): Example 2.9 (Wilkinson matrix), Theorem 2.10 and Example 2.11 (perturbation of the inverse), Theorem 2.13 and Example 2.14 (distance to singularity), Example 2.21 and Corollary 2.24 (dual norms and vectors), Theorems 2.26 (Rigal&ndash;Gaches) and 2.27.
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
            except (NotImplementedError, NameError):   # NameError: the variable is not defined yet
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
      · Winter Semester 2026/27 · Programming sheet&nbsp;2.<br>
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
