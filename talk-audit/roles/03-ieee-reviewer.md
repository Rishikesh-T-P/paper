### IEEE reviewer (role agent report, 2026-12-03)
"I believe what is plotted, I query what is only asserted, and I count the seeds."

- cover · must · notes header "9 min" vs "12 min".
- prior · should · "Neither need hold" overreaches; paper argues only (ii) → "(ii) need not hold: …".
- codesign · should · three names for one concept ("drop threshold", "drop/mark", q_th) → "dropping/marking threshold q_th". Should: τ defined as average RTT, but in f(q_th) it is the minimum RTT averaged across flows (Sec. III-B) → footnote on threshold slide.
- router · must · card overruns footer/page number. Should: β vs effective β̄ conflated; paper keeps β̄ for the aggregate the ESN estimates.
- esn · must · title states accuracy generally; MAE measured on synthetic fluid-model traces only → "…MAE 0.046 on unseen synthetic fluid-model traces, under 40 ms per estimate". Should: caption overlap.
- pipeline · OK (numbers match Table I, Fig. 1).
- threshold · should · card "Condition (2)" shows f with κ = 0.9, no [13] citation, only regime w* ≥ Cτ → "f from (2), regime w* ≥ Cτ, κ = 0.9 [13]".
- setup · nice · cite ns-3 [20]; "30–300 ms in 30 ms steps"; agrees B5.
- adapt · must · title "UDP surges" (plural) but a clear dip only in the 9 Mbps surge; paper: "during a strong UDP surge" → "The threshold falls during a strong UDP surge and settles higher at larger RTT".
- tput · nice · truncated axes.
- latency · must · FCT multiplier clipped, reads "·10⁴"; paper Fig. 2b "·10²"; stray ")" → re-crop. Should: overlap within ±1 std → "Lowest mean latency at every RTT, close to ARED and DCTCP-K"; delete duplicate bullet.
- system · must · "slightly higher loss" names no comparator; at 30 ms ours ≈7.6 % is above every policy → "Slightly higher loss than ARED, CoDel and DCTCP-K at most RTTs" (paper's wording); notes admit gap largest at 30 ms. Nice: "DCTCP negligible loss" observed, not plotted.
- kiviat · should · "improves as RTT grows" rests on two points → "from 30 to 300 ms"; notes: explain normalisation of LB metrics.
- takeaways · must · general claims from local result; stability limitation missing from main deck → add "Stability guarantee: long-lived AIMD flows only; ESN error on synthetic traces."
- ref1 · nice · [2] lacks URL/access date (same in paper).
- ref3 · should · [15], [18] never cited on slides; add [18] to b1/b4, [15] to codesign.
- ref4 · nice · [20] never cited; [22] no report number (same in paper).
- b1 · must · notes say "scored by MAE on the test corpus" — not in paper, implies tuning on the test set → delete "on the test corpus".
- b4 · should · "still covers it" is argued, not measured → "is argued to cover it".
- b6 · should · CoDel ≈70 ms queue delay vs 5 ms target unexplained → "as configured in ns-3.43; not investigated".

Likely Q&A: (1) β̂ accuracy for DCTCP in ns-3 (partly answered); (2) loss trade-off and CoDel configuration (CoDel not answered); (3) what "stability-based" guarantees with UDP/short flows (notes only).
