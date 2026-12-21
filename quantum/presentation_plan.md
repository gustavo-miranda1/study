# Presentation Plan: QUBO and Quantum Computing

**Course:** Scientific Computing (TU Berlin / ZIB — Prof. Thorsten Koch, *L11 Computing Differently*)  
**Format:** 2 students × 20 minutes each (40 minutes total, 20 slides — 12 slides in Part 1, 8 slides in Part 2)  
**Goal:** Introduce the theme cleanly using all 5 assigned references before Prof. Koch’s lecture—slim, conceptual, balanced in difficulty, and structured so each 20-minute half stands on its own and is easy to defend in Q&A.

---

## Official Source Material Map

| File | Reference | Role in Presentation |
| :--- | :--- | :--- |
| `the quantum talk.txt` | SMBC comic *"The Talk"* (Scott Aaronson & Zach Weinersmith) | Opening intuition: debunking "parallelism", explaining amplitudes, interference, and decoherence. |
| `what_is_a_qpu_nvidia_blogs.md` | NVIDIA Blog *"What Is a QPU?"* (Rick Merritt, 2022) | Hardware & systems overview: QPU vs. GPU, qubit modalities, hybrid classical-quantum systems. |
| `1708.03684.pdf` | Giacomo Nannicini, *"An Introduction to Quantum Computing, Without the Physics"* | Core math (circuit model, qubits, entanglement, 4 gates, measurement, no-cloning) + high-level intuition of Grover (Part 1) & Simon (Part 2). |
| `quant-ph 0502072.pdf` | Scott Aaronson, *"NP-complete Problems and Physical Reality"* | Complexity limits (BBBV lower bound, BQP vs. NP, soap bubbles / local minima, Quantum Adiabatic Algorithm). |
| `the quantum hype bubble is about to burst.txt` | Sabine Hossenfelder video transcript | Reality check: engineering bottlenecks, NISQ vs. fault-tolerant scale gap, "Quantum Winter". |

---

## Part 1 (Student 1 — 20 min, 12 slides): *Hardware, Circuit Model & Grover’s Algorithm*

**Focus:** Build intuition without physics, bridge from Topic 1 (GPGPU) to QPUs & hardware, present the minimal linear-algebraic circuit model from Nannicini, show why superposition alone fails on SAT, and finish with Grover’s algorithm and its optimal $\sqrt{N}$ limit.

