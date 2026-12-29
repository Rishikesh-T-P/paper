# Indeed shortlist, 10 Dec 2026

Searched Indeed India through the Indeed connector and read 18 postings in full. Applying is your step: click the title, sign in to Indeed and attach the PDF named in the row. Postings change daily, so check the role is still open first.

**Read this first.** You graduate in 2027. Most open full-time roles want someone who can join now with 1+ years of experience. Few postings fit a final-year M.Tech exactly, so the main route is still IIT Mandi CnPC on-campus hiring plus company graduate programmes (for example Code with Cisco FY27 on careers.cisco.com, not on Indeed). Before applying off-campus, check the CnPC policy on off-campus offers.

## Tier A: apply (fresher-friendly, or experience is flexible)

| Role | Company, place | Résumé | Why it fits | Gap to address in the cover note |
|---|---|---|---|---|
| [Junior C++ Developer](https://to.indeed.com/aay6kblk7v88) | Tradelab, Bengaluru (posted 7 Sep) | Networking SDE | 0–2 yrs, freshers with strong projects welcome; C++, TCP/IP, Linux, Git | DSA, OOP, multithreading not shown; posting is three months old |
| [Machine Learning Intern (PPO track)](https://to.indeed.com/aaht78sht4yn) | Enterpret, Bengaluru | ML Engineer | Wants one system owned end to end plus rigorous evaluation: iitmandi.app and the held-out evaluation of MambaTS | LLM-centred; lead with Ask Campus. Needs full-time onsite, so check it fits your M.Tech schedule |
| [Associate Engineer – Edge AI](https://to.indeed.com/aazwjq4844yr) | Aptiv / Wind River, Karnataka | ML Engineer | Python, Linux, AI coding tools, interest in the networking stack, on-device inference latency (your per-segment latency budget) | Asks 1–3 yrs; no Rust or embedded Linux |

## Tier B: stretch (strong domain match, but asks 1–4 yrs)

| Role | Company, place | Résumé | Why it fits | Main gap |
|---|---|---|---|---|
| [Software Engineer, C8000v virtual router](https://to.indeed.com/aa8jwqhcbst7) | Cisco, Bengaluru | Networking SDE | C/C++, TCP/IP, Linux, Python; routing platform | 1–3 yrs; BGP/OSPF/VLAN, YANG/NETCONF, Kubernetes. The same role is also listed at [this link](https://to.indeed.com/aam96nwt2zvn), so apply once |
| [Systems/Software Engineer (Networking, Linux, C, C++)](https://to.indeed.com/aa9fd7mynsxs) | HPE, Bengaluru | Networking SDE | Networking, Linux, C++, testing and debugging | 2–4 yrs |
| [Software Engineer, pyATS](https://to.indeed.com/aa62jxk97ks9) | Cisco, Bengaluru | Networking SDE | Python, network automation, TCP/IP | 2–4 yrs Python; test-framework focus |
| [Engineer, NMS AI](https://to.indeed.com/aarn4qq6fmlj) | Tejas Networks, Bengaluru | ML Engineer | Telecom domain plus LLM applications (Ask Campus, provider failover) | 1–3 yrs; vLLM, Ollama, LangGraph, RAG are mandatory |
| [Machine Learning Engineer, RL for network systems](https://to.indeed.com/aa8z2pw4xysq) | Avesha, Bengaluru | ML Engineer | ML for distributed networks, the closest topic match to your research | 3+ yrs, RL, Kubernetes; posted Feb 2026, likely closed |
| [Software Engineer III, Datacenter Networking](https://to.indeed.com/aaf29bch6snn) | Google Cloud, Bengaluru | Networking SDE | QoS and switch software; Master's preferred | 2 yrs embedded C/C++; a long shot |

## Skipped (experience far above a fresher)

Cisco AI control plane (7+ yrs), Cisco DC networking test (3 yrs), Opplane network development (2+ yrs, IPsec/VXLAN), Harman time-series ML (5+), Wipro research engineer (5–8), Phenom ML (4–7), Empower AI/ML (3+).

## Keyword check of your résumé against three JDs

`ats_check.py --jd` raw top-term coverage: Tradelab 20%, Cisco C8000v 20%, Aptiv Edge AI 32%. The tool counts every frequent word, including filler such as "freshers" and "welcome", so the percentages understate the fit. Missing terms you can honestly add, but only if a project supports them:
- "data structures", "algorithms", "debugging", "Linux" (already in skills; mention it in a bullet), "multithreading" (only if the ns-3/Slurm pipeline used it)
- Do **not** add BGP/OSPF/VLAN/YANG/Kubernetes/Rust: nothing on the page supports them, and an interviewer will probe them.

## Better sources than Indeed for your profile

- Cisco Code with Cisco FY27 and University Hiring roles at careers.cisco.com
- Arista, Juniper (HPE), Nokia, Ericsson, Qualcomm, Samsung R&D graduate pages
- Research roles: Microsoft Research India, TCS Research, IISc/IIT project positions (the publications count more there)

## Update 12 Dec: AI-datacentre networking roles open to freshers

| Role | Company | Experience | Why it fits |
|---|---|---|---|
| [Software Engineer](https://to.indeed.com/aa2wqlmkn6y6) | Nexthop AI (AI-datacentre switches, well funded), Bengaluru | "all experience levels" | Names **congestion control**, packet processing and SONiC for AI workloads. The closest match to your research. |
| [Software Engineer, routing protocols (DSE PI-Common)](https://to.indeed.com/aak9yvkn2mdn) | Cisco, Bengaluru | **0–3 yrs** | C/C++, OS, networking fundamentals; OSPF/BGP are a plus |
| [Cloud Platform Engineer Intern](https://to.indeed.com/aagwpvscc26k) | SambaNova (AI chips), Bengaluru | Student, M.S. preferred | 12-week summer internship; TCP/IP, Linux, Python; return offers possible |
| [Software Engineer, Routing (DSE)](https://to.indeed.com/aaqx4rnlh7pl) | Cisco, Bengaluru | Master's + 1–3 yrs (stretch) | Its preferred skills list "**QoS and congestion control**", which is exactly your topic |

Not open to freshers: Cisco Industrial IoT AI (3–6 yrs), Arista AI-datacentre network engineer (5–8 yrs), Fireworks AI systems (PhD new grad).

Skills these postings keep asking for: RDMA/RoCEv2, PFC/ECN/DCQCN, NCCL, SONiC. Your ECN/DCTCP/AQM work is the foundation of DCQCN, so you are one small project away from showing this on the résumé.

## Update 23 Dec: new finds

| Role | Company | Résumé | Fit | Watch out |
|---|---|---|---|---|
| [AI Research Intern](https://to.indeed.com/aagrtxnqvhks) | Proofpoint (cybersecurity MNC), Hyderabad, posted 3 Dec | ML Engineer | Current students; LLMs, AI agents, research mindset, reliable AI workflows: Ask Campus plus your papers | Focus is agentic AI for security; the stipend isn't stated ("competitive compensation") |
| [SDE-I (campus hiring)](https://to.indeed.com/aaxq6tj4nmxv) | Bluphlux, Hyderabad | Networking SDE | M.Tech eligible; DSA, OS, networks, plus ML/DL "a strong plus" | Posted July, may be closed; pay set by assessment |

Checked and not eligible: Rubrik CPD Winter Intern (CGPA 8+), Zycus Software Intern 2027 (B.Tech only, 80% in 10th, 12th and B.Tech, Java), Cisco ML Engineer Hyderabad (3+ yrs), Airbus SWE (4–7 yrs), Google ML Infrastructure early career (PhD only).

## Update 23 Dec: roles asking for 1–3 years (apply honestly)

Research years are not industry years. On every form, enter industry experience as **0**. Describe the research role (2025–present) as research or relevant experience. "Relevant experience" can include research; "non-internship professional" or "industry" experience cannot.

| Role | Company | Asks | Research counts? | Fit |
|---|---|---|---|---|
| [Applied Scientist, International ML](https://to.indeed.com/aag8mqyx988z) | Amazon, Bengaluru | Basic: programming + SQL; **publications preferred** | No years stated | Best stretch; posted June, check it's open |
| [Software Engineer, Routing (DSE)](https://to.indeed.com/aaqx4rnlh7pl) | Cisco, Bengaluru | Master's + 1–3 yrs "related" | Possibly | QoS and congestion control preferred |
| [Software Engineer, C8000v](https://to.indeed.com/aa8jwqhcbst7) | Cisco, Bengaluru | 1–3 yrs | Possibly | C/C++, TCP/IP, Linux |
| [Network Development Engineer](https://to.indeed.com/aa24cqhcwmcy) | NetBrain, Hyderabad | 2–4 yrs Python; BGP/OSPF/QoS | Unlikely | Network automation; posted May |
| [SWE – C++, Network Security](https://to.indeed.com/aawwsl9dfn7y) | Ivanti, Bengaluru | 2+ yrs networking/security appliances | Unlikely | C++, Python, TCP/IP; needs IPsec/SSL-VPN |
| Earlier list | HPE, Cisco pyATS, Tejas, Aptiv Edge AI, Google DC Networking | 1–4 yrs | Varies | See Tier B above |

Not eligible even with 2 yrs: Uber Scientist II (2+ yrs **industry** after an MS), Amazon MLE II (3+ non-internship), Microsoft SWE 2 Azure Network Device Health (5+; but the team is a perfect topic match, so target it through Microsoft new-grad hiring), Cytiva Research AI (4+), HPE AI research (PhD + 5).

## Update 23 Dec (second pass): posted 9–21 Dec

| Role | Company | Posted | Résumé | Fit | Watch out |
|---|---|---|---|---|---|
| [Software Engineer, Class of 2027](https://to.indeed.com/aaqn9qmv6kzj) | Bank of America (BA Continuum), Mumbai | 12 Dec | Networking SDE | **Freshers only, 2027 batch, M.Tech allowed, CGPA 6+**; C++/Python, Linux; tracks include network security, SRE, AI/ML | Majors listed: CS/CE/IT/MnC/DSAI. Your M.Tech is in the School of Computing and Electrical Engineering, so apply and state the school name exactly |
| [ML Intern (6 months, chance of a full-time offer)](https://to.indeed.com/aacc7dlhfzww) | Entrupy, Bengaluru (remote or hybrid) | 9 Dec | ML Engineer | Bachelor's or Master's students; PyTorch, probability, linear algebra; "market-competitive" pay | Computer-vision work; 6 months needs advisor approval |

Checked, not eligible: Cisco Enterprise Switching (5–8 yrs), Cisco Cygnus CI/CD (5–6 yrs Python), Everseen Applied AI (3–5 yrs), The Hartford Agentic AI (4+), Ericsson validation (6+).

## Update 23 Dec: targeted search (Nexthop, NVIDIA, Cisco routing, AI-infra startups)

| Role | Where | Experience | Status | Résumé |
|---|---|---|---|---|
| [Cisco Software Engineer (Evergreen), India, job 2015359](https://careers.cisco.com/global/en/job/CISCISGLOBAL2015359EXTERNALENGLOBAL/Software-Engineer-Evergreen-Full-Time-India-Engineering-UHR) | India (mainly Bengaluru), hybrid | 0 years | Evergreen pipeline; open status not confirmed | Networking SDE |
| [Cisco Software Engineer, Routing Protocols](https://jobs.cisco.com/jobs/ProjectDetail/Software-Engineer-Routing-Protocols-1-to-3-years/1443883) | India | 1+ years | Old listing (2025); probably closed | Networking SDE |
| [NVIDIA System Software Engineer, New College Grad 2027](https://nvidia.wd5.myworkdayjobs.com/en-US/NVIDIAExternalCareerSite/job/System-Software-Engineer---New-College-Grad-2027_JR2031573) | Location not confirmed (likely US) | New grad | Open | Networking SDE |
| [NVIDIA C++ Software Engineer, Infrastructure Tools, NCG 2027](https://nvidia.wd5.myworkdayjobs.com/en-US/NVIDIAExternalCareerSite/job/C---Software-Engineer--Infrastructure-Tools---New-College-Grad-2027_JR2027431) | Location not confirmed | New grad | Open | Networking SDE |
| [Nexthop AI careers](https://nexthopai.bamboohr.com/careers) | Bengaluru office | India roles seen: 3–5+ yrs; new-grad role is Santa Clara | Check in a browser | Networking SDE |

Not eligible: NVIDIA Bengaluru networking roles (5+ yrs); Sarvam AI infra/performance/platform roles (3–5+ yrs).
Leads to check: Yotta (Shakti Cloud), E2E Networks (GPU cloud), Together AI and Nebius in Bengaluru.

## Update 28 Dec: Qualcomm, Ericsson, Nokia, HPE and similar

| Role | Where | Experience | Résumé | Notes |
|---|---|---|---|---|
| [Qualcomm 2027 Campus Hire, Engineer SW (3094022)](https://careers.qualcomm.com/careers/job/446719783573) | Hyderabad, Bengaluru, Chennai, Noida | Freshers, 2027 batch, Master's accepted | Networking SDE | Eligibility and "apply by 8 Mar 2027" come from [careersat.tech](https://careersat.tech/jobs/qualcomm-2027-campus-hire-engineer-sw); the official page exists but its text could not be read |
| [Qualcomm Associate Engineer, WLAN Firmware](https://to.indeed.com/aazwyzdd4gyr) | Bengaluru | None stated | Networking SDE | ECE accepted; C/C++, OS, networking basics; posted 30 Oct |
| [Qualcomm Engineer (Software)](https://to.indeed.com/aasg2hkgk4cz) | Bengaluru | None stated | Networking SDE | Junior duties, "works under supervision"; posted 12 Nov |
| [HPE Networking Software Engineer, Data Plane (1219753-1)](https://hpe.wd5.myworkdayjobs.com/Jobsathpe/job/Bengaluru-Karntaka-India/Networking-Software-Engineer---Data-Plane_1219753-1) | Bengaluru | Unclear | Networking SDE | M.Tech listed; stretch, wants hands-on C/C++ networking |
| [HPE Intern (1211844)](https://hpe.wd5.myworkdayjobs.com/Jobsathpe/job/Bengaluru-Karntaka-India/Intern_1211844) | Bengaluru, hybrid | 2026/2027 batch, Master's accepted | Networking SDE | Stipend and duration not disclosed |
| [Dell Graduate Intern (D11709)](https://enterpriseplatform.dell.com/hcmUI/CandidateExperience/en/sites/CX_1001/job/D11709) | Bengaluru | 2026-2029 batches | Software Engineer | Stipend estimated by careersat.tech at 25k-42k a month |

Closed: Cisco "Code with Cisco" FY27 (2016168) and Cisco 2031151 (the user had already applied).
Weak match: [Nokia Applied R&D Engineer SW](https://to.indeed.com/aar9rbw2hczt), up to 3 yrs, Java and Spring Boot mandatory.
Not eligible: Ericsson SWE (4-6 yrs), Nokia IP Routing (3-10) and Broadband (4-8), Arista (5+), HPE System SW (2-4), Broadcom (2-4+ with M.Tech), Tejas (1-3 and 2-7).

## Update 28 Dec: full audit

"Company page" means the posting was read on the employer's own job system; "Indeed" means the full posting was read there; "job site" means only a third-party page was read, so confirm the details before applying.

**Dates to watch:** UIDAI internship closes 4 Jan 2027. Microsoft Research India fellows: last year opened 7 Jan and closed 15 Feb. NEC PhD closes 15 Jan 2027. Qualcomm campus hire closes 8 Mar 2027 (job site).

### Full-time, India

| Role | Where | Eligibility | Résumé | Source and notes |
|---|---|---|---|---|
| [Qualcomm 2027 Campus Hire, System Engineer](https://to.indeed.com/aabtzmykntqr) | Bengaluru | Bachelor's minimum, no years asked | Networking SDE | Indeed, 30 Sep; simulation and algorithm work, close to the ns-3 research |
| [KLA Software Engineer](https://to.indeed.com/aajkcntypns4) | Chennai | MTech with 0 years | Software Engineer | Indeed, 5 Nov; C#/.NET, C++, Angular |
| [SixSense AI Engineer](https://careers.sixsense.ai/jobs/8915762-ai-engineer) | Bengaluru | 0-2 yrs, freshers welcome | ML Engineer | Job site, 21 Dec; image, tabular and time-series models |
| [Vertex Software Engineer I](https://vertexinc.wd1.myworkdayjobs.com/VertexInc/job/Hyderabad-India/Software-Engineer-I_JR102879-1?source=LinkedIn) | Hyderabad | 0-2 yrs, 2025-2027 batches, M.Tech | Software Engineer | Job site |

### Abroad

| Role | Where | Eligibility | Résumé | Source and notes |
|---|---|---|---|---|
| [Arista Software Engineer Graduate 2026/2027](https://jobs.smartrecruiters.com/AristaNetworks/744000168502639-software-engineer-graduate-2026-2027) | Dublin | Master's accepted, no years asked | Networking SDE | Company page, reposted 22 Dec; C/C++, Go, Python, BGP/OSPF, switch chips. Visa support not stated |
| [Metabit Market Data Connectivity Engineer, 27 New Grad](https://to.indeed.com/aatv7bzrfzjd) | Singapore | Master's, Electronics named | Networking SDE | Indeed, 14 Oct; C++, Python, PCAP parsing, TCP/UDP; no finance experience needed. Visa not stated |
| [Tower Research Software Engineer C++, Graduate](https://to.indeed.com/aacjqdbk4xg6) | Singapore | Bachelor's; asks for a prior C++ internship | Networking SDE | Indeed, 9 Dec; stretch |

### Internships

| Role | Where | Eligibility | Résumé | Source and notes |
|---|---|---|---|---|
| [SambaNova Cloud Platform Engineer Intern](https://sambanova.ai/sambanova-available-positions/?gh_jid=6271382004) | Bengaluru | Current M.S. students | Networking SDE | Company page, 4 Dec; AI inference infrastructure. Asks for Docker, Kubernetes and Terraform exposure. Pay and PPO not stated |
| [PayPal Machine Learning, AI Intern](https://to.indeed.com/aax2k7ys29v6) | Chennai | Students, no experience needed | ML Engineer | Indeed, 22 Dec; 3 months; LLMs, PyTorch. Pay and PPO not stated |
| [UIDAI Technology Centre internship](https://career.uidai.gov.in/en) | Bengaluru | M.Tech accepted | ML Engineer | Job site; **closes 4 Jan**; one site reports Rs 40,000 a month; PPO not promised |
| [Harman Students/Trainees](https://jobsearch.harman.com/en_US/careers/JobDetail/Students-Trainees/33596) | Bengaluru | 2027 batch, M.Tech, electronics | Software Engineer | Job site; pay not stated |

### Research

| Role | Where | Eligibility | Notes |
|---|---|---|---|
| [Microsoft Research India, Research Fellow](https://www.microsoft.com/en-us/research/academic-program/research-fellows-program-at-microsoft-research-india/) | Bengaluru | MTech; other backgrounds, electronics included, accepted; must have graduated by joining | Company page. 1-2 years. 2027 dates not posted yet. Referrals are not considered; recommendation letters matter |
| [NEC Laboratories Europe, PhD in GenAI for mobile networks](https://euraxess.ec.europa.eu/jobs/484228) | Heidelberg | Master's degree | Job site. Fully funded, closes 15 Jan. Ask whether finishing the M.Tech in 2027 is acceptable |

### Checked, not a fit

Rubrik CPD Winter Intern (current CGPA 8+), Visa Singapore (needs existing Singapore work rights), Arista India software roles (listed mid-senior; the ones read ask 3-15 yrs or prior product work), HPE Network Validation (4-7 yrs), Cisco routing 23 Nov (Master's + 1-3 yrs; already listed as a stretch), Graviton C++ (3-5 yrs), AlphaGrep DevOps (monitoring shifts), Teradyne ML (3+), State Street and Zycus (B.Tech only), Microsoft apprenticeship (2026 Bachelor's), Amazon 6-month SDE intern (page read says 2028 graduates).
Not checked: NVIDIA and HPE job systems refused automated searches; TikTok, ByteDance and Standard Chartered graduate roles in Singapore were seen but not read.

## Update 28 Dec (last batch): added after reading eight more listing sources

**Top addition: Google DeepMind India, closes 31 Jan 2027.**

| Role | Where | Eligibility | Résumé | Source and notes |
|---|---|---|---|---|
| [Google Pre-Doctoral Researcher, University Graduate, 2027 Starts](https://www.google.com/about/careers/applications/jobs/results/131764895048704710-predoctoral-researcher-university-graduate-2027-starts-fixedterm-contract) | Bengaluru (DeepMind India) | STEM Bachelor's; Python or C/C++; ML research experience, publications count | ML Engineer | Company page. 24-month contract. Needs one PDF (projects, publications, research, references, statement of purpose up to 500 words, graduation date MM/YY) and a transcript. **Apply by 31 Jan 2027** |
| **Closed 29 Dec:** [Thales Embedded Software Intern](https://careers.thalesgroup.com/global/en/job/TGPTGWGLOBALR0347902EXTERNALENGLOBAL/Embedded-Software-Intern) | Bengaluru | M.Tech, Electronics & Communication | Networking SDE | Company page, 16 Nov. C/C++, DSA, microcontroller basics. Pay and PPO not stated |
| **Closed 29 Dec:** [Thales Software Intern](https://careersat.tech/jobs/thales-software-intern) | Bengaluru | Master's, electronics accepted | Software Engineer | Job site, 10 Nov |
| [ION Software Developer, 2027 Leadership Development Program](https://jobs.lever.co/ion/6f66cbb4-c882-4234-b84e-68baea56e1ea) | Noida, Mumbai, Pune, Hyderabad, Gurugram | 2027 graduate programme; no degree or CGPA rule stated | Software Engineer | Company page |
| [Stripe Software Engineer, New Grad, Dublin](https://stripe.com/jobs/search?gh_jid=8130881) and [Bucharest](https://stripe.com/jobs/search?gh_jid=8130922) | Ireland, Romania | Master's by summer 2027 in CS "or a directly related field" | Software Engineer | Company page. Stretch on degree and languages (Java, Ruby, JavaScript, Scala, Go). Visa not stated |
| [Tieto Junior Software Engineer, 5G RAN](https://jobs.smartrecruiters.com/Tieto2/744000166913671-junior-software-engineer-5g-ran-tieto-tech-consulting-m-f-d-?oga=true) | Bengaluru | Marked entry level; requirements are blank | Networking SDE | Company page, 14 Dec. Consultancy; the posting's internal fields name an Ericsson baseband team |
| [Microsoft Applied Sciences Intern](https://careersat.tech/jobs/microsoft-corporation-applied-sciences-intern) | Bengaluru, Hyderabad, Gurugram | One academic term must remain after the internship | ML Engineer | Job site, 26 Oct; it reports Rs 80,000-120,000 a month |

Leads, eligibility not read: Cisco Software Engineer [2034672](https://cisco.wd5.myworkdayjobs.com/en-US/cisco_careers/job/Bangalore-India/Software-Engineer_2034672-1) (about 3 days old), KLA [C++/Linux Associate](https://kla.wd1.myworkdayjobs.com/en-US/search/job/Chennai-India/Software-Engineer--C----Linux----Associate--Software-Development_2636502), Amazon SDE I [10611128](https://www.amazon.jobs/en/jobs/10611128), Harmonic, Juspay, Wayfair ML Intern, and the full list at https://careersat.tech/jobs/batch/2027.
Not a fit: Stripe New Grad Bengaluru (no longer on Stripe's board), GlobalFoundries AI compiler (senior role), Motorola GenAI Intern (Bachelor's students), NK Securities (asks for 2026 graduates).
