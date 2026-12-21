# Deck audit: MINDS 2027 talk (Reservoir computing-based AQM)

Deck: https://claude.ai/artifact/EED8W4fgDGvii1dps3imwT · 28 slides (16 main + Thank you + 4 references + 7 backups)
Slot: 12 min talk + 3 min Q&A · plan 11:35

Status key: OPEN = not yet applied · PICK = recommended to apply · APPLIED = done on 2026-12-03 23:40 IST (deck version 16)

---

## Part 1 · Guide-style audit (supervisor's voice), 2026-12-03

Dials: workshop venue · senior voice · TCP/AQM domain pack. Report only; nothing edited.
Tools: style_lint (2 question headings, 3 acronyms before expansion; "center"/"Modeling" are inside reference titles, exempt; "FCT" was a false flag) ·
stylometrics on notes: 60 words/sentence (bullets count as one sentence), "we" about 4 per 1,000 (guide 6–17), hedges about 1 per 1,000 (guide 2–6).

### Critical (claim does not match the paper or the deck)
- **C1 · outline** — APPLIED. Title "…to a short, stable queue": no stability evidence is shown. Fix: "From a TCP parameter opaque to the network to a stability-based threshold".
- **C2 · codesign** — APPLIED. Notes and later slides cite (1) and (2), but neither equation is numbered on screen. Fix: label the fluid model (1) and the condition (2); rename card "Stable if [14]" to "Condition (2) [14]".
- **C3 · problem notes** — APPLIED. "most of the latency we see … comes from packets queuing" vs paper "Much of the empirically observed latency … is attributed to the build-up of queues". Fix: use the paper's wording.

### Major
- **A1 · codesign, setup** — APPLIED. Question headings "Who knows what?", "Why sweep RTT?". Fix: "What the router can and cannot read"; "RTT as the primary variable factor" with "Given that RTT is an uncontrollable network parameter, and large RTTs are detrimental to network performance, we use RTT as a primary variable factor."
- **A2 · several titles/cards** — APPLIED. Colon reveals, contrast pairs, fragments: "The threshold adapts: it drops…", "But the decrease factor moves", "Neither need hold: …", "…: lightweight to deploy", "Cost: slightly more loss…", "today's AQMs either stay fixed or learn at a high cost". Fixes: problem title "Most AQMs need co-design with TCP parameters that are opaque to the network"; adapt title "The proposed AQM lowers the threshold during UDP surges and settles at a larger value at larger RTT"; router card "The MD parameter varies with time"; takeaway 05 "This comes with a slight increase in packet loss, of unresponsive and short flows."
- **A3 · notes** — APPLIED. Metaphors and fragments: "buy the user", "does not cost throughput", "fills to the brim", "Exactly the case we want to test.", "The one idea to keep", "trial and error", "congestion by design". Fixes: "affect user-oriented performance", "does not reduce throughput", "the buffer fills up", "This is the setting we wish to evaluate.", "The central idea is …", "emulating congestion".
- **A4 · prior ("This work" card)** — APPLIED. Use the paper's positioning sentence: "Unlike learning-based AQMs, our framework is aimed at a stability guarantee rather than an empirical reward."
- **A5 · results slides** — APPLIED. No "Hence/Thus" takeaway. system: "Hence, the lower queue delay of our AQM comes with only a slight increase in packet loss."; kiviat: "Thus, the proposed AQM encloses the largest area at both RTTs."

### Moderate
- **B1 · deck-wide** — APPLIED. "Decrease factor" and "hidden TCP parameter" are coinages; use "multiplicative-decrease (MD) parameter" and "a crucial TCP parameter … not readable to any network device" in the prior, router, esn and takeaways titles.
- **B2 · tput** — APPLIED. Difference without a cause. Fix: "Our AQM marks early without starving the link, so throughput and goodput are similar to those of ARED and DCTCP-K."
- **B3 · system** — APPLIED. Cause only in notes. Add: "…as its marking threshold is computed from the estimated MD parameter, rather than set from the RTT alone or tuned around a fixed set-point."
- **B4 · tput and others** — APPLIED. "Ours tracks…" → "Our AQM tracks ARED and DCTCP-K at every RTT."
- **B5 · setup** — APPLIED. Baselines no longer named on the set-up slide (colour-dot row removed in the editor). Add: "Compared with DropTail (the de facto policy), ARED (in Linux-based routers), CoDel (in some router firmware) and DCTCP-K (the recommended marking threshold)."
- **B6 · notes** — APPLIED. "We" too rare; make method bullets first-person when notes are revised.

### Minor
- **D1 · slides** — APPLIED. Expand PIE, CoDel, ARED, DCTCP-K (problem), "(ESN)" (esn title), "round-trip time (RTT)" and AIMD (codesign).
- **D2 · problem notes** — APPLIED. "queuing" → "queueing".
- **D3 · thanks notes** — APPLIED. "it still performs well" → "its performance is seen to remain favourable".
- **D4 · takeaways notes** — APPLIED. "To sum up:" → "In this work, we …".

### S-conflict (talk format vs paper voice)
- **X1** numbers on slides (0.046, <40 ms, 28 s): keep.
- **X2** telegraphic slide text and message titles: keep.
- **X3** "Link → …?" bridges and "Say aloud" lines: keep; reword questions per A3.
- **X4** "Mean of 5 seeds · whiskers ±1 std" on three slides: keep once (tput).
- **X5** speaker cues ("be honest here"): your call.

---

## Part 2 · Role-play audit (guide-ppt §13), one agent per role, 2026-12-03

Seven read-only agents each walked all 28 slides (rendered images, HTML, notes, paper): Speaker, Senior professor, IEEE reviewer,
Research student, Normal audience, Supervisor, Session chair. Full reports: `roles/01…07-*.md`.
Below, duplicates are merged; "raised by" lists the roles (Sp, Pr, Rv, St, Au, Su, Ch). ✓ = verified by me against the files or paper.

