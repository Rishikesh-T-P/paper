# Learning Dr. Arpita Dutta's Research, Step by Step
### With examples, the reasoning behind them, and what to say to her

> **How to study this:** Each lesson has 4 parts:
> 1. **The idea** in simple words
> 2. **An example** worked by hand (do it on paper yourself!)
> 3. **Why it works** (the reasoning, which is what professors test)
> 4. **🎤 Say it to her**: an honest line showing you learned it from her work
>
> At the end there is a **full "what I learned from your work" speech**, **likely follow-up questions with answers**, and **self-test exercises**.

---

## ⚠️ First: how to "impress" her honestly

Professors can tell **within 2 questions** whether you read something or are repeating words. So:

- **Say exactly what you read.** Good: *"I went through your KLEE Workshop 2024 slides on TracerX and the TracerX paper on arXiv, and I looked at your publication list."* Bad: *"I read all your papers."* She will ask a detail and you'll be caught.
- **Tonight, actually open these** (15 min each):
  - Her KLEE'24 slides: github.com/tracer-x/tracer-x.github.io → publications → KLEE-24_Slides.pdf
  - TracerX paper on arXiv: **arxiv.org/abs/2012.00556**. Read the **abstract + introduction** only.
- **What impresses a professor:**
  1. You can **explain an example** from her work by hand (the x+=3 / x+=2 tree, see Lesson 4).
  2. You **connect it to something you did** (your test cases, your throttling analysis).
  3. You **ask a thoughtful question** about it. Asking shows real engagement. You don't need to know everything.

