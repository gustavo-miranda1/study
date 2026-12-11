# Numerical Linear Algebra — Intuitive Oral Exam Guide

> **How to use this guide:** Read this to build a **mental story** of the course in plain English, then use the exact formulas and theorem pointers (`NLA_version_050926.pdf`, `ha1`–`ha4`, `nb1`–`nb3`) whenever you need to zoom in on details. Every section directly answers the questions in `remarks_nla_exams.pdf`.

---

## The Story of the Whole Course (in 60 Seconds)

Linear algebra gives us two big problems: solving **$Ax = b$** and finding eigenpairs **$Ax = \lambda x$**.
In theory, Cramer's rule solves $Ax = b$ — in practice, it would take longer than the age of the universe for a $26 \times 26$ matrix. So Numerical Linear Algebra asks two questions:
1. **How do we compute answers fast?** (algorithmic cost / flops)
2. **Can we trust the computer's rounded answer?** (sensitivity of the problem vs. stability of the algorithm)

The entire 188-page script follows one clean arc:

```mermaid
flowchart LR
    A["1. Decompositions<br/>Break A into easy pieces"] --> B["2. Perturbation Theory<br/>How sensitive is Ax = b?"]
    B --> C["3. Direct Solvers<br/>Factor A in floating point"]
    C --> D["4. Iterative / Krylov<br/>Too big to factor -> project!"]
    D --> E["5. Least Squares & SVD<br/>No exact solution -> closest fit"]
    E --> F["6. Eigenvalue Sensitivity<br/>How sensitive is Ax = lambda x?"]
    F --> G["7. Power & QR Algorithm<br/>Multiply repeatedly to find lambdas"]
    G --> H["8. Galerkin / Krylov Eig<br/>Reuse Lanczos & Arnoldi from Ch. 4!"]
```

Notice the **symmetry**:
- **Chapters 1–2** give you the toolkit (matrix factorizations + how to talk about errors).
- **Chapters 3–5** solve linear systems $Ax = b$ (first directly, then iteratively, then approximately via least squares).
- **Chapters 6–8** repeat the *exact same pattern* for eigenvalues $Ax = \lambda x$ (first error theory, then basic iterations, then the same Krylov projections from Chapter 4!).

---

## 1. Matrix Decompositions
*Big idea: A general matrix $A$ is hard to work with. A decomposition rewrites $A$ as a product of "easy" matrices — triangular (easy to solve), diagonal (trivial), or unitary (preserves lengths and angles, never amplifies errors).*
*Script: Ch. 0–1 (pp. 9–26) | Homework: `ha1.pdf` | Lab: `nb1_matrices_norms_sol.zip`*

It helps to group the 7 decompositions into **two families**:

### Family A: Elimination (Triangular) Decompositions
These come from systematically eliminating entries below the diagonal.

- **$LDU$ (and $LU$) Decomposition** *(Thm 1.1, pp. 18–19)*
  - **In plain words:** A square matrix $A$ can be factored uniquely into a unit lower triangular $L$ (1s on the diagonal), a nonsingular diagonal $D$, and a unit upper triangular $U$ — **if and only if** every top-left $k \times k$ submatrix $A(1:k, 1:k)$ is nonsingular. *(Absorb $D$ into $U$ to get $A = LU$.)*
  - **How the proof works:** Induction on the size $n$. Peel off the last row and column, eliminate them using the top-left block $A_{11}$, and what's left in the bottom-right corner is a single number — the **Schur complement** $s = A_{22} - A_{21}A_{11}^{-1}A_{12}$. Because $\det(A) \neq 0$, we get $s \neq 0$, and induction finishes the top-left block. Uniqueness works by putting $L$'s on one side and $U$'s on the other: a matrix that is both lower and upper triangular must be diagonal.

- **$LDL^H$ Decomposition** *(Cor 1.2, p. 20)*
  - **In plain words:** If $A$ is **Hermitian** ($A = A^H$) and has nonsingular leading principal submatrices, then the upper factor is just the conjugate transpose of the lower one ($U = L^H$), and $D$ is **real**.
  - **How the proof works:** Take the unique $A = LDU$, take its Hermitian transpose $A = A^H = U^H D^H L^H$, and invoke uniqueness of $LDU$.

- **Cholesky Decomposition** *(Cor 1.3, pp. 20–21)*
  - **In plain words:** If $A$ is **Hermitian positive definite (HPD)** — meaning Hermitian and $x^H A x > 0$ for all $x \neq 0$ — then you don't even need $D$: there is a unique lower triangular $L$ with **positive diagonal entries** such that $A = LL^H$.
  - **How the proof works:** Every leading submatrix of an HPD matrix is automatically HPD (hence nonsingular), so $A = \tilde L D \tilde L^H$ exists. Then $D = \tilde L^{-1}A\tilde L^{-H}$ is also HPD, so its diagonal entries are strictly positive. Take their square roots and absorb $D^{1/2}$ into $\tilde L$: set $L = \tilde L D^{1/2}$.

### Family B: Unitary (Length-Preserving) Decompositions
Unitary matrices ($Q^H Q = I$) are rotations/reflections — they keep 2-norms unchanged ($\|Qx\|_2 = \|x\|_2$), which makes them gold for numerical stability.

- **$QR$ Decomposition** *(Thm 1.4 & Alg 1, pp. 21–23)*
  - **In plain words:** Any tall-or-square matrix $A \in \mathbb{C}^{n\times m}$ ($n \ge m$) can be written as $A = Q \begin{bmatrix} R \\ 0 \end{bmatrix}$, where $Q$ is unitary ($n \times n$) and $R$ is upper triangular ($m \times m$) with $r_{ii} \ge 0$. If $A$ has full column rank $m$, then $r_{ii} > 0$ and the "thin" factors $Q_1 \in \mathbb{C}^{n\times m}$ and $R$ are **unique**.
  - **How the proof works:** Induction on the number of columns $m$. Pick a unitary $Q_1$ whose first column points along the first column of $A$ (exists by Gram–Schmidt). Then $Q_1^H A$ zeros out everything below the $(1,1)$ entry. Apply induction to the remaining $(n-1)\times(m-1)$ submatrix.
  - **Nice connection:** For full-rank $A$, $A^H A = R^H R$ is the Cholesky factorization of $A^H A$!