| # | Slide Title | Time | Source Mapping | Slide Content | Know This for Q&A |
| :-: | :--- | :-: | :--- | :--- | :--- |
| **1** | **Title & Roadmap** | 1m | — | Part 1 (Hardware, Circuit Model & Grover’s Algorithm) vs. Part 2 (Hidden Structure, QUBO & Reality Check). | Keep it brief; frame as a self-contained intro setting up Part 2 and Prof. Koch’s deep dive. |
| **2** | **The Myth vs. Reality ("The Talk")** | 1.5m | `the quantum talk.txt` (lines 15–56) | Quantum computing is **not** "trying all answers in parallel." It uses **probability amplitudes** (can be negative/complex) + **interference** (canceling wrong paths, amplifying right ones). | Classical probabilities are $\ge 0$ so they only add; quantum amplitudes can interfere destructively. |
| **3** | **What Is a QPU? (QPU vs. GPU)** | 1.5m | `what_is_a_qpu_nvidia_blogs.md` (lines 13–30) | Comparison table: classical physics / bits / transistors (GPU) vs. quantum physics / qubits / subatomic states (QPU); promising domains (crypto, simulation, optimization, ML). | QPUs don't replace CPUs/GPUs—they only accelerate specific problem structures. |
| **4** | **Qubit Hardware & Hybrid Systems** | 1.5m | `what_is_a_qpu_nvidia_blogs.md` (lines 39–110) | 3 main approaches: **Superconducting** (near 0 K fridges), **Photonics** (lasers), **Quantum Annealing** (analog, specialized). **Hybrid CPU+GPU+QPU** architecture (control/readout is classical). | Why QPUs live in supercomputing/data centers, not laptops (cryogenics, control electronics, shielding). |
| **5** | **Qubits & Superposition (No Physics Needed)** | 2m | `1708.03684.pdf` (Sec. 1.3, 2, 2.1, pp. 5–8) | Bra-ket = column vector. 1 qubit: $\lvert\psi\rangle = \alpha\lvert 0\rangle + \beta\lvert 1\rangle$ with $\lvert\alpha\rvert^2 + \lvert\beta\rvert^2 = 1$. $q$ qubits live in $(\mathbb{C}^2)^{\otimes q}$ ($2^q$ amplitudes). | Exponential state space ($2^q$) vs. linear classical bits ($q$). Global phase $e^{i\theta}$ doesn't matter; relative phase ($\pm$) does. |
| **6** | **Multi-Qubit States: Product vs. Entangled** | 2m | `1708.03684.pdf` (Sec. 2.2, Ex. 5–6, pp. 8–10, 15–16) | Contrast a **product state** $\frac{1}{2}(\lvert 00\rangle+\lvert 01\rangle+\lvert 10\rangle+\lvert 11\rangle)$ with an **entangled state** $\frac{1}{\sqrt{2}}(\lvert 00\rangle+\lvert 11\rangle)$. Show how measuring qubit 2 changes qubit 1’s probabilities only when entangled. | Entanglement = cannot be factored as $\lvert\psi_1\rangle \otimes \lvert\psi_2\rangle$; this is why classical simulation requires exponential memory/time. |
| **7** | **Quantum Gates & Circuits** | 1.5m | `1708.03684.pdf` (Sec. 3, 3.1, pp. 10–12) | Circuit = init $\lvert 0\dots 0\rangle \to$ sequence of gates $\to$ measure. Every gate is a **unitary matrix** ($U^*U = I$), meaning operations are **linear** and **reversible**. | Classical irreversible logic is made reversible by keeping the input and writing output to a separate register. |
| **8** | **The 4 Core Gates ($X, Z, H, \text{CNOT}$)** | 1.5m | `1708.03684.pdf` (Sec. 3.4, pp. 18–22) | Show just 4 gates: $X$ (bit flip), $Z$ (phase flip), $H$ (uniform superposition in $q$ gates), $\text{CNOT}$ (creates entanglement). Mention **universality** (a small gate set approximates any unitary). | Applying $H^{\otimes q}$ to $\lvert 0\dots 0\rangle$ creates a uniform superposition of all $2^q$ states in only $q$ steps. |
| **9** | **Measurement, Collapse, & No-Cloning** | 1.5m | `1708.03684.pdf` (Sec. 3.2–3.3, pp. 13–18) | Measuring yields basis state $\vec{j}$ with prob. $\lvert\alpha_{\vec{j}}\rvert^2$ and **destroys** the superposition. You only extract $q$ classical bits. **No-cloning:** cannot copy an unknown state (consequence of unitarity). | Why we can't read out all $2^q$ amplitudes or clone a state to measure it repeatedly. |
| **10** | **Why Superposition Alone Fails on SAT** | 1.5m | `1708.03684.pdf` (Sec. 3.5, p. 24) & `quant-ph 0502072.pdf` (Sec. 4, p. 5) | Evaluating a SAT formula on a uniform superposition gives $\frac{1}{\sqrt{2^q}}\sum \lvert\vec{j}\rangle\lvert f(\vec{j})\rangle$. Measuring gives a solution with prob. $\rho / 2^q$—**no better than random guessing**. | You *must* amplify the right answer's amplitude before measuring. |
| **11** | **Grover's Algorithm: How It Works** | 2.5m | `1708.03684.pdf` (Sec. 5.2, Fig. 16, pp. 30–32) | Use **Nannicini's Fig. 16 bar chart** (no heavy matrix algebra): (1) Uniform superposition $\to$ (2) Oracle flips sign of target $\to$ (3) Invert amplitudes about the mean $\to$ repeat. | Explain intuitively why flipping the sign lowers the mean slightly, so reflecting about the mean boosts the target bar. |
| **12** | **Grover's Speedup, Limits & Part 1 Wrap-Up** | 2m | `1708.03684.pdf` (Sec. 5.1, 5.3, p. 36) & `quant-ph 0502072.pdf` (Sec. 4, p. 5) | Classical $O(N)$ vs. Quantum $O(\sqrt{N})$ after $\approx \frac{\pi}{4}\sqrt{N}$ iterations. **Two caveats:** (1) Stop on time or you overshoot! (2) **BBBV lower bound:** $\Omega(\sqrt{N})$ is optimal for black-box search. **Part 1 takeaway:** Without structure, quantum search gives at most a quadratic speedup. | Linearity of QM prevents faster black-box search. (Teases Prof. Koch's slide on Grover's database data-loading bottleneck, and sets up Part 2.) |

