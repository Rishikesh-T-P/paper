# Deck audit: MINDS 2027 talk (Reservoir computing-based AQM)

Deck: https://claude.ai/artifact/EED8W4fgDGvii1dps3imwT · 28 slides (16 main + Thank you + 4 references + 7 backups)
Slot: 12 min talk + 3 min Q&A · plan 11:35

Status key: OPEN = not yet applied · PICK = recommended to apply

---

## Part 1 · Guide-style audit (supervisor's voice), 2026-12-03

Dials: workshop venue · senior voice · TCP/AQM domain pack. Report only; nothing edited.
Tools: style_lint (2 question headings, 3 acronyms before expansion; "center"/"Modeling" are inside reference titles, exempt; "FCT" was a false flag) ·
stylometrics on notes: 60 words/sentence (bullets count as one sentence), "we" about 4 per 1,000 (guide 6–17), hedges about 1 per 1,000 (guide 2–6).

### Critical (claim does not match the paper or the deck)
- **C1 · outline** — OPEN · PICK. Title "…to a short, stable queue": no stability evidence is shown. Fix: "From a TCP parameter opaque to the network to a stability-based threshold".
- **C2 · codesign** — OPEN · PICK. Notes and later slides cite (1) and (2), but neither equation is numbered on screen. Fix: label the fluid model (1) and the condition (2); rename card "Stable if [14]" to "Condition (2) [14]".
- **C3 · problem notes** — OPEN · PICK. "most of the latency we see … comes from packets queuing" vs paper "Much of the empirically observed latency … is attributed to the build-up of queues". Fix: use the paper's wording.

### Major
- **A1 · codesign, setup** — OPEN · PICK. Question headings "Who knows what?", "Why sweep RTT?". Fix: "What the router can and cannot read"; "RTT as the primary variable factor" with "Given that RTT is an uncontrollable network parameter, and large RTTs are detrimental to network performance, we use RTT as a primary variable factor."
- **A2 · several titles/cards** — OPEN · PICK. Colon reveals, contrast pairs, fragments: "The threshold adapts: it drops…", "But the decrease factor moves", "Neither need hold: …", "…: lightweight to deploy", "Cost: slightly more loss…", "today's AQMs either stay fixed or learn at a high cost". Fixes: problem title "Most AQMs need co-design with TCP parameters that are opaque to the network"; adapt title "The proposed AQM lowers the threshold during UDP surges and settles at a larger value at larger RTT"; router card "The MD parameter varies with time"; takeaway 05 "This comes with a slight increase in packet loss, of unresponsive and short flows."
- **A3 · notes** — OPEN · PICK. Metaphors and fragments: "buy the user", "does not cost throughput", "fills to the brim", "Exactly the case we want to test.", "The one idea to keep", "trial and error", "congestion by design". Fixes: "affect user-oriented performance", "does not reduce throughput", "the buffer fills up", "This is the setting we wish to evaluate.", "The central idea is …", "emulating congestion".
- **A4 · prior ("This work" card)** — OPEN · PICK. Use the paper's positioning sentence: "Unlike learning-based AQMs, our framework is aimed at a stability guarantee rather than an empirical reward."
- **A5 · results slides** — OPEN · PICK. No "Hence/Thus" takeaway. system: "Hence, the lower queue delay of our AQM comes with only a slight increase in packet loss."; kiviat: "Thus, the proposed AQM encloses the largest area at both RTTs."

### Moderate
- **B1 · deck-wide** — OPEN · PICK. "Decrease factor" and "hidden TCP parameter" are coinages; use "multiplicative-decrease (MD) parameter" and "a crucial TCP parameter … not readable to any network device" in the prior, router, esn and takeaways titles.
- **B2 · tput** — OPEN · PICK. Difference without a cause. Fix: "Our AQM marks early without starving the link, so throughput and goodput are similar to those of ARED and DCTCP-K."
- **B3 · system** — OPEN · PICK. Cause only in notes. Add: "…as its marking threshold is computed from the estimated MD parameter, rather than set from the RTT alone or tuned around a fixed set-point."
- **B4 · tput and others** — OPEN · PICK. "Ours tracks…" → "Our AQM tracks ARED and DCTCP-K at every RTT."
- **B5 · setup** — OPEN · PICK. Baselines no longer named on the set-up slide (colour-dot row removed in the editor). Add: "Compared with DropTail (the de facto policy), ARED (in Linux-based routers), CoDel (in some router firmware) and DCTCP-K (the recommended marking threshold)."
- **B6 · notes** — OPEN. "We" too rare; make method bullets first-person when notes are revised.

### Minor
- **D1 · slides** — OPEN · PICK. Expand PIE, CoDel, ARED, DCTCP-K (problem), "(ESN)" (esn title), "round-trip time (RTT)" and AIMD (codesign).
- **D2 · problem notes** — OPEN · PICK. "queuing" → "queueing".
- **D3 · thanks notes** — OPEN. "it still performs well" → "its performance is seen to remain favourable".
- **D4 · takeaways notes** — OPEN. "To sum up:" → "In this work, we …".

### S-conflict (talk format vs paper voice)
- **X1** numbers on slides (0.046, <40 ms, 28 s): keep.
- **X2** telegraphic slide text and message titles: keep.
- **X3** "Link → …?" bridges and "Say aloud" lines: keep; reword questions per A3.
- **X4** "Mean of 5 seeds · whiskers ±1 std" on three slides: keep once (tput).
- **X5** speaker cues ("be honest here"): your call.

---

## Part 2 · Role-play audit (guide-ppt §13), one agent per role

(added below once the role agents report)
