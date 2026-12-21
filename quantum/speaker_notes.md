# Slide Content & Speaker Notes: QUBO and Quantum Computing

**Format:** 2 students × 20 minutes (20 slides total — 12 slides in Part 1, 8 slides in Part 2)  
**Style:** Plain, accessible language — easy to follow, easy to explain in your own words, balanced in difficulty, and structured so each half stands on its own.

---

# Part 1 (Student 1 — 20 min, Slides 1–12)
## *Hardware, Circuit Model & Grover’s Algorithm*

---

### Slide 1: Title & Roadmap *(1 min)*
**On the slide:**
- **Title:** QUBO and Quantum Computing — An Introduction
- **Part 1 (20 min):** Hardware, circuit model & Grover’s algorithm
- **Part 2 (20 min):** Hidden structure, optimization (QUBO) & reality check

**What to say:**
> Today we’re introducing quantum computing and QUBO before Prof. Koch dives deeper into the optimization side. Because quantum computing is surrounded by a lot of hype and confusing physics jargon, our goal is to keep things simple and clear. In this first 20-minute talk, I’ll explain what quantum hardware looks like compared to GPUs, build up the quantum circuit model using only basic linear algebra, and walk through our first real quantum algorithm, Grover’s search, along with its limits. Then Part 2 will look at structured speedups, optimization via QUBO, and the engineering reality check.

---

### Slide 2: The Myth vs. Reality — "The Talk" *(1.5 min)*
*Source: `the quantum talk.txt`*

**On the slide:**
- **The Myth:** "A quantum computer tries every answer at the same time in parallel."
- **The Reality:** Qubits have **probability amplitudes** (which can be positive, negative, or complex).
- **The Engine:** **Interference** — cancel out wrong answers, boost the right one.
- *(Visual: Two waves adding up vs. canceling out)*

**What to say:**
> If you’ve ever read a pop-science article about quantum computing, you’ve probably heard: "A qubit is 0 and 1 at the same time, so a quantum computer just tries every possible answer in parallel." That’s actually a myth—and one of our reading sources, the comic *"The Talk"* by Scott Aaronson, specifically debunks it.
>
> Here is the real idea. In everyday probability, chances are always numbers between 0 and 1—they can only add up. In quantum mechanics, states have **amplitudes**, which can be positive, negative, or even complex numbers. Because they can be negative, different paths to the same answer can **cancel each other out**—just like water waves or noise-canceling headphones. That’s called **interference**. A quantum algorithm doesn’t just try everything at once; it carefully choreographs interference so that wrong answers cancel out and the right answer gets boosted.

**If asked:** *Why can't classical probability do interference?*  
> Because classical probabilities are always non-negative ($\ge 0$). If two paths lead to an outcome, their probabilities only add—they can never cancel each other to zero.

---

### Slide 3: What Is a QPU? (QPU vs. GPU) *(1.5 min)*
*Source: `what_is_a_qpu_nvidia_blogs.md`*

**On the slide:**
- **QPU** = Quantum Processing Unit (the "brain" of a quantum computer)
- Simple table:
  - **GPU:** Classical physics | Bits (0 or 1) | Transistors | Great for AI, HPC, graphics
  - **QPU:** Quantum physics | Qubits | Subatomic states | Promising for crypto, chemistry simulation, some optimization

**What to say:**
> Earlier in this lecture we looked at GPUs, which accelerate classical computing by running thousands of operations in parallel. A **QPU**, or Quantum Processing Unit, is a completely different kind of chip. While CPUs and GPUs switch electrical currents through transistors to store 0s and 1s, a QPU uses the quantum state of tiny physical systems—like electrons or photons—to store **qubits**.
>
> Importantly, QPUs are **not** meant to replace your CPU or GPU. They aren’t faster at everything. Instead, researchers hope they’ll act as specialized accelerators for very specific tasks: breaking or building cryptography, simulating molecules and materials for chemistry, and maybe helping with certain optimization or machine-learning problems.

**If asked:** *Will we have QPUs in laptops someday?*  
> Very unlikely—most QPUs need extreme cooling or laser setups, so they are expected to stay in data centers and supercomputing centers.

---

### Slide 4: Qubit Hardware & Hybrid Systems *(1.5 min)*
*Source: `what_is_a_qpu_nvidia_blogs.md`*

