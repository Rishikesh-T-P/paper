# Q&A bank: Reservoir computing-based adaptive queue management (MINDS 2027)

3-minute slot: expect 2–3 questions. Repeat the question in one line, answer in 20–30 s, stop.
**Bold** = the one-line answer. The lines after it are for a follow-up.
Marked *(not in the paper)* = reasoning or background you can say, but present it as your view, not as a result.

---

## 1. The top 10 (most likely)

**Q1. How accurate is the β estimate in ns-3, with DCTCP?**
**We can't measure it directly: DCTCP's β = α_D/2 changes with marking and is not exposed. The 0.046 mean absolute error is on unseen fluid-model segments; in ns-3 the evidence is the network performance.**
RMSE 0.093, almost no bias; redrawing the reservoir under five seeds changes the error by less than 0.001.

**Q2. Trained on Compound TCP, tested on DCTCP: why does it transfer?**
**β sets only the depth of each cut, not its timing; any TCP with d(w) = βw has that shape, so one corpus covers them.**
This is argued from the model, not measured separately per variant. The training β range, 0.05–0.95, covers DCTCP's cut.

**Q3. Where does the extra loss come from?**
**UDP and short Cubic flows, which ignore marking. The DCTCP flows had negligible loss.**
The proposed AQM marks with ECN; a shorter queue leaves less room for unresponsive bursts.

**Q4. How is this different from [13]?**
**[13] assumed a fixed β and a per-host cwnd estimate. Here β may change over time and is estimated from aggregate router data only.**

**Q5. Why an ESN, not an LSTM or a transformer?**
**Only the linear readout is trained, in closed form: one ridge regression, no back-propagation. A modest corpus suffices, with little risk of overfitting.**
Training takes about 28 s on one CPU core.

**Q6. What is the overhead at the router?**
**Training is once, offline (about 28 s). Each estimate takes under 40 ms, every 50 s.**
Stored: the reservoir weights, W_in, W_out, μ and σ. Nothing is retrained at the router.

**Q7. How does the router get the cwnd if it only sees packets?**
**Little's law: the average window follows from the arrival rate, the RTT and the number of flows, averaged over T_B = 2.1 s.**

**Q8. Does the stability guarantee hold with UDP and short flows?**
**No. The guarantee is for long-lived AIMD flows. UDP and short flows were added to test it beyond the model; no guarantee is claimed for them.**

**Q9. Why not compare with ACC, PET or HAECN?**
**That is our next step; they train online over a multi-dimensional queue state, and a fair comparison needs them in the same set-up.**

**Q10. Is 50 s fast enough for surges of 100–300 s?**
**Yes: T = 50 s was chosen by a simulation sweep, and the threshold follows the strong surge: at 30 ms it drops to the floor, then recovers.**

---

## 2. Model and stability (control theorists, senior professors)

**Q11. Where does condition (2) come from?**
**From the fluid-model stability analysis of the threshold policy in [14]; we use the result.**
Outline *(not in the paper)*: model the threshold queue's marking probability as p = (w/(Cτ))^{q_th}; substitute into (1) with d(w) = βw; linearise about the fixed point; the delayed equation ẋ = −a·x(t−τ) is stable for aτ < π/2, and aτ takes the form q_th β w* (w*/(Cτ))^{q_th}.

**Q12. Is (2) a local or a global result?**
**Local: it comes from linearising about the fixed point.** *(Say "local stability" unless you have checked [14] for more.)*

**Q13. Why the smallest q_th that satisfies (2)?**
**The smallest threshold gives the shortest queue that is still stable.**

**Q14. Why a floor of 5 packets?**
**The paper calls it a heuristic floor; it stops the threshold from collapsing in strong surges.**

**Q15. Which τ goes into (2)?**
**The measured minimum RTT, averaged across flows. τ̄ in (8), the mean RTT by ack-clocking, is used only to rebuild c_s.**

**Q16. What is C, and how is it known?**
**C is the per-flow bottleneck capacity: link rate over the number of flows.**

**Q17. Why is β central rather than the AI parameter?**
**The fixed point links the two, i(w*)(1 − p*) = d(w*)p*, so stability can be written in either; the MD function d(w) = βw is the one central to TCP–AQM co-design [10], [14], [15].**

**Q18. What if w* ≥ Cτ?**
**Then the left-hand side takes the form q_th β̂ Cτ κ^(q_th+1) with κ = 0.9, as in [13] (the threshold-equation backup).**

**Q19. Does the fluid model hold for small numbers of flows?**
**It is a mean-field model; it describes the average behaviour of many flows. The ns-3 set-up has 55 long-lived flows.** *(Reasoning, not a claim in the paper.)*