---

## Clean Midpoint (20:00) — Handover from Student 1 to Student 2

---

## Part 2 (Student 2 — 20 min, 8 slides): *Hidden Structure, Optimization (QUBO) & Reality Check*

**Focus:** Stand on its own with a 60-second framing; give breathing room to the denser topics—how hidden structure enables exponential speedups (Simon $\to$ Shor), theoretical limits on NP-complete problems, Adiabatic QC & QUBO/Ising, and the engineering/hype reality check.

| # | Slide Title | Time | Source Mapping | Slide Content | Know This for Q&A |
| :-: | :--- | :-: | :--- | :--- | :--- |
| **13** | **Part 2: Hidden Structure, QUBO & Reality** | 1m | — | Self-contained 60-second framing: unstructured quantum search caps at $O(\sqrt{N})$. This part asks 3 questions: (1) What if a problem *has* hidden structure? (2) Can physics/annealing solve NP-hard optimization (QUBO)? (3) Why is building useful hardware so hard? | Ensures Part 2 holds up even as a standalone talk. |
| **14** | **Simon's Algorithm: Exploiting Hidden Structure** | 3.5m | `1708.03684.pdf` (Sec. 4, pp. 24–28) | Problem: 2-to-1 function with hidden XOR period $\vec{a}$. Circuit ($H^{\otimes n} \to U_f \to H^{\otimes n} \to$ measure; brief reminder that $H^{\otimes n}$ creates uniform superposition) cancels all $\vec{k}$ with $\vec{k}\cdot\vec{a} \equiv 1 \pmod 2$ via **destructive interference**. Repeat $O(n)$ times + classical linear solver. Classical: $\Omega(2^{n/2})$. | Skip the algebraic derivation; focus on the **hybrid pattern** (quantum samples structural constraints, classical solves & verifies) and how this inspired **Shor's algorithm**. |
| **15** | **Can Physics Solve NP-Complete Problems?** | 2.5m | `quant-ph 0502072.pdf` (Sec. 2–4, pp. 2–5) | Aaronson's **NP Hardness Assumption**:<br>• **Soap bubbles / Steiner trees** (Sec. 3): physical relaxation gets stuck in **local minima**.<br>• **Quantum computers** (Sec. 4): widely believed $\text{NP} \not\subseteq \text{BQP}$. | Physical systems don't magically find global optima; they still face energy barriers and long relaxation times. |
| **16** | **Adiabatic QC & Quantum Annealing** | 3m | `quant-ph 0502072.pdf` (Sec. 4.2, pp. 6–7) & `what_is_a_qpu_nvidia_blogs.md` (line 55) | Alternative to gates: start in easy ground state ($H_0$), slowly evolve to problem Hamiltonian ($H_1$). Quantum tunneling can bypass narrow barriers, **but** if the **spectral gap** shrinks exponentially, evolution must be exponentially slow. | Adiabatic theorem = stays in ground state *if transition is slow enough*. Quantum annealing is the heuristic/noisy hardware version (e.g., D-Wave). |
| **17** | **QUBO & The Ising Model (Intro)** | 3m | `student_presentation_last_year.pdf` (slides 36–39, slimmed) & `teacher_presentation_last_year.pdf` (slides 53–54) | Define QUBO: $\min_{x \in \{0,1\}^n} x^T Q x$ (unconstrained, linear terms on diagonal since $x_i = x_i^2$, pairwise interactions off-diagonal). Map to Ising spins $s_i \in \{-1,+1\}$ via $x_i = \frac{s_i+1}{2}$ (biases $h_i$, couplers $J_{ij}$). | Keep it strictly conceptual—Prof. Koch covers ILP-to-QUBO penalties, dense $Q$, Max-Cut/TSP/BPSP, and solver benchmarks right after. |
| **18** | **Why Building a Quantum Computer Is Hard** | 3m | `the quantum hype bubble is about to burst.txt` & `the quantum talk.txt` (line 69) | 4 concrete bottlenecks:<br>1. **Decoherence** (microseconds for superconducting)<br>2. **Cryogenics** (10–20 mK) & scaling (no Moore's Law for atoms)<br>3. **Noise & crosstalk** $\to$ massive **error-correction overhead**<br>4. **Few known useful algorithms** | Distinguish **physical qubits** (noisy) vs. **logical qubits** (error-corrected, requiring many physical qubits each). |
| **19** | **Hype vs. Reality: NISQ & "Quantum Winter"** | 2.5m | `the quantum hype bubble is about to burst.txt` | **Quantum Supremacy** (random sampling faster than classical) $\neq$ **Useful Quantum Advantage**. Today: ~100s noisy qubits (NISQ); useful factoring/chemistry needs $10^5$–$10^6$+ qubits. Risk of a **"Quantum Winter"** when hype outruns hardware. | Factoring record on real QC is tiny ($21 = 3 \times 7$ via a tailored shortcut). |
| **20** | **Takeaways & Handoff** | 1.5m | — | 3-bullet summary + handoff to Prof. Koch (*"So how do QUBOs and quantum hardware actually compare to classical optimization solvers today?"*). | Sets up Prof. Koch’s slides 31–122 directly. |

---

## Avoiding Overlap with Prof. Koch (`teacher_presentation_last_year.pdf`, slides 31–122)

Prof. Koch’s lecture immediately after your presentation covers:
- Practical resource estimates for Shor (millions of physical qubits) and Grover’s database data-loading bottleneck (slides 31–32).
- Hype & bad benchmarking (HSBC "qombie", Supremacy vs. Utility, comparing against weak heuristics).
- Hardware metrics & roadmaps (John Martinis on error rates/connectivity, IBM/IonQ roadmaps, D-Wave Pegasus topology & DAC quantization).
- Deep dive into ILP $\to$ binary $\to$ QUBO, penalty terms, dense $Q$ matrices, QUBO-Plus, concrete graph/routing problems (MIS, Vertex Cover, Max-Cut, TSP, BPSP), and classical QUBO solvers (QuBowl, Gurobi) outperforming quantum annealers.

---

## Intentionally Cut (Compared to Last Year’s 42-Slide Deck)

- **Bloch Sphere, Density Matrices ($\rho$), Pure vs. Mixed States, State Tomography, Entanglement Entropy:** Not in the 5 assigned references and high risk in Q&A.
- **Full algebraic proofs of Grover & Simon (and GF(2) Gaussian elimination):** Nannicini notes each takes 90–120 minutes on a blackboard—visual intuition is much better for a 20-minute slot.
- **Aaronson Sec. 5–9 (nonlinear QM, hidden variables, time travel, anthropic computing):** Entertaining paper excursions, not needed for Scientific Computing.
- **Deep QUBO penalty derivations & benchmarks:** Covered extensively by Prof. Koch right after.