- **Schur Decomposition** *(Thm 1.5, p. 23)*
  - **In plain words:** **Every** square complex matrix $A$ can be made upper triangular using a unitary similarity: $A = URU^H$ ($U$ unitary, $R$ upper triangular). The diagonal of $R$ holds the eigenvalues of $A$ (in any order you want).
  - **How the proof works:** Induction on $n$. Pick any eigenvalue $\lambda$ and unit eigenvector $x$. Extend $x$ to a unitary matrix $X = [x, Y]$. Then $X^H A X$ has $\lambda$ in the top-left corner and zeros below it. Apply induction to the bottom-right $(n-1)\times(n-1)$ block.

- **Spectral Decomposition** *(Cor 1.6, pp. 23–24)*
  - **In plain words:** When can $A$ be **unitarily diagonalized** ($A = UDU^H$)? Exactly when $A$ is **normal** ($A^H A = AA^H$). Even better:
    - $A$ is Hermitian $\iff$ unitarily diagonalizable with **real** eigenvalues.
    - $A$ is unitary $\iff$ unitarily diagonalizable with eigenvalues on the **unit circle** ($|\lambda| = 1$).
  - **How the proof works:** Take a Schur form $A = URU^H$. Normality passes to $R$: $R^H R = RR^H$. Comparing diagonal entries of an upper triangular normal matrix forces every off-diagonal entry to be $0$ (`ha1` Ex. 1.3a), so $R$ is diagonal!

- **Singular Value Decomposition (SVD)** *(Thm 1.7, pp. 25–26)*
  - **In plain words:** Even if $A \in \mathbb{C}^{n\times m}$ is rectangular or non-normal, you can still diagonalize it — you just need *two* different unitary bases ($U$ for the output space, $V$ for the input space):
    $$A = U \begin{bmatrix} \Sigma_+ & 0 \\ 0 & 0 \end{bmatrix} V^H = \sum_{j=1}^r \sigma_j u_j v_j^H$$
    where $r = \operatorname{rank}(A)$ and $\sigma_1 \ge \dots \ge \sigma_r > 0$ are the unique **singular values**.
  - **How the proof works:** $A^H A$ is Hermitian positive semidefinite of rank $r$, so the Spectral Theorem diagonalizes it: $V^H (A^H A) V = \operatorname{diag}(\Sigma_+^2, 0)$. Split $V = [V_1, V_2]$; the zero block forces $AV_2 = 0$. Define the first $r$ left singular vectors by $U_1 := AV_1 \Sigma_+^{-1}$ (check $U_1^H U_1 = I_r$), extend $U_1$ to a unitary $U = [U_1, U_2]$, and verify $U^H A V$ has the desired block form.
  - **Instant payoff:** $\|A\|_2 = \sigma_1$, and for nonsingular square $A$, $\|A^{-1}\|_2 = 1/\sigma_n$.

---

## 2. Perturbation Theory: Sensitivity vs. Stability
*Big idea: Before blaming an algorithm for a bad answer, ask two separate questions: (1) Is the **problem itself** touchy to tiny input changes? (Conditioning.) (2) Did our **algorithm** introduce big errors? (Stability.)*
*Script: Ch. 2 (pp. 27–48) | Homeworks: `ha2.pdf`, `ha3.pdf` (Ex. 3.1–3.2) | Lab: `nb2_conditioning_sol.zip`*

### What is the condition number?
- **In plain words:** Imagine nudging the input $x$ of a problem $f(x)$ by a tiny relative amount. The **condition number $\kappa_f(x)$** is the worst-case amplification factor: how many times bigger the relative change in the output can be.
- **The exact math (Def 2.2 & eq. 2.4, pp. 29–30):**
  $$\kappa_f(x) := \lim_{\delta \to 0} \sup_{\|\Delta x\| \le \delta} \frac{\|f(x+\Delta x) - f(x)\| / \|f(x)\|}{\|\Delta x\| / \|x\|} = \|f'(x)\|_* \frac{\|x\|}{\|f(x)\|}$$
  *(the second form holds when $f$ is Fréchet differentiable)*.
- **For a matrix $A$ (Def 2.7, p. 32):** Taking the worst case over all $x$ for $Ax$ or $A^{-1}x$ gives $\kappa(A) := \|A\|\|A^{-1}\| \ge 1$. In the 2-norm, $\kappa_2(A) = \sigma_1 / \sigma_n$, which also measures **how close $A$ is to being singular**: any perturbation $\Delta A$ that makes $A + \Delta A$ singular must satisfy $\|\Delta A\|/\|A\| \ge 1/\kappa(A)$ *(Thm 2.13, p. 37; `ha2` Ex. 2.4c)*.
- **Watch out (`nb2`, Wilkinson matrix Ex. 2.9):** Nice eigenvalues do **not** mean a well-conditioned matrix! Wilkinson's $100 \times 100$ matrix has eigenvalues in $[0.501, 0.6]$, yet $\kappa_2(A) \approx 2.2 \times 10^{26}$.

### The "Rule of Thumb": Forward Error, Backward Error, and Condition Number
- **In plain words:**
  - **Forward error** ($\|\hat x - x\| / \|x\|$) asks: *"How far is my computed answer $\hat x$ from the true answer $x$?"* (We usually can't compute this because we don't know $x$!)
  - **Backward error** asks: *"How little do I need to perturb the input data $(A, b)$ so that $\hat x$ is the **exact** answer to the perturbed problem?"* (We *can* compute this from the residual $r = b - A\hat x$!)
  - **The Rule of Thumb (eq. 2.2, p. 29):**
    $$\text{relative forward error} \;\lesssim\; \text{condition number} \times \text{relative backward error}$$
- **For $Ax = b$ (Thm 2.16, p. 39):** Since $A\hat x = b - r$, the residual $r$ is literally a backward perturbation $\Delta b = -r$ of $b$, giving:
  $$\frac{\|\hat x - x\|}{\|x\|} \le \kappa(A) \frac{\|r\|}{\|b\|}$$
- **Practical takeaway (p. 40):** If $\kappa(A) \approx 10^k$, expect to lose up to **$k$ significant digits** (out of ~16 in double precision). A tiny residual does **not** guarantee an accurate $\hat x$ when $\kappa(A)$ is huge (Vandermonde Ex. 2.17, `nb2`).

