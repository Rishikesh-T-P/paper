# What went on the résumé and why (from the three Work Dossiers, 10 Dec 2026)

I scored each piece of work on five criteria: relevance to the role (×3), measured impact (×2), verified evidence (×2), ownership (×1) and how well you can defend it in an interview (×1).

## Chosen

| Work | Networking SDE | ML Engineer | Key verified numbers (source) |
|---|---|---|---|
| ESN-based AQM (MINDS @ COMSNETS 2027, accepted) | 3 bullets, first | 2 bullets | MAE 0.046 (`ProposedMechanism.tex:381`); 2.1–7.6x lower queue delay than ARED at throughput within 0.6% (`summary_pareto_dynamic.csv`) |
| Large-scale AQM evaluation (P50–P59) | merged into the AQM bullets | – | 1,750 parking-lot simulations, best in 139/140 settings (`phase58/.../summary.csv`); trace reader 29–36x faster (`PHASE59_LOG.md:96`) |
| MambaTS CWND inference (ICASSP 2027, under review) | 3 bullets | 4 bullets, first | R² 0.977 vs 0.687 (`CLAIMS.md` claim 1); ~2x / ~4x lower RMSE (`PerformanceEvaluation.tex:112`); R² 0.982 under mixed traffic (`heterogeneous_testing/FINDINGS.md` §3) |
| Baseline benchmark and RF audit | 2.67 ms latency, 2,200x smaller | 2 bullets | `rebuttal/results/bench.csv`, `bench_rf.csv`; 185x gap (`results/rf_buf2084_591373/cwnd_pipeline.log`) |
| Congestion detector R3 | 1 bullet | 1 bullet | 15 s → 0.37 s; F1 0.998, 0 false alarms on 3,552 runs (`R3_evaluation_labelled_simulations.pdf` p22) |
| iitmandi.app | 1 bullet | 1 bullet | 700+ installs and ~300 DAU (**your figures; keep the analytics screenshots**) |
| Multiplayer netcode | 1 bullet | – | 18-byte frames (`protocol.js:27`); p95 9.4 cm (re-run of `net-accuracy.mjs`) |
| Ask Campus (LLM) | – | 1 bullet | 5 providers (`_worker.js:2312-2391`); 100-prompt harness |

## Left off the page (keep for tailoring)
- **Little's-law cwnd estimator.** Strong for networking, but it overlaps with the AQM paper. Use it in interviews.
- **Campus World 3D twin** (374 buildings, 312 KiB budget). Swap it in for general-SDE or frontend roles.
- **Live bus tracker** (median + MAD consensus in PL/pgSQL). Swap it in for backend or full-stack roles.
- GLOBECOM draft and survey, BBR teaching testbed, LEARNING syllabus, Convex Optimization homework.

## Claims removed because the dossiers could not verify them
- "Up to 29% higher R² than LSTM". The context-matched LSTM **wins on trained RTTs** (`FINDINGS_reset.md`), so do not claim to beat LSTM in general.
- "Lowest latency at every RTT" (replaced by the measured ratios against ARED and DropTail).
- C, Wireshark, P4 and OpenFlow as skills: nothing in your code uses them. Add them back only if you can show and defend them.

## Interview traps to prepare for (from the dossiers)
1. **Detector F1:** a trivial "queue non-empty" rule also scores F1 0.998 on the smooth test sets, with 10 false positives against R3's 0. Your real win is the **0.37 s delay, zero false alarms and one setting portable across speeds**. Say so before you are asked.
2. **LSTM vs MambaTS:** the LSTM wins interpolation and event detection, and MambaTS wins far extrapolation. Give the honest version.
3. **RF audit:** the RF code is a colleague's. Describe the result as an evaluation-protocol finding, not as criticism, and credit them.
4. **AI assistance is high** across every project. Work through `Research 2.0/LEARNING` sections 2, 3, 5 and 6. Be able to explain without notes:
   - ESN vs LSTM;
   - Takens embedding;
   - teacher forcing and data leakage;
   - Little's law;
   - WebRTC NAT fallback;
   - the token bucket.
5. **ICASSP Conclusions** overstate RF and Kalman failing on BBR; fix this before camera-ready.