---

## 3. ESN and learning (ML researchers)

**Q20. Why does an ESN need memory here?**
**One sample says nothing about β; the depth of a cut shows only over a stretch of samples.**

**Q21. What do ρ = 0.9, α_L = 0.2, γ = 0.8, δ = 0.6 do?**
**ρ: scales A so each step keeps at most 90 % of the old state (a fading memory). α_L: keeps 80 % of the old state, adds 20 % new. γ: the range of W_in, so how hard the input drives tanh. δ: keeps 60 % of A's links.**
All were chosen by a staged sweep scored by mean absolute error.

**Q22. Why the ridge penalty?**
**Reservoir states are highly correlated; plain least squares would give large, unstable weights. λ = 0.00055 keeps them small.**

**Q23. Why not solve W_out = R̃⁻¹P?**
**R̃ has far more rows than columns, so it has no inverse; (6) is the least-squares fit with a ridge penalty.**

**Q24. What is the difference between r_t and R?**
**r_t is one reservoir state (875 numbers); R stacks all of them from the training trace, one row per step.**

**Q25. Why synthetic data?**
**Real packet captures do not carry β, so they can't be labelled.**

**Q26. Could it overfit to Compound TCP's shape?**
**Only the readout is trained, with a ridge penalty, on 600 segments spanning 25 β values; the error is measured on unseen segments.** Honest limit: the error on non-fluid traces is not measured.

**Q27. Why m = 9 and D = 25?**
**Chosen by the same sweep: the window must hold one cut's shape, and downsampling removes redundant samples.**