### Theorem of Rigal and Gaches *(Thm 2.26, pp. 45–46)*
- **In plain words:** Suppose you have an approximate solution $\hat x \neq 0$ to $Ax = b$, and you're allowed to perturb *both* $A$ and $b$ (with relative sizes controlled by weights $E$ and $f$). What is the **smallest** perturbation size $\varepsilon$ that makes $(A + \Delta A)\hat x = b + \Delta b$ hold exactly? Rigal & Gaches gives an exact, computable formula — and it works for *any* vector norm and its induced matrix norm!
- **The exact math:** Define $\eta_{E,f}(\hat x) := \min\{\varepsilon \ge 0 : (A+\Delta A)\hat x = b + \Delta b,\; \|\Delta A\| \le \varepsilon\|E\|,\; \|\Delta b\| \le \varepsilon\|f\|\}$. Then:
  $$\eta_{E,f}(\hat x) = \frac{\|r\|}{\|E\|\|\hat x\| + \|f\|}$$
  achieved by $\Delta A_{\min} = \frac{\|E\|\|\hat x\|}{\|E\|\|\hat x\|+\|f\|} r y^H$ and $\Delta b_{\min} = -\frac{\|f\|}{\|E\|\|\hat x\|+\|f\|} r$, where $y$ is a **dual vector** of $\hat x$ (meaning $1 = y^H \hat x = \|\hat x\|\|y\|^D$, guaranteed by Cor 2.24; in the 2-norm, simply $y = \hat x / \|\hat x\|_2^2$).
- **How the proof works:**
  1. *Lower bound:* Rewrite $(A+\Delta A)\hat x = b + \Delta b$ as $r = \Delta A \hat x - \Delta b$. Take norms and apply triangle inequality + consistency to get $\|r\| \le \varepsilon(\|E\|\|\hat x\| + \|f\|)$.
  2. *Attainment:* Plug $\Delta A_{\min}, \Delta b_{\min}$ into $(A + \Delta A_{\min})\hat x$ — using $y^H \hat x = 1$, it simplifies directly to $b + \Delta b_{\min}$. Finally check their norms: $\|\Delta b_{\min}\| = \varepsilon_{\min}\|f\|$ immediately, and $\|\Delta A_{\min}\| = \varepsilon_{\min}\|E\|$ because $\max_{z \neq 0} \frac{|y^H z|}{\|z\|} = \|y\|^D = \frac{1}{\|\hat x\|}$.
- **Most important special case ($E = A, f = b$):** The **normwise relative backward error** is $\eta_{A,b}(\hat x) = \frac{\|r\|}{\|A\|\|\hat x\| + \|b\|}$.

### Forward Stability vs. Backward Stability *(p. 47 & Thm 2.27, pp. 47–48)*
- **In plain words:**
  - **Backward stable** = the algorithm gives the *exact* answer to a *slightly perturbed* problem ($\eta_{A,b}(\hat x) = O(u)$, where $u$ is unit roundoff). This is the gold standard!
  - **Forward stable** = the algorithm gets about as close to the true answer as the problem's conditioning allows ($\|\hat x - x\|/\|x\| = O(\kappa(A) u)$).
- **How they're related (Thm 2.27):** **Backward stability implies forward stability!** Specifically, if $\|\Delta A\| \le \varepsilon\|A\|$, $\|\Delta b\| \le \varepsilon\|b\|$, and $\varepsilon\kappa(A) < 1$, then:
  $$\frac{\|\hat x - x\|}{\|x\|} \le \frac{2\varepsilon\kappa(A)}{1 - \varepsilon\kappa(A)}$$
  *(Proof: rearrange $A(\hat x - x) = \Delta b - \Delta A x + \Delta A(x - \hat x)$, multiply by $A^{-1}$, take norms, and collect $\|\hat x - x\|$ on the left.)* The converse is **not** true in general.

---

## 3. Direct Methods & Floating-Point Arithmetic
*Big idea: Now we actually solve $Ax = b$ on a computer using Cholesky or LU. How fast are they, and how do tiny rounding errors accumulate?*
*Script: Ch. 3 (pp. 49–77) | Homeworks: `ha3.pdf` (Ex. 3.3–3.5), `ha4.pdf` (Ex. 4.1) | Lab: `nb3_sol.zip`*

### Floating-Point Arithmetic & Cancellation
- **In plain words:** Computers only store a finite grid of numbers $F(\beta, t, e_{\min}, e_{\max})$ — think scientific notation with base $\beta$ (2 on computers) and $t$ digits ($t=53$ in IEEE double, ~16 decimal digits). The spacing grows with the size of the number.
- **Key definitions (pp. 50–54):**
  - **Machine epsilon $\epsilon_M := \beta^{1-t}$:** the gap between $1$ and the next larger float ($2^{-52} \approx 2.22 \times 10^{-16}$ in double).
  - **Unit roundoff $u := \frac{1}{2}\epsilon_M$:** the maximum relative rounding error when rounding a real number to the nearest float ($2^{-53} \approx 1.11 \times 10^{-16}$ in double).
  - **Standard model (eq. 3.2):** Every basic operation ($+, -, *, \div, \sqrt{\cdot}$) on floats has relative error at most $u$: $fl(y_1 \circledast y_2) = (y_1 \circledast y_2)(1+\delta)$ with $|\delta| \le u$.
  - **How errors stack up (Lemma 3.10, p. 58):** Multiplying $n$ factors $(1+\delta_i)$ stays within $1 \pm \gamma_n$, where $\gamma_n := \frac{nu}{1-nu} \approx nu$ (for $nu < 1$).
- **Cancellation (`ha3` Ex. 3.3, `nb3` Ex. 3.1, Ex. 3.8–3.9):** When you subtract two nearly equal numbers that already have small rounding errors, the matching leading digits cancel out and you are left with mostly noise! Fix it by rewriting the formula algebraically before evaluating (e.g., $\sqrt{x+1}-1 = \frac{x}{\sqrt{x+1}+1}$). Also remember: floating-point arithmetic is **not associative**.

### Computational Costs (Flops) to Know by Heart *(Script p. 77)*
Think in terms of **matrix-vector ($2n^2$)** and **matrix-matrix ($2n^3$)** as your anchors:
- **Forward / back substitution ($Tx = b$):** $n^2$ flops *(half a mat-vec)*.
- **Matrix-vector product ($Av$):** $2n^2$ flops.
- **Cholesky ($A = LL^T$, SPD):** $\frac{1}{3}n^3$ flops *(cheapest factorization — exploits symmetry!)*.
- **LU ($A = PLU$):** $\frac{2}{3}n^3$ flops *(twice Cholesky — no symmetry)*.
- **QR ($n \times m$):** $2nm^2 - \frac{2}{3}m^3$ via Householder ($\frac{4}{3}n^3$ for square) or $2nm^2$ via MGS ($2n^3$ for square).
- **Matrix-matrix product ($AB$):** $2n^3$ flops.
- **Matrix inversion ($A^{-1}$ via LU):** $2n^3$ flops *($\frac{2}{3}n^3$ for LU + $\frac{1}{3}n^3$ for $U^{-1}$ + $n^3$ to solve $XL = U^{-1}$ — which is why you never invert $A$ just to solve $Ax = b$!)*.