**On the slide:**
- **Ways to build a qubit:**
  - **Superconducting** (IBM, Google) — tiny circuits cooled near absolute zero
  - **Photonic** (Xanadu) — particles of light controlled by lasers
  - **Quantum Annealing** (D-Wave) — analog chips built specifically for optimization
- **Hybrid Reality:** QPUs don't work alone — CPUs/GPUs handle control, readout, and most of the workflow.

**What to say:**
> Right now, nobody knows which hardware design will win, so companies are trying several approaches. The most common is **superconducting qubits**, used by IBM and Google, which have to sit inside huge chandelier-like refrigerators cooled to near absolute zero. Others use **photons**—particles of light—guided by lasers, which don't need giant fridges but have their own control challenges. And there is **quantum annealing**, an analog approach designed only for optimization problems, which Part 2 will dive into.
>
> One practical takeaway: a quantum computer is never a standalone box. It always works in a **hybrid** setup with classical CPUs and GPUs that send instructions, read out the results, and run the rest of the program.

**If asked:** *Why do superconducting qubits need to be so cold?*  
> Even tiny amounts of heat or vibration disturb the qubits and destroy their quantum state (decoherence).

---

### Slide 5: Qubits & Superposition (Without the Physics) *(2 min)*
*Source: `1708.03684.pdf` (Sec. 1.3, 2, 2.1)*

**On the slide:**
- **Classical bit:** either `0` or `1`
- **1 Qubit:** a unit vector in $\mathbb{C}^2$:
  $$|\psi\rangle = \alpha|0\rangle + \beta|1\rangle \quad \text{with } |\alpha|^2 + |\beta|^2 = 1$$
- **Notation:** $|0\rangle = \binom{1}{0}$, $|1\rangle = \binom{0}{1}$ ("ket" = column vector)
- **$q$ Qubits:** a unit vector of **$2^q$ amplitudes** (grows exponentially!)

**What to say:**
> Now let's look at the math—and the nice thing about Giacomo Nannicini’s tutorial is that you don’t need any physics at all, just basic linear algebra.
>
> A single qubit is simply a 2D column vector of length 1, written using Dirac’s "ket" notation: $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$. Here $|0\rangle$ and $|1\rangle$ are just the standard basis vectors, and $\alpha, \beta$ are complex numbers called **amplitudes** whose squared magnitudes add up to 1. If both $\alpha$ and $\beta$ are nonzero, we say the qubit is in a **superposition**.
>
> When we put $q$ qubits together, we combine their spaces using the tensor product, so the state lives in a $2^q$-dimensional space. With 3 classical bits, you just store one 3-bit string. With 3 qubits, the state is described by $2^3 = 8$ amplitudes. With 50 qubits, it’s $2^{50}$ amplitudes—already huge.

**If asked:** *Does the sign of an amplitude matter if we square it to get probabilities?*  
> Yes! A **global** sign/phase on the whole vector doesn't matter, but a **relative** sign between $|0\rangle$ and $|1\rangle$ (like $+$ vs. $-$) changes how future gates interfere.

---

### Slide 6: Multi-Qubit States — Product States vs. Entanglement *(2 min)*
*Source: `1708.03684.pdf` (Sec. 2.2, Examples 5–6)*

**On the slide:**
- **Product state (independent):**
  $$\tfrac{1}{2}(|00\rangle + |01\rangle + |10\rangle + |11\rangle) = \tfrac{1}{\sqrt{2}}(|0\rangle+|1\rangle) \otimes \tfrac{1}{\sqrt{2}}(|0\rangle+|1\rangle)$$
  *Measuring qubit 2 tells you nothing about qubit 1.*
- **Entangled state (linked):**
  $$\tfrac{1}{\sqrt{2}}(|00\rangle + |11\rangle) \quad \text{(cannot be factored!)}$$
  *Measuring qubit 2 = `1` forces qubit 1 = `1` immediately.*

**What to say:**
> Having $2^q$ dimensions gives us a second key feature besides superposition: **entanglement**.
>
> Look at these two 2-qubit states. The top one can be factored into two separate 1-qubit states—we call that a **product state**. The two qubits are independent: if you measure the second qubit and get `1`, the first qubit is still 50/50 between `0` and `1`.
>
> The bottom state, $\frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)$, **cannot** be written as a product of two individual qubits. They are **entangled**. Before measuring, each qubit looks 50/50 on its own. But the moment you measure the second qubit and see `1`, the state collapses to $|11\rangle$, so the first qubit is guaranteed to be `1` too. This inability to split qubits apart is also why simulating entangled quantum computers on a classical computer takes exponential memory.

