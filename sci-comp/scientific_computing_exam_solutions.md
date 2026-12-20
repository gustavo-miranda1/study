# Scientific Computing – Test Exam: Solutions & Study Guide

Complete worked solutions for the **TU Berlin / ZIB Scientific Computing Test Exam** (74 points, 90 minutes), paired with commentary on **how to approach each problem type**, **common pitfalls**, and **what to remember** for your one-sided A4 cheat sheet.

---

## Task 1: Number representation [8 points]

### a) Byte `0xC5` [3 P]

Memory only stores bits (`0`s and `1`s) — the **same** 8 bits mean different numbers depending on whether you interpret them as **unsigned** or **signed**.

1. **Binary:** Each hex digit (`0`–`9`, `A`–`F`) is **4 bits**:
   * `C` $= 12 = 8 + 4 =$ `1100`
   * `5` $= 5 = 4 + 1 =$ `0101`
   $$\texttt{0xC5} = \texttt{1100\,0101}_2$$

2. **Unsigned 8-bit integer** (range `0` to `255`): Add the positive power-of-2 weights where the bit is `1`:

   | Bit | `1` | `1` | `0` | `0` | `0` | `1` | `0` | `1` |
   |---|---|---|---|---|---|---|---|---|
   | **Weight** | $128$ | $64$ | $32$ | $16$ | $8$ | $4$ | $2$ | $1$ |

   $$128 + 64 + 4 + 1 = \mathbf{197}$$

3. **Signed 8-bit integer in two's complement** (range `-128` to `+127`): Everything is identical to unsigned **except the leftmost bit has a negative weight** ($-128$ instead of $+128$):

   | Bit | `1` | `1` | `0` | `0` | `0` | `1` | `0` | `1` |
   |---|---|---|---|---|---|---|---|---|
   | **Weight** | **$-128$** | $64$ | $32$ | $16$ | $8$ | $4$ | $2$ | $1$ |

   $$-128 + 64 + 4 + 1 = -128 + 69 = \mathbf{-59}$$

> [!TIP]
> **Two equivalent shortcuts for two's complement (when the leftmost bit is `1`, i.e., negative):**
> 1. **Subtract $256$ from the unsigned value** (changing $+128$ to $-128$ is a difference of $-256$): $197 - 256 = -59$.
> 2. **Flip all bits and add `1`:** `1100 0101` $\to$ `0011 1010` $+ 1 =$ `0011 1011` $= 59 \implies -59$.
>
> *(If the leftmost bit is `0`, the unsigned and signed values are **identical**.)*

---

### b) Why `0.1 + 0.2 == 0.3` is `false` [2 P]

* **Why:** IEEE 754 floating-point numbers represent values in **base 2** ($m \cdot 2^e$). Decimal fractions like `0.1`, `0.2`, and `0.3` have infinite repeating binary expansions (e.g., $0.1_{10} = 0.0\overline{0011}_2$), so they must be rounded to the nearest representable 64-bit float. These tiny rounding errors accumulate such that `fl(0.1) + fl(0.2)` ($\approx 0.30000000000000004$) differs slightly from `fl(0.3)`.
* **How to compare instead:** Check whether the difference is within a small tolerance $\varepsilon > 0$ (absolute and/or relative):
  $$|a - b| \le \varepsilon \quad \text{or} \quad |a - b| \le \varepsilon_{\text{rel}} \cdot \max(|a|, |b|) + \varepsilon_{\text{abs}}$$

> [!IMPORTANT]
> **Exam checklist:** This question almost always has two parts worth 1 point each: (1) *why* (base-2 representation + rounding error) and (2) *how to fix* (tolerance $\varepsilon$, never `==`). Make sure you explicitly answer both.

---

### c) Grid size $65\,536 \times 65\,536$ in a signed 32-bit integer [3 P]

* **Largest signed 32-bit integer:** **$2^{31} - 1$** ($= 2\,147\,483\,647$).
  * *Why?* Just like 8-bit signed has leftmost weight $-2^7$, 32-bit signed has leftmost weight $-2^{31}$ and 31 positive bits ($2^{30}, \dots, 2, 1$). The largest positive value is `0` followed by 31 ones:
    $$2^{30} + 2^{29} + \dots + 2 + 1 = \mathbf{2^{31} - 1}$$
    *(In binary, $k$ ones in a row is always $2^k - 1$, just like `999` $= 10^3 - 1$ in decimal.)*

* **What goes wrong:** The product is
  $$65\,536 \times 65\,536 = 2^{16} \cdot 2^{16} = \mathbf{2^{32}} > 2^{31} - 1$$
  which does not fit in 32 bits — this is an **integer overflow**. In binary, $2^{32}$ needs **33 bits**: a `1` followed by 32 zeros:
  $$\underbrace{\texttt{1}}_{\text{33rd bit}} \underbrace{\texttt{00000000\,00000000\,00000000\,00000000}}_{\text{32 bits}}$$

