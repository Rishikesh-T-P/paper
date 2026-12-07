# Her Research, Made EASY
### Simple words, everyday examples, small pictures

> Read this **first**. Once this makes sense, the detailed PDF ("Learn-Her-Research-Explained") will feel easy.
> Every topic has: 🧠 **Simple idea** → 🏠 **Everyday example** → 💻 **Code example** → 🎤 **What to say**

---

## The big picture in 3 lines

Dr. Arpita Dutta's research is about **bugs in software**:

1. **Where is the bug?** → *Fault Localization* (her PhD)
2. **Find bugs automatically and prove there are none** → *Symbolic Execution / TracerX* (her postdoc)
3. **Use AI (LLMs) to help with this** → *her new direction*

```
   PhD (IIT Kharagpur)          Postdoc (NUS Singapore)          Now (IIT Mandi)
 ┌────────────────────┐      ┌────────────────────────┐      ┌──────────────────┐
 │ WHERE is the bug?  │ ───▶ │ FIND bugs automatically│ ───▶ │ + AI / LLMs      │
 │ Fault Localization │      │ TracerX, MC/DC, loops  │      │ to help testing  │
 └────────────────────┘      └────────────────────────┘      └──────────────────┘
```

🎤 **Say:** *"Your work moved from finding where bugs are, to generating tests automatically and proving programs safe, and now to using LLMs with these tools."*

---

## 1. Test case: you already know this!

🧠 **Simple idea:** A test case = **situation + what you do + what should happen**.

🏠 **Everyday example (ATM):**

| Precondition | Input | Expected output |
|---|---|---|
| Account has ₹1000 | Withdraw ₹500 | Get ₹500, balance = ₹500 |
| Account has ₹1000 | Withdraw ₹2000 | "Insufficient balance" |
| Card is blocked | Insert card | "Card blocked" |

You did exactly this in Jira at TCS. ✅

**Problem:** You only test what **you can think of**. Bugs hide in cases nobody thinks of.

---

## 2. Symbolic Execution: the computer writes test cases for you

🧠 **Simple idea:** Instead of trying numbers one by one, the computer treats input as an **unknown "x"** (like algebra in school), follows **every road** in the code, and at the end **solves the equation** to get the test input.

🏠 **Everyday example: a maze.**
- Normal testing = walking the maze randomly and hoping to find the exit.
- Symbolic execution = looking at the **map**, writing down every turn, and calculating the exact route to every room.

💻 **Code example:**
```c
if (x > 10) {
    if (y == 2 * x)
        CRASH();        // bug
}
```

The computer draws a **tree** of all roads:

```
                 start
                   │
            is x > 10 ?
           /            \
        NO               YES
        │                 │
   Road 1: done     is y == 2x ?
                    /         \
                  NO           YES
                  │             │
            Road 2: done    Road 3: CRASH!
```

For each road, it writes the **conditions** and **solves** them, just like school algebra:

| Road | Conditions (path condition) | Solve → test input |
|---|---|---|
| 1 | x ≤ 10 | x = 0, y = 0 |
| 2 | x > 10 and y ≠ 2x | x = 11, y = 0 |
| 3 | x > 10 and y = 2x | **x = 11, y = 22 → finds the CRASH!** |

**Why this is great:** a human or a random test would almost never guess y = 22 exactly. The computer **calculates** it.

🎤 **Say:** *"Symbolic execution is like automatically writing my Jira test cases. The path condition is the precondition, and the solver's answer is the input."*

**Words to know:**
- **Path** = one road through the code
- **Path condition** = the rules you must follow to take that road
- **Solver (SMT solver, e.g. Z3)** = the calculator that finds numbers satisfying the rules
- **KLEE** = the most famous tool that does this (from 2008)

---

## 3. The big problem: too many roads (Path Explosion)

🧠 **Simple idea:** Every `if` **splits** the road into 2. So the roads **double** every time.

🏠 **Everyday example:** Folding paper. Fold once → 2 layers. Fold 10 times → 1,024 layers. Fold 30 times → 1 billion layers!

```
1 if   →  2 roads
2 ifs  →  4 roads
3 ifs  →  8 roads
10 ifs →  1,024 roads
30 ifs →  1,000,000,000 roads 😱
```

With a **loop**, the roads can be **infinite**.

**So KLEE gets stuck** on big programs. This is the problem her tool **TracerX** solves.

