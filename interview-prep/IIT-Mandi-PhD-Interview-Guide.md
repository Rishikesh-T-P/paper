# IIT Mandi M.Tech + PhD (Dual Degree) Interview Prep
### Target: Dr. Arpita Dutta (Software Testing, Symbolic Execution, Program Analysis, AI for SE)

> How to use this: Read **Part A** first (your story + her work). It matters most.
> Then go through **Part B** (fundamentals) in the order of the study plan.
> Say every answer **out loud** at least once. Speaking it is different from reading it.

---

## 0. Tonight's Study Plan (about 8–10 hours)

| Time | Block | What to do |
|---|---|---|
| 1 h | Part A1–A2 | Understand her work. Do the symbolic execution example by hand on paper. |
| 1 h | Part A3–A5 | Practise your intro, the "what I improved" answer and your 5 stories **out loud**. |
| 1.5 h | B1 Testing | Test design, coverage, MC/DC, writing test cases, automation |
| 1.5 h | B7 Complexity | Your weak spot. Work every example yourself. |
| 1 h | B3–B4 ML + Gradient | Gradient descent numeric example by hand |
| 45 min | B5 LLM + Agents | |
| 30 min | B6 Edge computing | |
| 45 min | B8–B9 DSA + OOP | Brush-up list, quick code |
| 30 min | B10 Stats | Her course is statistics, so she may ask |
| 15 min | Morning | Re-read A3–A5 and the cheat sheet at the end |

**Sleep at least 5–6 hours.** A tired brain does badly at reasoning questions.

---

# PART A: YOU AND HER

## A1. Who she is

- **Dr. Arpita Dutta**, Assistant Professor, SCEE, IIT Mandi (joined June 2026)
- PhD CSE, **IIT Kharagpur** (2021); M.Tech CSE, **NIT Rourkela** (2017)
- Senior Postdoc, **National University of Singapore**, with **Prof. Joxan Jaffar** (a well-known figure in constraint logic programming and symbolic execution)
- Research: **software testing and verification, symbolic execution, automated fault localization, program analysis, AI for software engineering (LLMs + program analysis)**
- Main tool: **TracerX**, an open-source symbolic execution engine built on KLEE (github.com/tracer-x)
- Teaches: **DS-313 Statistical Foundations for Data Science**

### Her papers you should know (one line each)

| Paper | Venue | What it is, in simple words |
|---|---|---|
| Toward Optimal **MC/DC** Test Case Generation (Godboley, Jaffar, Maghareh, Dutta) | ISSTA 2021 | Automatically generate the smallest set of tests that achieves MC/DC coverage (the coverage standard used for aircraft software) |
| **TracerX**: Pruning Dynamic Symbolic Execution with Deletion & Weakest Precondition Interpolation | FASE 2024 | Make symbolic execution faster by learning *why* a path is safe and skipping similar paths |
| TracerX-WP slides | KLEE Workshop 2024, Lisbon | Same idea. Results: 348 bugs found vs KLEE 245 vs CBMC 117, about 29.6× faster than KLEE |
| TracerX poster | ETAPS 2025 | Same line of work |
| **Incremental and Unbounded Loop Analysis** (Dutta, Jaffar) | SPLASH 2025 | Loops are the hardest part of symbolic execution because they can run forever. This is about analysing loops without unrolling them fully |
| Fault localization work (PhD, IIT KGP) | IEEE Trans. on Reliability, etc. | Given failing tests, automatically find **which line of code is buggy** (e.g. spectrum-based fault localization) |

Before the interview, open her **Google Scholar** (scholar.google.com/citations?user=wZHKDvAAAAAJ) and read the **titles** of her PhD-era papers. They will be on fault localization. Remember 2 titles.

---

## A2. Her research explained simply (with an example you can draw on a whiteboard)

### What is symbolic execution?

Normal testing runs a program with **concrete** inputs (x = 5).
Symbolic execution runs it with **symbolic** inputs (x = α) and follows **every branch**. At each `if` it records a **path condition**. At the end it asks an **SMT solver** (e.g. Z3, STP): "Give me an input that makes this path happen." That input **is a test case**.

```c
int f(int x, int y) {
    if (x > 10) {            // branch 1
        if (y == x * 2)      // branch 2
            assert(0);       // BUG
        return 1;
    }
    return 0;
}
```

Symbolic run with x = α, y = β:

| Path | Path condition | Solver gives test | Output |
|---|---|---|---|
| 1 | α ≤ 10 | x=0, y=0 | returns 0 |
| 2 | α > 10 ∧ β ≠ 2α | x=11, y=0 | returns 1 |
| 3 | α > 10 ∧ β = 2α | **x=11, y=22** | **BUG found** |

A random tester would almost never guess y = 2x exactly. Symbolic execution finds it in 3 paths.

**Link to your work:** each row is exactly a test case as you wrote them in Jira:
**precondition** (path condition) → **input** (solver model) → **expected output**.
*"Symbolic execution is basically automatic generation of the test cases I used to write by hand."* ← Say this line in the interview.

### The problem: path explosion
With n `if` statements there can be 2ⁿ paths. Loops make it infinite. KLEE (Cadar et al., OSDI 2008) is the standard tool, but it explodes on big programs.

