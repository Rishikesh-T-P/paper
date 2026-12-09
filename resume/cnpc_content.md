# Content for the IIT Mandi CnPC résumé template (on-campus placements)

The CnPC policy (§2.3, Ver. 2021) says: *"Students registered by CnPC shall prepare a resume as per the template of CnPC … Resume checks will continue throughout the internship/placement process … If any discrepancies are found, the student would be debarred."*

So for **on-campus** placements, download the current template from the CnPC portal and paste the blocks below into its fields. Use the LaTeX PDFs in `out/` for **off-campus** applications, LinkedIn, referrals and careers portals.

Rules for both versions:
- Do **not** write a JEE or GATE rank or score. This follows the AIPC 2026–27 directive.
- Write the CGPA **exactly** as it is on the transcript, without rounding.
- Keep proof of every number. Save screenshots of the analytics showing 700+ installs and about 300 DAU, plus the paper's acceptance email. CnPC verifies claims.

---

## Education (table rows, reverse chronological)
| Degree | Institute | Year | CGPA/% |
|---|---|---|---|
| M.Tech (Research), School of Computing and Electrical Engineering | Indian Institute of Technology Mandi | 2025–2027 | 7.63/10 |
| B.Tech, Electronics and Communication Engineering | Cochin University of Science and Technology (CUSAT) | 2021–2025 | 8.01/10 |
| Class XII | [board / school] | [year] | [%] |
| Class X | [board / school] | [year] | [%] |

## Research experience / M.Tech thesis
**Machine learning for TCP congestion control and router queue management**, NetSys Research Group, IIT Mandi. Guide: Dr Sreelakshmi Manjunath. 2025–present.

*Reservoir computing-based AQM (accepted, MINDS @ COMSNETS 2027)*
- Designed an echo state network that infers TCP's hidden multiplicative-decrease factor from aggregate router traffic: mean absolute error 0.046, under 40 ms per estimate, 28 s of single-core training.
- Used the estimate to re-tune a stability-based ECN-marking threshold every 50 s. It can be deployed from an SDN controller through an OpenFlow meter or P4 register.
- In ns-3 with mixed DCTCP, UDP and CUBIC traffic at RTTs from 30 to 300 ms, it gave the lowest queuing delay and end-to-end latency of all the schemes compared (DropTail, ARED, CoDel, DCTCP-K), at near-full link utilisation.

*Passive per-flow CWND inference with MambaTS (under review, IEEE ICASSP 2027)*
- Recovered the congestion windows of 60 concurrent TCP flows passively at a single router, using a selective state-space (Mamba) model in PyTorch on 10 router-side packet features (R² 0.977 vs a 0.687 linear baseline).
- On CUBIC, its RMSE was about 2x lower than Random Forest and about 4x lower than a Kalman filter; on BBR it detected loss events 25% better. It held R² 0.982 at an unseen RTT under mixed CUBIC/NewReno, UDP and short-flow traffic.
- It generalised across NewReno, CUBIC and BBR and to held-out RTTs from 140 to 550 ms. The model is 7.9 MB, 2,200x smaller than the Random Forest. Training and test data came from my own ns-3.43 (C++) simulations, processed by a Python pipeline.

*Switch-local congestion detector (research prototype)*
- Cut congestion-detection delay from about 15 s to 0.37 s versus the published rule, with F1 0.998 and zero false alarms on 3,552 held-out ns-3 runs, by sizing the analysis window to buffer drain time.

*Large-scale AQM evaluation*
- 1,750 parking-lot ns-3 simulations across 7 TCP variants: lowest queue delay in 139 of 140 settings; packet-trace reader sped up 29–36x for 1–10 Gb/s runs.

## Publications
1. Rishikesh T P and S. Manjunath, "Reservoir computing-based adaptive queue management for networks carrying TCP flows," MINDS Workshop, COMSNETS 2027, Bengaluru. Accepted.
2. Rishikesh T P, S. Manjunath and P. Rajan, "Sequence models for TCP state estimation in network middleboxes," IEEE ICASSP 2027. Under review.

## Projects
**iitmandi.app: anonymous campus super-app (solo).** An installable PWA with 15+ tools: bus tracker, cab pool, marketplace, course reviews, timetable, CGPA calculator and communities. It has 700+ installs (about 1 in 3 IIT Mandi students) and about 300 daily active users. Built with JavaScript, HTML, CSS and [backend].

**Campus World: 3D web game of IIT Mandi.** A browser-based 3D open world on Sentinel-2 satellite terrain, with a motorbike and a paraglider, missions and 48 collectibles. Built with [engine].

## Technical skills
Networking: TCP/IP, TCP congestion control (NewReno, CUBIC, BBR, DCTCP), AQM (RED, CoDel, PIE), ECN, SDN (OpenFlow, P4), ns-3, Wireshark.
Languages: C, C++, Python, JavaScript, Bash.
ML: PyTorch, scikit-learn, state-space models (Mamba), LSTM, echo state networks, Kalman filtering.
Tools: Linux, Git, LaTeX.

## Positions of responsibility / achievements
- Speaker, MINDS Workshop at COMSNETS 2027, Bengaluru (January 2027).
- [award, scholarship or TA duty]