---

## 4. TracerX: learn once, skip many ⭐ (MOST IMPORTANT)

🧠 **Simple idea:** After checking one part of the tree, TracerX writes down a **simple rule** for *why* it was safe. Next time it reaches the same point and the rule is true, it **skips** that whole part. No need to check again.

**Two words:** **LEARN** the rule → **PRUNE** (cut/skip) the branches.

🏠 **Everyday example: a lift (elevator).**
A lift's safety limit is 500 kg. You tested it with 300 kg and it was fine.
- **Bad note:** "300 kg is safe." Now someone comes with 350 kg and you have to test again. 😩
- **Smart note:** "**Anything up to 500 kg** is safe." Now 350 kg? ✅ Skip the test. 400 kg? ✅ Skip.

**A general rule lets you skip more tests.** That's TracerX's whole trick.

💻 **Her example (from her KLEE 2024 slides):**
```c
x = 0;
if (b1) x = x + 3;  else x = x + 2;
if (b2) x = x + 5;  else x = x + 7;
if (b3) x = x + 9;  else x = x + 14;
check: x must be ≤ 24
```
3 ifs → **8 roads** normally.

**Step-by-step, like a story:**

**Step 1.** Take the first road: +3, then +5 → **x = 8**. Try both last options: 8 + 9 = 17 ✅, 8 + 14 = 22 ✅. Safe.

**Step 2. LEARN.** "At this point, what's the biggest x that is still safe?"
The worst case is adding 14: x + 14 ≤ 24 → **x ≤ 10**.
📝 Note: **"Here, if x ≤ 10, it's safe."** (Smart note, not "x = 8".)

**Step 3.** Next road: +3, then +7 → **x = 10**. Is 10 ≤ 10? **Yes!** ✂️ **SKIP**, no need to check.

**Step 4. LEARN one step up.** "Before the second `if`, what x is safe?"
The worst case is adding 7 and the result must be ≤ 10 → x + 7 ≤ 10 → **x ≤ 3**.
📝 Note: **"Here, if x ≤ 3, it's safe."**

**Step 5.** Other side: +2 → **x = 2**. Is 2 ≤ 3? **Yes!** ✂️ **SKIP the whole half** (4 roads)!

```
                        x = 0
                   /             \
              +3 (x=3)          +2 (x=2)
             note: x≤3          2 ≤ 3 ✂️ SKIPPED (4 roads)
            /         \
      +5 (x=8)       +7 (x=10)
     note: x≤10      10 ≤ 10 ✂️ SKIPPED
     /       \
  +9=17 ✅  +14=22 ✅
```

**Result: only 2 roads checked instead of 8!** In big programs, this saves hours.

**Her results (on real test programs, RERS 2012, 1159 targets):**

| Tool | Bugs/targets found in 1 hour |
|---|---|
| **TracerX** (hers) | **348** 🏆 |
| KLEE | 245 |
| CBMC | 117 |

And TracerX was **about 30× faster than KLEE**.

🎤 **Say:** *"In your slides, after checking the x = 8 road, TracerX learns the general rule x ≤ 10 instead of the exact x = 8. Because the rule is general, the x = 10 road is skipped, and one level up, x ≤ 3 skips the whole other half. So only 2 of 8 roads are checked. I understood that the key is making the rule as general as possible while still being correct."*

**Words to know:**
- **Interpolant** = the smart note / the learned rule
- **Subsumption** = "this case is already covered by my note, so skip it"
- **Pruning** = cutting off branches of the tree

---

## 5. Weakest Precondition: how to make the "smart note"

🧠 **Simple idea:** Start from the **goal** and work **backwards** to find the **widest** starting condition that still reaches the goal.

🏠 **Everyday example:** "I must reach the office by 10:00. The drive takes 30 minutes."
→ Work backwards: **leave by 9:30 or earlier**.
That's the weakest precondition: the **most freedom** you have while still reaching the goal.

💻 **The rule is easy: just replace (substitute).**

| Code line | Goal after it | Replace x with the right side | Weakest precondition |
|---|---|---|---|
| x = z + 2 | x ≤ 15 | z + 2 ≤ 15 | **z ≤ 13** *(her slide example)* |
| x = x + 14 | x ≤ 24 | x + 14 ≤ 24 | **x ≤ 10** *(the TracerX example!)* |
| y = 2 * x | y > 10 | 2x > 10 | **x > 5** |