### TracerX idea: learn and prune (interpolation)
1. Explore one path fully (depth first, like KLEE).
2. Coming back up (backtracking), compute an **interpolant**: a formula that says *why* this subtree was safe. Example: "as long as x ≤ 10 here, the assert can never fail below."
3. Later, if another path reaches **the same program point** with a state that satisfies the interpolant (e.g. x = 2 ≤ 10), it is **subsumed**: skip the whole subtree. It is already proven safe.

Example from her slides:
```
x = 0;
if (b1) x += 3 else x += 2
if (b2) x += 5 else x += 7
if (b3) x += 9 else x += 14
assert(x <= 24)
```
After exploring the x+=3 side, TracerX learns "x ≤ 3 at this point is safe". On the x+=2 side, x = 2 ≤ 3, so the **whole subtree is skipped**.

### Weakest precondition (WP)
WP(statement, post) = the weakest condition *before* a statement that guarantees `post` *after* it.
- Example from her slides: `wp(x = z + 2, x ≤ 15)` = `z + 2 ≤ 15` = **`z ≤ 13`**. (Substitute the right-hand side into the condition.)
- The exact WP is the best interpolant, but it becomes a huge OR of cases (exponential). TracerX builds a cheap **conjunctive approximation**, splitting the constraints into independent groups (an idea from separation logic) and dropping the ones that don't matter.

### MC/DC (Modified Condition/Decision Coverage), very likely to be asked
Required by DO-178C (avionics) for the most critical software.
Rule: **each condition must be shown to independently change the decision's outcome.**

`if (A && B)`:

| Test | A | B | Result |
|---|---|---|---|
| T1 | T | T | T |
| T2 | F | T | F ← only A changed vs T1, so A independently matters |
| T3 | T | F | F ← only B changed vs T1, so B independently matters |

n conditions need at least **n + 1** tests (here 3), compared with 2ⁿ for all combinations.
Compare: statement coverage ⊂ branch coverage ⊂ condition/decision ⊂ MC/DC ⊂ multiple-condition coverage.

### Fault localization (her PhD area)
Given passing and failing tests, rank code lines by suspiciousness.
**Spectrum-based (SBFL), Ochiai formula:**
`susp(s) = failed(s) / sqrt(totalFailed × (failed(s) + passed(s)))`
A line executed by many failing tests and few passing tests is suspicious.
**Link to you:** when you debugged throttling, you did manual fault localization. You compared what happened in "bad" windows vs "good" windows and found the cause (the shared admin user).

### LLM + program analysis (her new direction)
- LLMs can write tests and propose bug fixes, but they **hallucinate** and cannot *prove* anything.
- Symbolic execution and verification are **precise but slow** and don't scale.
- Combine them: the LLM proposes (test inputs, loop invariants, fixes) and the analyzer checks (solver, symbolic execution, test run). Examples: an LLM guessing **loop invariants** that a verifier then checks (ties to her loop-analysis paper), or an LLM generating test drivers/harnesses for KLEE.
- **Link to you:** your agentic monitoring prototype used an LLM to turn messy logs into structured JSON. That is the same pattern: **LLM for understanding unstructured data, a deterministic program for the decision.**

---

## A3. Your 2-minute introduction (adapt the words, keep the structure)

> "Good morning ma'am/sir. I'm ___, I completed my B.Tech in Computer Science in 2025 with a CGPA of 7.77.
> After that I worked for about a year at **TCS** on a **Microsoft Dynamics 365 CRM** project. My role was a mix of CRM development, Azure Data Factory pipelines moving data from SQL Server staging tables into Dataverse, deployments, and supporting the operations team.
>
> The work I'm most proud of was a **performance and throttling analysis**. Our system was hitting Dataverse API throttling limits. I analysed the logs, found that all plugins, flows and integrations were running under a **single admin user**, so they were all sharing one user's throttling quota. I proposed splitting them into **separate application users** and analysing load in **four time windows** instead of two. During performance testing I also found that one of our metrics was **invalid**: a 15-minute 'wait' was actually a user switching tabs, not a system delay, so I recommended excluding it from the criteria.
>
> That experience, along with writing test cases in Jira and talking with the automation team who use **Playwright**, made me realise that **testing and validation is where most of the real engineering effort goes, and that it is still largely manual**. I also built a small prototype that used an **LLM to convert logs into structured JSON** for monitoring.
>
> That's why your work on **automated test generation with symbolic execution and TracerX**, and your new direction of **combining LLMs with program analysis**, interests me. I want to work on making testing automatic and trustworthy."

---

## A4. "What have you improved since the last interview?" (they WILL ask)

Be honest. Say you messed up, then show concrete learning. **Only say things you actually did tonight.**

> "Honestly, I wasn't well prepared in the last round, especially on fundamentals and on connecting my experience to research. Since then I've done three things:
> 1. **I studied your research.** I went through the TracerX KLEE-workshop slides. I understand the basic idea: symbolic execution generates tests by solving path conditions, and TracerX prunes the tree using interpolants derived from weakest preconditions. I worked out the example with `x+=3 / x+=2` by hand. I also understand MC/DC from your ISSTA paper.
> 2. **I revised my weak area, time complexity.** (Be ready to analyse a loop on the spot.)
> 3. **I re-framed my industry work in testing terms.** For example, my throttling analysis was really a fault-localization and performance-testing problem, and my PT finding was an invalid **test oracle**: the pass/fail criterion itself was wrong.
>
> I know I still have a lot to learn, but I've learned that I learn fastest when I connect theory to a real system I've worked on."