### Must fix
- **R1 · router** ✓ · dark card ends at y=1005, over the footer rule; page number "06" hidden. Fix: shorten card text by one line or lift the card. (Sp, Pr, Rv, Au, Su, Ch)
- **R2 · latency** ✓ · FCT plot: top of "·10²" clipped so it reads "·10⁴"; stray ")" at left. Fix: re-crop from the paper with more top margin. (Sp, Pr, Rv, St, Au, Su, Ch)
- **R3 · esn** ✓ · caption "Random, frozen reservoir; only the readout is trained" collides with "On 100 unseen synthetic segments". Fix: one-line caption "Frozen random reservoir; only the readout is trained" and more space. (all seven)
- **R4 · cover notes** ✓ · header still says "Slot: 9 min talk + 3 min Q&A". Fix: "12 min talk + 3 min Q&A". (Sp, Pr, Rv, Au, Su, Ch)
- **R5 · b1-table notes** ✓ · "staged sweep scored by MAE on the test corpus": "on the test corpus" is not in the paper and implies test-set tuning. Fix: delete it. (Rv, Su)
- **R6 · esn title** · MAE measured on synthetic fluid-model traces only; title reads as a network result (agrees C-level). Fix: "…with a mean absolute error of 0.046 on unseen fluid-model traces, in under 40 ms". (Pr, Rv, Su)
- **R7 · takeaways** · no slide states the scope: stability guarantee holds for long-lived AIMD flows; estimation error is on synthetic traces; results are one ns-3 dumbbell. Fix: extend 05 or add a footer line with both limits; 04 → "In ns-3, against four policies: …". (Rv, Su)
- **R8 · system** · "Slightly higher loss" has no comparator; at 30 ms ours is above every policy. Fix: paper's wording "slightly higher than that of ARED, CoDel and DCTCP-K at most RTTs"; notes admit the gap is largest at 30 ms. (Rv, Au, Pr)
- **R9 · adapt title** · "drops during UDP surges" (plural) but a clear dip appears only in the 9 Mbps surge; "drops" also reads as packet dropping. Fix: "The threshold falls during a strong UDP surge and settles higher at larger RTT" (merges with A2). (Rv)
- **R10 · timing** · Chair and Speaker estimate the talk as written at about 15 min (notes ≈ 2,700 words); budget says 11:35. Worst: threshold 2.6×, setup 2.1×, pipeline 1.9×. Fix: (a) merge pipeline + threshold, keeping one slide of method (−1:00); (b) mark a ~80–100-word "Say" core per slide and move Technical/Tip/Expert hook lines to the thanks notes (−1:15); (c) live cuts outline → Kiviat → throughput; (d) checkpoints in cover notes: leave method by 5:30, leave the queue-delay slide by 10:15. (Ch, Sp, Au, Pr)
- **R11 · pipeline/threshold notes** ✓ · both end "Link → Does it work in a realistic network?"; pipeline clicks C/D repeat the threshold slide. Resolved by R10(a); otherwise link → "How is the threshold updated?". (Sp, Ch, Su)
- **R12 · setup click note** ✓ · notes say "Click: RTT is varied … 30 ms steps", card says "The network cannot control RTT…". Fix: match the note to the card (with A1). (Sp)
- **R13 · legends** · the cropped legend strip is ≈18 px, unreadable from the front row (tput, latency, system, kiviat). Fix: one HTML legend at ≥ 26 px in the paper's colours, reused on all four. (Pr, Au)