### Backward Error Bounds: Cholesky vs. LU with Partial Pivoting
- **Triangular solves (Thm 3.17, p. 67):** $(T + \Delta T)\hat y = b$ with $|\Delta T| \le \gamma_n |T|$, so $\|\Delta T\|_2/\|T\|_2 \le n^{3/2}u$. **Backward stable.**
- **Cholesky (Thm 3.14 & Cor 3.15, pp. 64–65; `ha3` Ex. 3.5; `nb3` Ex. 3.2):**
  - *In plain words:* Rounding errors in Cholesky give $\hat L \hat L^T = A + \Delta A$ with $|\Delta A| \le \gamma_{n+1}|\hat L||\hat L^T|$. Because $A$ is SPD, the entries of $\hat L$ can **never blow up** (in exact arithmetic, $|l_{ij}| \le \sqrt{a_{ii}}$!). That lets us bound $|\hat L||\hat L^T|$ cleanly by $n\|A\|_2$:
    $$\frac{\|\Delta A\|_2}{\|A\|_2} \le \frac{n\gamma_{n+1}}{1 - n\gamma_{n+1}} \approx n^2 u$$
  - *Verdict:* **Unconditionally backward stable** (both factorization and full solve, eq. 3.13)! It only fails to finish if $A$ is so ill-conditioned that rounding makes a diagonal pivot $\le 0$ (like `hilb(14)`, Ex. 3.12; contrast `pascal(20)`, Ex. 3.13, where $\kappa$ is huge yet Cholesky succeeds with zero backward error).
- **LU with Partial Pivoting (Thm 3.19, Def 3.20, pp. 72–77; `ha4` Ex. 4.1):**
  - *Why pivot?* Without pivoting, dividing by a tiny pivot $\varepsilon$ makes entries of $L$ and $U$ blow up like $1/\varepsilon$, destroying accuracy (Ex. 3.18).
  - *How partial pivoting helps:* At each step, swap rows so the largest entry in the current column is on the diagonal. This works for **every nonsingular $A$**, produces $A = PLU$, and guarantees every entry of $L$ satisfies $|l_{ij}| \le 1$.
  - *The one catch — Growth Factor:* Entries of $U$ can still grow! We measure this by the **growth factor** $\rho_n := \frac{\max_{i,j}|u_{ij}|}{\max_{i,j}|a_{ij}|}$, which satisfies $\frac{1}{n} \le \rho_n \le 2^{n-1}$ (and Wilkinson's matrix on p. 75 actually hits $2^{n-1}$).
  - *Backward error:* $A + \Delta A = \hat P \hat L \hat U$ (and $(A+\Delta A)\hat x = b$) with $\frac{\|\Delta A\|}{\|A\|} \le p(n)\rho_n u$.
  - *Verdict:* **Formally NOT backward stable** in the worst case (because of $2^{n-1}$), but **"utterly stable in practice"** because large growth factors almost never happen on real problems.

---

## 4. Projection & Krylov Methods for Linear Systems
*Big idea: For huge sparse matrices ($n = 10^6$), LU costs $O(n^3)$ and destroys sparsity ("fill-in"). Instead, we only ever multiply $A$ by vectors ($v \mapsto Av$) to build a small $k$-dimensional search subspace and find the best approximation inside it.*
*Script: Ch. 4 (pp. 78–107) | Homework: `ha4.pdf` (Ex. 4.2–4.4)*

*(Note on Ch. 4.1 Classical Splitting Methods, pp. 78–82: Split $A = M - N$ to get $x_{k+1} = M^{-1}N x_k + M^{-1}b$. Converges for every $x_0 \iff \rho(M^{-1}N) < 1$ (Thm 4.1). Jacobi/Gauss–Seidel work for strictly diagonally dominant $A$; SOR needs $\omega \in (0,2)$ (Kahan, Thm 4.3), which is sufficient for HPD $A$ (Ostrowski, Thm 4.4). Today, splittings are mostly used as **preconditioners**.)*

### General Projection Methods *(Ch. 4.2, pp. 83–89; `ha4` Ex. 4.4)*
- **In plain words:** Start at $x_0$ (with initial residual $r_0 = b - Ax_0$). At step $k$, pick a $k$-dimensional **search space $\mathcal{S}_k$** (where we look for the correction) and a $k$-dimensional **constraints space $\mathcal{C}_k$** (which gives us $k$ equations to pin down the $k$ unknowns):
  $$x_k \in x_0 + \mathcal{S}_k \qquad \text{and} \qquad r_k = b - Ax_k \perp \mathcal{C}_k$$
  With basis matrices $S_k, C_k$, this means solving the small $k \times k$ system $(C_k^H A S_k) t_k = C_k^H r_0$ and setting $x_k = x_0 + S_k t_k$.
- **When is it well-defined? (Lemma 4.5, Thm 4.8):** Exactly when the projected matrix $C_k^H A S_k$ is nonsingular (equivalently $\mathbb{C}^n = A\mathcal{S}_k \oplus \mathcal{C}_k^\perp$). Two rock-solid sufficient cases:
  1. $A$ is **HPD** and $\mathcal{C}_k = \mathcal{S}_k$ *(gives CG)*.
  2. $A$ is **nonsingular** and $\mathcal{C}_k = A\mathcal{S}_k$ *(gives GMRES / MINRES)*.
- **When does it terminate with the exact answer $r_k = 0$? (Lemma 4.9–4.10):** Whenever $r_0 \in \mathcal{S}_k$ and $\mathcal{S}_k$ is **$A$-invariant** ($A\mathcal{S}_k = \mathcal{S}_k$).
  - That's *why* we choose **Krylov subspaces** $\mathcal{K}_k(A, r_0) := \operatorname{span}\{r_0, Ar_0, \dots, A^{k-1}r_0\}$: they automatically start with $r_0$, grow by 1 dimension each step, and become $A$-invariant at step $d$ (the **grade** of $r_0$, $d \le \deg(M_A) \le n$), guaranteeing exact termination $r_d = 0$ in exact arithmetic!

### Building an Orthonormal Basis: Arnoldi vs. Lanczos *(Ch. 4.3, pp. 90–95)*
The raw vectors $r_0, Ar_0, A^2 r_0, \dots$ all bend toward the dominant eigenvector (ill-conditioned!), so we orthogonalize them on the fly:
- **Arnoldi (Alg 6, Thm 4.12):** Orthogonalizes $Av_k$ against *all* previous $v_1, \dots, v_k$ (use Modified Gram–Schmidt, not Classical). Produces $AV_k = V_k H_k + h_{k+1,k} v_{k+1} e_k^T$ with an upper **Hessenberg** $H_k$. Cost & memory grow with $k$.
- **Lanczos (Alg 7):** When $A$ is **Hermitian**, $H_k = V_k^H A V_k$ is Hermitian Hessenberg $\implies$ **tridiagonal** $T_k$! So $Av_k$ only needs to be orthogonalized against the **last two** vectors (a **3-term recurrence** — constant work & memory per step!).

### CG vs. GMRES *(Thm 4.11, Ch. 4.4–4.5, pp. 88–107)*

**1. Conjugate Gradient (CG) — for HPD $A$**
- **Characterization (Thm 4.11(i)):** $\mathcal{S}_k = \mathcal{C}_k = \mathcal{K}_k(A, r_0)$. Residual is orthogonal to $\mathcal{K}_k$ ($r_k \perp \mathcal{K}_k$), which is equivalent to $x - x_k \perp_A \mathcal{K}_k$, and by Pythagoras equivalent to **minimizing the $A$-norm of the error**:
  $$\|x - x_k\|_A = \min_{z \in x_0 + \mathcal{K}_k(A, r_0)} \|x - z\|_A$$
- **Implementation (Alg 8, pp. 96–98):** Combines Lanczos with the tridiagonal $LDL^T$ factorization of $T_k$ to get tiny **short recurrences** updating $x_k, r_k$, and $A$-orthogonal search directions $p_k$.
- **Convergence (Thm 4.15, p. 100):** Rewriting $x - z = p(A)(x - x_0)$ with $p(0)=1$ and plugging in shifted Chebyshev polynomials gives the worst-case bound:
  $$\frac{\|x - x_k\|_A}{\|x - x_0\|_A} \le \min_{p \in \mathcal{P}_k(0)} \max_{1 \le i \le n} |p(\lambda_i)| \le 2\left(\frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1}\right)^k$$
  Fast when $\kappa_2(A)$ is small or eigenvalues are clustered — this motivates **preconditioning** $(L^{-1}AL^{-H})(L^H x) = L^{-1}b$ (p. 101).
