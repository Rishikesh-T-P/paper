### Supervisor (final audit, Sonnet, deck v19)
No must-fix. Numbers, cited lines and trade-offs match the paper.
Should: 03 restore "is attributed to … [1], [2]"; 04 and 07 sufficient-vs-necessary wording ("is guaranteed when"/"holds when"); 06 i(w) form for training (Compound TCP [18]) and "long-lived" in title; 08 link β̂(t) to β̄, α_D "running estimate"; 11 τ = minimum RTT (≠ average RTT of (1)), "heuristic floor"; 12 surge details, 1000 s runs, UO/SO grouping; 13 "in one run"; 14 axis starts at 1 Mbps; 16 loss and queue causes on slide; 18 "β̂ not measured in ns-3"; 24 remove unsourced CoDel remark.
Nice: 09 ESN-vs-LSTM line; 17 axis-order caveat; 21 δ, ρ; 26 "Estimates (on fluid-model traces)".
Content rules: fail — i(w)/d(w) symmetry (06); partial — conditions before results (12), define at first use (11, 14–16), one symbol per concept (τ; β̄/β̂), precise titles (04, 06, 07, 13, 18); pass — the rest.
Omissions: synthetic-data rationale, OpenFlow/P4, N from address/port pairs, "almost no bias", first threshold under DropTail (backup only), "implementation-friendly".
