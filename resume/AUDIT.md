# Role-play audit of both résumés (10 Dec 2026)

Each reader below saw the PDF the way that reader really sees it. The ATS parser and the LLM screener read the extracted text layer (`pdftotext` / pdfplumber). The humans read the rendered page. Every finding was fixed in `resume.tex` unless it is marked **open**.

## 1. ATS parser (Workday / Taleo / Greenhouse style)
| Finding | Fix |
|---|---|
| Right-aligned dates came loose from their entries in the text layer ("2025–2027" appeared after *both* degrees), so dates could attach to the wrong school or job | Dates and places now sit inline: `IIT Mandi \| 2025–2027 (expected) \| Mandi, India` |
| R² extracted as "R2" and × as "x" | Real Unicode glyphs (`textcomp`), checked in the extracted text |
| No location in the header; many ATS search filters use it | Added "Mandi, Himachal Pradesh, India" |
| The LinkedIn URL was so long that it wrapped the header | The header shows a clickable **LinkedIn** label. The URL is in the PDF link, and portals have a separate LinkedIn field. The GitHub URL is short, so it stays as visible text |
| Section headings | Standard names in a fixed order, checked automatically |

## 2. LLM / semantic screener (ranks résumés against a job description)
- **Networking SDE JD** (Cisco new-grad style: C/C++, Python, TCP/IP, Linux, routing/switching, data structures). Strong matches: TCP, congestion control, C++, Python, Linux, packet capture, latency, simulation, plus 2 papers. Keyword-bank coverage: 71%.
- **Gaps (open):** routing/switching (OSPF, BGP, VLAN), C, data structures, operating systems, Wireshark. None appear in your work, so none were added. If you have taken Computer Networks, OS or DSA, uncomment the coursework line for those applications.
- **ML Engineer JD:** 100% keyword coverage. Training, evaluation, baselines, ablations, latency, PyTorch, Slurm/GPU. A screener scores semantic fit highest where each bullet ties a method to a measured result, and every bullet here does that.
- No hidden text and no keyword stuffing. Both are detected and penalised by modern screeners.

## 3. Recruiter / HR (non-technical, 6–7 second skim)
| Finding | Fix |
|---|---|
| The first AQM bullet opened with jargon ("echo state network… decrease factor") | The plain-impact bullet now comes first: "Cut mean queueing delay 2.1–7.6× versus ARED" |
| Projects (700+ installs, the easiest numbers for a non-specialist) sat under Publications | Projects now come before Publications |
| Name, IIT, headline sentence and bold numbers are visible in the top third | Kept |

## 4. Networking hiring manager (Cisco / Juniper / Arista)
- Likes: ns-3 in C++, 7 TCP variants including BBRv2, the parking-lot topology, 1–10 Gb/s scaling, 18-byte binary frames, WebRTC with NAT fallback.
- Will probe: "Is any of this on real hardware or a real kernel?" Answer honestly that it is simulation. The live multiplayer system is real deployed networking.
- "Durable Objects" means nothing to most networking managers, so it now reads "a Cloudflare WebSocket relay".

## 5. ML hiring manager
- Likes: baselines (LSTM, PatchTST, iTransformer, DLinear), ablations, held-out RTTs, the seed-split dataset, latency and size profiling, and the 185× leakage audit (a strong signal of evaluation maturity).
- Will probe: data size (24K training / 7K test windows), LSTM vs Mamba on trained RTTs (the LSTM wins there; say so), and why R² is reported (see `SELECTION.md`).

## 6. IIT Mandi CnPC verifier (misleading claims mean debarment)
| Finding | Fix |
|---|---|
| "Accepted; presented, January 2027" was **false** on 10 Dec 2026, because the talk is on 5 Jan 2027 | Now reads "Accepted; to be presented, January 2027". Change it to "presented" after 5 Jan |
| 700+ installs, ~300 DAU, "1 in 3 students" | **Open:** keep analytics screenshots as proof |
| ICASSP "Under review" | Correct; update it when the decision arrives |

## 7. Skeptical technical interviewer
| Finding | Fix |
|---|---|
| "deployable from an SDN controller" implied an implementation that doesn't exist | Now "designed to run on an SDN controller" |
| Detector F1 0.998: a trivial rule scores about the same on the smooth sets | Kept, because the bullet leads with the delay (15 s → 0.37 s) and zero false alarms. Prepare the answer in `SELECTION.md` |
| "Linux" was listed under skills with no evidence | Now shown in a bullet: "two Linux HPC clusters" |

## 8. Design / typography reviewer
- One page, single column, Charter at 10 pt, clean 0.45 in margins and even spacing (≈40 pt spare at the bottom).
- No orphan lines; the checker enforces this.
- Every link is clickable: phone (tel:), email, LinkedIn, GitHub and iitmandi.app.

## Open items for you
1. **Set a LinkedIn custom URL** (LinkedIn → *Edit public profile & URL*), e.g. `linkedin.com/in/rishikesh-tp`. Then the header can show the URL as text, which is best for both people and parsers.
2. **Use a personal email for off-campus applications.** The student address may stop working after 2027, while recruiters reply months later. Tell me which address and I'll swap it in.
3. Proof screenshots for the app numbers.
4. After 5 Jan 2027, change "to be presented" to "presented".