### Facts about her you can use naturally
- PhD at **IIT Kharagpur (2017–2020)**, supervised by **Prof. Rajib Mall** and **Prof. Pabitra Mitra**. *Prof. Rajib Mall wrote the famous "Fundamentals of Software Engineering" textbook many of us studied in B.Tech!* (Only mention it if it's true for you.)
- M.Tech at NIT Rourkela with Prof. D.P. Mohapatra
- Postdoc at **NUS Singapore (Dec 2020 – May 2026)** with **Prof. Joxan Jaffar**
- PhD topic: **Fault localization** (finding *where* a bug is). Two **Best Paper Awards** (MSFL at LASD 2021, ensemble-classifier FL at QR2MSE 2019)
- Postdoc topic: **TracerX** (symbolic execution with interpolation), **MC/DC test generation**, **loop analysis**
- New direction: **LLMs + program analysis**

So her research journey is: **find bugs (fault localization) → generate tests and prove programs safe (symbolic execution) → now add LLMs.** Remember this one line, it shows you understand her big picture.

---

# LESSON 1: Why automate testing at all?

### The idea
A program with inputs has a huge input space. A tester picks a few inputs by hand. Bugs often hide in **rare inputs** that humans never think of.

### Example
```c
void process(int a, int b) {
    if (a * 3 == b + 1000)
        crash();    // bug
}
```
If you pick random a and b from about 4 billion values each, the chance of hitting `3a = b + 1000` is roughly **1 in 4 billion**. A human tester also wouldn't guess it. So **random testing and manual testing both fail here.**

### Reasoning
We need a method that **reads the code**, sees the condition `3a == b + 1000`, and **solves** it: a = 334, b = 2. That method is **symbolic execution**.

### 🎤 Say it to her
> "In my TCS work I wrote test cases by hand: preconditions, steps, input, expected output. I realised I only test what I can think of. Your work on symbolic execution generates inputs by actually *solving* the conditions in the code, so it can find cases a human tester wouldn't think of."

---

# LESSON 2: Symbolic Execution (the core of everything)

### The idea
Instead of running the program with real numbers, run it with **symbols** (unknowns like α, β). At every `if`, **fork into two paths**: one where the condition is true, one where it's false. Each path collects a **path condition (PC)**, the conditions that must be true to follow that path. At the end, give the PC to an **SMT solver** (like Z3), which finds concrete values, i.e. a **test case**.

### Example (do this on paper)
```c
int check(int x, int y) {
1:  int z = 2 * y;
2:  if (z == x) {
3:      if (x > y + 10)
4:          return ERROR;     // bug
5:      return 1;
    }
6:  return 0;
}
```

**Step-by-step symbolic run** with x = α, y = β:

| Step | Line | Symbolic state | Path condition (PC) |
|---|---|---|---|
| 1 | z = 2*y | x=α, y=β, z=2β | true |
| 2 | if (z == x) → **fork** | | |
| 2a | true branch | | 2β = α |
| 2b | false branch → line 6 | | 2β ≠ α → **Path A ends, return 0** |
| 3 | if (x > y + 10) → **fork** | | |
| 3a | true → line 4 | | 2β = α ∧ α > β + 10 → **Path B: ERROR** |
| 3b | false → line 5 | | 2β = α ∧ α ≤ β + 10 → **Path C: return 1** |

**Solve each PC (this is what the SMT solver does):**
- Path A: 2β ≠ α → e.g. α = 1, β = 0 → **Test: x=1, y=0, expected 0**
- Path B: substitute α = 2β into α > β + 10 → 2β > β + 10 → **β > 10** → β = 11, α = 22 → **Test: x=22, y=11 → ERROR found!**
- Path C: 2β ≤ β + 10 → β ≤ 10 → β = 0, α = 0 → **Test: x=0, y=0, expected 1**

### Reasoning: why this is powerful
1. **3 tests cover all 3 paths**, i.e. 100% path coverage, generated automatically.
2. The bug needs x = 2y **and** y > 10. Random testing would almost never hit that.
3. Each path = one test case in **your exact Jira format**:

| Jira field | Symbolic execution |
|---|---|
| Precondition | Path condition |
| Input | Solver's answer (model) |
| Expected output | What that path returns |

### Key words
- **Path condition:** AND of all branch conditions on a path
- **Feasible path:** PC is satisfiable (the solver finds values). **Infeasible:** UNSAT, no input can follow it (skip it!)
- **SMT solver:** "Satisfiability Modulo Theories". It decides if a formula with integers/arrays/bit-vectors has a solution
- **Dynamic Symbolic Execution (DSE) / concolic:** run with real values *and* symbols together (KLEE is DSE)

### 🎤 Say it to her
> "I worked out a small example by hand: with `z = 2y; if (z == x) if (x > y+10) error`, symbolic execution gives three path conditions, and solving them gives three tests, including x=22, y=11 which hits the error. That mapped directly to how I wrote test cases: the path condition is like my precondition, and the solver's answer is the input."

---

# LESSON 3: KLEE and the big problem, path explosion

### The idea
**KLEE** (Cadar et al., OSDI 2008) is the most famous symbolic execution tool. You mark inputs as symbolic, compile C to **LLVM IR** (bitcode) with Clang, and KLEE explores paths and outputs test cases.

```c
int x;
klee_make_symbolic(&x, sizeof(x), "x");   // tell KLEE: x is symbolic
```

### The problem: path explosion
Every `if` can **double** the number of paths.
- 10 ifs in sequence → 2¹⁰ = **1,024 paths**
- 30 ifs → 2³⁰ ≈ **1 billion paths**
- A **loop** with an `if` inside running n times → 2ⁿ paths; an unbounded loop → **infinite** paths

### Reasoning
Most of these paths do **the same thing for the property we care about**. Exploring all of them is wasted work. *If we could recognise "this path is basically the same as one I already checked", we could skip it.* That is exactly TracerX's idea.

### 🎤 Say it to her
> "The main limitation of KLEE is path explosion, where the paths grow exponentially with branches. From your slides I understood that TracerX addresses this not by exploring faster, but by **learning from explored paths and skipping redundant ones**."

---

# LESSON 4: TracerX, learning and pruning with interpolants ⭐ (MOST IMPORTANT)

### The idea in one line
After exploring a subtree and finding it safe, TracerX **writes down a general reason why it was safe** (the **interpolant**). Later, if it reaches **the same program point** in a state that satisfies that reason, it **skips the whole subtree** (**subsumption**).

The slide calls this **"1: LEARN, 2: PRUNE"**.

### Her example from the KLEE'24 slides (work through it slowly)
```c
x = 0;
if (b1) x += 3; else x += 2;     // branch 1
if (b2) x += 5; else x += 7;     // branch 2
if (b3) x += 9; else x += 14;    // branch 3
assert(x <= 24);                 // target: can this fail?
```
b1, b2, b3 are unknown (symbolic). Question: **can the assert ever fail?**

**Without TracerX (plain KLEE):** 2 × 2 × 2 = **8 paths**, check each:

| b1 | b2 | b3 | x | x ≤ 24? |
|---|---|---|---|---|
| +3 | +5 | +9 | 17 | ✔ |
| +3 | +5 | +14 | 22 | ✔ |
| +3 | +7 | +9 | 19 | ✔ |
| +3 | +7 | +14 | **24** | ✔ (largest possible) |
| +2 | +5 | +9 | 16 | ✔ |
| +2 | +5 | +14 | 21 | ✔ |
| +2 | +7 | +9 | 18 | ✔ |
| +2 | +7 | +14 | 23 | ✔ |

All safe. But we did 8 checks.

**With TracerX (depth-first + learning):**

**Step 1.** Go down the first path: b1 → x=3, b2 → x=8, then both b3 children: 8+9=17 ✔, 8+14=22 ✔.

**Step 2. LEARN at the node just before branch 3** (where x = 8). Ask: *what is the weakest condition on x here so that BOTH b3 branches stay safe?*
- b3 true: need x + 9 ≤ 24 → x ≤ 15
- b3 false: need x + 14 ≤ 24 → x ≤ 10
- Both: x ≤ 15 AND x ≤ 10 → **interpolant: x ≤ 10**

Note: we did **not** write "x = 8" (the exact state). We wrote **x ≤ 10**, which is more general. This is the trick!

**Step 3.** Backtrack to the other b2 branch: x = 3 + 7 = **10**. Same program point (before branch 3). Is **10 ≤ 10**? **Yes → SUBSUMED.** Skip the subtree, no need to check +9 and +14. *(Slide: "⟨8b⟩ context contains x = 10. It is subsumed with the tree interpolant from ⟨8a⟩: x ≤ 10.")*

**Step 4. LEARN one level up**, at the node before branch 2 (where x = 3). What must x be so both b2 branches lead to a state with x ≤ 10?
- b2 true: x + 5 ≤ 10 → x ≤ 5
- b2 false: x + 7 ≤ 10 → x ≤ 3
- Both → **interpolant: x ≤ 3**

**Step 5.** Backtrack to the b1 false branch: x = 0 + 2 = **2**. Before branch 2, is **2 ≤ 3**? **Yes → SUBSUMED.** The whole right half of the tree (4 paths) is skipped! *(Slide: "⟨5b⟩ context contains x = 2. Subsumed with the tree interpolant from ⟨5a⟩: x ≤ 3.")*

**Result:** only **2 leaf paths** fully explored instead of **8**. In real programs with hundreds of branches, this saving is enormous.

### Reasoning: WHY generalise (x ≤ 10 instead of x = 8)?
- If we stored the **exact** state (x = 8), the other path (x = 10) would **not match** and we couldn't prune.
- If we stored something **too weak** (e.g. "true", meaning anything is safe), it would be **wrong**, because x = 11 before branch 3 would make x + 14 = 25 > 24 and fail.
- The **best** interpolant is the **most general condition that is still guaranteed safe**. That is called the **weakest precondition** (Lesson 5).

> **More general interpolant → more states match → more pruning → faster.**
> **But it must still be correct (sound) → never skip a path that could fail.**

This balance is the heart of her research.

### Where does the name "interpolant" come from? (if she asks)
In logic, given A (what we know on the path) and B (the bad condition), where A ∧ B is impossible, an **interpolant** I is a formula **between** them: A implies I, and I ∧ B is impossible, and I only uses shared variables. It "interpolates" between the path facts and the error, so it's a summary of *why* the error can't happen.

### Results (from her slides): read them like a researcher
- Benchmark: **RERS 2012 Challenge** C programs, **1159 targets** (reachability goals), **1 hour** time limit each
- **TracerX-WP found 348** targets, **KLEE 245**, **CBMC 117**
- TracerX-WP **29.59× faster than KLEE**, **66.37× faster than CBMC**
- How to read this: computing interpolants has **overhead** (extra work at every backtrack), but the **pruning saves far more** than it costs. The TracerX arXiv abstract says the same: *"despite the overhead of computing interpolants, the pruning… often brings significant overall benefits."*
- **CBMC** = bounded model checking (static symbolic execution; it unrolls loops to a fixed bound and encodes the whole program as one big formula). Very different approach.
- Note the TracerX paper says *"our focus is verification"*: proving a target is **reachable OR unreachable**. KLEE mainly finds bugs. TracerX can also **prove** a bug **cannot** happen, because if the whole tree is explored or subsumed with no error, the program is proven safe for that target.

### 🎤 Say it to her
> "The example in your KLEE workshop slides helped me understand interpolation. After exploring the x+=5 path, TracerX learns x ≤ 10 rather than the exact x = 8, and that generalisation is what lets the x+=7 path, with x = 10, be subsumed. Then x ≤ 3 one level up prunes the entire b1-false half. So only 2 of 8 paths are fully explored. I found it interesting that the key is choosing an interpolant that is **as general as possible while still being safe**."

**Then ask her:** *"How does TracerX decide the interpolant when the weakest precondition gets too complex? I saw on the slides that it uses an approximation."* (This leads naturally into Lesson 5, and she'll enjoy explaining it.)

---

# LESSON 5: Weakest Precondition (WP)

### The idea
**WP(S, Q)** = the **weakest** (most general) condition that must hold **before** statement S so that condition Q holds **after** it.
- "Weakest" = allows the most states = most general.

### Rule 1: Assignment, just substitute
**WP(x = e, Q) = Q with x replaced by e**

| Statement | Post Q | WP | Reasoning |
|---|---|---|---|
| x = z + 2 | x ≤ 15 | **z ≤ 13** | z + 2 ≤ 15 *(her slide example)* |
| x = x + 14 | x ≤ 24 | **x ≤ 10** | x + 14 ≤ 24 (Lesson 4!) |
| y = 2 * x | y > 10 | **x > 5** | 2x > 10 |
| x = x - 1 | x ≥ 0 | **x ≥ 1** | x − 1 ≥ 0 |

### Rule 2: Sequence, go backwards
WP(S1; S2, Q) = WP(S1, WP(S2, Q))
Example: `x = x + 3; x = x * 2;` with post x ≤ 20:
- WP(x = x*2, x ≤ 20) = 2x ≤ 20 = x ≤ 10
- WP(x = x+3, x ≤ 10) = x + 3 ≤ 10 = **x ≤ 7**
- Check: x = 7 → 10 → 20 ✔. x = 8 → 11 → 22 ✘. Correct!

### Rule 3: If-statement, both branches
WP(if B then S1 else S2, Q) = **(B → WP(S1,Q)) ∧ (¬B → WP(S2,Q))**

### Why exact WP is a problem (her slide's point)
With many ifs, WP becomes a big **OR of cases** ("if b1 and not b2 then …, or if b2 then …"). That is **exponential** in size, which is as bad as path explosion itself! Her slide: *"WP is exponentially disjunctive. Challenge is to obtain a conjunctive approximation."*

- **Disjunctive** = lots of ORs = expensive for the solver
- **Conjunctive** = a list of ANDs = cheap, easy to check subsumption

### Her approximation (the "heart of TracerX", per the slide)
At an `assume(B)` (a branch condition), with incoming context C and needed post ω, she splits C into **independent pieces** (pieces that share no variables, an idea from **separation logic**) and puts each into one of 3 buckets:

| Bucket | What it is | Action | Why |
|---|---|---|---|
| **Target independent** | constraint unrelated to both the branch B and the target ω | **Delete it** (replace with true) | Doesn't affect safety, so removing it makes the interpolant more general |
| **Guard independent** | constraint unrelated to B, but related to ω | **Replace it with the needed part of ω** | ω is what's actually needed, which is weaker than the exact fact |
| **Remainder** | constraint tangled with B | **Keep as is** | Computing the exact WP here is hard, so keep it (safe but less general) |

**Small example:**
Context C: `y == 7  ∧  w == 3  ∧  z == 5`. Branch: `assume(x > z − 2)`. Needed after: `x > 0 ∧ w ≥ 0`.
- `y == 7`: y appears nowhere else → **target independent → drop**
- `w == 3`: not in the branch, but the target needs `w ≥ 0` → **guard independent → replace with w ≥ 0** (more general than w == 3)
- `z == 5`: z is in the branch → **remainder → keep z == 5**
- Interpolant: `w ≥ 0 ∧ z == 5`. This is much more general than the original, so more future states will be subsumed.

Her slide calls finding this a kind of **abduction problem** (finding a hypothesis C̄ that explains/guarantees the result).

### 🎤 Say it to her
> "I understood that the ideal interpolant is the weakest precondition, for example wp(x = z + 2, x ≤ 15) is z ≤ 13, but with many branches the exact WP becomes exponentially disjunctive. So TracerX computes a conjunctive approximation by partitioning the context into independent parts: dropping what's irrelevant, replacing guard-independent parts with what the target actually needs, and keeping the rest. It's a trade-off between precision and cost."

---

# LESSON 6: MC/DC (Modified Condition/Decision Coverage)

### The idea
For safety-critical software (aircraft, **DO-178C Level A**), you must show that **every condition in a decision independently affects the outcome**.

Terms:
- **Decision:** the whole boolean expression in an `if`, e.g. `A && (B || C)`
- **Condition:** each atomic part: A, B, C

### Why not simpler coverage? (reasoning)
`if (A && B)`:
- **Branch coverage** needs only 2 tests: (T,T) → true, (F,F) → false. But in (F,F) we never learn whether **B** matters at all! If the code wrongly had `A && true`, these tests would still pass.
- **All combinations** need 2ⁿ tests. 20 conditions = 1 million tests. Too many.
- **MC/DC** is the middle ground: about **n + 1 tests**, and each condition is proven to matter.

### Worked example (practise this, she may ask you to do one)
Decision: **D = A && (B || C)**

Find, for each condition, a **pair of tests** where only that condition changes and the outcome changes:

| Test | A | B | C | D |
|---|---|---|---|---|
| T1 | T | T | F | **T** |
| T2 | F | T | F | **F** |
| T3 | T | F | F | **F** |
| T4 | T | F | T | **T** |

- **A independently:** T1 vs T2 (only A changed, D changed T→F) ✔
- **B independently:** T1 vs T3 (only B changed, D changed) ✔
- **C independently:** T4 vs T3 (only C changed, D changed) ✔

**4 tests = n + 1** for 3 conditions (instead of 2³ = 8).

### Her paper: "Toward Optimal MC/DC Test Case Generation" (ISSTA 2021)
(Godboley, Jaffar, Maghareh, **Dutta**)

What we can say safely from the title and the team's work: it generates MC/DC test cases using **their symbolic execution tooling (TracerX line of work)**. Reasoning about why symbolic execution fits:
- Each MC/DC requirement ("a test where A=T, B=F, C=F") is a **target to reach**, with its own path condition, so the solver can find the input.
- Some requirements are **impossible** in a real program (e.g. if earlier code guarantees B is always true). A normal test generator would waste time forever on them. A **verification-focused** tool like TracerX can try to **prove them unreachable** and stop.
- That's likely why "**optimal**" is in the title: cover what's coverable and recognise what's not.

⚠️ **Don't state those details as facts from the paper** (we only know the title). Instead, **ask her**:
> "I saw your ISSTA 2021 paper on optimal MC/DC test generation. I understood MC/DC needs each condition to independently affect the decision, about n+1 tests. Does 'optimal' refer to also proving which MC/DC requirements are infeasible, using TracerX's ability to show unreachability?"

That's a smart question. Even if the answer is "partly" or "no", she'll see you're thinking at the right level.

---

# LESSON 7: Fault Localization, her PhD work ⭐

### The idea
Testing tells you **that** there is a bug (a test failed). **Fault localization (FL)** tells you **where** the bug is: it ranks code lines from most to least suspicious.

### Spectrum-Based Fault Localization (SBFL): worked example
```python
L1: def abs_diff(a, b):
L2:     if a > b:
L3:         return a - b
L4:     else: return a - b        # BUG! should be b - a
```

Tests (✔ = pass, ✘ = fail). Mark which lines each test executes:

| Test | Input | Expected | Got | Result | L1 | L2 | L3 | L4 |
|---|---|---|---|---|---|---|---|---|
| t1 | (5,3) | 2 | 2 | ✔ | ● | ● | ● | |
| t2 | (3,5) | 2 | −2 | **✘** | ● | ● | | ● |
| t3 | (7,1) | 6 | 6 | ✔ | ● | ● | ● | |
| t4 | (2,2) | 0 | 0 | ✔ | ● | ● | | ● |

Totals: **1 failing test**, **3 passing tests**.

For each line, count:
- **ef** = failing tests that execute it
- **ep** = passing tests that execute it

| Line | ef | ep | **Ochiai** = ef / √(totalFail × (ef + ep)) | **Tarantula** = (ef/F) / ((ef/F) + (ep/P)) |
|---|---|---|---|---|
| L1 | 1 | 3 | 1/√(1×4) = **0.50** | 1 / (1 + 1) = **0.50** |
| L2 | 1 | 3 | **0.50** | **0.50** |
| L3 | 0 | 2 | **0** | **0** |
| L4 | 1 | 1 | 1/√(1×2) = **0.71** | 1 / (1 + 0.33) = **0.75** |

**Ranking: L4 is most suspicious → correct, that's the bug!**

### Reasoning: why does this work?
- A line executed by **failing** tests is suspicious.
- A line also executed by **many passing** tests is less suspicious ("it ran fine many times").
- L1 and L2 run in every test, so they're not informative. L4 runs in the failing test and only one passing test → top.
- Notice t4 passes **even though it runs the buggy line** (when a = b, a − b = b − a = 0). This is called **coincidental correctness**, and it's a known weakness of SBFL. It's one reason researchers combine SBFL with other techniques.

### Her approaches (from her publication titles, so you know the landscape)
| Her paper | Idea (simple) |
|---|---|
| **Hierarchically localizing software faults using DNN** (IEEE Trans. Reliability, 2019) | Use a deep neural network, and localize **hierarchically**: as the title says, narrow down level by level (e.g. find the suspicious function first, then statements inside it) instead of ranking every line in a huge program |
| **Combi-FL** (J. Computer Languages, 2021) | **Combine** neural network + SBFL, using **mutation analysis** |
| **MSFL: Mutation-Spectra** (LASD 2021, **Best Paper**) | Combine mutation-based and spectrum-based information |
| **FTFL: Fisher's test-based FL** (ISSE 2021) | Use a **statistical test** (Fisher's exact test) to check whether executing a line is significantly associated with failure |
| **Ensemble classifier FL** (QR2MSE 2019, **Best Paper**) | Combine several ML classifiers |
| BP neural network FL using function and branch coverage | Neural network trained on coverage |

**Mutation-based FL idea (simple):** make small changes ("mutants") to each line, e.g. `a - b` → `b - a`. If mutating a line makes **failing tests pass**, that line is likely the bug. In our example, mutating L4 to `b - a` fixes t2, so L4 is strongly suspicious.

**Neural-network FL idea (simple):** train a network where **input = which lines a test covered** (a 0/1 vector) and **output = pass/fail**. Then feed a "virtual test" that covers **only line i**. The network's predicted failure probability = suspiciousness of line i.

**Fisher's test idea (connects to her statistics course!):** build a 2×2 table for each line: (executed / not executed) × (pass / fail). Fisher's exact test gives a p-value for whether executing that line is associated with failure. Small p-value → suspicious.

### 🎤 Connect it to YOUR throttling work (very impressive if said well)
> "When I learned about spectrum-based fault localization from your earlier work, I realised my throttling analysis was a manual version of the same idea. I compared the 'failing' time windows, where throttling happened, with the 'passing' ones, and looked for what was common to the failing ones: all integrations running under the single admin user. Splitting into four windows instead of two was like getting finer-grained spectra. Two windows mixed the good and bad periods, so the signal got diluted."

This is a **strong, genuine connection**. Practise it.

---

# LESSON 8: Loops, "Incremental and Unbounded Loop Analysis" (SPLASH 2025)

### Why loops are the hardest problem
```c
int i = 0, s = 0;
while (i < n) {      // n is symbolic, so how many iterations?
    s = s + 2;
    i = i + 1;
}
assert(s == 2 * n);
```
- Symbolic execution **unrolls** the loop: 0 iterations, 1 iteration, 2, 3, … **forever** if n is unbounded. It can never finish.
- **Bounded** approaches (like CBMC) only check up to k iterations, e.g. 10. They can miss bugs at iteration 11 and **can't prove** it's safe for all n.

### Key concept: loop invariant
A **loop invariant** is a property true **before the loop, and after every iteration**.
Here: **s == 2 * i**
- Before: s = 0, i = 0 → 0 == 0 ✔
- If s == 2i before an iteration, after it s' = s+2 = 2i+2 = 2(i+1) = 2i' ✔
- At exit: i == n (loop condition false), so s == 2n → **assert proven for ALL n**, without unrolling forever!

That's what **unbounded** means: proving something for **any** number of iterations.

### "Incremental" (reasoning about the word)
Rather than starting from scratch, reuse what was learned in earlier iterations (like TracerX reuses interpolants) to build up the proof step by step. Her talk titles link it to TracerX ("TracerX for Incremental Loop Analysis", 2024).

⚠️ We couldn't access the paper's abstract, so **don't claim details**. **Ask her instead:**
> "I saw your SPLASH 2025 paper on incremental and unbounded loop analysis. From what I understand, loops make symbolic execution never terminate, and bounded checking can't prove safety for all iterations. Does the incremental approach reuse interpolants learned from earlier unrollings to eventually find something like a loop invariant?"

### Connect to LLMs (her new direction)
Finding loop invariants is hard for tools, but **LLMs are surprisingly good at guessing them**, though they can be wrong. A natural combination: **the LLM guesses an invariant, the verifier checks it**. If you mention this, it shows you understand where her two directions meet.

---

# LESSON 9: LLMs + Program Analysis (her current direction)

### The idea: two tools with opposite strengths
| | LLMs | Program analysis (symbolic execution, verification) |
|---|---|---|
| Strength | Understands natural language, intent, messy code; fast; creative guesses | **Precise, provably correct** |
| Weakness | **Hallucinates**, no guarantees | Doesn't scale (path explosion), can't understand intent |

**Combine them: the LLM proposes, the analyzer verifies.**

### Examples of combinations
1. **LLM writes test drivers/harnesses** (the code that sets up symbolic inputs for KLEE). Writing these by hand is tedious.
2. **LLM guesses loop invariants** → the verifier checks them (Lesson 8).
3. **LLM explains fault localization results** in plain English to a developer, or suggests a fix → re-run tests to confirm (**automated program repair**).
4. **LLM picks which paths to explore first** (search heuristic), and symbolic execution stays sound.
5. **LLM generates test oracles** (expected outputs) from requirement documents. The **oracle problem** is a big open problem in testing.

### 🎤 Connect to YOUR prototype
> "My monitoring prototype used an LLM to convert raw logs into structured JSON. What I learned from it is that the LLM is great at understanding unstructured text but sometimes produces wrong or missing fields, so the next step would be validating its output against a schema. I think that's the same principle as your direction: **use the LLM for what it's good at, and a precise, deterministic method to check it.**"

---

# THE SPEECH: "What I learned from your work" (2–3 minutes)

Practise this **out loud 3 times**. Change the words to your own; don't memorise it word-for-word.

> "Ma'am, after my last interview I realised I hadn't connected my experience to research, so I went through your work: your **KLEE Workshop 2024 slides on TracerX**, the **TracerX paper on arXiv**, and your **publication list**.
>
> What I understood is that your research has moved from **finding where bugs are**, fault localization in your PhD, to **automatically generating tests and proving programs safe** with symbolic execution, and now **combining LLMs with program analysis**.
>
> In symbolic execution, inputs are symbolic, each path gives a path condition, and the solver turns it into a test case. I noticed this is exactly the structure of the test cases I wrote at TCS: precondition, input and expected output, except it's generated automatically.
>
> The main problem is **path explosion**. I worked through the example on your slides: after exploring one subtree, TracerX learns the interpolant **x ≤ 10** rather than the exact x = 8. Because it's general, the next path with x = 10 is subsumed, and one level up **x ≤ 3** prunes the whole other half. So only 2 of the 8 paths are explored. The ideal interpolant is the weakest precondition, but that becomes exponentially disjunctive, so TracerX uses a conjunctive approximation that partitions the context into independent parts.
>
> I also learned about **spectrum-based fault localization**, and I realised my throttling analysis at TCS was a manual version of it. I compared the failing and normal time windows to find what was common to failures, which was all integrations running as one admin user.
>
> I'm still a beginner in this area, but I'd like to work on making testing more automatic and reliable, and I'm especially interested in how LLMs can help, for example in writing harnesses or guessing loop invariants, while tools like TracerX keep the results trustworthy."

---

# LIKELY FOLLOW-UP QUESTIONS (with reasoning answers)

**Q1. What is the difference between testing and verification?**
Testing runs some inputs and can show the **presence** of bugs but not their absence (Dijkstra's famous line). Verification **proves** a property for **all** inputs. TracerX does both: it generates tests, and if it explores or subsumes the whole tree without reaching the error, it proves the target unreachable.

**Q2. Why not just use random testing or fuzzing?**
Fuzzing is fast and finds shallow bugs well, but it struggles with **narrow conditions** like `x == 2*y && x > y + 10` (Lesson 2). Symbolic execution solves the condition directly. In practice they're combined (hybrid fuzzing).

**Q3. What if the SMT solver can't solve a path condition (e.g. non-linear math, hash functions)?**
That's a real limitation. **Concolic execution** helps: use the **concrete** value for the hard part (e.g. compute the hash concretely) and keep the rest symbolic. KLEE is dynamic symbolic execution partly for this reason.

**Q4. Is the interpolant always correct? What if pruning skips a real bug?**
The interpolant must be **sound**: it's derived from the actual paths explored (via weakest preconditions), so any state satisfying it is guaranteed to be safe for that subtree. The approximation in TracerX only makes it **less general** (keeps more constraints), never **wrong**. Less general = less pruning, not missed bugs.

**Q5. What is the trade-off in computing interpolants?**
Computing interpolants costs time at every backtrack (**overhead**). If the program has little redundancy, you pay the overhead with little pruning benefit. Her results show that on RERS benchmarks the benefit wins by a lot (348 vs 245 targets, about 29.6× faster than KLEE).

**Q6. Give an example of where your test case would map to a path condition.**
Use your CRM throttling retry: precondition "server returns 429 with Retry-After = 5", input "request from app user", expected "client waits 5 s then retries". In code: `if (status == 429) { wait(retryAfter); retry(); }`. The path condition `status == 429` is exactly the precondition.

**Q7. How would you automate testing of your Dynamics system?**
(From the first guide.) Playwright with Page Object Model + data-driven tests for UI; FakeXrmEasy/mocking for plugin unit tests; API tests for integrations; a load test for throttling; run everything in the Azure DevOps CI pipeline after each deployment.

**Q8. What's MC/DC and why is it used?**
Lesson 6. Every condition must be shown to independently affect the decision; about n+1 tests; required in avionics (DO-178C).

**Q9. What is coincidental correctness?**
A test executes the buggy line but still passes (like t4 with a = b in Lesson 7). It confuses SBFL because the buggy line gets "passing" credit.

**Q10. What would you like to research?**
Pick one, honestly:
- "Using LLMs to generate test harnesses or invariants for TracerX, with the tool verifying them."
- "Applying symbolic execution or fault localization ideas to enterprise/business-rule systems like the CRM systems I worked on, where testing is mostly manual today."

---

# SELF-TEST (cover the answers, solve, then check)

**1.** Find path conditions and test inputs:
```c
if (a > 5) { if (b == a - 2) return 1; return 2; } return 3;
```
> **Answer:** 
Path 1: a > 5 ∧ b = a − 2 → a=6, b=4 → returns 1.
Path 2: a > 5 ∧ b ≠ a − 2 → a=6, b=0 → returns 2.
Path 3: a ≤ 5 → a=0, b=0 → returns 3.


**2.** WP(x = 3*y + 1, x > 10) = ?
> **Answer:** 3y + 1 > 10 → 3y > 9 → **y > 3**

**3.** WP(x = x + 2; x = x * 3, x ≤ 30) = ?
> **Answer:** WP(x=x*3, x≤30) = x ≤ 10; WP(x=x+2, x≤10) = **x ≤ 8**. Check: 8 → 10 → 30 ✔

**4.** In the TracerX example, change the assert to `x <= 22`. What interpolant is learned before branch 3, and is the x = 10 path subsumed?
> **Answer:** Need x+9 ≤ 22 (x ≤ 13) and x+14 ≤ 22 (x ≤ 8) → interpolant **x ≤ 8**. The other path has x = 10 > 8 → **NOT subsumed**, so it must be explored, and indeed 10+14 = 24 > 22 → **bug found**. Pruning correctly refused to skip a buggy path, which shows soundness.

**5.** MC/DC tests for `A || B`?
> **Answer:** (F,F)→F, (T,F)→T [A matters], (F,T)→T [B matters]. **3 tests.**

**6.** In the SBFL table, if we add a failing test t5 = (1, 4) (covers L1, L2, L4), what's L4's new Ochiai score?
> **Answer:** Now totalFail = 2, L4: ef = 2, ep = 1 → 2 / √(2 × 3) = 2/2.45 ≈ **0.82**. L1: ef=2, ep=3 → 2/√(2×5) ≈ 0.63. L4 still top, with more confidence.

**7.** Give a loop invariant:
```c
i = 0; p = 1; while (i < n) { p = p * 2; i = i + 1; }
```
> **Answer:** **p == 2^i**. At exit i = n so p = 2ⁿ.

---

## One-page memory card
- **Her journey:** fault localization (PhD, IIT KGP, Rajib Mall & Pabitra Mitra) → symbolic execution / TracerX / MC/DC / loops (NUS, Joxan Jaffar) → LLM + program analysis (now)
- **Symbolic execution:** symbols → path conditions → SMT solver → tests. Problem: path explosion 2ⁿ
- **TracerX:** LEARN interpolant (general reason for safety) → PRUNE by subsumption. Example: x ≤ 10 subsumes x = 10; x ≤ 3 subsumes x = 2 → 2 of 8 paths
- **WP:** substitute for assignment; backwards for sequence. wp(x=z+2, x≤15) = z≤13. Exact WP is exponential → conjunctive approximation (drop / replace / keep)
- **Results:** RERS 2012, 1159 targets: TracerX-WP 348, KLEE 245, CBMC 117; 29.59× faster than KLEE
- **MC/DC:** each condition independently flips the decision; n+1 tests. A&&(B||C): TTF, FTF, TFF, TFT
- **SBFL:** Ochiai = ef/√(F·(ef+ep)). Buggy line = run by failing tests, few passing ones
- **Loops:** unbounded → need invariants. s == 2i style
- **LLM + PA:** LLM proposes, analyzer verifies
- **Your connections:** test case = path condition + input + oracle; throttling = manual fault localization; LLM-log prototype = LLM + validation
