# Numerical Linear Algebra — Oral Exam Simulation

> **How to use this file:** This simulates a realistic oral exam with Dr. Jan Zur covering **all 8 topic blocks** from `remarks_nla_exams.pdf`. A real 30-minute exam will typically pick **4–5 of these rounds** (~6 minutes each), starting with a broad question and then probing your assumptions, proof ideas, and numerical intuition.
>
> Try covering the **Student** replies and answering out loud first, then compare! Cross-references match [NLA_Oral_Exam_Guide.md](file:///C:/Users/Gustavo/Desktop/coding/nla/NLA_Oral_Exam_Guide.md) and `NLA_version_050926.pdf`.

---

## Round 1: Matrix Decompositions
*Covers: LU/LDU, $LDL^H$, Cholesky, QR, Schur, Spectral, SVD + existence proof sketches (Ch. 1)*

**Examiner:** Welcome! Let's start with Chapter 1: matrix decompositions. We saw quite a few of them in the course. Could you give me a quick overview of the decompositions we covered, and then let's pick two or three to look at more closely?

**Student:** Sure. I like to think of them in two groups. First, the **triangular elimination** ones: $LDU$ (or $LU$), $LDL^H$ for Hermitian matrices, and Cholesky $LL^H$ for Hermitian positive definite matrices. Second, the **unitary** ones: $QR$ for tall-or-square matrices, the Schur decomposition $A = URU^H$ for any square complex matrix, the Spectral decomposition $A = UDU^H$ for normal matrices, and finally the SVD $A = U\Sigma V^H$, which works for any rectangular matrix.

**Examiner:** Good overview. Let's look at $LDU$ and Cholesky first. What is the exact theorem for $LDU$ — does every nonsingular matrix have one?

**Student:** Careful — no, not every nonsingular matrix. The theorem says a square matrix $A \in \mathbb{C}^{n\times n}$ has a factorization $A = LDU$ — with $L$ unit lower triangular, $D$ nonsingular diagonal, and $U$ unit upper triangular — **if and only if** every leading principal submatrix $A(1:k, 1:k)$ is nonsingular for $k = 1, \dots, n$. And when that holds, $L, D, U$ are unique. For example, $\begin{bmatrix}0 & 1 \\ 1 & 1\end{bmatrix}$ is nonsingular, but its $(1,1)$ entry is $0$, so it has no $LU$ without swapping rows.

**Examiner:** Right. How did we prove existence of $LDU$, and how do we get Cholesky from it?

**Student:** For $LDU$, we use induction on $n$.
> *[writes on board]*
> $$A = \begin{bmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{bmatrix} = \begin{bmatrix} I_{n-1} & 0 \\ A_{21}A_{11}^{-1} & 1 \end{bmatrix} \begin{bmatrix} A_{11} & 0 \\ 0 & s \end{bmatrix} \begin{bmatrix} I_{n-1} & A_{11}^{-1}A_{12} \\ 0 & 1 \end{bmatrix}$$

Here $s = A_{22} - A_{21}A_{11}^{-1}A_{12}$ is the Schur complement. Taking determinants gives $\det(A) = \det(A_{11}) \cdot s \neq 0$, so $s \neq 0$. Then we just apply the induction hypothesis to the $(n-1)\times(n-1)$ block $A_{11}$ and multiply the triangular factors together.

To get **Cholesky** when $A$ is HPD: first, every leading principal submatrix of an HPD matrix is also HPD, hence nonsingular, so $A = LDU$ exists and is unique. Since $A = A^H = U^H D^H L^H$, uniqueness gives $U = L^H$ and $D = D^H$ (that's the $LDL^H$ corollary). Finally, $D = L^{-1}AL^{-H}$ is congruent to $A$, so $D$ is HPD too, meaning all $d_{ii} > 0$. Then we absorb $D^{1/2}$ into $L$ to get $A = (LD^{1/2})(LD^{1/2})^H$ with positive diagonal entries.

**Examiner:** Clean. Now switch to the unitary side: state the Schur decomposition and sketch how we get the Spectral theorem and SVD from it.

**Student:** **Schur** says that for *every* $A \in \mathbb{C}^{n\times n}$, there exists a unitary $U$ and an upper triangular $R$ such that $A = URU^H$, with the eigenvalues on the diagonal of $R$. We prove it by induction on $n$: pick one eigenvalue $\lambda$ with unit eigenvector $x$, extend $x$ to a unitary matrix $X = [x, Y]$, then $X^H A X$ has $\lambda$ in the top-left and zeros below it, and we apply induction to the $(n-1)\times(n-1)$ block $Y^H A Y$.

For the **Spectral theorem**: if $A$ is normal ($A^H A = AA^H$), then its Schur factor $R$ is also normal ($R^H R = RR^H$). Comparing the diagonal entries of $R^H R$ and $RR^H$ forces every strictly upper triangular entry of $R$ to be zero, so $R$ is diagonal. If $A$ is Hermitian, the diagonal entries must be real; if unitary, they have modulus $1$.

For the **SVD** of any $A \in \mathbb{C}^{n\times m}$ of rank $r$: the matrix $A^H A$ is Hermitian positive semidefinite of rank $r$, so by the Spectral theorem we can unitarily diagonalize it as $V^H (A^H A) V = \operatorname{diag}(\Sigma_+^2, 0)$ with $\Sigma_+ = \operatorname{diag}(\sigma_1, \dots, \sigma_r)$, $\sigma_1 \ge \dots \ge \sigma_r > 0$. Splitting $V = [V_1, V_2]$, the zero block gives $AV_2 = 0$. Then we define $U_1 := AV_1\Sigma_+^{-1}$ — it's easy to check $U_1^H U_1 = I_r$ — extend it to a unitary $U = [U_1, U_2]$, and $U^H A V$ becomes $\operatorname{diag}(\Sigma_+, 0)$.

**Examiner:** And very briefly, how does the existence proof of $QR$ work?

**Student:** Also induction on the number of columns $m$. Take the first column $a$ of $A$, build a unitary $Q_1$ whose first column is $a/\|a\|_2$ (using Gram–Schmidt on a completed basis), so $Q_1^H A$ zeroes out everything below the $(1,1)$ entry. Then apply induction to the remaining $(n-1)\times(m-1)$ submatrix.

> **Examiner's Tip:** Notice how the student never forgot the **assumptions** (*leading principal minors nonsingular* for $LDU$, *HPD* for Cholesky, *normal* for Spectral) and immediately named the **proof engine** (Schur complement, congruence, $A^H A$).

---

## Round 2: Perturbation Theory & Stability
*Covers: Condition number, rule of thumb, Rigal & Gaches + proof sketch, forward vs. backward stability (Ch. 2)*

**Examiner:** Let's move to perturbation theory. How do we define the condition number of a general problem $f : \mathcal{X} \to \mathcal{Y}$, and what does it tell us intuitively?

**Student:** Intuitively, the relative condition number measures how sensitive the problem $f$ is to tiny relative perturbations in its input $x$ — it's the worst-case amplification factor from relative input error to relative output error.
> *[writes on board]*
> $$\kappa_f(x) := \lim_{\delta \to 0} \sup_{\|\Delta x\|_{\mathcal{X}} \le \delta} \frac{\|f(x+\Delta x) - f(x)\|_{\mathcal{Y}}}{\|f(x)\|_{\mathcal{Y}}} \cdot \frac{\|x\|_{\mathcal{X}}}{\|\Delta x\|_{\mathcal{X}}}$$

Assuming $f(x) \neq 0$. If $f$ is Fréchet differentiable at $x$, this simplifies to $\kappa_f(x) = \|f'(x)\|_* \frac{\|x\|_{\mathcal{X}}}{\|f(x)\|_{\mathcal{Y}}}$. For a nonsingular matrix $A$, taking the worst case over all $x$ for $Ax$ or $A^{-1}x$ gives $\kappa(A) = \|A\|\|A^{-1}\|$.

**Examiner:** How does this connect to forward error and backward error — our "rule of thumb"?

**Student:** If $\hat y$ is our computed approximation of $y = f(x)$, the **forward error** is $\|\hat y - y\|/\|y\|$, which we usually can't compute because we don't know $y$. Instead, we ask for the **backward error**: the smallest perturbation $\Delta x$ such that $\hat y = f(x + \Delta x)$. By definition of $\kappa_f(x)$, for small perturbations we get the rule of thumb:
$$\text{relative forward error} \;\lesssim\; \text{condition number} \times \text{relative backward error}$$
For $Ax = b$ with residual $r = b - A\hat x$, $\hat x$ solves $A\hat x = b - r$, so $\Delta b = -r$ is a backward error in $b$, giving $\|\hat x - x\|/\|x\| \le \kappa(A) \|r\|/\|b\|$. In double precision (~16 digits), if $\kappa(A) \approx 10^k$, we expect to lose up to $k$ digits — even if the residual is tiny!

**Examiner:** What if we allow perturbations in *both* $A$ and $b$? Can you state the theorem of Rigal and Gaches and sketch its proof?

**Student:** Yes! Let $\|\cdot\|$ be any vector norm on $\mathbb{C}^n$ with its induced matrix norm, let $\hat x \neq 0$ with $r = b - A\hat x$, and let $E \in \mathbb{C}^{n\times n}, f \in \mathbb{C}^n$ be given weights. We define the normwise backward error:
> *[writes on board]*
> $$\eta_{E,f}(\hat x) := \min\left\{\varepsilon \ge 0 : \exists \Delta A, \Delta b \text{ with } (A+\Delta A)\hat x = b + \Delta b,\; \|\Delta A\| \le \varepsilon\|E\|,\; \|\Delta b\| \le \varepsilon\|f\|\right\}$$

The theorem states that:
$$\eta_{E,f}(\hat x) = \frac{\|r\|}{\|E\|\|\hat x\| + \|f\|}$$
and the minimum is attained by $\Delta A_{\min} = \frac{\|E\|\|\hat x\|}{\|E\|\|\hat x\|+\|f\|} r y^H$ and $\Delta b_{\min} = -\frac{\|f\|}{\|E\|\|\hat x\|+\|f\|} r$, where $y$ is a **dual vector** of $\hat x$, meaning $1 = y^H \hat x = \|\hat x\|\|y\|^D$.

**Examiner:** Nice. How do you prove both directions?

**Student:** Two short steps:
1. **Lower bound:** From $(A+\Delta A)\hat x = b + \Delta b$, we get $r = \Delta A \hat x - \Delta b$. Taking norms and using consistency gives $\|r\| \le \|\Delta A\|\|\hat x\| + \|\Delta b\| \le \varepsilon(\|E\|\|\hat x\| + \|f\|)$, so $\varepsilon \ge \frac{\|r\|}{\|E\|\|\hat x\|+\|f\|}$.
2. **Attainment:** Plug $\Delta A_{\min}$ and $\Delta b_{\min}$ into $(A + \Delta A_{\min})\hat x$. Because $y^H \hat x = 1$, it simplifies directly to $b + \Delta b_{\min}$. Finally, $\|\Delta b_{\min}\| = \varepsilon_{\min}\|f\|$ is immediate, and for the rank-1 matrix $\Delta A_{\min}$ its induced norm is $\frac{\|E\|\|\hat x\|}{\|E\|\|\hat x\|+\|f\|}\|r\| \max_{z\neq 0}\frac{|y^H z|}{\|z\|} = \varepsilon_{\min}\|E\|$, using $\|y\|^D = 1/\|\hat x\|$.

**Examiner:** Last question here: what do normwise backward stability and forward stability mean, and how are they related?

**Student:** Setting $E = A$ and $f = b$ gives the normwise relative backward error $\eta_{A,b}(\hat x) = \frac{\|r\|}{\|A\|\|\hat x\|+\|b\|}$. An algorithm is **normwise backward stable** if it produces $\hat x$ with $\eta_{A,b}(\hat x) = O(u)$ (unit roundoff) — meaning $\hat x$ is the exact solution of a slightly perturbed system. It's **normwise forward stable** if $\|\hat x - x\|/\|x\| = O(\kappa(A) u)$.

They're related by Theorem 2.27: **backward stability implies forward stability** (as long as $u\kappa(A) < 1$), because $(A+\Delta A)\hat x = b+\Delta b$ with relative perturbations $\le \varepsilon$ gives $\frac{\|\hat x - x\|}{\|x\|} \le \frac{2\varepsilon\kappa(A)}{1-\varepsilon\kappa(A)}$. The converse doesn't hold in general.

---

## Round 3: Direct Methods & Floating-Point Arithmetic
*Covers: Standard model, $\epsilon_M, u$, cancellation, flop counts, Cholesky & LU+PP backward error bounds (Ch. 3)*

**Examiner:** Now let's talk about floating-point arithmetic and direct solvers. What is the standard model of floating-point arithmetic, and how do machine epsilon and unit roundoff differ?

**Student:** In a floating-point system $F(\beta, t, e_{\min}, e_{\max})$ with base $\beta$ and $t$ digits, the **machine epsilon** is $\epsilon_M = \beta^{1-t}$ — the distance between $1$ and the next larger floating-point number (around $2.22 \times 10^{-16}$ in IEEE double). The **unit roundoff** is $u = \frac{1}{2}\epsilon_M$ — the maximum relative rounding error when rounding a real number to the nearest float (assuming no underflow or overflow).

In the **standard model**, we assume that for any two floats $y_1, y_2$ and any operation $\circledast \in \{+, -, *, \div\}$ (and $\sqrt{\cdot}$),
$$fl(y_1 \circledast y_2) = (y_1 \circledast y_2)(1 + \delta), \qquad |\delta| \le u.$$

**Examiner:** And what is cancellation? Give me a quick example.

**Student:** Cancellation happens when you subtract two nearly equal numbers that already contain small rounding errors. The matching leading digits cancel out, leaving mostly the rounding noise — so the *relative* error blows up. For example, evaluating $\sqrt{x+1} - 1$ for $x \approx 0$ suffers from cancellation; we avoid it by rewriting it as $\frac{x}{\sqrt{x+1} + 1}$.

**Examiner:** Let's check computational costs. Give me the leading flop counts for: matrix-vector product, triangular solve, matrix-matrix product, Cholesky, LU, QR, and inverting $A$.

**Student:** For $n \times n$ matrices:
- Forward or backward substitution: **$n^2$** flops.
- Matrix-vector product $Av$: **$2n^2$** flops.
- Cholesky: **$\frac{1}{3}n^3$** flops (exploiting symmetry).
- LU: **$\frac{2}{3}n^3$** flops (twice Cholesky).
- QR: **$\frac{4}{3}n^3$** via Householder (or $2n^3$ via Modified Gram–Schmidt).
- Matrix-matrix product $AB$: **$2n^3$** flops.
- Matrix inversion $A^{-1}$ via LU: **$2n^3$** flops ($\frac{2}{3}n^3$ for LU, $\frac{1}{3}n^3$ for $U^{-1}$, and $n^3$ to solve $XL = U^{-1}$).

**Examiner:** Good. Now compare the backward error bounds of **Cholesky** and **Gaussian elimination with partial pivoting**. Are both backward stable?

**Student:** For **Cholesky** on an SPD matrix $A$ (assuming it runs to completion and $nu < 1$), the computed factor $\hat L$ satisfies $A + \Delta A = \hat L \hat L^T$ with entrywise $|\Delta A| \le \gamma_{n+1}|\hat L||\hat L^T|$, where $\gamma_k = \frac{ku}{1-ku}$. The key magic of SPD matrices is that the entries of $\hat L$ can't grow uncontrollably — we can bound $\||\hat L||\hat L^T|\|_2$ in terms of $n\|A\|_2$, which gives:
$$\frac{\|\Delta A\|_2}{\|A\|_2} \le \frac{n\gamma_{n+1}}{1 - n\gamma_{n+1}} \approx n^2 u.$$
Combined with backward-stable triangular solves, Cholesky is **unconditionally normwise backward stable**.

For **LU with partial pivoting**, swapping rows ensures $|l_{ij}| \le 1$, so $L$ is completely under control. However, the entries of $U$ can still grow! We measure that with the **growth factor** $\rho_n = \frac{\max_{i,j}|u_{ij}|}{\max_{i,j}|a_{ij}|}$, and the backward error bound becomes:
$$\frac{\|\Delta A\|}{\|A\|} \le p(n) \rho_n u.$$
In the worst case, $\rho_n$ can be as large as $2^{n-1}$ (attained by Wilkinson's matrix!). So strictly speaking, LU with partial pivoting is **not** backward stable in theory — **but** it is "utterly stable in practice" because matrices with large growth factors almost never appear in real applications.

> **Examiner's Tip:** Saying *"strictly speaking NO, because $\rho_n \le 2^{n-1}$, but utterly stable in practice"* is the exact phrasing Dr. Zur / Prof. Liesen look for!

---

## Round 4: Projection & Krylov Methods for $Ax = b$
*Covers: General projection method, well-definedness & termination, CG & GMRES characterization, convergence & finite precision (Ch. 4)*

**Examiner:** When $A$ is huge and sparse, direct methods suffer from fill-in and $O(n^3)$ cost. So we turn to projection methods. How is a general projection method for $Ax = b$ characterized?

**Student:** Starting from an initial guess $x_0$ with residual $r_0 = b - Ax_0$, at step $k$ we choose two $k$-dimensional subspaces: a **search space $\mathcal{S}_k$** and a **constraints space $\mathcal{C}_k$**. We require:
> *[writes on board]*
> $$x_k \in x_0 + \mathcal{S}_k \qquad \text{and} \qquad r_k = b - Ax_k \perp \mathcal{C}_k$$

If $S_k, C_k \in \mathbb{C}^{n\times k}$ are bases for these spaces, this means $x_k = x_0 + S_k t_k$ where $t_k$ solves the $k \times k$ projected system $(C_k^H A S_k) t_k = C_k^H r_0$.

**Examiner:** When is step $k$ well-defined, and when does the method terminate with the exact solution?

**Student:** It's **well-defined** if and only if $C_k^H A S_k$ is nonsingular (equivalently $\mathbb{C}^n = A\mathcal{S}_k \oplus \mathcal{C}_k^\perp$). We have two very clean sufficient conditions (Theorem 4.8):
1. $A$ is **HPD** and $\mathcal{C}_k = \mathcal{S}_k$.
2. $A$ is **nonsingular** and $\mathcal{C}_k = A\mathcal{S}_k$.

For **termination**: if it's well-defined at step $k$, $r_0 \in \mathcal{S}_k$, and $\mathcal{S}_k$ is **$A$-invariant** ($A\mathcal{S}_k = \mathcal{S}_k$), then $r_0 \in A\mathcal{S}_k$, so the projection leaves $r_0$ unchanged and $r_k = (I - P_k)r_0 = 0$. That's why we pick **Krylov subspaces** $\mathcal{K}_k(A, r_0) = \operatorname{span}\{r_0, Ar_0, \dots, A^{k-1}r_0\}$: they start with $r_0$ and automatically become $A$-invariant at step $d$ (the grade of $r_0$), guaranteeing exact termination at step $d$ (for nonsingular $A$).

**Examiner:** Now characterize **CG** and **GMRES** in this framework, and compare their convergence and finite-precision behavior.

**Student:** Both use $\mathcal{S}_k = \mathcal{K}_k(A, r_0)$, and differ in their constraints space:
- **CG** assumes $A$ is **HPD** and takes $\mathcal{C}_k = \mathcal{K}_k(A, r_0)$. The orthogonality $r_k \perp \mathcal{K}_k$ is equivalent to $x - x_k \perp_A \mathcal{K}_k$, which by Pythagoras means CG **minimizes the $A$-norm of the error**: $\|x - x_k\|_A = \min_{z \in x_0 + \mathcal{K}_k} \|x - z\|_A$. Because $A$ is Hermitian, Lanczos gives a 3-term recurrence, so CG only needs constant work and memory per step!
- **GMRES** only assumes $A$ is **nonsingular** and takes $\mathcal{C}_k = A\mathcal{K}_k(A, r_0)$. Here $r_k \perp A\mathcal{K}_k$ is equivalent to **minimizing the 2-norm of the residual**: $\|r_k\|_2 = \min_{z \in x_0 + \mathcal{K}_k} \|b - Az\|_2$. It's implemented via Modified Gram–Schmidt Arnoldi plus Givens QR on $H_{k+1,k}$, so work and storage grow linearly with $k$.

**Examiner:** What can we say about convergence, and what goes wrong in finite precision?

**Student:** For **CG**, rewriting the error as $p(A)(x - x_0)$ with $p(0)=1$ and bounding via Chebyshev polynomials on $[\lambda_n, \lambda_1]$ gives:
$$\frac{\|x - x_k\|_A}{\|x - x_0\|_A} \le \min_{p \in \mathcal{P}_k(0)} \max_i |p(\lambda_i)| \le 2\left(\frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1}\right)^k.$$
This is a *worst-case* bound — fast when $\kappa$ is small or eigenvalues are clustered (motivating HPD preconditioning). In **finite precision**, loss of orthogonality destroys finite termination at step $d$ and delays convergence; also $\|r_k\|_2$ doesn't necessarily decrease monotonically even though $\|x - x_k\|_A$ does, so $\|r_k\|_2$ can be a misleading stopping test.

For **GMRES**, if $A = X\Lambda X^{-1}$ is diagonalizable, we get $\frac{\|r_k\|_2}{\|r_0\|_2} \le \kappa_2(X) \min_{p \in \mathcal{P}_k(0)} \max_i |p(\lambda_i)|$. If $\kappa_2(X)$ is huge (non-normal $A$), that bound is useless, and GMRES can even stagnate completely for $n-1$ steps. In **finite precision**, even MGS Arnoldi can lose orthogonality on non-normal matrices (like the Grcar matrix), and the cheap updated residual norm from the Givens rotations can drift away from the true computed residual $\|b - Ax_k\|_2$.

---

## Round 5: Least Squares & Low-Rank Approximation
*Covers: Normal equations characterization, QR vs. Cholesky vs. SVD, best rank-$k$ approximation (Ch. 5)*

**Examiner:** Let's look at overdetermined systems: $A \in \mathbb{C}^{n\times m}$ with $n \ge m$ and full column rank $m$, and we want to minimize $\|b - Ax\|_2$. How do we characterize the solution?

**Student:** Geometrically, $A\hat x$ has to be the orthogonal projection of $b$ onto $\operatorname{ran}(A)$. So $\hat x$ solves the least squares problem **if and only if** the residual is orthogonal to the column space: $b - A\hat x \perp \operatorname{ran}(A)$. Writing that out as $A^H(b - A\hat x) = 0$ gives the **normal equations**:
$$A^H A \hat x = A^H b.$$
Because $A$ has full rank $m$, $A^H A$ is HPD, so the solution $\hat x = (A^H A)^{-1} A^H b = A^+ b$ is unique.

**Examiner:** We have three ways to compute $\hat x$: Cholesky, QR, and SVD. How do they work, and which would you choose in practice?

**Student:**
1. **Cholesky:** Form $A^H A$, factor $A^H A = LL^H$, and solve two triangular systems. It's the fastest when $n \gg m$, **but** it squares the condition number: $\kappa_2(A^H A) = \kappa_2(A)^2$! So if $A$ is even moderately ill-conditioned, you lose twice as many digits.
2. **QR:** Compute $A = Q\begin{bmatrix}R \\ 0\end{bmatrix} = Q_1 R$. Because $Q$ is unitary, $\|b - Ax\|_2^2 = \|Q_1^H b - Rx\|_2^2 + \|Q_2^H b\|_2^2$, so we just solve the upper triangular system $R\hat x = Q_1^H b$. This avoids forming $A^H A$ and is the **standard numerically stable choice** for full-rank problems.
3. **SVD:** Compute $A = U_1 \Sigma_+ V_1^H$, then $\hat x = V_1 \Sigma_+^{-1} U_1^H b = \sum_{j=1}^r \frac{u_j^H b}{\sigma_j} v_j$. It's the most expensive, **but** it also works when $A$ is rank-deficient (giving the unique **minimum-norm** least squares solution) and directly reveals small singular values.

**Examiner:** Speaking of the SVD, how do we characterize the best rank-$k$ approximation to a matrix $A$?

**Student:** That's the Eckart–Young theorem (Theorem 5.9). If $A = \sum_{j=1}^r \sigma_j u_j v_j^H$ with $\sigma_1 \ge \dots \ge \sigma_r > 0$, then for $k < r$, truncating the SVD to $A_k := \sum_{j=1}^k \sigma_j u_j v_j^H$ achieves the minimum 2-norm error over all rank-$k$ matrices $B$:
$$\sigma_{k+1} = \|A - A_k\|_2 \le \|A - B\|_2.$$

**Examiner:** Can you sketch why no other rank-$k$ matrix $B$ can beat $\sigma_{k+1}$?

**Student:** Sure — it's a neat dimension-counting argument! Since $\operatorname{rank}(B) = k$, its nullspace $\ker(B)$ has dimension $m - k$. Meanwhile, $\operatorname{span}\{v_1, \dots, v_{k+1}\}$ has dimension $k+1$. Because $(m-k) + (k+1) = m+1 > m$, those two subspaces must intersect in some unit vector $v = \sum_{j=1}^{k+1} \alpha_j v_j$ ($\sum |\alpha_j|^2 = 1$) with $Bv = 0$. Then:
$$\|A - B\|_2 \ge \|(A-B)v\|_2 = \|Av\|_2 = \left(\sum_{j=1}^{k+1} |\alpha_j|^2 \sigma_j^2\right)^{1/2} \ge \sigma_{k+1}.$$

---

## Round 6: Perturbation Theory for Eigenvalue Problems
*Covers: General forward error bound, small residual trap, Rayleigh quotient bounds, rule of thumb (Ch. 6)*

**Examiner:** Let's switch to eigenvalue problems $Ax = \lambda x$. Suppose $(\hat\lambda, \hat x)$ is an approximate eigenpair with $\|\hat x\|_2 = 1$ and residual $r = A\hat x - \hat\lambda \hat x$. Can you state a general forward error bound on $\hat\lambda$?

**Student:** Yes — if $A = XJX^{-1}$ is the Jordan form, then Theorem 6.3 says there exists an eigenvalue $\lambda$ of $A$ with Jordan index $d$ such that:
> *[writes on board]*
> $$\frac{|\lambda - \hat\lambda|^d}{\sum_{j=0}^{d-1}|\lambda - \hat\lambda|^j} \le \kappa_2(X)\|r\|_2$$

In particular, if $A$ is **diagonalizable** ($d=1$), there is an eigenvalue $\lambda$ with $|\lambda - \hat\lambda| \le \kappa_2(X)\|r\|_2$; and if $A$ is **normal** ($\kappa_2(X) = 1$), simply $|\lambda - \hat\lambda| \le \|r\|_2$.

**Examiner:** So if my residual $\|r\|_2$ is $10^{-14}$, is $\hat\lambda$ guaranteed to be close to an eigenvalue?

**Student:** **No!** Only if $\kappa_2(X)$ is small. For a highly non-normal matrix, $\kappa_2(X)$ can be huge, so $\|r\|_2$ can go to zero while $\hat\lambda$ stays $O(1)$ away from every eigenvalue — like the $2\times 2$ example $\begin{bmatrix}1 & \varepsilon^{-1} \\ 0 & 1+\varepsilon\end{bmatrix}$ where $\|r\|_2 \approx \varepsilon \to 0$ yet $|\hat\lambda - \lambda| = 1-\varepsilon$.

**Examiner:** Now suppose $A$ is Hermitian (or normal) and we choose $\hat\lambda = R_A(\hat x) = \hat x^H A \hat x$, the Rayleigh quotient. Can we do better than $|\lambda - \hat\lambda| \le \|r\|_2$?

**Student:** Much better! Let $\lambda$ be the closest eigenvalue to $\hat\lambda$ and $\delta$ be the distance from $\hat\lambda$ to the *rest* of the spectrum.
- For **Hermitian $A$** (Theorem 6.7): $|\lambda - \hat\lambda| \le \frac{\|r\|_2^2}{\delta}$ — it's **quadratic** in $\|r\|_2$!
- For **normal $A$** and a simple $\lambda$ with unit eigenvector $x$ (Theorem 6.8): $\sin\theta(\hat x, x) \le \frac{\|r\|_2}{\delta}$ — **linear** in $\|r\|_2$.

So for Hermitian matrices, once the residual is small, the eigenvalue accuracy is roughly the **square** of the eigenvector accuracy!

**Examiner:** Do we see the "rule of thumb" (forward error $\lesssim$ condition number $\times$ backward error) here as well?

**Student:** Yes, directly! First, for a simple eigenvalue $\lambda$ with right eigenvector $x$ and left eigenvector $y$, differentiating $(A+t\Delta A)x(t) = \lambda(t)x(t)$ gives $|\lambda'(0)| \le \|\Delta A\|_2 \kappa_2(\lambda)$, where $\kappa_2(\lambda) = \frac{\|x\|_2\|y\|_2}{|y^H x|} = \frac{1}{\cos\theta(x,y)} \le \kappa_2(X)$. Second, Theorem 6.9 shows that the minimum-norm backward perturbation making $(\hat\lambda, \hat x)$ an *exact* eigenpair of $A + E$ has norm $\|E\|_2 = \|r\|_2$ (attained by $E = -r\hat x^H$). Plugging $\|E\|_2 = \|r\|_2$ into our diagonalizable bound gives $|\lambda - \hat\lambda| \le \kappa_2(X)\|E\|_2$ — exact same rule of thumb! (And globally, Bauer–Fike gives $\operatorname{sv}(A, A+\Delta A) \le \kappa_2(X)\|\Delta A\|_2$.)

---

## Round 7: Power Iterations & the QR Algorithm
*Covers: Power, shifted inverse, RQI, QR algorithm, Hessenberg & shifted QR (Ch. 7)*

**Examiner:** Why are all eigenvalue algorithms iterative, and how do the power method, shifted inverse iteration, and Rayleigh quotient iteration relate to each other?

**Student:** Because eigenvalues are roots of the characteristic polynomial, and by the **Abel–Ruffini theorem**, there is no finite algebraic formula for polynomials of degree $> 4$ — so we *have* to iterate.

The three single-vector iterations build directly on each other:
1. **Power method:** Repeatedly multiply and normalize, $q^{(k)} = Aq^{(k-1)}/\|Aq^{(k-1)}\|_2$, and take $\lambda^{(k)} = R_A(q^{(k)})$. If there is a unique dominant eigenvalue $|\lambda_1| > |\lambda_2| \ge \dots$ (and our starting vector isn't orthogonal to it), it converges **linearly** at rate $|\lambda_2/\lambda_1|^k$ for the eigenvector (and $|\lambda_2/\lambda_1|^{2k}$ for the eigenvalue if $A$ is Hermitian). It fails if two distinct eigenvalues tie for largest modulus.
2. **Shifted inverse iteration:** Apply the power method to $(A - \sigma I)^{-1}$ by solving $(A - \sigma I)\hat q^{(k)} = q^{(k-1)}$ (you compute the LU/Cholesky of $A-\sigma I$ *once* upfront). It converges linearly to the eigenvalue **closest to $\sigma$**.
3. **Rayleigh quotient iteration (RQI):** Update the shift dynamically at every step to $\rho_{k-1} = R_A(q^{(k-1)})$. For symmetric $A$, the residual norm decreases monotonically (Theorem 7.4), and convergence is locally **cubic**!

**Examiner:** Now tell me about the **QR algorithm**: how does it work, and when does it converge?

**Student:** Starting from $A^{(0)} = (Q^{(0)})^H A Q^{(0)}$ (e.g. $Q^{(0)} = I_n$), each step computes a QR factorization $Q^{(k)}R^{(k)} = A^{(k-1)}$ and multiplies in reverse order: $A^{(k)} = R^{(k)}Q^{(k)}$. Since $A^{(k)} = (Q^{(k)})^H A^{(k-1)} Q^{(k)}$, all iterates are **unitarily similar** to $A$, and it's mathematically equivalent to orthogonal iteration on all $n$ columns.

Theorem 7.5 says that if $A$ is diagonalizable with strictly separated eigenvalue magnitudes $|\lambda_1| > |\lambda_2| > \dots > |\lambda_n| > 0$ (and $X^{-1}$ has an LU), then $A^{(k)}$ converges to an upper triangular **Schur form** with $\lambda_1, \dots, \lambda_n$ on the diagonal. The speed depends on the ratios $|\lambda_i/\lambda_j|$ ($i > j$). If eigenvalues have equal modulus — like a real matrix with a complex conjugate pair $\pm i$ — plain QR can stagnate (or leave $2\times 2$ blocks).

**Examiner:** Plain QR costs $O(n^3)$ per step. How do **Hessenberg QR** and **shifted QR** make it practical?

**Student:** Two big upgrades:
- **Hessenberg QR:** First reduce $A$ upfront to **upper Hessenberg** form $H$ by unitary similarity ($O(n^3)$ once). A QR factorization of an upper Hessenberg matrix only needs $n-1$ Givens rotations ($O(n^2)$ flops), and crucially, $R^{(k)}Q^{(k)}$ **preserves upper Hessenberg form**! So every iteration drops from $O(n^3)$ to **$O(n^2)$** (and $O(n)$ for symmetric tridiagonal).
- **Shifted QR:** Factor $A^{(k-1)} - \sigma_k I = Q^{(k)}R^{(k)}$ and set $A^{(k)} = R^{(k)}Q^{(k)} + \sigma_k I$ (e.g., Rayleigh shift $a^{(k-1)}_{nn}$ or Wilkinson shift). This still preserves unitary similarity and Hessenberg form, **breaks stagnation**, boosts convergence from linear to **quadratic/cubic**, and allows **deflation** once subdiagonal entries become negligible.

---

## Round 8: Galerkin Projection Methods for Eigenvalues
*Covers: Galerkin framework, Ritz = Rayleigh quotient, Lanczos + Sturm, Arnoldi + Hessenberg QR (Ch. 8)*

**Examiner:** For our final topic: Galerkin projection methods for $Ax = \lambda x$. How are they characterized, and can you prove that every Ritz value is a Rayleigh quotient?

**Student:** Given a $k$-dimensional search space $\mathcal{S}_k$, we seek a **Ritz pair** $(\lambda_k, x_k) \in \mathbb{C} \times (\mathcal{S}_k \setminus \{0\})$ whose residual is orthogonal to $\mathcal{S}_k$:
> *[writes on board]*
> $$Ax_k - \lambda_k x_k \perp \mathcal{S}_k$$

With an orthonormal basis $S_k \in \mathbb{C}^{n\times k}$ and $x_k = S_k t_k$, this becomes the $k \times k$ eigenvalue problem $S_k^H A S_k t_k = \lambda_k t_k$.

To prove $\lambda_k$ is a Rayleigh quotient, I just multiply $S_k^H A S_k t_k = \lambda_k t_k$ on the left by $t_k^H$ and use $S_k^H S_k = I_k$:
$$t_k^H S_k^H A S_k t_k = \lambda_k t_k^H S_k^H S_k t_k \implies \lambda_k = \frac{x_k^H A x_k}{x_k^H x_k} = R_A(x_k).$$
That's great because it means all our Rayleigh-quotient error bounds from Chapter 6 apply automatically to Ritz pairs!

**Examiner:** Now tell me about the **Lanczos method** — how it's derived, how we implement the small eigenvalue problem using Cauchy interlacing and Sturm sequences, and how it behaves in convergence and finite precision.

**Student:** For **Hermitian $A$**, we take $\mathcal{S}_k = \mathcal{K}_k(A, v_1)$ and build the orthonormal basis $V_k$ via the **Lanczos algorithm**: $AV_k = V_k T_k + \beta_k v_{k+1} e_k^T$, where $T_k = V_k^H A V_k$ is a real symmetric tridiagonal matrix with $\beta_j > 0$. The eigenpairs $(\hat\lambda_j^{(k)}, z_j^{(k)})$ of $T_k$ give the Ritz pairs $(\hat\lambda_j^{(k)}, V_k z_j^{(k)})$.

To compute specific eigenvalues of $T_k$ efficiently: the characteristic polynomials $p_j(\mu) = \det(T_j - \mu I_j)$ satisfy a 3-term recurrence $p_j(\mu) = (\gamma_j - \mu)p_{j-1}(\mu) - \beta_{j-1}^2 p_{j-2}(\mu)$. By **Cauchy interlacing** (Theorem 8.5), the $j$ distinct real roots of $p_j$ strictly interlace the $j+1$ roots of $p_{j+1}$. From that we get the **Sturm sequence property** (Theorem 8.6): for any $\tilde\mu \in \mathbb{R}$, the number of sign agreements in $1, p_1(\tilde\mu), \dots, p_k(\tilde\mu)$ equals the number of eigenvalues of $T_k$ strictly larger than $\tilde\mu$! So we can find any desired eigenvalues of $T_k$ cheaply by **bisection**.

For **convergence**: we get a cheap a posteriori residual $\|r_j^{(k)}\|_2 = \beta_k |e_k^T z_j^{(k)}|$ (no $V_k$ storage needed if we only want eigenvalues!), and Theorem 8.11 bounds $\lambda_1 - \hat\lambda_1^{(k)}$ via Chebyshev polynomials normalized at $\lambda_1$, showing Lanczos converges **much faster than the power method** — especially to **extreme, well-separated** eigenvalues, and slower to interior ones. In **finite precision**, loss of orthogonality in $V_k$ (right when Ritz values start converging) creates duplicate "ghost" copies of converged eigenvalues unless we reorthogonalize.

**Examiner:** And finally, what changes when $A$ is **non-Hermitian** — the **Arnoldi method**?

**Student:** Same Galerkin setup on $\mathcal{K}_k(A, v_1)$, but we use the **MGS Arnoldi algorithm**: $AV_k = V_k H_k + h_{k+1,k} v_{k+1} e_k^T$. Now $H_k$ is unreduced **upper Hessenberg** instead of tridiagonal, so we compute its eigenvalues using the **Hessenberg QR algorithm** ($O(k^2)$ per QR step), and both work and storage grow linearly with $k$ due to full recurrences.

For **convergence**: the monic characteristic polynomial $q_k$ of $H_k$ minimizes $\|p(A)v_1\|_2$ over all monic degree-$k$ polynomials (Theorem 8.13). For near-normal matrices ($\kappa_2(X)$ small), Ritz values quickly approximate the **outer** eigenvalues and the residual bound $|\lambda - \hat\lambda_j^{(k)}| \le \kappa_2(X) h_{k+1,k}|e_k^T z_j^{(k)}|$ is informative. For **highly non-normal** matrices (like the Grcar matrix), $\kappa_2(X)$ is huge and Ritz values can lie far from the actual spectrum! In **finite precision**, even MGS Arnoldi can lose orthogonality on such matrices, so in practice we use reorthogonalization and **restarting** to keep storage bounded.

**Examiner:** That was very clear and well-structured — thank you, we're done!