- **In finite precision:** Loss of orthogonality means CG does **not** terminate at step $d$ (convergence is delayed). Also, while $\|x - x_k\|_A$ decreases strictly, $\|r_k\|_2$ can jump up and down, so $\|r_k\|_2$ alone can be a misleading stopping test (p. 98).

**2. GMRES — for any nonsingular $A$** *(and MINRES for Hermitian nonsingular)*
- **Characterization (Thm 4.11(ii)):** $\mathcal{S}_k = \mathcal{K}_k(A, r_0)$, $\mathcal{C}_k = A\mathcal{K}_k(A, r_0)$. Residual is orthogonal to $A\mathcal{K}_k$, which is equivalent to **minimizing the 2-norm of the residual**:
  $$\|r_k\|_2 = \min_{z \in x_0 + \mathcal{K}_k(A, r_0)} \|b - Az\|_2$$
- **Implementation (Alg 9, pp. 102–104):** Runs MGS Arnoldi ($AV_k = V_{k+1}H_{k+1,k}$), reducing the minimization to a tiny $(k+1)\times k$ Hessenberg least squares problem solved cheaply by updating a QR factorization with **one Givens rotation per step**. Work & memory grow linearly with $k$. *(MINRES uses Lanczos to get short recurrences when $A = A^H$.)*
- **Convergence (eq. 4.30, p. 104):** For diagonalizable $A = X\Lambda X^{-1}$:
  $$\frac{\|r_k\|_2}{\|r_0\|_2} \le \kappa_2(X) \min_{p \in \mathcal{P}_k(0)} \max_{1 \le i \le n} |p(\lambda_i)|$$
  Fast if eigenvectors are well-conditioned ($\kappa_2(X)$ small) and eigenvalues sit in a cluster away from $0$. **Caveats:** If $\kappa_2(X)$ is huge (Ex. 4.16), this bound is useless (use the field-of-values bound, Thm 4.17, p. 106, instead). Also, GMRES residuals can **stagnate completely** until step $n$ (p. 90).
- **In finite precision:** Even MGS Arnoldi can lose orthogonality on non-normal matrices (Grcar Ex. 4.14, Fig. 4.1). Also, the cheap **updated residual norm** from the Givens rotations can drift away from the true computed $\|b - Ax_k\|_2$ (p. 103).

---

## 5. Least Squares & Low-Rank Approximation
*Big idea: What if $A \in \mathbb{C}^{n\times m}$ is tall ($n > m$), so $Ax = b$ has no exact solution? We find the $x$ that makes $Ax$ as close as possible to $b$ in 2-norm — which geometrically means dropping a perpendicular from $b$ onto the column space $\operatorname{ran}(A)$.*
*Script: Ch. 5 (pp. 108–119)*

### Characterizing the Full-Rank Least Squares Solution *(Lemma 5.4, p. 112)*
- **In plain words:** When $A$ has full column rank $m$, the following three statements are completely equivalent:
  1. $\hat x$ minimizes $\|b - Ax\|_2$.
  2. The residual is perpendicular to the column space: $b - A\hat x \perp \operatorname{ran}(A)$.
  3. $\hat x$ solves the **normal equations** $A^H A \hat x = A^H b$ (unique solution $\hat x = A^+ b$ with $A^+ = (A^H A)^{-1}A^H$).