* **Wrap-around value (two's complement):** **`0`**.
  * *Why?* Like a 4-digit car odometer going from `9999` to `10000` and dropping the leading `1` to wrap back to `0000`, a 32-bit integer drops the 33rd bit (`1`) and keeps only the lowest 32 bits — all zeros (`0`).
  * Mathematically, keeping the lowest 32 bits is the **remainder** when dividing by $2^{32}$ (written $\bmod 2^{32}$):
    $$2^{32} \bmod 2^{32} = \mathbf{0}$$
  * In two's complement, the $2^{32}$ values form a circle ($0 \to \dots \to 2^{31}-1 \to -2^{31} \to \dots \to -1 \to 0$), so going $2^{32}$ steps lands back on `0`.

* **Fix:** Use a **64-bit integer** (e.g. `int64_t` / `long long` / `uint64_t`, signed max $2^{63} - 1$) and cast at least one operand to 64-bit *before* multiplying: `(int64_t)65536 * 65536`.

> [!WARNING]
> **Common pitfall:** Switching to an *unsigned* 32-bit integer does **not** fix this! Its maximum is $2^{32} - 1$ (32 ones), which is still 1 too small for $2^{32}$ and still overflows to `0`. Also make sure to cast *before* multiplying so the intermediate product isn't still computed in 32 bits.

---

## Task 2: Complexity of code [10 points]

In Big-$\mathcal{O}$ analysis, your goal is to **count how many times the `...` line runs** as a function of $n$ (and $m$), then drop constant multipliers and smaller terms. Plugging in a small concrete number like $n = 4$ or $n = 6$ makes every pattern easy to see.

### a) `for i = 0 to n-1:` / `for j = 1 to i*i:` $\to \mathcal{O}(n^3)$

Try $n = 4$ and count how many times the inner loop runs for each `i`:
* `i = 0`: `j = 1 to 0` $\to 0$ times
* `i = 1`: `j = 1 to 1` $\to 1$ time ($= 1^2$)
* `i = 2`: `j = 1 to 4` $\to 4$ times ($= 2^2$)
* `i = 3`: `j = 1 to 9` $\to 9$ times ($= 3^2$)

For general $n$, add up the squares:
$$0^2 + 1^2 + 2^2 + \dots + (n-1)^2 = \frac{(n-1)n(2n-1)}{6} \approx \frac{1}{3}n^3 = \mathbf{\mathcal{O}(n^3)}$$
* **Intuition:** Outer loop runs $n$ times, inner loop runs up to $\sim n^2$ times $\implies n \cdot n^2 = n^3$.
* **General rule:** $\sum_{i=1}^n i^p = \mathcal{O}(n^{p+1})$.

---

### b) `i = 1; while i < n: i = 3 * i` $\to \mathcal{O}(\log n)$

Watch what values `i` takes after each step:
* Start ($0$ steps): `i = 1` $= 3^0$
* After $1$ step: `i = 3` $= 3^1$
* After $2$ steps: `i = 9` $= 3^2$
* After $k$ steps: `i` $= 3^k$

The loop stops when $3^k \ge n$, i.e. $k = \lceil \log_3 n \rceil$. In Big-$\mathcal{O}$, log bases only differ by a constant factor ($\log_3 n = \frac{\log_2 n}{\log_2 3}$), so we write **$\mathcal{O}(\log n)$**.
* **Intuition:** Whenever a loop variable is **multiplied or divided by a constant** each step (`i *= 3`, `i /= 2`), it runs $\mathcal{O}(\log n)$ times.

---

### c) `for i = 1 to n: j = i; while j <= n: j = j + i` $\to \mathcal{O}(n \log n)$

Don't jump to $\mathcal{O}(n^2)$ just because there are two nested loops up to $n$! Try $n = 6$ to see how fast the inner loop shrinks:
* `i = 1`: `j` visits `1, 2, 3, 4, 5, 6` $\to 6$ times ($= 6/1$)
* `i = 2`: `j` visits `2, 4, 6` $\to 3$ times ($= 6/2$)
* `i = 3`: `j` visits `3, 6` $\to 2$ times ($= 6/3$)
* `i = 4`: `j` visits `4` $\to 1$ time ($\lfloor 6/4 \rfloor$)
* `i = 5`: `j` visits `5` $\to 1$ time ($\lfloor 6/5 \rfloor$)
* `i = 6`: `j` visits `6` $\to 1$ time ($\lfloor 6/6 \rfloor$)

Because `j` jumps by `i` each step, the inner loop runs $\lfloor n/i \rfloor$ times. Summing over all `i`:
$$\frac{n}{1} + \frac{n}{2} + \frac{n}{3} + \dots + \frac{n}{n} = n \left(1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}\right) = n H_n = \mathbf{\mathcal{O}(n \log n)}$$
*(The sum in parentheses is the **Harmonic series** $H_n$, which grows like $\ln n$, just like $\int_1^n \frac{1}{x}\,dx = \ln n$.)*

---

### d) Searching $m$ queries in an unsorted array of size $n$

* **(i) Linear search $\to \mathcal{O}(m \cdot n)$:**
  Because `v` is unsorted, checking if one query `x` is in `v` requires scanning up to all $n$ elements ($\mathcal{O}(n)$). Doing this for all $m$ queries in `q` takes $m \times n = \mathbf{\mathcal{O}(m \cdot n)}$.