**Two lines? Go backwards one by one:**
`x = x + 3;  x = x * 2;` goal: x ≤ 20
1. Last line first: 2x ≤ 20 → x ≤ 10
2. Then: x + 3 ≤ 10 → **x ≤ 7**
3. Check: 7 → 10 → 20 ✅. And 8 → 11 → 22 ❌. Correct!

**Her challenge:** with many `if`s, the exact rule becomes very long ("if this AND that OR this…"), which is too slow. So TracerX makes a **simpler, shorter version** of the rule:
- Facts that **don't matter** → **throw away**
- Facts where we only need part → **keep only the needed part**
- Facts that are complicated → **keep as is** (safe)

🏠 Like packing for a trip: throw out what you won't use, keep what you need.

🎤 **Say:** *"The best rule is the weakest precondition, but with many ifs it becomes too big. So TracerX makes a simpler approximation: dropping facts that don't matter and keeping the important ones."*

---

## 6. MC/DC: testing each condition fairly

🧠 **Simple idea:** If an `if` has several conditions, prove that **each one actually matters** by changing **only that one** and seeing the result change.

🏠 **Everyday example: a car starts only if (key is ON) AND (brake is pressed).**

| Test | Key ON | Brake pressed | Car starts? | What it proves |
|---|---|---|---|---|
| 1 | ✅ | ✅ | ✅ Yes | baseline |
| 2 | ❌ | ✅ | ❌ No | only the key changed → **key matters** |
| 3 | ✅ | ❌ | ❌ No | only the brake changed → **brake matters** |

**3 tests** for 2 conditions. Rule: **number of conditions + 1** tests.

**Why do we need it?** It's required for **aircraft software**. If a pilot's safety condition is accidentally ignored by the code, MC/DC tests will catch it.

**Compared to others:**
- Testing every combination: 2 conditions = 4 tests, 20 conditions = **1 million tests** ❌ too many
- MC/DC: 20 conditions = **21 tests** ✅

**Her paper:** "Toward Optimal MC/DC Test Case Generation" (ISSTA 2021) is about creating these tests **automatically** with their tools.

🎤 **Ask her (smart question):** *"In your MC/DC paper, does 'optimal' also mean the tool can prove that some MC/DC tests are impossible, so it doesn't waste time on them?"*

---

## 7. Fault Localization: finding WHERE the bug is (her PhD)

🧠 **Simple idea:** Look at which lines ran in **failing** tests versus **passing** tests. Lines that run mostly in **failing** tests are **suspicious**.