---

## A5. Your 5 stories (STAR format: Situation, Task, Action, Result)

### Story 1: Throttling analysis (your strongest)

**Background facts (know these cold), Dataverse service protection API limits:**
Per **user**, per web server, in a **5-minute sliding window**:
1. **Number of requests**: 6,000
2. **Combined execution time**: 20 minutes (1,200 s)
3. **Concurrent requests**: 52

On hitting a limit you get **HTTP 429 Too Many Requests** with a **`Retry-After`** header. The correct client response is to wait that long and retry (**exponential backoff**). The limits are **per user**, which is why your fix worked.

- **S:** Production was facing throttling errors (429) and slow performance. The BA asked to categorise throttling into **2 windows: day and night**.
- **T:** Find the cause and recommend a fix.
- **A:**
  - I went further and used **4 windows**: (1) night batch window, (2) morning peak when users log in, (3) normal daytime, (4) normal night. *Why?* Two windows mix very different load patterns, so averages hide the real peaks. With 4 windows the spikes lined up with the batch jobs and the morning login surge.
  - I found that **all plugins, Power Automate flows and integrations ran as one admin user**. Since limits are per user, they all competed for a single quota of 6000 requests / 5 min.
  - Recommendation: **separate application users per integration/application**. That spreads load across quotas, isolates failures (one noisy job can't block others) and makes logs traceable per application.
- **R:** Throttling reduced (say what you actually observed; if you don't have a number, say "throttling errors reduced significantly and became traceable per application").
- **Research angle:** "This was essentially **fault localization by comparing good vs bad executions**, the same intuition as spectrum-based fault localization. Also, the 4-window choice is a **stratification** decision in statistics: you stratify by the variable that changes the distribution."

**Possible follow-ups:**
- *"Isn't splitting users just a workaround?"* → "Partly. The proper fix also includes **retry with Retry-After / exponential backoff**, **batching** (ExecuteMultiple), moving heavy work to off-peak, and reducing unnecessary calls. Separate users fixed the root cause of shared quota and gave isolation."
- *"How would you test that the fix works?"* → Write a **load test**: precondition = 52+ concurrent calls from one user vs from separate users. Expected: the single user gets 429, separate users don't. Monitor the 429 count per user per window before and after.

### Story 2: Performance-test validity (PT)

- **S:** In performance testing some transactions showed about 15-minute response times.
- **A:** I traced them and found the request was sent, but the **user had switched tabs or logged off**, so the response was never "received" by the measured session. The tool logged it as a 15-minute wait.
- **R:** I showed it was **not a system issue** and recommended excluding such cases from the acceptance criteria.
- **Research term:** this is a **test oracle problem** / **false positive**. The test said "fail" but the system was fine. It is also related to **flaky tests**. Say: *"A test is only as good as its oracle. Here the oracle was measuring human behaviour, not system behaviour."*

### Story 3: ADF pipeline (SQL Server staging → Dataverse)
- Azure Data Factory copies data from **SSMS/SQL Server staging tables** into **Dataverse**.
- Testing ideas: **row-count reconciliation** (source count = target count), **field-level validation** (sample records match), **null/mandatory checks**, **duplicate checks**, **lookup/reference integrity**, **idempotency** (re-running doesn't create duplicates).
- Link: large pipelines also hit throttling. That is why batch size and parallelism settings matter.

### Story 4: Agentic AI monitoring prototype
- **What you did:** fed logs to an LLM, got back **structured JSON** (e.g. `{timestamp, user, error_type, entity, severity}`), then displayed it in a readable dashboard.
- Be honest: *"It was a prototype, not production."*
- **Show you understand the limits and next steps** (this impresses researchers):
  - LLMs can **hallucinate** fields, so validate the output against a **JSON schema** and reject or retry on mismatch.
  - Use a **regex/parser first** for known formats and the LLM only for unstructured messages (cheaper, deterministic).
  - Make it truly **agentic**: the agent *decides actions* through tools. Loop: observe logs → classify → if throttling spikes, call a tool to fetch metrics → propose an action (alert / open a Jira ticket) → **a human approves**.
  - **Evaluate it**: build a small labelled set of logs and measure precision/recall of the extracted error types.
- **Link to her:** "LLM proposes, deterministic checker verifies. The same pattern as combining LLMs with program analysis."

### Story 5: Playwright automation (what you learned from testers)
- What they did: reusable functions where you **pass the element/button index or locator as a parameter**, and the function performs the click/fill. This keeps scripts generic and follows the company style guide.
- ⚠️ **Do NOT call this "dynamic programming"** in the interview. DP is an algorithm technique (memoization, overlapping subproblems). What they did is **parameterised / data-driven testing** and the **Page Object Model (POM)**. If you say "dynamic programming" a CS professor will think you don't know DP.
- Say: *"They used a Page Object Model with parameterised helper functions, and data-driven tests where test data comes from a file, following a style guide for locators and naming."*

### Story 6 (bonus): Your seminar on Glaze
- **Glaze** (University of Chicago, USENIX Security 2023) adds tiny, almost invisible **perturbations** to artwork so that AI image models **cannot learn the artist's style**. Its sister tool **Nightshade** (2024) goes further and **poisons** training data so models learn wrong associations.
- How it works: optimisation using **gradients**. Find a small change δ to the image (bounded so humans don't notice) that moves the image's **feature representation** toward a different style. This is an **adversarial example**.
- **Where it connects:**
  1. **Gradients**: it's gradient descent on the *input image* instead of the weights. A great bridge if they ask about gradients.
  2. **Testing ML systems**: adversarial examples are a way of *testing* the robustness of ML models. Testing and verifying neural networks is an active SE research area (e.g. tools like DeepXplore, neural-network verification). You can say: *"Just as symbolic execution searches for an input that breaks a program, adversarial attacks search for an input that breaks a model. One uses a solver, the other uses gradients."* ← strong line.

---

## A6. Experience ↔ her research mapping (one table to remember)

| Your experience | Research concept | Her work |
|---|---|---|
| Writing test cases (precondition, steps, input, expected output) | Test case = path condition + input + oracle | Symbolic execution auto-generates these |
| 3–4 Jira test cases, manual | Coverage, test adequacy | MC/DC test generation (ISSTA'21) |
| Throttling root cause | Fault localization | Her PhD work |
| 15-min PT false result | Test oracle problem, flaky tests | Testing & validation |
| LLM log → JSON prototype | LLM + deterministic validation | Her LLM + program analysis direction |
| Playwright parameterised tests | Test automation, data-driven testing | Automated testing |
| Glaze seminar | Adversarial inputs, gradient-based search | Testing ML / input generation |
| Night batch loops / big data loads | Scalability, path explosion analogy | TracerX pruning, loop analysis |

---

# PART B: FUNDAMENTALS

## B1. Software Testing

### Test case anatomy (what you already do; use the correct words)
| Field | Example: Create Account in CRM |
|---|---|
| Test ID | TC_ACC_001 |
| Title / Objective | Verify account is created with valid mandatory fields |
| **Preconditions** | User logged in with Sales role; environment = UAT; no duplicate account with same name |
| Test steps | 1. Open Accounts 2. Click New 3. Enter Name 4. Save |
| **Test data / Input** | Name = "Test Corp", Phone = "9876543210" |
| **Expected result** | Record saved; success notification; account visible in list |
| Actual result | (filled during execution) |
| Status | Pass / Fail |
| Postconditions | Delete test record (cleanup) |

### Levels and types
- **Levels:** Unit → Integration → System → Acceptance (UAT)
- **Functional vs non-functional** (performance, load, stress, security, usability)
- **Black-box** (spec-based, no code) vs **white-box** (code-based, coverage) vs grey-box
- **Regression testing:** re-run old tests after changes
- **Smoke** (does it start?) vs **sanity** (does the fixed part work?)
- **Static testing** (reviews, static analysis, no execution) vs **dynamic** (execute)
- **Verification** ("are we building the product right?" — matches the spec) vs **Validation** ("are we building the right product?" — meets the user's need). ← Very commonly asked.

### Black-box test design techniques
1. **Equivalence partitioning:** age field valid 18–60 → classes: <18, 18–60, >60. One test per class.
2. **Boundary value analysis:** test 17, 18, 19, 59, 60, 61. Bugs live at boundaries (`<` vs `<=`).
3. **Decision table:** combinations of conditions → actions.
4. **State transition:** e.g. order states New → Paid → Shipped; test valid and invalid transitions.

### White-box coverage criteria
- **Statement coverage:** every line executed at least once
- **Branch/decision coverage:** every `if` both true and false
- **Condition coverage:** each atomic condition true and false
- **MC/DC:** see A2
- **Path coverage:** every path (infeasible with loops, hence symbolic execution + pruning)

Example: `if (a > 0 && b > 0) x = 1;`
- Statement coverage: 1 test (a=1, b=1)
- Branch coverage: 2 tests (a=1, b=1) and (a=0, b=1)
- MC/DC: 3 tests (1,1)→T, (0,1)→F, (1,0)→F

### Important concepts
- **Test oracle:** the mechanism that decides pass/fail. The oracle problem = it's often hard to know the correct output.
- **Flaky test:** passes or fails without code change (timing, network, test order).
- **Mutation testing:** inject small bugs (change `<` to `<=`) and check that the tests catch them. The **mutation score** measures test-suite quality.
- **Test pyramid:** many unit tests, fewer integration tests, very few UI/E2E tests (slow and brittle).
- **Regression test selection / prioritisation:** run the most relevant tests first.
- **Fuzzing:** random or mutated inputs at high volume (AFL, libFuzzer). Compare: fuzzing is fast but shallow; symbolic execution is deep but slow. **Concolic testing** = concrete + symbolic (KLEE is a dynamic symbolic executor).

### "How would you automate this?" (answer template)
1. **What to automate:** stable, repetitive, high-value regression flows. Not one-time or highly changing UI.
2. **Tool:** Playwright (web UI), API tests (Postman / REST client), unit test framework (JUnit/pytest), and for Dynamics, **FakeXrmEasy** for plugin unit tests.
3. **Design:** Page Object Model, data-driven (test data in JSON/CSV/Excel), reusable helpers, a style guide for naming and locators.
4. **Run:** in a **CI/CD pipeline** (Azure DevOps / GitHub Actions) on every deployment.
5. **Report:** dashboard, screenshots and traces on failure, auto-create Jira bugs.
6. **Maintain:** stable locators (data-testid, not XPath by position), avoid hard sleeps, use auto-waits.

### Sample Playwright test (know roughly what it looks like)
```python
# pytest + Playwright (Python)
import pytest
from playwright.sync_api import Page, expect

class LoginPage:                       # Page Object Model
    def __init__(self, page: Page):
        self.page = page
    def login(self, user, pwd):
        self.page.fill("#username", user)
        self.page.fill("#password", pwd)
        self.page.click("button[type=submit]")

@pytest.mark.parametrize("user,pwd,expected", [      # data-driven
    ("valid_user", "valid_pwd", "Dashboard"),
    ("valid_user", "wrong_pwd", "Invalid credentials"),
    ("",           "any",       "Username is required"),
])
def test_login(page: Page, user, pwd, expected):
    page.goto("https://app.example.com/login")      # precondition
    LoginPage(page).login(user, pwd)                  # steps + input
    expect(page.get_by_text(expected)).to_be_visible()  # expected output (oracle)
```
Point out how this maps to precondition, steps, input and expected output. That's your format, automated.

### Practice: write test cases for these (likely questions)
- A **login page** (valid, invalid password, empty fields, SQL injection `' OR 1=1 --`, locked account after 3 tries, very long input, case sensitivity)
- A function `isLeapYear(y)` (2024 → T, 2023 → F, 1900 → F, 2000 → T, 0, negative)
- A **throttling retry** function: precondition = server returns 429 with Retry-After=5 → expected: client waits ≥5 s and retries; after N retries it gives up with an error
- A **triangle classifier** (classic!): equilateral, isosceles, scalene, invalid (0, negative, a+b ≤ c)

---

## B2. Symbolic execution words cheat sheet
- **Path condition:** conjunction of branch conditions along a path
- **SMT solver:** decides if a logical formula is satisfiable and gives a model (Z3, STP)
- **Path explosion:** exponential number of paths
- **Concolic:** run concrete + symbolic together
- **Interpolant:** a formula that summarises why something is unreachable or safe; used for pruning
- **Subsumption:** the current state is covered by an earlier learned interpolant, so skip it
- **Weakest precondition:** the weakest condition before a statement that guarantees the postcondition
- **Loop invariant:** a property true before and after every loop iteration
- **LLVM IR:** the intermediate code KLEE/TracerX execute (C → Clang → LLVM bitcode)

---

## B3. Machine Learning Fundamentals

- **Supervised** (labelled data: classification, regression), **Unsupervised** (clustering, PCA), **Reinforcement** (agent, reward).
- **Train / validation / test split:** train to fit, validation to tune hyperparameters, test for a final unbiased score.
- **Overfitting:** great on train, bad on test (memorised). Fixes: more data, regularisation (L1/L2), dropout, simpler model, early stopping, cross-validation.
- **Underfitting:** bad on both. The model is too simple.
- **Bias–variance tradeoff:** high bias = underfit, high variance = overfit.
- **Metrics:**
  - Accuracy = correct / total (misleading on imbalanced data)
  - **Precision** = TP / (TP + FP): of predicted positives, how many are right
  - **Recall** = TP / (TP + FN): of actual positives, how many we caught
  - **F1** = 2PR / (P + R)
  - For a bug detector: recall = bugs caught, precision = how many alarms are real
- **Your Titanic project, be able to explain:** problem = predict survival (binary classification). Features: Pclass, Sex, Age, Fare, Embarked. Steps: handle missing Age (fill with median), encode Sex (0/1), drop Name/Ticket, train **logistic regression / decision tree / random forest**, evaluate with accuracy. Insight: women and 1st class had a higher survival rate.
- **Linear regression:** ŷ = wx + b, loss = MSE = (1/n)Σ(y − ŷ)²
- **Logistic regression:** ŷ = sigmoid(wx + b) = 1/(1+e^−(wx+b)), loss = **cross-entropy**
- **Decision tree:** split on the feature with the best information gain / Gini. **Random forest** = many trees on random subsets, majority vote.
- **k-NN, k-means, SVM:** know a one-line definition of each.
- **Neural network:** layers of weighted sums + non-linear activation (ReLU, sigmoid), trained by **backpropagation + gradient descent**.

---

## B4. Gradient & Gradient Descent (work this by hand)

**Gradient** = vector of partial derivatives. It points in the direction of **steepest increase** of a function. To minimise loss, move **opposite** to the gradient.

**Update rule:** `w ← w − η · ∂L/∂w`  (η = learning rate)

**Worked example:** minimise L(w) = (w − 3)². Derivative: dL/dw = 2(w − 3). Start w = 0, η = 0.1.

| Step | w | gradient 2(w−3) | new w = w − 0.1·grad |
|---|---|---|---|
| 0 | 0 | −6 | 0.6 |
| 1 | 0.6 | −4.8 | 1.08 |
| 2 | 1.08 | −3.84 | 1.464 |
| … | → 3 | → 0 | converges to minimum at w = 3 |

- **Learning rate too big** → overshoots or diverges. **Too small** → very slow.
- **Batch GD** (all data per step), **Stochastic GD** (1 sample), **Mini-batch** (e.g. 32 samples, most common).
- **Local minima / saddle points:** non-convex loss surfaces in neural nets.
- **Momentum / Adam:** smarter optimisers that use past gradients.
- **Vanishing gradient:** in deep nets with sigmoid, gradients become ≈0 in early layers. ReLU and residual connections help. **Exploding gradient:** gradient clipping.
- **Backpropagation** = chain rule applied layer by layer from the output back to the input.
- **Linear regression gradient:** for L = (1/n)Σ(wx+b−y)²: ∂L/∂w = (2/n)Σ(wx+b−y)x, ∂L/∂b = (2/n)Σ(wx+b−y)
- **Bridge to Glaze:** normal training = gradient of loss w.r.t. **weights**. Adversarial attack = gradient w.r.t. the **input** (e.g. FGSM: x' = x + ε·sign(∇ₓL)).

---

## B5. LLMs and Agentic AI

### LLM basics
- **Transformer** architecture (2017, "Attention Is All You Need")
- **Tokens:** text is split into sub-word pieces. The model predicts the **next token**.
- **Self-attention:** each token looks at all other tokens and weighs their relevance (Query, Key, Value; softmax(QKᵀ/√d)·V).
- **Pre-training** (huge text, next-token prediction) → **fine-tuning / instruction tuning** → **RLHF** (human preference alignment).
- **Context window:** maximum tokens the model can see at once.
- **Temperature:** randomness. 0 = deterministic-ish, higher = creative.
- **Hallucination:** confident but false output. Mitigations: **RAG**, validation, tool use, citations.
- **RAG (Retrieval-Augmented Generation):** retrieve relevant documents (via **embeddings** + vector search) and put them in the prompt.
- **Prompt engineering:** zero-shot, few-shot (examples in prompt), chain-of-thought.
- **Embeddings:** vectors representing meaning; similar text gives nearby vectors (cosine similarity).

### Agentic AI
- **Agent = LLM + tools + loop + memory.** The LLM decides which tool to call, observes the result and repeats until the goal is done.
- **ReAct pattern:** Reason → Act (tool call) → Observe → repeat.
- **Tools:** APIs, database queries, code execution, search.
- **Guardrails:** human-in-the-loop for risky actions, output validation, limits on actions.
- **Your prototype as an agent (how to describe the next version):**
  - Tools: `fetch_logs(time_window)`, `count_429_by_user()`, `create_jira_ticket()`
  - Loop: every 5 minutes → fetch logs → LLM classifies to JSON → schema-validate → if 429 count > threshold for a user → agent investigates (which flows ran?) → drafts an alert → human approves.
- **LLMs in testing (her area):** generate unit tests from code, generate test inputs, explain failures, suggest fixes (automated program repair), generate loop invariants. Problem: they can be wrong, so you **verify with execution or a solver**.

---

## B6. Edge Computing

- **Definition:** processing data **near where it is generated** (devices, gateways, local servers) instead of sending everything to a central cloud.
- **Why:** low **latency**, less **bandwidth**, **privacy** (data stays local), works with **intermittent connectivity**.
- **Cloud vs Fog vs Edge:** cloud = central data centre; fog = intermediate layer (gateways, local servers); edge = on/near the device.
- **Examples:** self-driving cars (can't wait for the cloud to brake), smart cameras doing on-device face detection, industrial IoT sensors, phones doing on-device speech recognition.
- **Edge AI challenges:** limited CPU, memory and battery → **model compression**: quantisation (32-bit → 8-bit), pruning, knowledge distillation; TinyML.
- **Federated learning:** train models across many devices without sending raw data. Only model updates (gradients/weights) go to the server, which averages them (FedAvg).
- **Testing edge systems (link to her area):** hard because of device heterogeneity, network failures and resource limits. You need testing under constrained resources, simulated network drops, etc.
- Your angle: *"My throttling work was about a shared central resource becoming a bottleneck. Edge computing addresses a similar problem at architecture level: distribute the work closer to the source."*

---

## B7. Time & Space Complexity (YOUR WEAK SPOT, spend time here)

### Big-O idea
How running time **grows** as input size n grows. Drop constants and lower terms: 3n² + 5n + 7 → **O(n²)**.
- **O** = upper bound (worst case), **Ω** = lower bound, **Θ** = tight bound.

### Growth order (memorise)
O(1) < O(log n) < O(√n) < O(n) < O(n log n) < O(n²) < O(n³) < O(2ⁿ) < O(n!)

### How to analyse code: the rules
1. **Sequential statements:** add them, keep the biggest. O(n) + O(n²) = O(n²)
2. **Loop:** (number of iterations) × (cost of body)
3. **Nested loops:** multiply
4. **Loop where i doubles or halves:** O(log n)
5. **Recursion:** write a recurrence and solve it

### Examples: cover the answers and try each one first
```python
# 1
for i in range(n):           # n times
    print(i)                 # O(1)
# → O(n)

# 2
for i in range(n):
    for j in range(n):
        print(i, j)
# → O(n²)

# 3
for i in range(n):
    for j in range(i):       # 0+1+2+...+(n-1) = n(n-1)/2
        print(i, j)
# → O(n²)   (still n², the half is a constant)

# 4
i = 1
while i < n:
    i = i * 2                # 1,2,4,8,... k steps until 2^k = n → k = log n
# → O(log n)

# 5
for i in range(n):           # n
    j = 1
    while j < n:             # log n
        j *= 2
# → O(n log n)

# 6
for i in range(n): pass      # n
for j in range(m): pass      # m
# → O(n + m)   (different inputs = different variables!)

# 7
def fib(n):
    if n <= 1: return n
    return fib(n-1) + fib(n-2)
# → each call makes 2 calls → O(2ⁿ) time, O(n) space (recursion depth)
# With memoization (real dynamic programming!) → O(n)

# 8
def binary_search(a, x):     # halves the range each step
    lo, hi = 0, len(a)-1
    while lo <= hi:
        mid = (lo+hi)//2
        if a[mid] == x: return mid
        elif a[mid] < x: lo = mid+1
        else: hi = mid-1
    return -1
# → O(log n)
```

### Recurrences (common ones, memorise)
| Recurrence | Example | Result |
|---|---|---|
| T(n) = T(n/2) + O(1) | Binary search | O(log n) |
| T(n) = T(n−1) + O(1) | Linear recursion, factorial | O(n) |
| T(n) = 2T(n/2) + O(n) | **Merge sort** | O(n log n) |
| T(n) = T(n−1) + O(n) | Quick sort worst, selection sort | O(n²) |
| T(n) = 2T(n−1) + O(1) | Naive fib, Tower of Hanoi | O(2ⁿ) |
| T(n) = 2T(n/2) + O(1) | Tree traversal | O(n) |

**Master theorem** for T(n) = aT(n/b) + O(n^d):
- if d > log_b(a) → O(n^d)
- if d = log_b(a) → O(n^d log n)
- if d < log_b(a) → O(n^(log_b a))

Merge sort: a=2, b=2, d=1 → log₂2 = 1 = d → **O(n log n)** ✔

### Space complexity
Extra memory used. Recursion uses stack space = depth. Merge sort needs O(n) extra; quick sort O(log n) stack on average.

### Data-structure operation costs
| Structure | Access | Search | Insert | Delete |
|---|---|---|---|---|
| Array | O(1) | O(n) | O(n) | O(n) |
| Linked list | O(n) | O(n) | O(1) at head | O(1) given node |
| Stack / Queue | – | O(n) | O(1) | O(1) |
| Hash map | – | O(1) avg, O(n) worst | O(1) avg | O(1) avg |
| Balanced BST (AVL, Red-Black) | – | O(log n) | O(log n) | O(log n) |
| Unbalanced BST worst | – | O(n) | O(n) | O(n) |
| Heap | O(1) min/max | O(n) | O(log n) | O(log n) |

### Sorting
| Algorithm | Best | Average | Worst | Space | Stable |
|---|---|---|---|---|---|
| Bubble | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Selection | O(n²) | O(n²) | O(n²) | O(1) | No |
| Insertion | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Merge | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
| Quick | O(n log n) | O(n log n) | O(n²) | O(log n) | No |
| Heap | O(n log n) | O(n log n) | O(n log n) | O(1) | No |
| Counting | O(n+k) | O(n+k) | O(n+k) | O(k) | Yes |

Comparison-based sorting can't beat **O(n log n)** in the worst case.

### Graph
BFS / DFS: **O(V + E)**. Dijkstra with heap: **O((V + E) log V)**.

### Link to her research (nice point)
Path explosion is complexity: n branches → **2ⁿ paths**, exponential. TracerX's pruning attacks exactly this blow-up. *"Symbolic execution is exponential in the number of branches, which is why interpolation-based pruning matters."*

---

## B8. DSA brush-up list
Be able to code each in about 5–10 minutes and state its complexity:
- Reverse an array / string; check palindrome; two-sum (hash map, O(n))
- Reverse a linked list (iterative); detect a cycle (Floyd slow/fast pointers); find the middle node
- Valid parentheses (stack)
- Binary search (and variants)
- BFS / DFS on a graph; level-order traversal of a tree
- Height of a binary tree; inorder/preorder/postorder; check if BST
- Merge two sorted arrays/lists
- **Real DP:** Fibonacci with memo, climbing stairs, 0/1 knapsack idea, longest common subsequence idea.
  **DP = optimal substructure + overlapping subproblems, solved by memoization (top-down) or tabulation (bottom-up).**
- Kadane's algorithm (maximum subarray, O(n))

```python
# Reverse linked list: O(n) time, O(1) space
def reverse(head):
    prev = None
    while head:
        nxt = head.next
        head.next = prev
        prev = head
        head = nxt
    return prev

# Climbing stairs (DP): ways(n) = ways(n-1) + ways(n-2)
def climb(n):
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a + b
    return a          # O(n) time, O(1) space
```

---

## B9. OOP Concepts

**Class** = blueprint, **Object** = instance.

### 4 Pillars
1. **Encapsulation:** bundle data and methods; hide internal state (private fields + getters/setters). *Example: a BankAccount whose `balance` can only change via `deposit()`/`withdraw()`.*
2. **Abstraction:** show *what* it does, hide *how* (abstract classes, interfaces). *Example: you call `car.start()` without knowing engine internals.*
3. **Inheritance:** a child class reuses the parent (`Dog extends Animal`), an "is-a" relationship.
4. **Polymorphism:** same interface, different behaviour.
   - **Compile-time / overloading:** same method name, different parameters
   - **Run-time / overriding:** child redefines a parent method; resolved at runtime (dynamic dispatch)

```java
abstract class Shape {               // abstraction
    abstract double area();
}
class Circle extends Shape {         // inheritance
    private double r;                // encapsulation
    Circle(double r) { this.r = r; }
    @Override double area() { return Math.PI * r * r; }   // overriding
}
class Rect extends Shape {
    private double w, h;
    Rect(double w, double h) { this.w = w; this.h = h; }
    @Override double area() { return w * h; }
}
// Polymorphism:
Shape s = new Circle(2);  s.area();   // calls Circle.area at runtime
```

### Common questions
- **Abstract class vs Interface:** abstract class can have state + implemented methods + constructors; single inheritance. Interface = contract; a class can implement many (Java 8+ allows default methods).
- **Overloading vs Overriding:** see above.
- **Composition vs Inheritance:** "has-a" vs "is-a". Prefer composition for flexibility (Car *has an* Engine).
- **Constructor**, **`this`**, **`super`**, **static** (belongs to the class, not the object), **final**.
- **Access modifiers:** private, default/package, protected, public.
- **SOLID:**
  - **S**ingle responsibility: one class, one reason to change
  - **O**pen/closed: open for extension, closed for modification
  - **L**iskov substitution: a child must be usable wherever the parent is expected
  - **I**nterface segregation: many small interfaces instead of one big one
  - **D**ependency inversion: depend on abstractions, not concrete classes
- **Link to testing:** Page Object Model is OOP: each page is a class that **encapsulates** its locators and actions. **Dependency inversion** makes code testable: you can inject a **mock** (e.g. mock the Dataverse service in a plugin unit test).
- **Link to your CRM work:** Dynamics plugins implement the `IPlugin` **interface** with an `Execute(IServiceProvider)` method. That is polymorphism, because the platform calls `Execute` on whatever plugin class is registered.

---

## B10. Statistics basics (her course is Statistical Foundations for Data Science)
- **Mean, median, mode**; **variance** = average squared deviation; **standard deviation** = √variance
- **Normal distribution:** about 68% within 1σ, 95% within 2σ, 99.7% within 3σ
- **Probability:** P(A∪B) = P(A)+P(B)−P(A∩B); independence: P(A∩B) = P(A)P(B)
- **Conditional probability & Bayes:** P(A|B) = P(B|A)·P(A) / P(B)
- **Expected value:** E[X] = Σ x·P(x)
- **Distributions:** Bernoulli/Binomial (coin flips), Poisson (count of events per time, e.g. **API requests per minute!**), Normal, Uniform, Exponential (time between events)
- **Hypothesis testing:** H₀ (no effect) vs H₁; **p-value** = probability of seeing data this extreme if H₀ is true; p < 0.05 → reject H₀. Type I error = false positive, Type II = false negative.
- **Correlation ≠ causation.**
- **Link to throttling:** request arrivals per window can be modelled as **Poisson**. Your 4-window analysis = comparing distributions across strata. Use **percentiles (p95, p99)** for performance, not the average, because averages hide spikes.

---

## C. Questions YOU should ask at the end (pick 1–2)
1. "In TracerX, how do you see LLMs helping: for example in generating loop invariants or test drivers for symbolic execution?"
2. "Would a first-year student in your group start on extending TracerX, or on the LLM + program analysis direction?"
3. "Are there industrial or real-world benchmarks you'd like to apply this to? My background is in enterprise CRM systems, which have a lot of business-rule logic that is hard to test."

---

## D. How to handle questions you don't know
- Don't bluff. Say: *"I'm not sure about that, but here's how I would think about it…"* and reason step by step. Professors value reasoning more than memorised answers.
- If you know a related thing: *"I haven't studied X directly, but it seems related to Y, which I know is…"*
- Take a few seconds to think. Silence is fine.
- If you said something wrong, correct yourself: *"Actually, let me correct that…"* It shows honesty.

---

## E. Last-morning cheat sheet (read 15 minutes before)
- **Symbolic execution:** symbolic inputs → path conditions → SMT solver → test inputs. Problem: path explosion (2ⁿ).
- **TracerX:** learn interpolants (why safe) → subsume similar states → prune. WP: `wp(x=z+2, x≤15) = z≤13`. 348 vs KLEE 245 vs CBMC 117 targets; about 29.6× faster than KLEE.
- **MC/DC:** each condition independently affects the outcome; n+1 tests. A&&B → TT, FT, TF.
- **Verification vs validation:** built right vs right thing built.
- **Throttling:** 6000 requests / 20 min execution time / 52 concurrent, per user per 5-min sliding window → 429 + Retry-After. Root cause: single admin user. Fix: separate app users + backoff + batching. 4 windows > 2 windows.
- **PT finding:** invalid oracle (tab switch counted as 15-min wait).
- **Playwright:** POM + parameterised/data-driven tests. **NOT "dynamic programming".**
- **Glaze:** adversarial perturbation via gradients w.r.t. input. Like symbolic execution, it searches for inputs that break a system.
- **Gradient descent:** w ← w − η∇L. Example: (w−3)², w: 0 → 0.6 → 1.08 → … → 3.
- **Complexity:** nested loops multiply; halving gives log n; merge sort n log n; naive fib 2ⁿ.
- **OOP:** encapsulation, abstraction, inheritance, polymorphism; overloading vs overriding.
- **Edge:** compute near the data: latency, bandwidth, privacy. Quantisation, federated learning.
- **LLM:** transformer, attention, next-token prediction, hallucination → RAG/validation. **Agent** = LLM + tools + loop.

**You have real industry experience with real problems. That is valuable to a testing researcher. Connect everything back to testing. All the best!**