**Q28. Is the estimate biased towards the middle of the β range?**
**The paper reports almost no bias overall (RMSE 0.093, MAE 0.046).** *(Don't claim a per-range breakdown.)*

**Q29. Why random congestion events in the corpus?**
**The marking probability is not modelled in the generator, so congestion signals come at random intervals, U(3, 5) s.**

**Q30. Why RTTs of 1–2 s in training?**
**They are the generator's setting; the router trace is mean-scaled to the training level before the ESN, so the scale does not matter.**

**Q31. What is the memory footprint?**
**Not reported. From the settings, about 470 thousand numbers, a few MB, mostly the fixed reservoir; only 876 weights are learned.** *(Derived, not in the paper.)*

---

## 4. Evaluation (reviewers)

**Q32. Why sweep RTT and not load?**
**RTT is outside the network's control and enters (2) directly, so it is the primary factor; the load is fixed at 130 Mbps offered on a 100 Mbps link.**

**Q33. Are the baselines fairly tuned?**
**ARED: ns-3.43 RED in adaptive mode at defaults; CoDel: RFC defaults; DCTCP-K: BDP/7, as recommended for DCTCP [1].**

**Q34. How many seeds? Confidence intervals?**
**All policies and RTTs of a given seed see the same surges; Fig. 2a shows one seed.** *(Say only what the paper states; don't guess the number of seeds.)*

**Q35. Throughput is similar; is the latency gain significant?**
**The clear gap is to CoDel and DropTail; the margin over ARED and DCTCP-K is smaller.**

**Q36. What does the Kiviat area mean?**
**All six metrics on one chart, outer ring best; the proposed AQM encloses the largest area at both 30 and 300 ms.**

**Q37. Why the 20 s skip and the first update at 40 s?**
**The first 20 s are the start-up transient; the first threshold is computed at 40 s under DropTail. The paper gives no further reason for 20 s.**

**Q38. Why is the first threshold off, then corrected?**
**It is computed under DropTail, before marking starts; DCTCP reacts differently to loss and to ECN, so it shifts after a few updates.**

**Q39. Only a dumbbell?**
**Yes, a single bottleneck; multiple bottlenecks are open.**

**Q40. Why 2084 packets of buffer?**
**The BDP rule for 1500 B packets at 250 ms RTT on 100 Mbps.**

---

## 5. Deployment (industry, systems people)

**Q41. Where does it run?**
**It fits SDN: the controller runs the ESN and the threshold computation, and pushes q_th through an OpenFlow meter or a P4 register; the data plane only marks at q_th.**

**Q42. Mixed TCP variants on one link?**
**The ESN estimates one aggregate β from the average window, refreshed every 50 s.**

**Q43. How is N, the number of flows, obtained?**
**Counted at the router.** If pressed: *"The paper doesn't detail it; flow counting is standard in switches."* Don't invent a method.

**Q44. Real hardware?**
**Not yet; ns-3 only.**

**Q45. Does it need ECN?**
**The proposed AQM marks with ECN in the evaluation; the policy itself drops or marks at q_th.**

**Q46. What if a host lies or misbehaves?**
**Unresponsive traffic (UDP) is in the test; it shows up as extra loss, not as instability of the DCTCP flows.** *(Reasoning beyond that is not in the paper.)*

---

## 6. High-reasoning questions (the hardest; think before answering)

**Q47. "If the router can't see β, how do you know the ESN's estimate is right in ns-3 at all? Isn't the performance gain possibly luck?"**
**Fair point: we validate the estimator where the truth is known (fluid traces, 0.046 MAE) and the closed loop where it isn't (ns-3 performance across five RTTs and surges, against four baselines).**
*(Not in the paper:)* A direct check would instrument the DCTCP senders to log α_D/2 and compare it with β̂; that is a natural next step.

**Q48. "Your estimate feeds the threshold, which changes the marking, which changes DCTCP's β. Isn't that a loop? Can it oscillate?"**
**Yes, it is a loop, but slow: β̂ is updated every 50 s, far slower than the RTT dynamics, and each update uses 50 s of history under the current threshold.**
*(Not in the paper:)* The separation of time scales is the argument; a formal analysis of the outer loop is not done.

**Q49. "Condition (2) assumes a homogeneous β, but your traffic mixes DCTCP, Cubic and UDP. What does the single β̂ mean?"**
**It is an effective β for the aggregate window the router sees; the guarantee holds for long-lived AIMD flows, and the rest is evaluated, not guaranteed.**

**Q50. "Why not just estimate β analytically from the trough-to-peak ratio of the rebuilt cwnd?"**
**The rebuilt cwnd is an aggregate, averaged and noisy, with cuts from many flows at different times; a learned estimator over a window is more robust.**
*(Not in the paper; [13] estimated from a per-host cwnd.)*

**Q51. "Little's law gives an average over flows. Cuts from different flows blur together. How can the ESN see β at all?"**
**The ESN is trained on the same kind of averaged trace (cwnd traces downsampled and embedded) and estimates from the shape over a window; the paper reports good network performance in ns-3.**
*Honest limit:* direct accuracy on aggregated ns-3 traces is not measured.

**Q52. "The ESN is a black box. How do you trust it in a control loop with a stability guarantee?"**
**The guarantee is in (2), not in the ESN; the ESN only supplies β̂, and it is clamped to the trained range [0.05, 0.95], with a threshold floor of 5.**
*(The clamping to the trained range: check before saying; the training range itself is in the paper.)*

**Q53. "What happens if β̂ is wrong by 0.1?"**
**q_th shifts; the smallest stable q_th moves with β, so an error mainly shifts the queue length, with the floor guarding the low side.** *(Reasoning; no sensitivity study in the paper.)*

**Q54. "Couldn't a simple rule, like queue-delay targeting (CoDel), already do this?"**
**CoDel keeps a fixed delay target, regardless of the TCP in the hosts; in our runs it had higher queue delay and latency and lower throughput.**

**Q55. "Why reservoir computing in 2027, when foundation models exist?"**
**The router needs something trained once, tiny at run time (under 40 ms), and trainable from a modest synthetic corpus; a large model gives no benefit for a single scalar from a short time series.**

**Q56. "Isn't 0.046 error large when β itself is around 0.5?"**
**It's about 5 % of the full 0.05–0.95 range; and (2) chooses an integer threshold, so small errors in β̂ often give the same q_th.** *(The integer point is reasoning, not a result.)*

**Q57. "Your evaluation uses DCTCP, which is data-centre TCP, yet the RTTs are 30–300 ms, wide-area values. Isn't that inconsistent?"**
**DCTCP is used because its MD behaviour varies over time (β = α_D/2), which is the case the method targets; the RTT sweep tests robustness across delay.**

**Q58. "What is the contribution: the ESN, or the pipeline?"**
**The pipeline: estimate a hidden TCP parameter at the router and use it to co-design a stable threshold, adaptively, with an estimator trained once offline.**

---

## 7. If you don't know
- "That's a good point. We haven't tested it yet, but it's a natural next step."
- Never guess a number (seeds, confidence intervals, memory).
- Point to a backup slide only if it holds the answer: configuration, threshold equation, DCTCP, workload, baselines, Fig. 1, comparison.

## 8. Future work (one sentence is enough)
Already on the takeaways slide: benchmark against ACC, PET, HAECN. If asked for more *(not in the paper)*: measure β̂ against logged α_D/2 in ns-3; multiple bottlenecks; a P4 or hardware prototype; an analysis of the slow outer loop (Q48).