🏠 **Everyday example: who ate the cake?**
The cake went missing on 1 day out of 4.
- Riya was home on **all 4 days** → not very suspicious (she's always there)
- Aman was home **only on the cake day** plus 1 other day → **very suspicious!** 🕵️

💻 **Code example:**
```python
Line 1: def difference(a, b):
Line 2:     if a > b:
Line 3:         return a - b
Line 4:     else: return a - b      # BUG! should be b - a
```

| Test | Input | Result | Line 1 | Line 2 | Line 3 | Line 4 |
|---|---|---|---|---|---|---|
| t1 | (5, 3) | ✅ pass | ● | ● | ● | |
| t2 | (3, 5) | ❌ **fail** | ● | ● | | ● |
| t3 | (7, 1) | ✅ pass | ● | ● | ● | |
| t4 | (2, 2) | ✅ pass | ● | ● | | ● |

**Think like a detective:**
- Lines 1 and 2 run in **every** test → like Riya, always there, not informative
- Line 3 **never** runs in the failing test → innocent
- Line 4 runs in the failing test and only 1 passing test → **most suspicious** 🕵️ → it IS the bug ✅

**Score formula (Ochiai), if she asks:**
`score = (failing tests that ran the line) ÷ √(total failing × all tests that ran the line)`
- Line 4: 1 ÷ √(1 × 2) = **0.71** (highest)
- Lines 1, 2: 1 ÷ √(1 × 4) = **0.50**
- Line 3: **0**

**Her PhD improved this** using **neural networks**, **mutation** (changing code slightly to see what fixes the failure) and **statistics** (Fisher's test).

🎤 **YOUR BEST CONNECTION. Practise this one:**
*"When I studied fault localization from your work, I realised my throttling analysis at TCS was a manual version of it. I compared the bad time windows (with throttling) to the good ones and found what was common in the bad ones: everything was running as one admin user. Using 4 time windows instead of 2 was like getting more detailed data, because 2 windows mixed good and bad times together."*

---

## 8. Loops: the never-ending road

🧠 **Simple idea:** A loop can run 1 time, 2 times, 100 times… The tool can't check every number of times; it would never finish.

**Solution: a loop invariant** = a fact that stays **true every round** of the loop.

🏠 **Everyday example: climbing stairs, 2 steps at a time.**
Fact: **"steps climbed = 2 × number of jumps"**. True after 1 jump, 2 jumps, 100 jumps. Always!
So you don't need to check each jump. You **know** the answer for any number.

💻
```c
i = 0; s = 0;
while (i < n) { s = s + 2; i = i + 1; }
// Invariant: s == 2 * i  → at the end, s == 2 * n ✅ for ANY n
```

**Her paper:** "Incremental and Unbounded Loop Analysis" (SPLASH 2025). **Unbounded** = works for **any** number of loop rounds. **Incremental** = builds the answer step by step, reusing what it learned.

🎤 **Ask her:** *"Does the incremental loop analysis reuse what TracerX learned from earlier loop rounds to find something like a loop invariant?"*

---

## 9. LLMs + these tools (her new direction)

🧠 **Simple idea:** The AI is **fast and creative** but sometimes **wrong**. Her tools are **slow but always correct**. Use both together.

🏠 **Everyday example:** **A student and a teacher.**
- The student (LLM) quickly writes answers. Some are wrong.
- The teacher (TracerX / verifier) **checks** each answer.
- Together: fast **and** correct. ✅

**Examples:**
- The AI **guesses** a loop invariant → the tool **checks** if it's true
- The AI **writes** test code → the tool **runs** it and confirms
- The AI **explains** a bug in simple English to the developer

🎤 **Connect to YOUR prototype:** *"In my monitoring prototype, the LLM turned messy logs into JSON. Sometimes it could produce wrong fields, so the next step is to check its output with a fixed schema. That's the same idea: the AI suggests, and a precise method checks."*

---

## 10. Your short speech (practise OUT LOUD 3 times)

> "Ma'am, after the last interview, I went through your **KLEE workshop slides on TracerX** and the **TracerX paper on arXiv**, and looked at your publication list.
>
> I understood that symbolic execution treats inputs as unknowns, follows every path, and solves the conditions to get test inputs. **It's like automatically writing the test cases I used to write in Jira.**
>
> The problem is too many paths. In your example, TracerX learns a general rule, **x ≤ 10**, instead of the exact x = 8, so it can **skip** similar paths. Only 2 of 8 paths need checking.
>
> I also learned about **fault localization**, and I realised my **throttling analysis** at TCS was a manual version of it: comparing bad and good time windows to find the cause.
>
> I'm still a beginner, but I want to work on making testing automatic and reliable, especially how **LLMs can help** while tools like TracerX keep the results correct."

---

## 11. Quick self-check (answer in your head)

1. What does symbolic execution give you at the end? → **Test inputs, by solving path conditions**
2. Why does KLEE get stuck? → **Path explosion: roads double with every if**
3. What does TracerX learn? → **A general rule (interpolant) for why a part was safe**
4. Why x ≤ 10 and not x = 8? → **General rules let us skip more paths**
5. Weakest precondition of `x = z + 2` for goal `x ≤ 15`? → **z ≤ 13**
6. MC/DC tests for 3 conditions? → **4 (n + 1)**
7. How do you find the buggy line? → **Lines run by failing tests but few passing tests**
8. How do you handle a loop with no fixed end? → **A loop invariant**
9. LLM + tools idea? → **The LLM suggests, the tool checks**
10. Your best connection? → **Throttling analysis = manual fault localization**

---

## Remember these 5 things if you forget everything else

1. **Symbolic execution = the computer writes test cases by solving equations.**
2. **TracerX = learn a general rule, skip similar paths (x ≤ 10 skips x = 10).**
3. **MC/DC = change one condition at a time and show it matters (n + 1 tests).**
4. **Fault localization = lines that run in failing tests are suspicious → my throttling analysis.**
5. **LLM + tools = AI suggests, tool checks → my log-to-JSON prototype.**

**You can do this. Be honest, be curious, connect everything to your real work. All the best! 🙌**