* **(ii) Hash set $\to \mathcal{O}(n + m)$ (expected):**
  A hash set uses a hash function to jump directly to an element's slot in $\mathcal{O}(1)$ average time (no scanning), so the two sequential steps **add** instead of multiplying:
  1. Build the hash set `s` by inserting all $n$ elements of `v`: $n \times \mathcal{O}(1) = \mathcal{O}(n)$.
  2. Look up all $m$ queries in `s`: $m \times \mathcal{O}(1) = \mathcal{O}(m)$.
  Total: **$\mathcal{O}(n + m)$**. *(Keep both $n$ and $m$ since we don't know which is larger.)*

---

### e) `g(n): if n <= 1: return 1; return g(n-1) + g(n-1)` $\to \mathcal{O}(2^n)$

Even though both terms say `g(n-1)`, the computer does **not** reuse the first result — it evaluates `g(n-1)` **twice** from scratch. Draw the call tree for `g(4)`:
* Level 0: `g(4)` $\to 1$ call
* Level 1: `g(3)`, `g(3)` $\to 2$ calls
* Level 2: `g(2)`, `g(2)`, `g(2)`, `g(2)` $\to 4$ calls
* Level 3: `g(1)` $\times 8 \to 8$ calls

Every time $n$ increases by $1$, the number of calls **doubles**:
$$1 + 2 + 4 + \dots + 2^{n-1} = 2^n - 1 = \mathbf{\mathcal{O}(2^n)}$$
*(By contrast, if you wrote `val = g(n-1); return val + val`, it would only make 1 recursive call per level and drop to $\mathcal{O}(n)$.)*

> [!TIP]
> **5 patterns to recognize on sight:**
> 1. $\sum i^p \implies \mathcal{O}(n^{p+1})$.
> 2. Loop variable multiplied/divided by a constant (`i *= 3`, `i /= 2`) $\implies \mathcal{O}(\log n)$.
> 3. Inner loop steps by outer variable `i` (`j += i`) $\implies$ Harmonic series $\mathcal{O}(n \log n)$ (do **not** jump to $\mathcal{O}(n^2)$!).
> 4. Sequential preprocessing + queries $\implies$ **add** both variables ($\mathcal{O}(n + m)$), don't drop either.
> 5. Two recursive calls of size $n - 1$ without saving the result $\implies \mathcal{O}(2^n)$.

---

## Task 3: Graphs and data structures [7 points]

### a) 7 vertices, every vertex of degree 3? [2 P]

**No.** By the **Handshaking Lemma**, in any undirected graph:
$$\sum_{v \in V} \deg(v) = 2|E|$$
which is always even. Seven vertices of degree 3 would give a degree sum of $7 \cdot 3 = 21$ (odd), which is impossible.

> [!TIP]
> **What to remember:** Whenever a question asks *"Does a graph with these degrees exist?"*, check the **Handshaking Lemma** first (sum of degrees must be even, i.e., an even number of odd-degree vertices).

---

### b) Trees and spanning trees [2 P]

* **Tree:** A connected, acyclic (cycle-free) undirected graph.
  * Think of it as a "bare-minimum road network": every vertex is reachable from every other vertex, with zero loops.
* **Number of edges in a tree with $n$ vertices:** **$n - 1$**.
  * Remove 1 edge $\implies$ disconnects; add 1 edge $\implies$ creates a cycle. *(Example: 4 cities need $4 - 1 = 3$ roads, e.g. `A–B–C–D` or a star.)*
* **What is a *spanning* tree?** Given a connected graph $G$ with extra edges/cycles, a spanning tree keeps **all $n$ vertices** (*"spanning"* = reaches every vertex) and drops redundant edges until what remains is a **tree** (still connected, no cycles).
* **Edges to remove from a connected graph with $n$ vertices and $m$ edges:**
  $$m - (n - 1) = \mathbf{m - n + 1}$$
  * *Mini-example:* A square with a diagonal has $n = 4$ vertices and $m = 5$ edges. Any spanning tree on 4 vertices must have $4 - 1 = 3$ edges, so you remove $5 - 3 = 2$ edges.

> [!TIP]
> **Connection to Tasks 3c & 4a:** Both the **BFS tree** (Task 3c: $n=6, m=7 \implies$ keeps $5$ edges, drops $2$) and the **Minimum Spanning Tree** (Task 4a: $n=6, m=9 \implies$ keeps $5$ edges, drops $4$) are spanning trees!

---

### c) Breadth-First Search from vertex `1` [3 P]

**How BFS uses a queue (waiting line):**
A **queue** works like a supermarket line (**First In, First Out**): **enqueue** joins the *back* of the line, and **pop (dequeue)** serves the vertex at the *front*.
When the vertex at the front gets its turn:
1. Check its neighbours in **increasing order**.
2. For each **unvisited** neighbour: mark it **visited** immediately, add it to the **back** of the line, and add that edge to the **BFS tree**.
3. For each **already visited** neighbour: **skip it** (do not add that edge to the tree).

**Adjacency lists** (undirected, sorted): `1: [2, 3]`, `2: [1, 4]`, `3: [1, 4, 6]`, `4: [2, 3, 5]`, `5: [4, 6]`, `6: [3, 5]`.

Start at `1`: mark `1` visited $\implies$ **Line:** `[1]`

| Step | Front of line (Pop) | Neighbours (sorted) | What happens? | Line (Queue) after |
|---|---|---|---|---|
| 1 | **`1`** | `2`, `3` | Both unvisited $\to$ discover **`2`** & **`3`**, add `1–2`, `1–3` | `[2, 3]` |
| 2 | **`2`** | `1`, `4` | `1` visited; discover **`4`**, add `2–4` | `[3, 4]` |
| 3 | **`3`** | `1`, `4`, `6` | `1` & `4` visited (skip `3–4`!); discover **`6`**, add `3–6` | `[4, 6]` |
| 4 | **`4`** | `2`, `3`, `5` | `2` & `3` visited; discover **`5`**, add `4–5` | `[6, 5]` |
| 5 | **`6`** | `3`, `5` | `3` & `5` visited (skip `6–5`!) | `[5]` |
| 6 | **`5`** | `4`, `6` | `4` & `6` visited | `[]` (done!) |

* **Visit order:** `1, 2, 3, 4, 6, 5` *(note: `6` comes before `5` because `3` is ahead of `4` in the line)*
* **BFS tree edges:** `{1, 2}, {1, 3}, {2, 4}, {3, 6}, {4, 5}` *(drops `{3, 4}` and `{5, 6}`)*
* **Depth:** **3** (longest path from root `1` is `1 → 2 → 4 → 5`).

```text
  Original graph (7 edges)          BFS tree from 1 (5 edges, depth 3)

          1                                 1          <- level 0
         / \                               / \
        2   3                             2   3        <- level 1
        | / |                             |   |
        4   6                             4   6        <- level 2
         \ /                              |
          5                               5            <- level 3
```

> [!WARNING]
> **Common pitfalls in BFS:**
> * **Undirected graphs:** Remember to add each edge in *both* directions when building adjacency lists (even though the file format says `tail head weight`).
> * **Mark vertices as visited when enqueuing**, not when dequeuing! That's why `4` becomes a child of `2`, not `3`.
> * **Depth vs. number of levels:** Root is at depth $0$, so depth = number of edges on the longest root-to-leaf path ($= 3$, not $4$).

---

## Task 4: Minimum spanning trees and shortest paths [11 points]

### a) Kruskal's algorithm [5 P]

Sort all edges by non-decreasing weight:
`{B,C}(1), {A,C}(2), {D,E}(2), {E,F}(3), {A,B}(4), {B,D}(5), {D,F}(6), {C,D}(8), {C,E}(10)`.

| Step | Edge | Weight | Decision | Reason |
|---|---|---|---|---|
| 1 | `{B, C}` | 1 | **Taken** | Connects `{B}` and `{C}` (no cycle) |
| 2 | `{A, C}` | 2 | **Taken** | Connects `{A}` and `{B, C}` (no cycle) |
| 3 | `{D, E}` | 2 | **Taken** | Connects `{D}` and `{E}` (no cycle) |
| 4 | `{E, F}` | 3 | **Taken** | Connects `{D, E}` and `{F}` (no cycle) |
| 5 | `{A, B}` | 4 | **Rejected** | Both in `{A, B, C}` — would form cycle `A–B–C–A` |
| 6 | `{B, D}` | 5 | **Taken** | Connects `{A, B, C}` and `{D, E, F}` (no cycle) |

Stop here: we have $n - 1 = 5$ edges. Total MST weight: $1 + 2 + 2 + 3 + 5 = \mathbf{13}$.

```mermaid
graph LR
    A((A)) ---|2| C((C))
    B((B)) ---|1| C
    B ---|5| D((D))
    D ---|2| E((E))
    E ---|3| F((F))
```

> [!TIP]
> **How to approach Kruskal's in an exam:**
> * Write down the sorted edge list first so you don't accidentally skip an edge.
> * Track connected components after each step — it makes justifying "taken" vs. "rejected" effortless.
> * Stop as soon as you have $n - 1$ edges (and double-check that your final count is $n - 1$).

---

### b) Counterexample for Dijkstra's algorithm with one negative arc [3 P]

#### First: How Dijkstra works normally (non-negative weights)

Dijkstra finds shortest paths from a start vertex `s` by repeating two steps until all vertices are finalized:
1. Pick the **unfinalized** vertex with the **smallest tentative distance** `d[x]` and **permanently finalize** (lock in) it.
2. **Relax** its outgoing arcs: for each arc `x → y` with weight `w`, if `d[x] + w < d[y]` (and `y` is not finalized), update `d[y] = d[x] + w`.

*Regular example:* `s → u` (weight `1`), `s → v` (weight `4`), `u → v` (weight `2`).

```mermaid
flowchart LR
    s1((s)) -->|1| u1((u))
    s1 -->|4| v1((v))
    u1 -->|2| v1
```

| Step | Finalize (min unfinalized) | Relax outgoing arcs | `d[s]` | `d[u]` | `d[v]` |
|---|---|---|---|---|---|
| Init | — | Start at `s` | `0` | `∞` | `∞` |
| 1 | **`s`** (`0`) | `s → u`: `0+1=1`; `s → v`: `0+4=4` | **0** | `1` | `4` |
| 2 | **`u`** (`1 < 4`) | `u → v`: `1+2=3 < 4` $\implies$ update `d[v] = 3` | **0** | **1** | `3` |
| 3 | **`v`** (`3`) | none | **0** | **1** | **3** |

*(Bold = finalized. Because all weights are $\ge 0$, once a vertex is finalized, no longer path through remaining vertices can ever shrink its distance.)*

---

#### Now: Why it breaks with a negative arc (Exam Solution)

```mermaid
flowchart LR
    s((s)) -->|2| u((u))
    s -->|1| v((v))
    u -->|-3| v
```

* **Trace from `s`:**
  1. Start: `d[s] = 0`, relax `s → u` (`d[u] = 2`) and `s → v` (`d[v] = 1`).
  2. Next minimum is `v` (`d[v] = 1 < 2`), so Dijkstra **permanently finalizes** `d[v] = 1`.
  3. Next is `u` (`d[u] = 2`). Relaxing `u → v` would give `2 + (-3) = -1 < 1`, **but `v` is already finalized**, so `d[v]` is never updated.
* **Wrong result:** Dijkstra outputs `d[v] = 1`, whereas the true shortest path `s → u → v` has length `-1`.
* **Which step goes wrong:** The greedy step that permanently fixes the vertex with minimum tentative distance assumes no unvisited path can later become shorter — an assumption that breaks when negative weights exist.

> [!TIP]
> **What to remember:** Keep this exact 3-node triangle (`s → v` cheap, `s → u` slightly more expensive, `u → v` negative) memorized! Compare it directly to the regular example above: with positive weights `u` gets finalized *before* `v` (so `u → v` can still improve `d[v]`); with the negative arc, `v` gets locked in *too early*.

---

### c) "A shortest path between two vertices only uses edges of an MST." [3 P]

**False.**
* **Counterexample:** A triangle `A, B, C` with weights `{A, B} = 2`, `{B, C} = 2`, `{A, C} = 3`.
  * The unique MST is `{A, B}, {B, C}` (weight 4).
  * The shortest path from `A` to `C` is the direct edge `{A, C}` (weight 3), which is **not** in the MST.
* **Why:** An MST optimizes a *global* objective (minimum total weight to connect all vertices), whereas a shortest path optimizes a *local* pairwise distance.

---

## Task 5: Certifying algorithms [4 points]

* **Answer "yes" ($G$ is bipartite):**
  * **Witness:** A 2-coloring $c : V \to \{0, 1\}$ (equivalently, a partition $V = A \cup B$).
  * **Checker:** Check that every $v \in V$ has color $0$ or $1$, and for every edge $\{u, v\} \in E$, verify $c(u) \neq c(v)$.
  * **Running time:** $\mathcal{O}(|V| + |E|)$.

* **Answer "no" ($G$ is not bipartite):**
  * **Witness:** An **odd cycle** $(v_0, v_1, \dots, v_{k-1})$ with $k \ge 3$ odd.
  * **Checker:** Verify that $k$ is odd ($k \ge 3$), that all $v_i \in V$ (and are distinct), and that $\{v_i, v_{(i+1) \bmod k}\} \in E$ for all $i = 0, \dots, k-1$.
  * **Running time:** $\mathcal{O}(|V| + |E|)$ with adjacency lists (or $\mathcal{O}(k)$ with $\mathcal{O}(1)$ edge lookup).

> [!IMPORTANT]
> **What to remember for certifying algorithms:**
> * A **good witness** must be easy to verify by a *simple* checker — usually in linear time.
> * Classic "yes / no" theorem pairs to memorize:
>   * **Bipartite:** 2-coloring vs. odd cycle.
>   * **Linear Programming optimality:** Primal feasible $x$ + dual feasible $y$ with $c^\top x = b^\top y$ (see Task 6b!).
>   * **Planarity:** Planar embedding vs. $K_5$ or $K_{3,3}$ subdivision.
>   * **DAG / Topological sort:** Topological ordering vs. directed cycle.

---

## Task 6: Linear programming [12 points]

### a) Formulation and graphical solution [5 P]

Let $x_A \ge 0$ be kg of Product $A$ and $x_B \ge 0$ be kg of Product $B$:
$$\begin{aligned}
\min \quad & 3x_A + 2x_B \\
\text{s.t.} \quad & 2x_A + x_B \ge 8 && \text{(protein)} \\
& x_A + 3x_B \ge 9 && \text{(vitamins)} \\
& x_A, x_B \ge 0
\end{aligned}$$

* **Boundary lines:**
  * Protein: $2x_A + x_B = 8$ through $(0, 8)$ and $(4, 0)$ (feasible side: above/right).
  * Vitamins: $x_A + 3x_B = 9$ through $(0, 3)$ and $(9, 0)$ (feasible side: above/right).
* **Intersection:** Solving $2x_A + x_B = 8$ and $x_A + 3x_B = 9$ gives $(x_A, x_B) = (3, 2)$.
* **Vertices of the feasible region:**
  * $(0, 8) \implies 3(0) + 2(8) = 16$ euros
  * $(3, 2) \implies 3(3) + 2(2) = \mathbf{13\text{ euros}}$
  * $(9, 0) \implies 3(9) + 2(0) = 27$ euros
* **Optimal mixture:** **$3\text{ kg}$ of Product $A$ and $2\text{ kg}$ of Product $B$** (minimum cost **$13$ euros**).

> [!TIP]
> **How to draw LP graphical solutions cleanly:**
> 1. Plot each constraint by finding its two axis intercepts (set $x_A=0$, then $x_B=0$).
> 2. Test $(0, 0)$ to know which side of the line is feasible (here $0 \not\ge 8$, so shade *away* from the origin).
> 3. Draw one objective contour line (e.g. $3x_A + 2x_B = 6$) and an arrow in the optimization direction (here $(-3, -2)$ for minimization) so the grader immediately sees you solved it graphically.

---

### b) Dual LP and optimality verification [4 P]

With dual variables $y_1 \ge 0$ (protein) and $y_2 \ge 0$ (vitamins):
$$\begin{aligned}
\max \quad & 8y_1 + 9y_2 \\
\text{s.t.} \quad & 2y_1 + y_2 \le 3 \\
& y_1 + 3y_2 \le 2 \\
& y_1, y_2 \ge 0
\end{aligned}$$

* **Compute optimal dual solution:** Since $x_A = 3 > 0$ and $x_B = 2 > 0$, complementary slackness gives equality in both dual constraints:
  $$\begin{aligned}
  2y_1 + y_2 &= 3 \\
  y_1 + 3y_2 &= 2
  \end{aligned} \implies y_1 = \frac{7}{5} = 1.4, \quad y_2 = \frac{1}{5} = 0.2$$
* **Check dual feasibility:** $y_1, y_2 \ge 0$, $2(1.4) + 0.2 = 3 \le 3$, and $1.4 + 3(0.2) = 2 \le 2$.
* **Dual objective value:** $8(1.4) + 9(0.2) = \mathbf{13}$.
* **Optimality proof:** By **Weak Duality**, $c^\top x \ge b^\top y$ for all primal feasible $x$ and dual feasible $y$. Since $(3, 2)$ is primal feasible with value $13$ and $(1.4, 0.2)$ is dual feasible with value $13$, both must be optimal.
* **Meaning of $y_1 = 1.4$:** The **shadow price** (marginal cost) of protein — requiring 1 additional unit of protein (within the basis stability range) increases the minimum cost by **$1.40$ euros**.

> [!IMPORTANT]
> **Quick recipe for taking the dual of standard $\min c^\top x \text{ s.t. } Ax \ge b, \, x \ge 0$:**
> * Swap $\min \leftrightarrow \max$, swap $c \leftrightarrow b$, transpose $A \to A^\top$, flip $\ge \leftrightarrow \le$.
> * **Weak Duality direction:** It never depends on "primal vs. dual", only on `min` vs. `max` — **any feasible $\min$ value $\ge$ any feasible $\max$ value**!
> * Always verify **all 3 things** when certifying optimality via duality: (1) primal feasibility, (2) dual feasibility, (3) equal objective values.

---

### c) Can an LP have *exactly* two optimal solutions? [3 P]

**No.** The feasible region of an LP is **convex** and the objective $c^\top x$ is linear. If $x_1 \neq x_2$ are both optimal with value $z^*$, then for every $\lambda \in [0, 1]$, the point
$$x(\lambda) = \lambda x_1 + (1 - \lambda) x_2$$
is also feasible and has objective value $c^\top x(\lambda) = \lambda z^* + (1 - \lambda) z^* = z^*$. Therefore, an LP with two distinct optimal solutions automatically has **infinitely many** optimal solutions.

---

## Task 7: Integer programming [12 points]

### a) Exam timetabling model [5 P]

**(i) Constraints [3 P]:**
$$\begin{aligned}
\sum_{t \in T} x_{ct} &= 1 && \forall c \in C && \text{(each course in exactly one slot)} \\
x_{ct} + x_{dt} &\le 1 && \forall \{c, d\} \in K, \; \forall t \in T && \text{(conflicting courses separated)} \\
x_{ct} &\in \{0, 1\} && \forall c \in C, \; \forall t \in T
\end{aligned}$$

**(ii) Minimise number of slots used [2 P]:**
Introduce binary variables $y_t \in \{0, 1\}$ for $t \in T$ ($y_t = 1$ iff slot $t$ is used):
$$\begin{aligned}
\min \quad & \sum_{t \in T} y_t \\
\text{s.t.} \quad & x_{ct} \le y_t && \forall c \in C, \; \forall t \in T \\
& y_t \in \{0, 1\} && \forall t \in T
\end{aligned}$$
*(plus all constraints from (i)).*

> [!TIP]
> **What to remember for IP modeling:**
> * **Rule of thumb for helper variables:** The solver can't read English! Whenever you introduce a new variable (like $y_t$), ask: *"What stops the solver from cheating and setting $y_t = 0$?"* — here, $x_{ct} \le y_t$ forces $y_t = 1$ whenever a course uses slot $t$ (and the $\min$ objective pushes $y_t$ to $0$ when empty).
> * Never forget the **quantifiers** ($\forall c \in C$, $\forall t \in T$) and **variable domains** ($x_{ct} \in \{0, 1\}$, $y_t \in \{0, 1\}$) — graders routinely deduct points when these are omitted.
> * The disaggregated linking constraint $x_{ct} \le y_t$ is tighter than $\sum_c x_{ct} \le |C| y_t$ and gives a better LP relaxation.
> * Notice that this problem is literally **Graph Coloring** in disguise!

---

### b) Graphical IP and Branch and Bound [5 P]

$$\max \; x + 3y \quad \text{s.t.} \quad 2x + y \le 7, \quad 2x - y \ge 3, \quad x, y \ge 0, \quad x, y \in \mathbb{Z}$$

**(i) LP relaxation vs. IP [3 P]:**

1. **Find the corners (vertices) of the LP feasible region** by intersecting pairs of the active boundary lines (**Line 1:** $2x + y = 7$, **Line 2:** $2x - y = 3$, **$x$-axis:** $y = 0$):
   * **Line 2 $\cap$ $x$-axis ($y = 0$):** $2x - 0 = 3 \implies x = 1.5 \implies \mathbf{(1.5, 0)}$ *(satisfies Line 1: $3 \le 7$ ✓)*.
   * **Line 1 $\cap$ $x$-axis ($y = 0$):** $2x + 0 = 7 \implies x = 3.5 \implies \mathbf{(3.5, 0)}$ *(satisfies Line 2: $7 \ge 3$ ✓)*.
   * **Line 1 $\cap$ Line 2:** Add $2x + y = 7$ and $2x - y = 3$ so $+y$ and $-y$ cancel:
     $$4x = 10 \implies x = 2.5, \quad y = 7 - 2(2.5) = 2 \implies \mathbf{(2.5, 2)}$$
   *(So the LP feasible region is the triangle with vertices $(1.5, 0)$, $(3.5, 0)$, and $(2.5, 2)$.)*

2. **Find the LP relaxation optimum** (by the Fundamental Theorem of LP, a bounded LP always achieves its optimum at a corner — just test all 3 vertices in $z = x + 3y$):
   * $(1.5, 0) \implies 1.5 + 3(0) = 1.5$
   * $(3.5, 0) \implies 3.5 + 3(0) = 3.5$
   * $(2.5, 2) \implies 2.5 + 3(2) = \mathbf{8.5}$ $\implies$ **LP optimum is $(2.5, 2)$ with $z_{\text{LP}} = 8.5$**.

3. **Find the integer optimum** by checking all integer points inside the triangle ($x \in \{2, 3\}$, and $y \le \min(7 - 2x, \, 2x - 3)$):
   * $(2, 0) \implies z = 2$
   * $(2, 1) \implies z = 5$
   * $(3, 0) \implies z = 3$
   * $(3, 1) \implies z = \mathbf{6}$ $\implies$ **Integer optimum is $(3, 1)$ with $z_{\text{IP}} = 6$**.

**(ii) Branch-and-bound tree (branching on $x$ only) [2 P]:**

At the root, $x = 2.5$ is fractional, so we branch into **$x \le 2$** and **$x \ge 3$**:
* **Left child ($x \le 2$):** Cutting the triangle at $x = 2$ gives new top corner where $x = 2$ meets Line 2 ($y = 2(2) - 3 = 1$) $\implies$ LP optimum **$(2, 1)$**, $z = 5$.
* **Right child ($x \ge 3$):** Cutting the triangle at $x = 3$ gives new top corner where $x = 3$ meets Line 1 ($y = 7 - 2(3) = 1$) $\implies$ LP optimum **$(3, 1)$**, $z = 6$.

```mermaid
flowchart TD
    R["Root: LP opt = (2.5, 2), z = 8.5"]
    L["LP opt = (2, 1), z = 5 (integer -> fathom)"]
    RR["LP opt = (3, 1), z = 6 (integer -> fathom)"]
    R -->|"x <= 2"| L
    R -->|"x >= 3"| RR
```

* **Why no further branching is needed:** Both child subproblems yield **integer** LP optima ($(2, 1)$ with $z=5$ and $(3, 1)$ with $z=6$), so all branches are fathomed by integrality. The optimal integer solution is **$(3, 1)$ with $z = 6$**.

> [!TIP]
> **Remember the 3 pruning (fathoming) rules in Branch and Bound:**
> 1. **Infeasibility:** The node's LP relaxation has no feasible solution.
> 2. **Integrality:** The node's LP optimum is already integer (update incumbent if better).
> 3. **Bound:** The node's LP optimum is no better than the current best integer incumbent.

---

### c) Why rounding the LP solution is not enough [2 P]

Rounding the LP optimum can yield an **infeasible** (or **suboptimal**) point. Here, the LP optimum is $(2.5, 2)$, and rounding $x$ either way violates a constraint:
* $(2, 2)$ violates $2x - y \ge 3$ ($2 \not\ge 3$).
* $(3, 2)$ violates $2x + y \le 7$ ($8 \not\le 7$).

---

## Task 8: Machine learning and neural networks [8 points]

### a) ReLU neuron outputs [2 P]

With $y = \text{ReLU}(2x_1 - x_2 - 1) = \max(0, 2x_1 - x_2 - 1)$:
* $(1, 0) \mapsto \max(0, 2 - 0 - 1) = \mathbf{1}$
* $(0, 1) \mapsto \max(0, 0 - 1 - 1) = \mathbf{0}$
* $(1, 1) \mapsto \max(0, 2 - 1 - 1) = \mathbf{0}$
* $(2, 1) \mapsto \max(0, 4 - 1 - 1) = \mathbf{2}$

### b) Training vs. validation loss [3 P]

* **After epoch 20:** **Overfitting** — training loss keeps falling ($0.20 \to 0.08 \to 0.03$) while validation loss rises ($0.48 \to 0.55 \to 0.71$), indicating the model is memorizing training data and losing generalization.
* **Network to keep:** **Epoch 20** (lowest validation loss $0.48$, i.e. early stopping).
* **Two other measures against overfitting:** Any two of **weight regularization ($L_2$ / $L_1$)**, **dropout**, **more training data / data augmentation**, or **reducing model capacity**.

### c) Gradient descent on $L(w) = (w - 4)^2$ [3 P]

Derivative: $L'(w) = 2(w - 4)$, so $w_{k+1} = w_k - 2\eta(w_k - 4)$.
* **For $\eta = 1/4$** ($w_0 = 0$):
  * $w_1 = 0 - \frac{1}{4} \cdot 2(0 - 4) = \mathbf{2}$
  * $w_2 = 2 - \frac{1}{4} \cdot 2(2 - 4) = \mathbf{3}$
* **For $\eta = 3/2$:**
  $w_{k+1} - 4 = -2(w_k - 4)$, giving $w_0 = 0, w_1 = 12, w_2 = -12, w_3 = 36, \dots$
  The learning rate is too large: the iterates **overshoot** $w^* = 4$ every step, **oscillate** with growing amplitude, and **diverge** ($|w_k - 4| \to \infty$).

> [!TIP]
> **Quick intuition for quadratic gradient descent $L(w) = (w - w^*)^2$:**
> Writing the error $e_k = w_k - w^*$ gives $e_{k+1} = (1 - 2\eta) e_k$:
> * $0 < \eta < 1/2$: monotone convergence to $w^*$.
> * $\eta = 1/2$: exact convergence in 1 step!
> * $1/2 < \eta < 1$: damped oscillation (converges).
> * $\eta = 1$: endless oscillation between $w_0$ and $2w^* - w_0$.
> * $\eta > 1$: **divergent oscillation** (like $\eta = 3/2$ here).

---

## Task 9: Problems, algorithms and programs [2 points]

* **Problem:** Abstract mathematical specification of *what* to compute (valid inputs + required output properties), independent of any solution method.
  * *Example:* Given a weighted graph $G = (V, E, w)$ and $s, t \in V$, find a minimum-weight path from $s$ to $t$.
* **Algorithm:** Finite, unambiguous step-by-step procedure for *how* to solve the problem, independent of programming language or hardware.
  * *Example:* Dijkstra's algorithm (or Bellman–Ford).
* **Program:** Concrete implementation of an algorithm in a specific programming language that can be executed on a computer.
  * *Example:* A Python/C++ implementation of Dijkstra's algorithm reading a graph file and printing the shortest path.

---

## Quick Reference: What to Put on Your A4 Cheat Sheet

* **Number representation:** $k$-bit signed range $[-2^{k-1}, 2^{k-1}-1]$; two's complement shortcut: $\text{signed} = \text{unsigned} - 2^k$ if MSB is `1`; IEEE 754 base-2 rounding $\implies$ compare with tolerance $\varepsilon$.
* **Complexity:** $\sum i^p = \Theta(n^{p+1})$, $\sum_{i=1}^n \frac{1}{i} = H_n = \Theta(\log n)$, multiplicative loops $\mathcal{O}(\log n)$, hash table $\mathcal{O}(1)$ expected, binary recursion $T(n)=2T(n-1)+c \implies \mathcal{O}(2^n)$.
* **Graphs:** Handshaking Lemma $\sum \deg(v) = 2|E|$; tree = connected + acyclic ($n-1$ edges); BFS uses a queue (mark visited on enqueue); Kruskal sorts edges & stops at $n-1$; Dijkstra needs weights $\ge 0$ (remember the 3-node counterexample).
* **Certifying algorithms:** Bipartite $\leftrightarrow$ 2-coloring vs. odd cycle; LP opt $\leftrightarrow$ primal + dual feasible with equal objective.
* **LP & IP:** Dual recipe ($\min \leftrightarrow \max$, $A \to A^\top$, $b \leftrightarrow c$, $\ge \leftrightarrow \le$); Weak Duality $c^\top x \ge b^\top y$; convexity $\implies$ 0, 1, or $\infty$ optimal LP solutions; B&B fathoming (infeasible, integer, bound); IP linking constraint $x_{ct} \le y_t$.
* **ML:** $\text{ReLU}(z) = \max(0, z)$; overfitting = train loss $\downarrow$, val loss $\uparrow$ (fix via early stopping, $L_1/L_2$, dropout, more data); GD update $w_{k+1} = w_k - \eta L'(w_k)$.