**If asked:** *Can you use entanglement to send messages faster than light?*  
> No—each person still sees random 50/50 outcomes locally; you only see the correlation when you compare results classically later.

---

### Slide 7: Quantum Gates & Circuits *(1.5 min)*
*Source: `1708.03684.pdf` (Sec. 3, 3.1)*

**On the slide:**
- **Quantum circuit:** Start in $|0\dots 0\rangle$ $\to$ apply gates $\to$ measure
- **Every gate is a unitary matrix** ($U^*U = I$)
- Two direct consequences:
  1. **Linear:** acts on every term in a superposition at once
  2. **Reversible:** no information is erased (unlike classical `AND`)
- *(Visual: Simple 3-line circuit diagram read left-to-right)*

**What to say:**
> So how do we compute with qubits? In the standard **quantum circuit model**, we start with all qubits in $|0\rangle$, apply a sequence of **gates**, and measure at the end.
>
> Mathematically, every gate is a **unitary matrix**—a matrix that preserves the length of our state vector so probabilities still sum to 1. Being unitary forces two big rules:
> First, gates are **linear**. Second, gates are **reversible**—you can always run a gate backward to recover the input. At first, reversibility sounds limiting because classical gates like `AND` erase information. But any classical computation can be made reversible simply by keeping the input bits intact and writing the result into an extra output qubit.

**If asked:** *In a circuit diagram, which gate is applied first?*  
> Diagrams are read **left to right**, but when writing matrix multiplication, the first gate goes on the **right** next to the state vector: $BA|\psi\rangle$ means apply $A$, then $B$.

---

### Slide 8: The 4 Core Gates You Actually Need *(1.5 min)*
*Source: `1708.03684.pdf` (Sec. 3.4)*

**On the slide:**
- **$X$ (NOT / Bit Flip):** flips $|0\rangle \leftrightarrow |1\rangle$
- **$Z$ (Phase Flip):** keeps $|0\rangle$, turns $|1\rangle \to -|1\rangle$
- **$H$ (Hadamard):** creates equal superposition: $|0\rangle \to \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$
- **$\text{CNOT}$ (2-qubit):** flips target qubit if control qubit is $|1\rangle$ *(creates entanglement!)*
- **Universality:** Just a tiny set of basic gates (e.g., $H, T, \text{CNOT}$) can build *any* quantum algorithm.

**What to say:**
> You don't need to memorize dozens of quantum gates. Almost everything in introductory quantum computing comes down to four simple ones:
> - The **$X$ gate** is just a quantum NOT—it flips 0 and 1.
> - The **$Z$ gate** flips the sign of $|1\rangle$ to $-|1\rangle$, which is how we set up interference.
> - The **Hadamard ($H$) gate** turns $|0\rangle$ into a 50/50 superposition. Applying $H$ to all $q$ qubits takes only $q$ gates, yet creates a uniform superposition over all $2^q$ bitstrings!
> - And **$\text{CNOT}$** is a 2-qubit gate: if the control qubit is 1, it flips the target. Combining $H$ on the first qubit with $\text{CNOT}$ is the standard way to create entanglement.
>
> Just like `NAND` is universal for classical computers, a small set of single-qubit gates plus $\text{CNOT}$ is **universal**—it can approximate any quantum operation.

**If asked:** *How does $H$ + $\text{CNOT}$ create entanglement?*  
> Start with $|00\rangle$. Apply $H$ to qubit 1 to get $\frac{1}{\sqrt{2}}(|00\rangle + |10\rangle)$. Then $\text{CNOT}$ flips qubit 2 when qubit 1 is 1, giving $\frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)$.

---

### Slide 9: Measurement, Collapse, & No-Cloning *(1.5 min)*
*Source: `1708.03684.pdf` (Sec. 3.2, 3.3)*

**On the slide:**
- **The Catch:** You can't directly read the $2^q$ amplitudes!
- **Measurement:**
  - Returns one classical bitstring $\vec{j}$ with probability $|\alpha_{\vec{j}}|^2$
  - **Collapses** the state — the superposition is gone forever
  - You only get $q$ classical bits out of $q$ qubits