### Should fix
- **R14 · threshold (or merged slide)** · κ = 0.9 has no source; β̂_trial, w*, regime w* ≥ Cτ undefined; τ here is the *minimum* RTT averaged across flows, unlike "average RTT" on codesign. Fix: "κ = 0.9, as in [13]"; key line "β̂_trial: time-mean ESN estimate · w*: mean of c_s · τ: measured minimum RTT averaged across flows". (Pr, Rv, St, Su, Au)
- **R15 · router** · Λ(t), τ̄(t), T_B, α_D undefined on the slide; the effective parameter β̄ (paper's term for what the ESN estimates) never appears. Fix: key line "Λ: data-packet arrival rate over the last T_B s · τ̄: mean RTT · α_D: fraction of ECN-marked ACKs"; "…learn an effective value β̄ [16]". (St, Su, Rv)
- **R16 · codesign** · title "drop threshold" vs card "Threshold policy" vs q_th; i(w) shown with less detail than d(w). Fix: "…the dropping/marking threshold…"; card "Threshold-based queue policy [14]"; "i(w), d(w): AI and MD functions" with d(w)=βw; units "C: per-flow capacity (pkts/s)". Cite [15] beside [10]. (Rv, Su, Pr)
- **R17 · prior** · "Neither need hold" goes beyond the paper, which argues only (ii); (i) also reads as contradicting slide 06. Fix: "(i) the network can estimate each host's congestion window; (ii) TCP parameters stay fixed over time, which need not hold when senders adapt their congestion response to network feedback." (Rv, Su, Au)
- **R18 · esn** · equations heavy for one minute; tanh, **1**, **I**, ridge undefined; "< 0.001 change, 5 seeds" unclear; uses "synthetic segments" before the corpus is introduced. Fix: move the readout equation to b2; "MAE change < 0.001 when the reservoir is redrawn (5 seeds)"; say "fluid-model test traces". (Pr, St, Au, Su)
- **R19 · latency** · three curves overlap within ±1 std above 30 ms; right-column first bullet repeats the title. Fix: "Lowest mean latency at every RTT, close to ARED and DCTCP-K"; FCT "nearly the same as ARED and DCTCP-K" (paper); delete duplicate bullet; equal panel sizes. (Rv, Pr, Au, Su)
- **R20 · setup** · scope and context missing before results: mix goes beyond fluid model (1); why DCTCP; ns-3 [20]; 30 ms steps; 2084 pkts from the BDP rule [11]. Fix: two short lines (with B5 baselines). (Su, St, Rv, Pr)
- **R21 · adapt** · RTT lines (black/purple/brown) can be read as policy colours; first on-screen line missing from notes. Fix: caption "all three lines are our AQM, at three RTTs"; open notes with the on-screen line. (Pr, Sp)
- **R22 · kiviat** · UO/SO key is behind the click; "improves as RTT grows" rests on two points; spoke labels small. Fix: key visible on arrival; "improves from 30 to 300 ms"; notes explain normalisation. (Sp, Rv, Pr, Au)
- **R23 · b4-dctcp title** · "still covers it" states an argument as a result. Fix: "…and why a model trained on Compound TCP is expected to cover it"; cite [18]. (Rv, Su)
- **R24 · thanks notes** · backups cited by name, not slide number; 10 answers for 3 min. Fix: slide numbers (config 22, embed 23, DCTCP 24, workload 25, baselines 26, Fig. 1 27, compare 28); rank the top 4; add answers for "is 50 s fast enough?" (simulation sweep, Table I), "why a floor of 5?" (heuristic, paper), "how is β̂ checked in ns-3?" (it cannot be observed; evidence is performance), "is CoDel fairly configured?" (ns-3.43 RFC defaults; not investigated). (Sp, Ch, Rv)
- **R25 · reference placement** · four reference slides sit between thanks and backups (5–11 presses to reach a backup). Fix: move references after the backups. (Ch)
- **R26 · problem** · "mark" undefined before ECN; 179 words + animation in 0:50. Fix: "drop/mark (mark = set the ECN bit)"; trim notes; check in the real player that the 5 s buffer animation starts when the slide opens. (St, Sp, Ch)
- **R27 · thanks slide** · no talk title on the slide body. Fix: small title line under "Thank you". (Ch)
- **R28 · b6-baselines** · CoDel queue delay ≈ 70 ms vs its 5 ms target is unexplained. Fix: "as configured in ns-3.43 (RFC defaults); not investigated". (Rv)

### Nice to have
- **R29** cover notes: say-aloud ≈ 45 words; trim; router is an orange box, not ring. (Sp, Ch)
- **R30** prior: "keeps re-estimating it every 50 s". (Pr)
- **R31** pipeline Phase A: give the Compound TCP forms [18]; "drop values" → "discard values" (threshold, b2). (Su)
- **R32** b1/b2: define γ, δ, D, Δt, 𝒰, k, x_i; training RTT U(1,2) s vs 30–300 ms — prepare an answer (mean-scaling); say "reason not in paper" where it isn't. (St, Pr, Au)
- **R33** b7: shrink figure ~5 % off the footer rule. (Sp, Pr, Ch, Su)
- **R34** b8 "Basis" row: add "(long-lived AIMD flows)". (Su)
- **R35** tput: y-axes start at 1.0 Mbps; say so aloud. (Pr, Rv)
- **R36** refs: [2] lacks URL/date and [22] no report number (same in the paper; leave unless the paper changes). (Rv)

### Agreement with Part 1
The role agents independently confirmed C1, C2, A1, A2, B1, B4, B5 and D1. No role disagreed with any Part 1 finding.

---

## Part 3 · Combined action plan (for approval)

Order of work if approved:
1. **Layout and figure defects**: R1, R2, R3, R13, R33.
2. **Facts and scope**: C1, C2, C3, R4, R5, R6, R7, R8, R9, R17, R23, R28.
3. **Timing**: R10 (merge pipeline + threshold; "Say" core in every note; cut list with checkpoints), R11, R12, R24, R25.
4. **Definitions and terms**: B1, R14, R15, R16, R18, R20, R22, R26, D1, B5.
5. **Guide voice**: A1–A5, B2–B4, R19, R21, D2, X4.
6. Nice-to-haves R29–R35 if time allows; R36 left as in the paper.
After applying: re-render every slide, re-run the mechanical checks, re-time the notes (target ≤ 11:30 at 140 wpm).

---

## Part 4 · Applied, 2026-12-03 23:40 IST (scheduled run), deck version 16

All Part 1 and Part 2 items were applied except as noted. Before editing, every live file matched the local copies, so no editor changes had to be merged.

**Structure:** pipeline and threshold-update slides merged into one method slide (08) with phases A–D, the f(q_th) key line and the 50 s timeline; references moved after the backups. Main talk is now 16 slides (cover … thank you); backups are 17–23, references 24–27.

**Timing:** every main slide's notes now open with spoken "Say" lines and keep extras under "If asked". Spoken text is 1,209 words (≈ 8.6 min at 140 wpm; ≈ 10 min with clicks and slide changes). Notes budgets sum to 11:20. Cover notes carry checkpoints (set-up slide by 5:30, leave the queue-delay slide by 10:15) and the live cut order (outline, Kiviat, throughput).

**Checks after applying:** all 27 slides rendered; no text under 26 px in slide files; no keyTimes/calcMode; every image has alt text; no sub- or superscript symbols typed as text; no "decrease factor" or "hidden TCP" left; click counts in every notes header match the slide; progress bars correct for 16 main slides; set-up, takeaways and queue-delay slides clear the footer (lowest card edge 965 px vs rule at 985 px).

**Applied with a change:**
- B2 (cause for throughput): the suggested cause ("marks early without starving the link") is not in the paper, so the slide instead defines throughput vs goodput and states the paper's finding only.
- R16: units for C were not added; the paper does not state them.
- R31: Phase A cites Compound TCP [18] instead of spelling out i(w)=αw^(k−1).
- R10: notes moved to the thank-you slide only where they are Q&A answers; other extras stay under "If asked" on each slide.

**Not applied:** R36 (reference [2] URL/date and [22] report number), left as in the paper.

**Still to do by the presenter:** one timed run in Present; check that the problem slide's buffer animation starts when the slide opens.

---

## Part 5 · Declutter pass, 2026-12-03 (deck version 19)

At the user's request ("too crowded… minimalistic yet aesthetic… finish in 12 min"):
- Split: problem → "queues" (buffer pictures only) + "existing AQMs" (three lines, gap on click); co-design → "model" (fluid model (1), i(w)/d(w), threshold rule) + "condition (2)" (large, read/not-readable row on click); method → "pipeline" (four phase cards) + "threshold updates" (rule + timeline).
- Simplified: router (duplicate sentence removed), ESN (three short lines; state update (5) moved to backup 21 beside the readout), set-up (plain lines, no card boxes), queue delay (one takeaway line, one-line trade-off on click), takeaways (one column of five lines; "Next" and [13] moved to the thank-you slide).
- 19 main slides; notes budgets sum to 11:20; spoken text 1,212 words ≈ 8.7 min. Backups are now slides 20–26, references 27–30; all slide-number references in notes updated. Checkpoints: set-up slide (12) by 6:20; leave queue-delay slide (16) by 10:10.
- Checks: all slides fit above the footer; no text under 26 px; click counts and progress bars match; no symbols typed as text.

---

## Part 6 · Final role audit (7 Sonnet agents, deck v19) and merged fix list — for approval

Full reports: `roles-final/01…07-*.md`. Roles: Sp speaker, Pr professor, Rv reviewer, St student, Au audience, Su supervisor, Ch chair.
Verified: every number and all 23 references match the paper (Rv, Su). Timing fits: ≈1,206 spoken words ≈ 8:40; realistic finish 10:05–11:00 vs 11:20 budget (Sp, Ch). Click counts and slide-number references all correct (Sp, Ch).
Slide 3 animation redesigned separately (looping drops and marks), published as v21.

### Must
- **F1 · queues** — "Mark: set the ECN bit…" footnote sits on the footer rule (verified, row 979 vs 985). Fold it into the AQM label line. (Au, Pr)
- **F2 · adapt** — plot too small; RTT colours read as policy colours; title generalises from one seed; the 30 ms dip reaches the 5-packet search floor. Enlarge the plot; caption "all three lines are our AQM (colours = RTT)"; title "In one run, the threshold falls during a strong UDP surge and settles higher at larger RTT"; notes "reaches the 5-packet floor". (Pr, Rv, Su)
- **F3 · latency** — FCT panel too small to read; curves overlap, so "lowest at every RTT" looks unconvincing. Equal-size panels with "FCT (×100 s)"; title "Lowest or on-par mean latency at every RTT, with completion time similar to ARED and DCTCP-K". (Pr, Sp, Au, Rv)

### Should
- **F4 · problem, codesign** — wording turns a sufficient condition into a necessary one. "Stability … is guaranteed when the AQM is co-designed…"; codesign title "Stability holds when the threshold satisfies (2), which involves the MD parameter no network device can read". (Su)
- **F5 · queues** — title: "Much of the empirically observed latency is attributed to queues in routers and switches [1], [2]". (Su)
- **F6 · prior** — duplicated "(ii)"; three-line title; "estimates a time-varying one" is not measured. Merge (ii) into one line; title "Earlier TCP-aware AQM [13] assumed a fixed MD parameter; this work aims to track a time-varying one". (Pr, Sp, Au, Rv)
- **F7 · model** — i(w) has no form, d(w) does; scope missing. Add "in training: i(w)=αw^(k−1), d(w)=βw (Compound TCP [18])"; title "…long-lived AIMD TCP flows…"; expand AIMD. (Su, St)
- **F8 · codesign** — β column uses the orange (proposed) rule for a problem → neutral rule. (Pr)
- **F9 · router** — busiest slide: shorten dark card to "DCTCP’s MD parameter varies with marking; the router learns one effective value β̄ [16]" (formula stays on backup 22); join symbols and glosses (no orphan colons); state Little's law (average cwnd = rate × RTT / flows); define T_B = 2.1 s averaging window. (Au, Pr, St, Su)
- **F10 · esn** — "MAE varies < 0.001 across 5 random reservoirs"; label "fluid-model segments, each with a constant β"; "β̂(t): ESN estimate of β̄"; gloss ridge regression (least squares with a penalty). (Pr, St, Rv, Su, Au)
- **F11 · pipeline** — expand "software-defined networking (SDN)"; C "in-range estimates only, averaged"; D "bounded by the buffer". (St, Rv)
- **F12 · threshold** — key: "τ: measured minimum RTT averaged across flows (not the average RTT of (1))"; "heuristic floor of 5 packets"; timeline "skipped: start-up transient (20 s)"; separate the colliding timeline labels; "κ = 0.9, constant from [13]". (all)
- **F13 · setup** — too many floating captions: keep 130 > 100 Mbps, 100 Mbps/2 ms, 2084-pkt buffer, access links; add "UDP surges 4–10 Mbps for 100–300 s · 1000 s runs"; group metrics as user-oriented (UO) / system-oriented (SO); expand BDP; "DCTCP-K: fixed threshold BDP/7". (Pr, Su, St, Au)
- **F14 · tput** — caption "y-axes start near 1 Mbps"; "above CoDel at most RTTs". (Su, Pr, Sp)
- **F15 · system** — put causes on the slide in one line each: short queue because the threshold follows the estimated MD parameter; extra loss from UDP and short flows that ignore marking, DCTCP loss negligible (paper text). Keep the trade-off to one line clear of the footer. (Su, Pr, Au, Ch)
- **F16 · kiviat** — shorter caption clear of the footer; add "area depends on axis order"; enlarge (c). (Au, Pr, Su)
- **F17 · takeaways** — title "A router can estimate an effective MD parameter and use it to set a stability-based threshold that keeps queues short"; scope line adds "β̂ itself is not measured in ns-3"; scope line larger. (Rv, Su, Au)
- **F18 · backups** — b4: "argued, not measured"; b6: drop "its high queue delay here was not investigated" (not in the paper); b8: "Aims to handle a time-varying MD parameter (accuracy on fluid-model traces)". (Rv, Su)
- **F19 · cover notes** — add mid-point checkpoint (slide 10 by 4:30) and hard stop (at 11:00 go to takeaways; at 12:00 go to thanks); tput budget 0:25. (Ch)

### Nice
- Gloss bufferbloat (03); add ESN-vs-LSTM line (09); define δ, ρ on b2; equal treatment of "This work" pill (10); slide 9: say only two of the five numbers (Sp).

### Rejected after checking
- Ch: "notes on slide 3 should cite [2], [3], not [1], [2]" — the paper cites [1], [2] for queue build-up; notes are correct.
- Pr/St: units for C — the paper does not state them; not added.

## Part 7 — Applied (deck v22)

All of F1–F19 (Part 6) applied, plus a pass over every slide asking for **bigger graphs and key terms only** (the speaker says the rest):

- Plots enlarged: adapt 532×600; throughput 552×360 + 564×360 (side column removed); latency 712×460 + FCT 412×460; system 514/508/497×322; Kiviat 476/476/424×370.
- Text cut to key terms on most slides, and pipeline cards, threshold equations and the takeaway lines were enlarged to fill the empty space.
- The router slide gets a Little’s-law column (eq. for average cwnd, key row: Λ(t), T_B = 2.1 s, τ̄(t), N) and an "MD parameter varies" card [16].
- Mechanical checks: no text under 26 px, no typed sub/superscripts, click counts match the notes, every slide clears the footer. Budget 11:10; spoken ≈1,216 words ≈ 8.7 min.

## Part 8 — User review fixes (deck v23)

- Slide 5 (prior): rebuilt as a side-by-side visual, [13] vs this work: what the router needs (each host's cwnd vs aggregate traffic) and the MD parameter (fixed line vs time-varying, re-estimated every 50 s). One click.
- Slide 6 (model): de-cluttered. Eq. (1) is shown large, a cwnd sawtooth illustrates AI and the MD cut by βw, the threshold rule sits on the right, and the Compound TCP forms moved to the notes.
- Slide 9 (ESN): now shows how β̂ is obtained in five steps: router data (Λ, τ̄, N) → Little's law (8) c_s → window (3) → reservoir (5) → linear readout (7) β̂(t). State update (5) and readout (7) are shown, and the accuracy stats remain on the click.
- Slides 14–16: one-line titles, larger plots, short 26 px lines.
  - Throughput: two equal plots.
  - Latency: two plots at equal area and scale, with the legend at the side.
  - System: three equal plots.
- Takeaways: Scope and Next are bullets. "Next" (benchmark against ACC, PET, HAECN [7]–[9]) moved here from the thank-you slide.
- Checks: 0 issues. Budget 11:15; spoken ≈1,273 words ≈ 9.1 min.

## Part 9 — Redundancy and flow pass (deck v27, scheduled run)

Decisions:
- **Old slide 5 (earlier mechanism [13]) dropped from the main talk.** Its two points repeated other slides: the time-varying MD parameter is on the router slide, and the [13] contrast is in the comparison backup. One line on [13] now sits in the gap card of the problem slide, so the earlier work is still credited. This saves 0:40.
- **ESN and pipeline overlap removed.**
  - The ESN slide no longer repeats Little's law, which is on the router slide. It now explains the inside of the ESN: input window → reservoir state update (5), which keeps part of the old state and adds a tanh response to the new input (a memory of recent samples) → linear readout (7), the only trained part, fitted by ridge regression (6).
  - Click 1 gives the reason for training only the readout (closed form, no back-propagation, modest corpus, little risk of overfitting). Click 2 gives the MAE of 0.046 and the under-40 ms estimate time.
  - The pipeline slide no longer restates Little's law. It carries the training cost (28 s) and the 50 s update.

Other repeats removed:
- Adaptation slide: no longer restates "every 50 s".
- System slide: the line under the plots no longer repeats "Shortest queue" from the title.
- Router slide: Little's law is stated once, in maths, instead of in words as well.

Flow:
- Every main slide's notes end with a spoken bridge sentence and the next slide's title.
- Slide-number references in the notes are replaced by slide titles.
- The cover checkpoints are rewritten for the new order.

Mechanical:
- 18 main slides; progress bars recomputed.
- Checks: 0 issues. Budget 10:40; spoken ≈1,381 words ≈ 9.9 min.

Left untouched:
- The pipeline slide's eyebrow carries a manual drag from the editor (translate 175 px, −121 px), which lifts it above the title. Reported to the user, not reverted.

## Part 10 — Compact titles (deck v31)

The title size is back at 56 px after a brief reduction to 44 px. Every slide title is rewritten as a short line of 5–10 words with the same message:
- main slides: outline, queues, problem, model, codesign, router, esn, pipeline, threshold, setup, adapt, tput, latency, system, kiviat, takeaways;
- backups: b1, b2, b4–b8.

Every title fits on one line. No other content changed.

## Part 11 — v32 changes

- **codesign** (slide 6): the empty space is filled. Equation (2) is 924×233; the symbol images, icons and text (34 px) are larger; the three-column row sits at the bottom of the slide.
- **pipeline**: the eyebrow is back in its usual place at the top and the content column moved up (margin 60 → 40 px).
- **threshold**: the timeline moved down (margin-top 50 → 120 px) so the slide looks less crowded.
- **threshold**: the line "Why: the threshold follows the estimated MD parameter" is removed.
- **system / kiviat**: the plots are larger (about 576 px wide, and 490/437 px). The captions are shortened to single 26 px lines that stay above the footer.
- **New slide esn-how** ("From the cwnd trace to the estimate in four steps"), placed after esn:
  - four steps, each with its equation from the paper: Embed (3), Normalise (4), State update (5), Readout (7) plus ridge regression (6);
  - an animated SVG: a window slides along the cwnd trace, 8 of the 875 reservoir state bars change, and an arrow leads to the β̂(t) readout;
  - the notes say the animation is an illustration, not data;
  - timing ~0:50, 3 clicks.
- **esn**: the right column now uses plain words only (no equations), and links to the next slide.
- **Bookkeeping**: 19 main slides; progress bars recomputed; cover checkpoints and outline updated; budget 11:15.
- **Checks**: no fonts under 26 px, no typed sub/sup, click counts match the notes, no slide-number references, all content above the footer.

## Part 12 — v33 changes

- **outline**: the content sits lower (margin-top 60 px).
- **problem**: "The gap" is now a light card with dark text and an orange edge, replacing the dark card with pale-blue text that was hard to read from a distance. It is split into three short lines: co-design is needed; the parameters are hidden at the end hosts; what [13] assumed.
- **Threshold policy moved**:
  - **queues** now shows the threshold policy [14] next to the AQM drawing, "drop or mark if q(t) ≥ q_th", and the marker in the drawing is labelled with q_th.
  - **model** no longer shows the policy and is retitled "A fluid model of AIMD TCP".
  - The speaker notes on both slides were updated to match.
- **codesign**: the legend now says "τ: round-trip time (RTT)", and the notes say what τ is. The model legend spells out "round-trip time (RTT)" on first use.
- **router**: the DCTCP card uses the same readable style (dark text on a light background) and is shortened to two lines.
- **esn-how**:
  - Step 04 now shows (7) and the ridge-regression equation (6) for W_out together, on an orange tint.
  - The step lines are shorter.
  - The new animation is an ESN diagram: a sliding window feeds the input nodes; grey fixed links (W_in, A) drive the reservoir; the node activity changes; orange trained links (W_out) lead to β̂(t). A legend reads "fixed, random" against "trained, once".
  - The notes explain R̃, P and λ (from the paper).
- **pipeline**:
  - The two halves are symmetric, with centred headers and the "This work" tag removed.
  - The cards have even padding and the block is centred vertically.
  - A new summary row uses the space at the bottom: fluid-model traces → W_out, and the router's cwnd trace → q_th to the data plane. The second half is click 4.
  - Timing is now 0:45.
- **threshold**:
  - The f(q_th)/κ form is replaced by condition (2) itself, with β̂_trial (in orange) in place of β, followed by "New q_th = smallest integer that satisfies (2)".
  - On the timeline, each update point carries a q_th label and an orange ring that pulses at each update in turn.
  - The κ form is kept in the notes, under "If asked".
- **Budget**: 11:20, and the cover checkpoints are updated.
- **Checks**: no fonts under 26 px, no typed sub/sup, click counts match the notes, no slide-number references, all content above the footer.

## Part 13 — v34 changes

- **model** (slide 5):
  - The duplicate "Fluid model of AIMD TCP" label is gone; [10], [15] now sits next to (1), and equation (1) is centred in its bar.
  - The sawtooth is larger (860×420) and the AI label no longer touches the line.
  - The right column now holds i(w), d(w) with "β sets the cut", and the w, p, τ definitions that used to be the footnote line. This fills the empty right side.
  - Still no clicks; the budget is unchanged at 11:20.

## Part 14 — v35 changes

- **Merged the two ESN slides.**
  - The old "Inside the ESN" slide (esn) is deleted.
  - esn-how becomes "Inside the ESN, only the readout is trained" (eyebrow "Inside the echo state network").
  - It keeps the four steps with their equations and the fixed-versus-trained animated diagram. The step lines are lighter: step 02 has no phrase; step 03 says "random, never trained"; step 04 says "fitted in closed form (6)".
  - The animation is slowed (6 s → 9 s) so it is calmer.
  - The notes now include the old slide's reasoning: why the input is a window, and why only the readout is trained (no back-propagation, modest corpus, little overfitting).
- **Moved the accuracy result to the pipeline slide.**
  - Card B: "Ridge readout in about 28 s · error 0.046 on unseen segments".
  - Card C: "under 40 ms per estimate".
  - The notes cover the error and the 40 ms, and the RMS error and the DCTCP caveat are under "If asked". The result now comes after the training data are introduced.
- **Bookkeeping**:
  - 18 main slides; progress bars recomputed.
  - The outline now says "inside the ESN".
  - Cover checkpoints: pipeline 5:15, set-up 5:55, system 9:35.
  - Budget 10:45.
- **Checks**: clean.

## Part 15 — v38: story-flow pass on slides 5–10 (approved plan)

- **New order**: router → pipeline (the overview) → inside the ESN (close-up of steps B and C) → threshold (close-up of step D).
- **Titles now follow on from each other**:
  - model: "TCP cuts its window by the MD parameter on congestion"
  - codesign: "A stable threshold needs the hidden MD parameter"
  - router: "The router sees aggregates; the MD parameter drifts"
- **codesign**: a recap line sits above (2): "Threshold policy: mark if q(t) ≥ q_th · stable ⇒ short queue [10]–[12], [14]". The notes say what stability buys. Timing 0:35.
- **router**: the closing card is now "The task": estimate a hidden, time-varying MD parameter from aggregate traffic alone; DCTCP's cut depends on marking; reservoir computing tracks such parameters [16]. The notes motivate the ESN from [16].
- **ESN slide**:
  - The diagram label now reads "router's cwnd trace".
  - The notes open with the paper's definition of an ESN and frame the slide as steps B and C of the pipeline.
- **Link sentences rewritten**:
  - problem → model
  - router → pipeline
  - pipeline → ESN
  - ESN → threshold
- **Takeaways** (optional item, applied):
  - 01 now includes "trained once offline".
  - 02 says "re-tuned every 50 s: no manual tuning".
  - 05 is "Use: short queues without losing throughput, adapting as traffic changes".
  - The "40 ms" line is dropped, since the pipeline slide already gives it.
- **Bookkeeping**:
  - The outline and section 2's description follow the new order.
  - Progress bars recomputed.
  - Cover checkpoints: ESN 5:20, set-up 6:00, system 9:40.
  - Budget 10:50.
- **Checks**: clean; nothing reaches the footer.

## Part 16 — v39: acronyms spelled out where they first appear (no added density)

- **queues**: a 26 px footnote, "ECN: Explicit Congestion Notification".
- **problem**: the footnote now starts with "cwnd: congestion window".
- **outline**: "inside the echo state network (ESN)".
- **router**: "In Data Center TCP (DCTCP), the cut depends on marking".
- **pipeline**: a 26 px footnote, "SDN: software-defined networking · ESN: echo state network".
- **setup**: "Adaptive RED (ARED) [22]", as worded in the paper.
- **Checks**: clean; budget 10:50; nothing reaches the footer.

## Part 17 — Export cross-check (v44)

Checked the exported web page (HTML) against the live deck.

- Loops (SMIL): packet flows, queue, router, ESN network, threshold rings, set-up, thanks: all run; counts match the deck.
- Click steps: identical on all 18 main slides (pipeline 4, ESN 3, adapt 2, the rest 0 or 1).
- Slide transitions (fade), keyboard navigation, offline use: work. Offline, IBM Plex falls back to a similar monospace font.
- Fixed: cover label "Bottleneck" wrapped to two lines in the export. Widened to 190 px with no-wrap (centre unchanged). The user's 9 px title nudge on the cover is kept.
- Not fixable from the deck: arrival entrances (rise, fade, plot wipe) are not carried into the web-page export; the Slides format plays motion in Present only. Slides open complete in the export; nothing is hidden or lost.

## Part 18 — PDF export audit against the paper (v44, report only)

Paper PDF (39d7530d) is word-for-word identical to talk-audit/paper.txt. Deck PDF: 29 pages, current version (cover label on one line), all click reveals shown, no notes.

Content vs paper:
1. Slide 5: eq. (1) cited "[10], [15]"; the paper cites only [10] for (1) ([15] is for the MD function's role).
2. Slide 4: "Our earlier TCP-aware AQM [13]"; paper says "One such mechanism [13]"; presenter is not an author of [13].
3. Slide 14 title "Lowest or on-par latency" vs paper "lowest end-to-end latency at all RTTs" and takeaway 03 "lowest … latency": inconsistent.
4. Slide 16: "area depends on axis order" is not in the paper.
5. Slide 17 line 02: "no manual tuning" is not in the paper; T_B and ESN settings were chosen by sweeps.
6. Slide 8 card B: "error 0.046" — paper names it MAE.
7. Slide 6 says "mark if"; slide 3 and paper say drop or mark. Slide 3 "(ECN bit)": "bit" not in paper.

Layout:
8. Slides 13, 14: bottom captions sit ~8 px above the footer rule.
9. Slide 6 legend wraps leaving "in (1)" alone; slide 7 legend splits τ̄(t) from "mean RTT"; slide 20 starts a line with ": leak rate"; slide 10 trailing β renders small.

References: all 23 match the paper; [20] (ns-3) is listed but not cited on any slide.
All other numbers and claims (28 s, 40 ms, 0.046/0.093, 600, 875, 2.1 s, 2084, 130/100 Mbps, 2 ms, 65 pairs, 55/5/5, surges, 1000 s, 50–1000 s, five seeds, 40 s/50 s/H, floor 5, BDP/7, Table I, eqs (1)–(9), result claims) match.

## Part 19 — Part 18 fixes applied (v47; item 5 kept by the user)

- model: eq. (1) cites [10] only.
- problem: "An earlier TCP-aware AQM [13]" (slide and notes).
- latency: title "Lowest latency, similar completion time" (matches paper and takeaway 03).
- kiviat: "area depends on axis order" removed (slide and notes).
- pipeline: card B "MAE 0.046"; footnote adds "MAE: mean absolute error".
- codesign: "drop/mark if"; legend shortened to one line ("τ: RTT … long-lived AIMD traffic (1)").
- queues: "(ECN)" instead of "(ECN bit)".
- router: Little's-law legend split into two clean lines.
- b2-embed: legend as two lines; no line starts with ":".
- threshold: trailing β is now the MathJax image.
- setup: title cites ns-3 [20].
- tput, latency: plots shrunk slightly (476→456 px; FCT 555→530 px) so captions clear the footer by ~23 px.
- Kept: the user's 2 px nudge on the esn-how title. Checks clean; budget 10:50; no slide got denser.

## Part 20 — Threshold-equation backup (v53)

- New backup b3-threshold, after the ESN-equations backup: (01) f(q_th) = LHS of (2) with β̂_trial; (02) for w* ≥ Cτ, f(q_th) = q_th β̂_trial Cτ κ^(q_th+1), κ = 0.9, as in [13]; (03) new q_th = smallest integer with f(q_th) ≤ π/2, searched up from 5, bounded by the buffer size. Footnote: w* = mean of c_s, C = per-flow capacity of the output link, τ = measured minimum RTT averaged across flows. All from Sec. III-A of the paper.
- All symbols are MathJax images (6 new assets). Three steps, no clicks; backups do not change the progress bar.
- Threshold-updates slide notes now point to this backup.
- Synced 12 of the user's editor edits (codesign, kiviat, latency, model, pipeline, problem, queues, router, setup, threshold, tput, b2-embed) before editing; none overwritten.

## Part 21 — Method restructured as pipeline phases A–D (v55; Rishi's feedback)

- New main order (18 slides): cover, queues, problem, model, codesign, pipeline, data (new, Phase A), esn-how (Phase B), esn-train (new, Phase B), router (Phase C), threshold (Phase D), setup, adapt, tput, latency, system, takeaways, thanks. The pipeline overview now comes before the router, and the router slide leads straight into the threshold slide.
- data: why synthetic traces are needed, how they are generated (fluid model (1), Compound TCP forms [18], random congestion events), and the corpus (600 segments, 25 β points in [0.05, 0.95]). The figure is an illustration with shared cut times and a sweeping time cursor; Table I values are in the notes.
- esn-how: three steps (input (3), reservoir state (5), readout (7)), each with a plain-words line; notes define the ESN and the reservoir state.
- esn-train: which weights change (A and W_in random and never updated; W_out found once by ridge regression (6)); r_t is what updates at each step; animation of states stacking into R and one solve; 28 s, MAE 0.046, RMSE 0.093; normalisation (4) with stored μ, σ.
- router: a horizontal Phase C flow (hosts → measurements → Little's law (8) → trained ESN → β̂_trial); the click explains why β drifts [16].
- Time cuts: outline and Kiviat moved to backups (the Kiviat result is now one sentence in the system notes); pipeline 0:45→0:30 (2 clicks); router 0:50→0:35; esn-how 1:00→0:45. Budget 10:35.
- Progress bars, sections, links and cover checkpoints updated. New assets: r_t, y_t. Checks clean; no editor edits since v53.

## Part 22 — ESN defined on the slide; story links; no redundancy (v57)

- Synced the user's editor change first: Kiviat moved back into the main talk (after system). Restored its progress bar and notes; it is live cut 2. Main talk: 19 slides; budget 11:25 (the user accepts up to about 12 min).
- pipeline: new "Idea" strip: β shapes the cwnd sawtooth, so an echo state network (ESN) can learn to read it from the router's trace. The phase cards are now plain one-line descriptions. Removed the numbers repeated on later slides (28 s, MAE, 40 ms, 50 s) and the two summary cards. 1 click.
- esn-how: title "What is an echo state network?"; definition line "A recurrent neural network [17]: a fixed, random reservoir and a trained linear readout"; new click "Why an ESN? Reservoir models have tracked time-varying parameters [16]; training is one regression". Removed the diagram legend, which the training slide repeated. 3 clicks.
- [16] and the LSTM/transformer reasoning now appear only on the ESN slide. Removed from the router card and the training notes.
- router: the click card now reads "β drifts … so one estimate is not enough", leading into Phase D.
- Spoken links: problem → "the router estimates it itself, with reservoir computing"; codesign → "β shapes the sawtooth the router sees"; data → "the sawtooth from the model"; setup → "the ESN never saw DCTCP; this is the real test".
- thanks: backup numbers corrected (threshold equation 22 added; outline 28; references 29–32); slide pointers fixed.
- cover: checkpoints and hard stops recomputed; live cuts are throughput, then Kiviat.

## Part 23 — ESN before the pipeline, no forward references (v58; checked against guide-ppt)

- Order 5–10: stability condition → echo state network (general) → pipeline (compact) → A: data → B: training → C: router. Slides 1–5 and 10–19 unchanged; 19 main slides; budget 11:10.
- Gap (slide 3): one-click chain "AQM stability needs TCP's parameters [10]–[12] → They live in the end hosts → The router cannot see them"; [13] as one small line.
- Stability condition: removed the repeated threshold-policy line (slide 2 already has it).
- ESN slide made general: h2 "An ESN keeps a fading memory; only its readout is trained". Input written as y_t (window of recent samples); no β, m or (3). Legend defines A, W_in, α_L, W_out and R̃ on the slide. Diagram label "input time series". Why card: "[16]; a modest corpus suffices". β̂ kept (user's choice).
- Pipeline: "Idea" strip removed; h2 "Train the ESN offline; use it at the router".
- Training slide: h2 "One regression on the synthetic corpus fits the readout". Steps: (3) with m = 9 and the trough-to-peak reason → states R → ridge (6). Weights table removed. Rows/pulse animation rebuilt without keyTimes (skill player rule).
- Router: card is general, using the paper's wording (traffic mix changes; some variants vary their cut); DCTCP is now explained only on the set-up slide.
- Threshold: legend no longer repeats β̂_trial.
- Set-up: corrected "access links set the RTT" to "their delay sets the RTT" (paper: propagation delay); UDP "2 Mbps each", "surges per source"; new line "ESN · trained on Compound TCP traces · tested here on DCTCP".
- Threshold adaptation: "Other AQMs: a fixed threshold or a fixed setpoint · ours moves with the traffic" (paper: ARED/DCTCP-K fixed thresholds; CoDel/PIE fixed setpoint); surges per UDP source.
- Kiviat click no longer repeats the title; takeaways 05 removed and 01 reworded; latency notes no longer point ahead.
- Thanks Q&A notes list backups by title (skill rule). Cover checkpoints updated. New asset: R̃.

## Part 24 — Plain ESN slide, equations at training, new Deployment slide (v59)

- ESN slide: no equations. Title "An ESN reads a hidden parameter from a time series"; steps The task → What it needs (memory) → The ESN (fixed reservoir, trained readout, one regression); diagram labels "fixed", "trained", "reservoir: memory". Why card kept.
- Training data: adds i(w) = αw(t)^(k−1), d(w) = βw(t) (Compound TCP [18]).
- Training: now holds (3), (4), (5), (6) with symbol legends; results card moved under the diagram; 3 clicks.
- Router: ends at the average cwnd trace c_s(t) (Little's law); title "The router rebuilds the average cwnd from packets"; ESN boxes moved out.
- New slide "deploy" (Phase C · Deployment): c_s (8) → mean-scale (9) → downsample D = 25 → embed (3) → normalise (4) with stored μ, σ ("as in training") → trained ESN → β̂(t) (7) → time-mean in [0.05, 0.95] → β̂_trial (click; under 40 ms). Eq. (9) shown below. Paper: Sec. III-B, Fig. 1 Phase C.
- Backup "ESN equations (3)–(7)" removed (all on main slides); thanks list and s5 description updated; s2 description mentions deployment.
- 20 main slides; prog widths round(1664·i/20); budget 11:45; cover checkpoints 5:15 / 7:00 / 10:40, hard stop 11:20.
- New assets: ctcp, cst, eq9, bhatt.

## Part 25 — Story-flow audit applied; training slide rebuilt (v60, artifact version 63)

- M1: "β varies over time" card moved from the router slide to the threshold slide (shown with the timeline as the reason to recompute). Router: no clicks, ~0:20; threshold ~0:50.
- M2/M3: training slide now shows "Downsample by D = 25", defines x_i, m = 9, ℓ = 1; (4) re-rendered in bold to match (3).
- S1: ESN slide step 01 now "Estimate β from a time series that it shapes" (no fourth "β hidden").
- S2: codesign link "it shapes the cwnd sawtooth over time".
- S3: training notes refer back ("as we saw") instead of repeating the trough-to-peak reason.
- S4: "mean absolute error 0.046" spelled out; RMSE moved to notes.
- N1: Phase C eyebrows "Estimation (1/2)" (router) and "Estimation (2/2)" (deployment), matching the pipeline card.
- Training slide layout: three columns (01 Prepare inputs (3), (4) · 02 Reservoir state (5) · 03 Ridge readout (6)), each with its picture above its equations; columns 02, 03 and the result card on clicks (3). (5) on two lines. Animations: sliding window, stacking states, pulsing readout; no keyTimes.
- Budget 11:50; cover checkpoints 5:15 / 7:05 / 10:45, hard stop 11:20.
- New assets: eq5b, eq4b, xi.

## Part 26 — Lighter ESN, pipeline map, calm training slide (artifact version 64)

- ESN slide: definition line removed; diagram enlarged to 900 px; plain labels "input time series", "fixed, random: the memory", "trained readout"; 12 node flickers removed (only the sliding window moves); three one-line points (Task · Needs memory · ESN [17]) and the "Why an ESN?" card; ~0:40, 3 clicks.
- Pipeline: SDN expansion moved under its header; each card has a grey pointer to its slides (Training data · Training · Router, Deployment · Threshold updates).
- Training slide: one thin static picture per column (corpus → windows; reservoir → R; R̃, P → W_out); definitions cut to one line per column; all animation removed; λ defined; ~0:55, 3 clicks. M1: link now names "The router rebuilds the average cwnd from packets".
- Threshold adaptation: plot enlarged to 576×650 (limited by its tall aspect ratio).
- Takeaways 01: "An ESN, trained once offline on synthetic traces, estimates β from router data alone."
- Router: flow boxes taller (260 px).
- Budget 11:40; cover checkpoints 5:05 / 6:55 / 10:35, hard stop 11:20.

- v65: ESN slide step 01 rebuilt as a row (text, β image, text) — the editor rejects an <img> inside a <p>. Scanned all slides: no other image sits inside a text block.

## Part 27 — Training-slide animations tied to the equations; clearer "needs memory"; takeaways fill the slide (artifact version 66)

- Training slide, one loop per column, each acting out its equation (no keyTimes; steps 0.7–0.8 s):
  - 01 (3), (4): a 9-sample window lights up on the downsampled trace → one row of bars Y_e[i] → centred and scaled bars Y_n → window steps on (9 s).
  - 02 (5): dot y_t enters through W_in → nodes dim (the 1 − α_L term) → nodes respond (rings; tanh via A) → new orange row r_t drops into R (11.2 s).
  - 03 (6): R gains a bias column of 1s (R̃) → P (β labels) beside it → arrow to "one solve" → W_out box highlights (6.4 s).
  - Labels are the equations' symbols (maths images); column 02 adds "y_t: row t of Y_n". ~1:05.
- ESN slide 02: "β sets how deep each cut is; that shows only over a stretch of samples" (refers back to the model slide).
- Takeaways: 38 px items, Scope/Next directly below, block centred; no new content.
- Budget 11:50; checkpoints 5:15 / 7:05 / 10:45.

## Part 28 — slide 9 (esn-train) minimal rebuild, v67
- Focus by dimming over 4 clicks: on arrival the title, three empty frames and headings (01 Embed + normalise, 02 Reservoir, 03 Readout) are the road map; clicks 1–3 light one column each and dim the earlier ones to 40 %; click 4 shows two result numbers (28 s on one CPU core · 0.046 mean absolute error, unseen segments).
- Pictures sit in 528×244 frames with thin grey arrows between them; per-column legends were replaced by one 26 px grey footnote line (D, x_i, m, ℓ, μ, σ, y_t, α_L, λ).
- Orange is kept only for new things (the window, the newest r_t row, W_out); Y_n bars are now slate, the y_t dot ink and the node rings grey.
- deck.css: added `.fragment.dim.visible{opacity:.4}.fragment.dim.current-fragment{opacity:1}`.
- Timing: slide ~1:10; total 11:55; cover checkpoints 5:20 / 7:10 / 10:50.
- Checks: chk.py clean, no keyTimes/calcMode, footnote ends above the footer, no img inside p, frames rendered at every click state.

## Part 29 — presenter and MINDS-audience role-play, applied in v68
- M1: speaker script trimmed from 1,827 to 1,466 spoken words (123 wpm over 11:55); trimmed detail moved to "If asked" (queues, problem, ESN, training data, ESN training, router, deployment, threshold).
- M2: cover hard stop moved to 11:30 (the plan reaches takeaways at 11:25).
- S1: slide 9 column 03 no longer dims; it stays bright with the result numbers.
- S3: pipeline C pointer → "Estimation (2 slides)".
- S4: thank-you Q&A pointers now name slides by title (deployment slide; the gap slide's title).
- A1: slide 9 error given its scale: "β in [0.05, 0.95]".
- A2: deployment row 1 merged to three boxes: Trace (8) → Mean-scale (9) → "Downsample, embed (3), normalise (4)" as in training.
- A3: full title "multiplicative-decrease (MD)" wrapped (1,808 px), so the title stays and the MD legend line moved above AI.
- A4: set-up metrics line expands FCT.
- A6: τ (minimum RTT, in (2)) vs τ̄ (mean RTT, in (8)) added to threshold notes and the Q&A list.
- Not applied, awaiting the user: S2 (slide 9 retitle), A5 ("radar chart" caption).
- Checks: chk.py clean, budget 11:55, no keyTimes/calcMode, changed slides rendered.

## Part 30 — surge percentages and R̃ definition, v70
- Threshold adaptation: click line now "9 Mbps per UDP source, so UDP takes 45 % of the link: at 30 ms the threshold falls 74 %, 19 → 5 packets, then recovers to 18". 45 % = 5 sources × 9 Mbps / 100 Mbps (paper: each UDP source's rate rises). Threshold values read exactly from the vector data of Fig. 2a (one seed; integer packets): 30 ms 19→5→18; 150 ms 40→35→39 (−12.5 %); 300 ms 48→43→48 (−10 %). The paper's text gives no percentages; notes say so.
- Fig. 2a band labels redrawn as "7 / 9 / 7 Mbps per source" (new asset qth_src); caption now "shaded: UDP surges of all 5 sources".
- ESN training, readout picture: labels R and 1 under the state block and bias column, a bracket under both with R̃ = [R | 1] (new asset Rtdef); footnote adds "P: β label of each row"; click-3 note explains the bias column and P (paper, eq. (6)).
- Checks: chk.py clean, budget 11:55; both slides rendered.

- v71: adaptation click line simplified to "UDP surges to 45 % of the link: the 30 ms threshold drops 74 %, then recovers"; exact values (19 → 5 → 18) stay in the notes.

## Part 31 — story-led speaker notes, v73
- All 20 main slides: notes rewritten to say only what the slide does not (meaning, "so what", bridge); no equations or symbols read aloud; one thread: the router is blind to β → teach it to see β → does it work?
- Notes layout: time and clicks, one or two "Say" lines per click, then the existing "If asked" lines (kept for Q&A). Picture/Technical/Link narration removed.
- Spoken script about 1,000 words. Budget 10:10 (1:50 buffer); cover checkpoints 4:45 / 6:15 / 9:15; hard stop at 10:30. Cut list unchanged.
- Wording that is the presenter's framing, not the paper's, approved by the user: "the same dance", "Remember β: the whole talk is about it", "Does it survive a packet simulator?", "The honest price", "First worry", "Next, we take on the learning-based AQMs".
- Checks: chk.py clean (click counts match).

- v74: training-data card reworded: "β changes only how deep each cut is, not when it happens. So one training set covers any TCP that cuts its window by a fraction".

## Part 32 — fewer clicks, v75
- Main-talk clicks 20 → 12. ESN: 3 → 1 (points 02–03 always visible; "Why an ESN?" on click). Adaptation: 2 → 1 (both lines together). Deployment, set-up, throughput, latency, Kiviat: 1 → 0. Pipeline kept at 1 (user's choice); ESN training kept at 4.
- Notes merged accordingly (click lines folded into "Say"); chk.py clean, budget 10:10.

- v76 takeaways: order is now estimate β → threshold "re-tuned periodically" → "Light enough for deployment at a router." → ns-3 results; loss line removed from the slide (still said aloud: "for slightly more loss"); notes updated.

## Part 33 — slide 9 readout label and 3 clicks, v85
- Readout picture: "one solve" replaced by the maths label "solve R̃ W_out ≈ P" (asset solveRWP), so R̃ and P beside an arrow can't be read as a product R̃·P. P column and arrow now always visible (no fade); only the bias column and the W_out outline still loop.
- Clicks 4 → 3: column 01 shows on arrival; click 1 = column 02 (plus a faded overlay over column 01, since the format turns :has() into fixed classes); click 2 = column 03; click 3 = result numbers.
- Notes: merged arrival line; new "If asked (why not R̃⁻¹P)" answer: R̃ is tall, so least squares with a ridge penalty; the ones column is the bias (intercept).
- chk.py now counts fragments sharing a data-fragment-index as one click. Built on the page-saved version 1797317479-3012 (identical to local).

- v87 cover: removed the slide-only background (#ECE8DF) so the cover uses the deck paper colour like every other slide; kept the user's title nudge (translate 0 9px). Built on the live page-saved cover.

## Part 34 — Annotated-PDF changes (v90)

Applied from the reviewer's annotated PDF (pages 1–7) plus the relevance concern:
- Cover: author line as in the paper, "Rishikesh T P and Sreelakshmi Manjunath", speaker bold and underlined; "with Dr" removed.
- Short references at the bottom of every citing slide (queues, problem, gap, model, codesign, esn-how, data, setup, takeaways): first author et al., "title", short venue, year. Full lists stay on the reference backups. ECN definition moved into the queues reference block.
- New slide "gap" (after problem): "This work lets the router learn what it cannot see". The gap row with [10]–[13]; a click reveals "This work" in plain words, no references or symbols. Problem slide now lists existing AQMs only, retitled "Existing AQMs are hand-tuned, static or heavy", 0 clicks.
- Model legend w, p, τ and the codesign condition line τ, C, w* are MathJax images. Single-letter variables inside sentences (β, μ, σ, λ, ℓ, D, m, t, P, d, w) use a serif-italic `.mi` span so they match the maths font without breaking line wrap.
- Codesign title: "Choosing the AQM threshold needs the hidden MD parameter"; equation 0.85× with the "stable ⇒ short queue" line beside it; old translate offsets removed.
- esn-how: "Echo State Network [17]"; diagram 0.955× to fit the references.
- Pipeline: "At the router" (SDN removed); SDN now only as a Q&A line on the thank-you slide, from the paper's Sec. III text.
- Takeaway 01: "The router learns the hidden TCP setting itself; the end hosts don't have to report it."
- Notes: bridge lines on pipeline, setup and takeaways; threshold notes drop SDN.
- 21 main slides, plan 10:30 (1:30 buffer), 12 clicks; checkpoints 5:05 / 6:35 / 9:35, hard stop 10:50.
- Wording not in the paper, to confirm: gap slide title and "This work" boxes; problem title; takeaway 01; note bridges; "et al." in place of "et. al.".

## Part 35 — Speaker notes rewritten for logical flow (v91)

- Every main slide's Say/Click lines rewritten so each opens with the question the previous slide raised (why queues → how AQMs set the threshold → what is missing → which setting → why it matters → how to estimate it → steps A–D → does it work → summary).
- No citation numbers or pointers to other slides in any spoken line; "If asked" lines kept for Q&A.
- Cover opening: "Good morning … joint work with Dr Sreelakshmi Manjunath … In this talk, the router learns it."
- esn-how 0:35 → 0:40 (need → what it is → how it works; click: why it suits). Plan 10:35 (1:25 buffer); checkpoints 5:10 / 6:40 / 9:40, hard stop 10:55. About 1,070 spoken words.
- Wording is mine (analogies such as "echoing around the links", the step-by-step bridges); facts are from the paper.

## Part 36 — Classical AQM examples; UDP surges (v100)

- problem: "Classical AQMs, e.g. RED [22], DCTCP-K [1]" — both from the paper (ARED's reference names RED; DCTCP-K is the paper's fixed-threshold baseline). Refs [1], [22] added; abbreviations moved into the reference block; notes mention both. The paper's introduction itself names no classical example: the choice is mine, to confirm.
- setup: UDP node reads "rate surges over time" (paper: each source rises from 2 Mbps to 4–10 Mbps in two or three surges).
- model: legend "w: average congestion window (cwnd)" — cwnd was defined only in the problem footnote, which no longer has it.
- Built on the live version 1797869089-1198 (includes the user's cover logo nudge).