- *(If $A$ is **rank-deficient**, Lemma 5.6 & Thm 5.7, pp. 113–115: the normal equations still describe all least squares solutions, but they aren't unique because you can add any vector from $\ker(A)$. The SVD picks out the unique **minimum-norm** solution $\hat x = V_1 \Sigma_+^{-1} U_1^H b$.)*

### Three Ways to Compute $\hat x$ (and Why $QR$ Usually Wins)
1. **Cholesky on the Normal Equations** *(Alg 11, p. 112)*: Form $A^H A$, compute $A^H A = LL^H$, solve two triangular systems.
   - *Tradeoff:* Fastest when $n \gg m$, **but** $\kappa_2(A^H A) = \kappa_2(A)^2$! Squaring the condition number doubles the digit loss — dangerous if $A$ is even moderately ill-conditioned.
2. **$QR$ Decomposition** *(Thm 5.3, Alg 10, pp. 110–111)*: Factor $A = Q\begin{bmatrix}R \\ 0\end{bmatrix} = Q_1 R$. Because $Q$ preserves 2-norms, $\|b - Ax\|_2^2 = \|Q_1^H b - Rx\|_2^2 + \|Q_2^H b\|_2^2$, so simply solve the upper triangular system $R\hat x = Q_1^H b$.
   - *Tradeoff:* **Standard method for full-rank LS** — avoids squaring $\kappa_2(A)$ and stays numerically stable.
3. **SVD** *(Cor 5.5, Alg 12, p. 113)*: Factor $A = U_1 \Sigma_+ V_1^H$, then $\hat x = V_1 \Sigma_+^{-1} U_1^H b = \sum_{j=1}^r \frac{u_j^H b}{\sigma_j} v_j$.
   - *Tradeoff:* Most expensive, **but** handles rank-deficient / near-singular matrices cleanly and exposes which tiny $\sigma_j$ are causing sensitivity.

### Best Rank-$k$ Approximation *(Eckart–Young, Thm 5.9, pp. 118–119)*
- **In plain words:** The SVD writes $A$ as a sum of $r$ rank-1 layers $\sigma_j u_j v_j^H$, ordered from most important ($\sigma_1$) to least important ($\sigma_r$). If you chop off everything after the first $k$ layers to get $A_k := \sum_{j=1}^k \sigma_j u_j v_j^H$, you get the **best possible rank-$k$ approximation to $A$ in the 2-norm**, and the exact error is the very next singular value $\sigma_{k+1}$:
  $$\sigma_{k+1} = \|A - A_k\|_2 \le \|A - B\|_2 \qquad \text{for every rank-}k \text{ matrix } B$$
- **How the proof works:** Any rank-$k$ matrix $B$ has a nullspace $\ker(B)$ of dimension $m - k$. Meanwhile, the first $k+1$ right singular vectors $\operatorname{span}\{v_1, \dots, v_{k+1}\}$ have dimension $k+1$. Because $(m-k) + (k+1) = m+1 > m$, those two subspaces **must overlap** in some unit vector $v$. Since $Bv = 0$, we get $\|A - B\|_2 \ge \|(A-B)v\|_2 = \|Av\|_2 \ge \sigma_{k+1}$.

---

## 6. Perturbation Theory for Eigenvalue Problems
*Big idea: Now we switch to $Ax = \lambda x$. Just like Chapter 2, ask: if an approximate eigenpair $(\hat\lambda, \hat x)$ has a tiny residual $r = A\hat x - \hat\lambda \hat x$, is $\hat\lambda$ actually close to a true eigenvalue? For **normal/Hermitian** matrices, YES (and even quadratically close!). For **non-normal** matrices, NO — non-orthogonal eigenvectors ($\kappa_2(X) \gg 1$) can hide huge errors behind tiny residuals.*
*Script: Ch. 6 (pp. 120–134)*

### General Forward Error Bound & the Residual Trap *(Thm 6.3, pp. 124–126)*
- **The exact math:** Let $A = XJX^{-1}$ (Jordan form) and $(\hat\lambda, \hat x)$ have $\|\hat x\|_2 = 1$ and residual $r = A\hat x - \hat\lambda \hat x$. Then there is an eigenvalue $\lambda$ of $A$ (with Jordan block size/index $d$) such that:
  $$\frac{|\lambda - \hat\lambda|^d}{\sum_{j=0}^{d-1}|\lambda - \hat\lambda|^j} \le \kappa_2(X)\|r\|_2$$
  - If $A$ is **diagonalizable** ($d=1$): $|\lambda - \hat\lambda| \le \kappa_2(X)\|r\|_2$.
  - If $A$ is **normal** ($\kappa_2(X) = 1$, Cor 6.4): $|\lambda - \hat\lambda| \le \|r\|_2$.
- **How the proof works:** Write $\hat x = (A - \hat\lambda I)^{-1} r = X(J - \hat\lambda I)^{-1} X^{-1} r$, take 2-norms to bound $1 \le \kappa_2(X)\|(J-\hat\lambda I)^{-1}\|_2 \|r\|_2$, and bound the largest Jordan block inverse using the finite Neumann series for nilpotent $J_d(0)$ (Lemma 6.2).
- **Does a small residual imply a small forward error? NO!** If $A$ is non-normal with huge $\kappa_2(X)$, $\|r\|_2$ can approach $0$ while $\hat\lambda$ stays $O(1)$ away from every eigenvalue (Ex. 6.5: $\begin{bmatrix}1 & \varepsilon^{-1} \\ 0 & 1+\varepsilon\end{bmatrix}$; also Toeplitz $B$ vs. $B^T$, Ex. 6.6).

### Rayleigh Quotient Bounds for Hermitian & Normal Matrices *(Thm 6.7–6.8, pp. 127–131)*
- **In plain words:** Given an approximate eigenvector $\hat x$ ($\|\hat x\|_2 = 1$), the best matching eigenvalue guess is its **Rayleigh quotient** $\hat\lambda = R_A(\hat x) := \hat x^H A \hat x$ (makes the residual orthogonal to $\hat x$: $\hat x \perp r$).
- Let $\lambda$ be the eigenvalue closest to $\hat\lambda$, and $\delta$ be the gap from $\hat\lambda$ to the *rest* of the spectrum:
  - **Hermitian $A$ — Eigenvalue error (Thm 6.7):** $|\lambda - \hat\lambda| \le \frac{\|r\|_2^2}{\delta}$ *(**quadratic** in $\|r\|_2$!)*
  - **Normal $A$, simple $\lambda$ — Eigenvector error (Thm 6.8):** $\sin\theta(\hat x, x) \le \frac{\|r\|_2}{\delta}$ *(**linear** in $\|r\|_2$!)*
- **Takeaway:** For Hermitian matrices, once the residual is small (say $10^{-6}$), the eigenvalue is already accurate to roughly the **square** of that ($10^{-12}$), while the eigenvector is accurate to $10^{-6}$!

### Where the "Rule of Thumb" Shows Up Here
1. **Individual simple eigenvalue sensitivity (eq. 6.1, p. 122):** Under $A + t\Delta A$, $|\lambda'(0)| \le \|\Delta A\|_2 \kappa_2(\lambda)$, where $\kappa_2(\lambda) := \frac{\|x\|_2\|y\|_2}{|y^H x|} = \frac{1}{\cos\theta(x, y)} \le \kappa_2(X)$ ($x, y$ = right and left eigenvectors). *Plain words: if left and right eigenvectors are nearly perpendicular, that eigenvalue is super sensitive!*
2. **Backward error (Thm 6.9, p. 131):** The smallest perturbation making $(\hat\lambda, \hat x)$ an *exact* eigenpair of $A + \Delta A$ has norm **literally equal to $\|r\|_2$**, attained by $E = -r\hat x^H$. Plugging $\|E\|_2 = \|r\|_2$ into Thm 6.3 gives $|\lambda - \hat\lambda| \le \kappa_2(X)\|E\|_2$ — our rule of thumb again!
3. **Global perturbation (Bauer–Fike, Thm 6.10, p. 132):** Every eigenvalue of $A + \Delta A$ lies within $\kappa_2(X)\|\Delta A\|_2$ of some eigenvalue of diagonalizable $A$ (for normal $A$, just $\|\Delta A\|_2$).

---

## 7. Power Iterations & the QR Algorithm
*Big idea: By the Abel–Ruffini theorem, there is no finite algebraic formula for polynomial roots of degree $> 4$, so **every** eigenvalue solver must be iterative. The simplest idea is to multiply by $A$ over and over — and scaling that idea up to all $n$ columns at once gives the famous QR algorithm!*
*Script: Ch. 7 (pp. 135–149)*

### Single-Eigenpair Iterations *(Ch. 7.1–7.2, pp. 135–141)*
1. **Power Method** *(Alg 13, Thm 7.1)*: Repeatedly multiply $q^{(k)} = Aq^{(k-1)} / \|Aq^{(k-1)}\|_2$ and estimate $\lambda^{(k)} = R_A(q^{(k)})$.
   - *How it converges:* If there is a unique largest eigenvalue $|\lambda_1| > |\lambda_2| \ge \dots$, all other components shrink like $|\lambda_j/\lambda_1|^k$. Converges **linearly** at rate $|\lambda_2/\lambda_1|^k$ for the eigenvector (and $|\lambda_2/\lambda_1|^{2k}$ for the eigenvalue if $A$ is Hermitian — quadratic bonus again!). Fails if two distinct eigenvalues tie for largest modulus (e.g. $\operatorname{diag}(1, -1)$, Ex. 7.2).
2. **Shifted Inverse Iteration** *(Alg 14, p. 140)*: Apply the power method to $(A - \sigma I)^{-1}$ by solving $(A - \sigma I)\hat q^{(k)} = q^{(k-1)}$ each step (factor $A - \sigma I$ **once** upfront!).
   - *How it converges:* The largest eigenvalue of $(A - \sigma I)^{-1}$ corresponds to the eigenvalue of $A$ **closest to $\sigma$**, so you can target *any* eigenvalue you want (linear convergence, super fast if $\sigma$ is close).
3. **Rayleigh Quotient Iteration — RQI** *(Alg 15, Thm 7.4, pp. 140–141)*: Why keep $\sigma$ fixed? At every step, update the shift to the current Rayleigh quotient $\rho_{k-1} = R_A(q^{(k-1)})$!
   - *How it converges:* For symmetric $A$, the residual norm decreases monotonically ($\|r_k\|_2 \le \|r_{k-1}\|_2$, Thm 7.4), and convergence is locally **cubic** (triples the number of accurate digits every step!).

### The QR Algorithm *(Ch. 7.3, Alg 16–17, Thm 7.5, pp. 142–148)*
- **In plain words:** Instead of iterating on 1 vector (power method), iterate on an $n \times n$ orthonormal frame (orthogonal iteration, Alg 16). Writing that purely in terms of similarity transforms gives the **QR algorithm**: start with $A^{(0)} = A$, and repeat:
  $$Q^{(k)} R^{(k)} = A^{(k-1)} \text{ (QR factor)}, \qquad A^{(k)} = R^{(k)} Q^{(k)}$$
  Every $A^{(k)}$ is **unitarily similar** to $A$ (same eigenvalues!).
- **Convergence (Thm 7.5, pp. 144–146):** For diagonalizable $A$ with distinct eigenvalue magnitudes $|\lambda_1| > |\lambda_2| > \dots > |\lambda_n| > 0$, $A^{(k)}$ converges to an upper triangular **Schur form** with all eigenvalues on the diagonal. Subdiagonal entry $(i, j)$ shrinks like $|\lambda_i / \lambda_j|^k$, so well-separated eigenvalues converge fastest (Ex. 7.7). Real matrices with complex conjugate pairs stagnate into $2 \times 2$ blocks (Ex. 7.6).

### Making QR Practical: Hessenberg QR & Shifted QR *(p. 143 + exercises)*
Running plain QR on a dense matrix costs $O(n^3)$ **per iteration** — way too slow! Two upgrades fix this:
1. **Hessenberg QR:** First reduce $A$ upfront to **upper Hessenberg** form $H$ (zeros below the first subdiagonal) via unitary similarity ($O(n^3)$ once). A QR step on an upper Hessenberg matrix only needs $n-1$ **Givens rotations** ($O(n^2)$ flops), and $RQ$ **stays upper Hessenberg**! That cuts every iteration from **$O(n^3)$ down to $O(n^2)$** (and $O(n)$ if $A$ is Hermitian tridiagonal!).
2. **Shifted QR:** Factor $A^{(k-1)} - \sigma_k I = Q^{(k)}R^{(k)}$ and set $A^{(k)} = R^{(k)}Q^{(k)} + \sigma_k I$ (using e.g. the Rayleigh shift $a^{(k-1)}_{nn}$ or Wilkinson shift). Still unitarily similar, still preserves Hessenberg form, **breaks stagnation**, accelerates convergence from linear to **quadratic/cubic**, and lets you **deflate** (split off) eigenvalues as soon as a subdiagonal entry drops to zero!

---

## 8. Galerkin Projection Methods for Eigenvalues
*Big idea: For huge sparse matrices, we can't even store a dense Hessenberg matrix. Instead, we reuse the **exact same Lanczos and Arnoldi algorithms** from Chapter 4 to project $Ax = \lambda x$ onto the small Krylov subspace $\mathcal{K}_k(A, v_1)$ and solve a tiny $k \times k$ eigenvalue problem!*
*Script: Ch. 8 (pp. 150–169)*

### General Galerkin Framework & Ritz Value = Rayleigh Quotient *(Ch. 8.1, pp. 150–152)*
- **In plain words:** Look for an approximate eigenpair $(\lambda_k, x_k)$ with $x_k \in \mathcal{S}_k \setminus \{0\}$ such that its residual is perpendicular to the search space:
  $$Ax_k - \lambda_k x_k \perp \mathcal{S}_k$$
  We call $(\lambda_k, x_k)$ a **Ritz pair** (Ritz value + Ritz vector). Using an orthonormal basis $S_k$ of $\mathcal{S}_k$ (so $x_k = S_k t_k$), this reduces to the small $k \times k$ eigenvalue problem $(S_k^H A S_k) t_k = \lambda_k t_k$. If $\mathcal{S}_k$ is $A$-invariant, every Ritz pair is an **exact** eigenpair (Lemma 8.2).
- **Why every Ritz value is a Rayleigh quotient (eq. 8.4, p. 152):** Multiply $S_k^H A S_k t_k = \lambda_k t_k$ on the left by $t_k^H$ and use $S_k^H S_k = I_k$:
  $$(S_k t_k)^H A (S_k t_k) = \lambda_k (S_k t_k)^H (S_k t_k) \implies \lambda_k = \frac{x_k^H A x_k}{x_k^H x_k} = R_A(x_k)$$
  *(Huge bonus: all the Rayleigh-quotient error bounds from Ch. 6 apply automatically!)*

### Lanczos Method — for Hermitian $A$ *(Ch. 8.2–8.3, Alg 19, pp. 154–163)*
- **Derivation:** Plug $\mathcal{S}_k = \mathcal{K}_k(A, v_1)$ into the Galerkin framework and build $V_k$ via the **Lanczos algorithm** ($AV_k = V_k T_k + \beta_k v_{k+1} e_k^T$). The projected matrix $T_k = V_k^H A V_k$ is a real symmetric **tridiagonal** Jacobi matrix with positive off-diagonals $\beta_j > 0$.
- **How to find the eigenvalues of $T_k$ (Cauchy Interlacing & Sturm Sequences, Thm 8.5–8.6, pp. 155–157):**
  - The characteristic polynomials $p_j(\mu) = \det(T_j - \mu I_j)$ satisfy a simple 3-term recurrence: $p_j(\mu) = (\gamma_j - \mu)p_{j-1}(\mu) - \beta_{j-1}^2 p_{j-2}(\mu)$.
  - **Cauchy Interlacing (Thm 8.5):** The $j$ distinct real roots of $p_j$ strictly separate (interlace) the $j+1$ roots of $p_{j+1}$.
  - **Sturm Sequence Property (Thm 8.6):** Pick any test number $\tilde\mu \in \mathbb{R}$ and evaluate $1, p_1(\tilde\mu), \dots, p_k(\tilde\mu)$ (cheaply in $O(k)$!). The number of **sign agreements** between consecutive terms equals the exact number of eigenvalues of $T_k$ **strictly larger than $\tilde\mu$**. That lets you zero in on any specific eigenvalues by simple **bisection**!
- **Convergence:**
  - *Cheap stopping check (Cor 8.8–8.9):* Residual norm $\|r_j^{(k)}\|_2 = \beta_k |e_k^T z_j^{(k)}|$ — you can check convergence **without** forming Ritz vectors or storing $V_k$!
  - *Why it beats the power method (Thm 8.11, p. 161):* The largest Ritz value approaches $\lambda_1$ from below with error bounded by $\min_{p \in \mathcal{P}_{k-1}(\lambda_1)} \max_{j \ge 2} |p(\lambda_j)|^2$ (evaluated with Chebyshev polynomials). It converges **much faster** than the power method, especially to **outer/well-separated** eigenvalues, and slower to **interior** eigenvalues (Ex. 8.10).
- **In finite precision:** As soon as Ritz values start converging, Lanczos vectors $V_k$ lose orthogonality, causing **duplicate ("ghost") copies** of already-converged eigenvalues unless you reorthogonalize.

### Arnoldi Method — for General Non-Hermitian $A$ *(Ch. 8.4, Alg 20, pp. 163–169)*
- **Derivation & Implementation:** Plug $\mathcal{S}_k = \mathcal{K}_k(A, v_1)$ into Galerkin and run **MGS Arnoldi** ($AV_k = V_k H_k + h_{k+1,k} v_{k+1} e_k^T$). Now $H_k$ is **upper Hessenberg** (not tridiagonal), so we solve $H_k z = \lambda z$ using the **Hessenberg QR algorithm** ($O(k^2)$ per QR step). Because Arnoldi needs full recurrences, work and memory grow linearly with $k$ (just like GMRES vs. CG).
- **Convergence:**
  - *A posteriori (Cor 8.12):* $|\lambda - \hat\lambda_j^{(k)}| \le \kappa_2(X) h_{k+1,k} |e_k^T z_j^{(k)}|$ — informative when $\kappa_2(X)$ is modest, useless if $A$ is strongly non-normal.
  - *Optimality (Thm 8.13):* The monic characteristic polynomial $q_k$ of $H_k$ minimizes $\|p(A)v_1\|_2$ over all monic degree-$k$ polynomials.
  - *Behavior (Ex. 8.14):* For near-normal matrices (`randn`), Ritz values quickly hug the **outer boundary** of the spectrum. For highly non-normal matrices (`grcar`, $\kappa_2(X) \approx 5\times 10^{34}$), Ritz values can sit far away from the actual eigenvalues!
- **In finite precision:** Even MGS Arnoldi can lose orthogonality completely on non-normal matrices (Ex. 4.14 Grcar), so practical codes use reorthogonalization and **restarting** to cap memory.

---

## 7 Classic Oral-Exam Follow-Up Traps (Quick Self-Check)
1. **Can every nonsingular matrix be written $A = LU$?** No — only if all leading principal submatrices are nonsingular. With row pivoting ($A = PLU$), *every* nonsingular matrix works.
2. **Does a tiny residual $\|r\|$ guarantee a tiny forward error?** No — only when the problem is well-conditioned (small $\kappa(A)$ for $Ax = b$; small $\kappa_2(X)$ for $Ax = \lambda x$).
3. **Is LU with partial pivoting backward stable?** Formally no (worst-case growth factor $\rho_n = 2^{n-1}$), but utterly stable in practice. Cholesky *is* unconditionally backward stable.
4. **Why prefer QR over Cholesky + normal equations for least squares?** Normal equations square the condition number: $\kappa_2(A^H A) = \kappa_2(A)^2$.
5. **Does a smaller $\kappa_2(A)$ guarantee faster CG convergence?** No — the Chebyshev bound is *worst-case*; actual speed depends on the full eigenvalue distribution (e.g., clusters).
6. **Why does Lanczos beat the power method?** Power method uses one fixed polynomial $(z/\lambda_1)^k$; Lanczos automatically picks the *best* polynomial of degree $k-1$ normalized at $\lambda_1$.
7. **Why are all eigenvalue algorithms iterative?** Abel–Ruffini: eigenvalues are roots of the characteristic polynomial, and degree $> 4$ polynomials have no general closed-form algebraic solution.