- **No-Cloning Theorem:** You cannot copy an unknown quantum state (so you can't "cheat" collapse by making backups).

**What to say:**
> Here is the big catch of quantum computing. Even though a $q$-qubit register holds $2^q$ complex amplitudes, we **cannot** look inside and read them all out. The only way to get an answer is through a **measurement**.
>
> When we measure all $q$ qubits, we get just **one** classical bitstring $\vec{j}$, with probability equal to $|\alpha_{\vec{j}}|^2$, and the quantum state immediately collapses—the original superposition is destroyed. So at the end of the day, $q$ qubits only give us $q$ classical bits of output.
>
> You might ask: "Why not just copy the quantum state before measuring it, and measure the copies?" Because of the **no-cloning theorem**, which follows directly from gates being unitary, it is mathematically impossible to copy an arbitrary unknown quantum state. If you want another sample, you have to run the whole circuit again.

**If asked:** *Can you copy a known state like $|0\rangle$?*  
> Yes, if you already know the state, you can just prepare another one. No-cloning says there is no single universal circuit that copies *any* unknown state $|\psi\rangle$.

---

### Slide 10: Why Superposition Alone Fails on SAT *(1.5 min)*
*Source: `1708.03684.pdf` (Sec. 3.5) & `quant-ph 0502072.pdf` (Sec. 4)*

**On the slide:**
- We can prepare a uniform superposition of all $2^q$ assignments in $q$ gates and evaluate a SAT formula $f(\vec{j})$:
  $$\frac{1}{\sqrt{2^q}} \sum_{\vec{j}} |\vec{j}\rangle |f(\vec{j})\rangle$$
- **What happens when we measure?**
  - Every assignment still has the same probability $\frac{1}{2^q}$.
  - If $\rho$ assignments satisfy the formula, chance of finding one = $\frac{\rho}{2^q}$.
- **Result:** No better than picking a random guess classically!

**What to say:**
> This brings us to the million-dollar question: if $q$ Hadamard gates create a superposition of all $2^q$ bitstrings at once, can't we just solve NP-hard problems like SAT instantly?
>
> Imagine we put all $2^q$ assignments of a SAT formula into superposition and run a quantum circuit that checks whether each assignment satisfies the formula. It *looks* like we evaluated all $2^q$ answers at once!
>
> But remember Slide 9: we have to measure to see the answer. Because every bitstring still has the exact same amplitude $\frac{1}{\sqrt{2^q}}$, measuring just picks one assignment uniformly at random. If only one assignment is right, our chance of seeing it is $\frac{1}{2^q}$—no better than flipping coins on a classical computer. To get a real speedup, an algorithm must **amplify** the amplitude of the right answer before we measure.

**If asked:** *Why not just measure the output qubit until we see `1`?*  
> You'd still have to repeat the whole circuit roughly $2^q / \rho$ times before you get `1`, which is still exponential!

---

### Slide 11: Grover’s Algorithm — How It Works *(2.5 min)*
*Source: `1708.03684.pdf` (Sec. 5.2, Fig. 16)*

**On the slide:**
- **Problem:** Find 1 marked item out of $N = 2^n$ unstructured items using a black-box checker $f(x)$ (measured in **query complexity**).
- *(Visual: Nannicini's Fig. 16 — 4 simple bar charts)*
  1. **Start:** All $N$ bars have equal height ($\frac{1}{\sqrt{N}}$)
  2. **Sign flip (Oracle):** Flip the target bar negative
  3. **Invert about the average:** Reflect every bar across the average height
  4. **Repeat:** Target bar grows taller every step!

**What to say:**
> So how *do* we amplify the right answer? The classic example is **Grover’s algorithm** for unstructured search—finding one marked item out of $N$ using a black-box checker, where we count how many times we query that oracle.
>
> We can see how it works visually without heavy matrix algebra. We start in a uniform superposition, so every item has the same small positive amplitude—picture $N$ bars of equal height. Then we repeat two simple steps:
> 1. **Sign flip:** The oracle recognizes the winning item and flips its bar upside down, making its amplitude negative.
> 2. **Inversion about the average:** Because that one bar is now negative, the overall average height drops slightly. Now we reflect every bar across that average line. The losing bars were slightly *above* average, so they shrink a bit. The winning bar was way *below* average, so reflecting it across the average shoots it **way up**!
>
> Every time we repeat these two steps, the winning bar gets taller and the losing bars get shorter, until measuring gives us the right answer with high probability. That is interference in action.

**If asked:** *Can the "inversion about the average" step actually be built out of simple gates?*  
> Yes—Nannicini shows it decomposes into Hadamards, $X$ gates, and a multi-controlled $Z$ gate using only $O(n)$ basic gates.

---

### Slide 12: Grover’s Speedup, Limits & Part 1 Wrap-Up *(2 min)*
*Source: `1708.03684.pdf` (Sec. 5.1, 5.3) & `quant-ph 0502072.pdf` (Sec. 4)*

**On the slide:**
- **Speedup:** Classical $O(N)$ vs. Quantum $O(\sqrt{N})$ — optimal after $\approx \frac{\pi}{4}\sqrt{N}$ iterations.
- **Caveat 1 — Don't overshoot:** Too many iterations rotate the amplitude *back down*!
- **Caveat 2 — Optimal bound (BBBV):** It is **proven** no quantum algorithm can beat $\Omega(\sqrt{N})$ for black-box search.
  - $\implies$ No brute-force exponential speedup for NP-complete problems!
- **Part 1 Takeaway:** Superposition alone fails; interference gives $O(\sqrt{N})$ on unstructured search—and without problem structure, you cannot do better.

**What to say:**
> How fast is Grover? Classically, searching $N$ unsorted items takes $O(N)$ checks. Grover needs only about $\frac{\pi}{4}\sqrt{N}$ iterations—so searching 1 million items takes roughly 1,000 steps instead of 500,000 on average.
>
> There are two important caveats. First, you have to stop at the right number of steps: each iteration acts like a rotation, so if you keep going, you rotate *past* the answer and your success probability drops again. Second, a famous theorem—the **BBBV lower bound**—proves that $\sqrt{N}$ is the best *any* quantum computer can do for unstructured black-box search, because of the linearity of quantum mechanics. For an NP-complete problem with $2^n$ possibilities, Grover cuts $2^n$ down to $2^{n/2}$: faster, yes, but still exponential.
>
> To wrap up Part 1: quantum computing isn’t magic parallelism—it’s unitary linear algebra plus interference. Without structure, search caps out at a quadratic speedup. Which sets up the natural question for Part 2: *what if a problem DOES have hidden structure, can physics solve NP-hard optimization, and what are the real engineering limits?* I’ll hand over to [Student 2].

**If asked:** *Does Grover speed up searching a normal database on disk?*  
> No! Loading $N$ records into a quantum computer already takes $O(N)$ work—Prof. Koch will show more on this "fine print" right after us.

---

# Clean Midpoint (20:00) — Handover to Student 2

---

# Part 2 (Student 2 — 20 min, Slides 13–20)
## *Hidden Structure, Optimization (QUBO) & Reality Check*

---

### Slide 13: Part 2 — Hidden Structure, QUBO & Reality *(1 min)*
**On the slide:**
- **Where we stand:** Unstructured quantum search (Grover) caps at a **quadratic** speedup ($O(\sqrt{N})$).
- **Three questions for Part 2:**
  1. **Hidden structure:** When *do* quantum algorithms achieve an **exponential** speedup?
  2. **Optimization & QUBO:** Can physics or quantum annealing solve NP-hard problems?
  3. **Reality check:** Why is building useful quantum hardware so hard, and how much of the hype is real?

**What to say:**
> Thanks [Student 1]. In Part 1 we saw what quantum hardware looks like, how quantum circuits use amplitudes and interference, and that on unstructured search, Grover’s algorithm gives a quadratic speedup—which is provably optimal when there’s no structure.
>
> In this second half, we’ll tackle three big questions. First: if unstructured search only gives a quadratic speedup, where do the famous **exponential** quantum speedups come from? Second: can alternative physical approaches—like quantum annealing and **QUBO**—crack NP-hard optimization problems? And third: why is building useful quantum hardware so hard in practice, and how much of the current hype is real?

---

### Slide 14: Simon’s Algorithm — Exploiting Hidden Structure *(3.5 min)*
*Source: `1708.03684.pdf` (Sec. 4)*

**On the slide:**
- **Problem:** Hidden secret string $\vec{a} \in \{0,1\}^n$ where $f(\vec{x}) = f(\vec{y}) \iff \vec{y} = \vec{x} \oplus \vec{a}$.
- **Classical:** Need $\Omega(2^{n/2})$ queries to find a matching pair.
- **Quantum ($H^{\otimes n} \to U_f \to H^{\otimes n} \to \text{Measure}$):**
  - First $H^{\otimes n}$ puts all $2^n$ inputs in uniform superposition; second $H^{\otimes n}$ creates **destructive interference** canceling every $\vec{k}$ where $\vec{k} \cdot \vec{a} \equiv 1 \pmod 2$.
  - Every measurement gives a clean linear equation: $\vec{k} \cdot \vec{a} \equiv 0 \pmod 2$.
- **Hybrid pattern:** Run quantum circuit $O(n)$ times $\to$ solve linear system **classically** to find $\vec{a}$! *(Inspired Shor’s factoring algorithm.)*

**What to say:**
> To get an **exponential** speedup, a problem needs hidden mathematical structure. The textbook example is **Simon’s algorithm**. Here, we’re given a 2-to-1 black-box function with a hidden secret string $\vec{a}$: two inputs give the same output if and only if they differ by XOR-ing with $\vec{a}$. Classically, you have to keep querying until you stumble on a collision, which takes about $2^{n/2}$ queries.
>
> Quantumly, the circuit is surprisingly short: apply Hadamards ($H^{\otimes n}$) to create a uniform superposition over all inputs, query the oracle $U_f$ once, apply Hadamards again, and measure. Because of the hidden pairing, **destructive interference** completely cancels out every bitstring $\vec{k}$ whose dot product with $\vec{a}$ is 1 (mod 2). So we *only* ever measure strings $\vec{k}$ that satisfy $\vec{k} \cdot \vec{a} = 0 \pmod 2$.
>
> Notice the **hybrid workflow**: the quantum computer doesn't hand us $\vec{a}$ directly. Instead, we run the circuit about $n$ times to collect $n$ linear equations, and then a **classical** computer solves that linear system in polynomial time. Simon’s problem itself isn’t practical, but Peter Shor asked "what if the hidden symmetry is periodicity instead of XOR?"—and that led directly to Shor’s factoring algorithm.

**If asked:** *Why does it only take $O(n)$ runs and not way more to get independent equations?*  
> Nannicini cites a bound showing that sampling just $n + t$ times gives $n$ linearly independent equations with probability at least $1 - 1/2^t$, independent of $n$.

---

### Slide 15: Can Physics Solve NP-Complete Problems? *(2.5 min)*
*Source: `quant-ph 0502072.pdf` (Sec. 2–4)*

**On the slide:**
- **Aaronson's Big Question:** Can *any* physical process solve NP-complete problems in polynomial time?
- **Soap bubbles & Steiner trees:** Folklore says soap films magically find the shortest network.
  - **Reality:** Aaronson actually tested it! Bubbles get stuck in **local minima** and take longer to settle as pegs increase.
- **Complexity picture:**
  - **BQP** = problems solvable efficiently by a quantum computer.
  - Widely believed: $\text{P} \subsetneq \text{BQP}$, but **$\text{NP} \not\subseteq \text{BQP}$**.

**What to say:**
> Moving to Scott Aaronson’s paper *"NP-complete Problems and Physical Reality"*: people often hope that nature itself can magically solve NP-complete problems. A famous folklore example is dipping two glass plates with pegs into soapy water—the soap film is supposed to instantly form the minimum-energy **Steiner tree**, which is NP-hard.
>
> Aaronson actually bought glass plates, pegs, and soap to test this himself! With 3 or 4 pegs it worked, but with more pegs, the soap bubbles got stuck in **local minima**—suboptimal shapes—just like a rock stuck in a mountain crevice doesn't roll uphill to reach a deeper valley.
>
> His broader thesis is the **NP Hardness Assumption**: just as physics forbids perpetual motion or faster-than-light signaling, the universe probably doesn't allow *any* physical device—including quantum computers—to solve NP-complete problems in polynomial time. In complexity terms, we believe $\text{NP} \not\subseteq \text{BQP}$.

**If asked:** *Has $\text{NP} \not\subseteq \text{BQP}$ been proven?*  
> No—proving $\text{NP} \not\subseteq \text{BQP}$ would automatically prove $\text{P} \neq \text{NP}$, which is still open. It's only proven in the black-box/oracle model.

---

### Slide 16: Adiabatic QC & Quantum Annealing *(3 min)*
*Source: `quant-ph 0502072.pdf` (Sec. 4.2) & `what_is_a_qpu_nvidia_blogs.md`*

**On the slide:**
- **A different model (no gates):**
  1. Start in the lowest-energy state (ground state) of an easy system $H_0$.
  2. Slowly morph it into a problem Hamiltonian $H_1$ whose lowest-energy state is the optimal solution.
- **Adiabatic Theorem:** You end up at the global optimum *if you go slowly enough*.
- **The Catch:** How slow is slow enough?
  - Depends on the **spectral gap** (energy gap between best and second-best states).
  - On hard instances, this gap shrinks **exponentially** $\implies$ exponential runtime!
- **Quantum Annealing (e.g., D-Wave):** Noisy, heuristic hardware version of this idea.

**What to say:**
> Besides gate-based circuits, there is a second paradigm that connects directly to optimization: **Adiabatic Quantum Computing**. Instead of applying gates, you start a quantum system in the lowest-energy state of a simple setup $H_0$, and then slowly morph the physics into a problem setup $H_1$ whose lowest-energy state encodes the answer to your optimization problem.
>
> The **quantum adiabatic theorem** promises that if you change the system slowly enough, it stays in the lowest-energy state the whole time—and quantum tunneling can even help it pass through narrow energy barriers where classical simulated annealing gets stuck.
>
> The catch? "Slowly enough" depends on the **spectral gap**—the energy gap between the lowest and second-lowest states. Researchers proved there are hard 3SAT instances where this gap becomes exponentially tiny, forcing the algorithm to take exponential time. **Quantum annealing** (like D-Wave machines) is the practical, noisy heuristic version of this approach.

**If asked:** *Is adiabatic quantum computing theoretically more powerful than the circuit model?*  
> No—they are proven to be polynomially equivalent (as noted in Nannicini Sec. 1.2).

---

### Slide 17: QUBO & The Ising Model (Setting the Stage) *(3 min)*
*Source: `student_presentation_last_year.pdf` (slides 36–39) & `teacher_presentation_last_year.pdf` (slides 53–54)*

**On the slide:**
- **QUBO** = Quadratic Unconstrained Binary Optimization:
  $$\min_{x \in \{0,1\}^n} x^T Q x$$
  - Binary variables $x_i \in \{0,1\}$, no hard constraints.
  - Since $x_i^2 = x_i$, linear terms sit on the diagonal of $Q$; pairwise interactions sit off-diagonal.
- **Why physics loves QUBO — Equivalence to the Ising Model:**
  - Substitute $x_i = \frac{s_i + 1}{2}$ with spins $s_i \in \{-1, +1\}$:
  $$H_{\text{Ising}} = \sum_i h_i s_i + \sum_{i,j} J_{ij} s_i s_j$$
  - $h_i$ = magnetic bias on qubit $i$; $J_{ij}$ = coupler between qubits $i$ and $j$.

**What to say:**
> This brings us directly to **QUBO**—Quadratic Unconstrained Binary Optimization. A QUBO simply asks us to minimize $x^T Q x$ over binary variables $x_i \in \{0,1\}$, with no separate constraints. Because $x_i^2 = x_i$ for 0 and 1, linear terms fit right onto the diagonal of the matrix $Q$, and pairwise products $x_i x_j$ sit off the diagonal.
>
> Why is QUBO everywhere in quantum computing? Because with a one-line substitution—replacing 0/1 variables with $+1/-1$ spins—a QUBO becomes an **Ising model** from physics! The linear terms become magnetic **biases** ($h_i$) on individual qubits, and the quadratic terms become **couplers** ($J_{ij}$) linking pairs of qubits. That’s why quantum annealers natively speak QUBO/Ising—and Prof. Koch will dive much deeper into how real optimization problems map to QUBO right after us.

**If asked:** *What happens if my optimization problem has constraints?*  
> You have to fold them into the objective as quadratic **penalty terms** (which can make $Q$ dense and tricky—Prof. Koch will cover this in detail!).

---

### Slide 18: Why Building a Quantum Computer Is So Hard *(3 min)*
*Source: `the quantum hype bubble is about to burst.txt` & `the quantum talk.txt`*

**On the slide:**
- **1. Decoherence:** Environment "observes" qubits $\to$ quantum state collapses in microseconds (superconducting) to minutes (slow ion traps).
- **2. Extreme Cooling:** 10–20 millikelvin (colder than outer space) — expensive and hard to scale.
- **3. Noise, Crosstalk, & Error Correction:** Qubits disturb their neighbors; fixing errors requires **many physical qubits** to make **one reliable logical qubit**.
- **4. No Moore's Law:** You can't miniaturize an electron or an ion!

**What to say:**
> So if the math is so neat, why aren't we using quantum computers everywhere today? Our last reference, Sabine Hossenfelder’s reality check, lays out the harsh engineering bottlenecks.
>
> First is **decoherence**: qubits are extremely fragile. If the outside world interacts with them even slightly, they lose their quantum behavior—superconducting qubits decohere in tens of microseconds. To fight this, we cool them to 10–20 millikelvin, colder than outer space, which is expensive and hard to scale up.
>
> Second, adding more qubits creates **noise and crosstalk**—qubits accidentally interfere with their neighbors. We can fix errors with quantum error correction, but that requires massive overhead: potentially hundreds or thousands of noisy **physical qubits** just to build one clean **logical qubit**. And unlike classical transistors, we can't rely on Moore's Law—you can't shrink an atom or an electron.

**If asked:** *What is the difference between a physical qubit and a logical qubit?*  
> A physical qubit is one real hardware unit (noisy). A logical qubit is an error-corrected virtual qubit spread across many physical qubits.

---

### Slide 19: Hype vs. Reality — NISQ & "Quantum Winter" *(2.5 min)*
*Source: `the quantum hype bubble is about to burst.txt`*

**On the slide:**
- **Quantum Supremacy $\neq$ Useful Advantage:**
  - Demonstrated so far: sampling a random distribution faster than a supercomputer (not commercially useful).
  - Factoring record on real hardware: $21 = 3 \times 7$ (using a tailored shortcut).
- **The Scale Gap:**
  - **Today (NISQ):** ~100s of noisy qubits.
  - **Useful fault-tolerant QC:** estimated $10^5$–$10^6$+ physical qubits.
- **"Quantum Winter":** Risk that overblown hype leads to a funding crash when real-world commercial payoffs take decades.

**What to say:**
> This leads to a huge gap between headlines and reality. You’ve probably seen news about "quantum advantage" or "quantum supremacy." So far, those demonstrations only generated random probability distributions faster than a supercomputer—impressive physics, but not useful for business. Meanwhile, the famous record for factoring a number on a quantum computer is 21 equals 3 times 7, and even that used a special shortcut.
>
> Today we are in the **NISQ** era—Noisy Intermediate-Scale Quantum devices with around a hundred to a thousand noisy qubits. Useful fault-tolerant applications like breaking RSA or simulating big molecules are estimated to need **hundreds of thousands to millions** of physical qubits. That’s why many physicists warn of a coming **"Quantum Winter"**: when investors realize useful quantum computers are still far away, the hype bubble could burst.

---

### Slide 20: Takeaways & Handoff *(1.5 min)*

**On the slide:**
- **Key Takeaways:**
  1. Quantum computing is about **amplitudes & interference**, not "trying all answers in parallel."
  2. Speedups are real (**Grover** $O(\sqrt{N})$, **Simon/Shor** exponential), but **$\text{NP} \not\subseteq \text{BQP}$** is still expected.
  3. **QUBO / Ising** bridges optimization to quantum hardware—but today's hardware is still small and noisy.
- **Next up (Prof. Koch):** *How do QUBOs and quantum hardware actually hold up against classical optimization solvers today?*

**What to say:**
> To sum up: quantum computers work by choreographing interference, not by brute-force parallelism. They offer real speedups for specific problems, and QUBO provides a natural bridge to optimization—but hardware noise and scaling remain huge hurdles. With that foundation in place, I’ll hand the floor over to Prof. Koch to show how QUBOs and quantum approaches actually compare to state-of-the-art classical solvers. Thank you!
