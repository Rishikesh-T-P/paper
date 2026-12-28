# Cisco preparation: referral and tests

Job applied: **Software Engineer, Bangalore, Job ID 2031151** (plus one other Cisco application).

---

## Part A: getting a referral

### 1. Who to ask (LinkedIn search)
Put these in the LinkedIn search bar, then filter by **People**:
- `Cisco IIT Mandi`: IIT Mandi alumni at Cisco (best).
- `Cisco CUSAT`: CUSAT alumni at Cisco.
- `Cisco Bangalore software engineer routing` or `Cisco IOS XR`, `Cisco Catalyst`, `Cisco data center switching`: people in networking teams.

Who to pick first:
1. **Engineers with 1–5 years' experience.** They answer more often than managers and can refer directly.
2. Alumni of your college over strangers.
3. People in networking teams (routing, switching, data centre) over unrelated teams.

Aim for **8–10 people**, not 1. Expect 2–3 replies.

### 2. How Cisco referrals work
- The employee refers you through Cisco's internal portal. They need **your name, email, the Job ID (2031151) and your résumé**.
- You have already applied. Many portals still accept a referral afterwards and link it to your application. If the employee's portal says you are already in the system, ask them to **message the recruiter or hiring manager for 2031151** instead. That often works better anyway.

### 3. Messages

**Connection note (under 200 characters):**
> Hi [Name], I'm an M.Tech (Research) student at IIT Mandi working on ML for TCP congestion control. I've applied to Cisco Bangalore (Job 2031151) and would value a quick word. Thanks!

**After they accept:**
> Hi [Name], thanks for connecting!
>
> I'm Rishikesh, M.Tech (Research) at IIT Mandi, graduating 2027. I've applied for the Software Engineer role in Bangalore (Job ID 2031151), and wanted to ask whether you'd be comfortable referring me, or passing my profile to the hiring team.
>
> • Research on congestion control and router queue management in ns-3 (C++): first-author paper accepted at COMSNETS 2027 (MINDS workshop), second paper under review at ICASSP 2027
> • Python/PyTorch sequence models that infer TCP state passively at a router
> • Built and run iitmandi.app alone, a campus app in daily use at IIT Mandi
>
> Résumé attached; a short summary for the referral form is below. If referring isn't possible, I'd still really value 10 minutes on what your team works on.
>
> Thanks a lot!
> Rishikesh
>
> *Summary:* M.Tech (Research), IIT Mandi, 2027. Congestion control and AQM research in ns-3/C++ (COMSNETS 2027 accepted; ICASSP 2027 under review). Python/PyTorch, Linux. Applied: Software Engineer, Bangalore, 2031151.

**Follow-up (once, after 5–7 days):**
> Hi [Name], just following up in case this got buried. No worries if it's not a good time. Thanks either way!

### 4. Tracker
| Name | Team | Alumni of | Sent | Accepted | Asked | Outcome |
|---|---|---|---|---|---|---|
| | | | | | | |

Rules: one message per person, change the brackets each time, never write "ICASSP accepted", and thank them whatever happens.

---

## Part B: online test and interviews

### What to expect (reported by candidates; varies by drive)
- **Online test:** about 70–90 minutes on HackerRank, proctored. Usually **2 coding problems (DSA)** plus **MCQs on networking, OS, C/C++ and CS fundamentals**, sometimes aptitude and output prediction.
- **Technical interviews (1–2):** DSA live coding, CS fundamentals (networking and OS are frequent), and a **deep dive into your projects**.
- **Managerial round:** projects, decisions, teamwork.
- **HR round:** behavioural questions, best answered with STAR stories (Situation, Task, Action, Result).

Sources: [FacePrep](https://faceprep.in/article/cisco-hiring-process-for-freshers-2026/), [TechPrep](https://www.techprep.app/companies/cisco/rounds/online-assessment), [Glassdoor reviews](https://www.glassdoor.co.in/Interview/Cisco-Interview-E1425-RVW92240465.htm), [LeetCode post on the Cisco 2027 OA](https://leetcode.com/discuss/post/8395487/).

### 4-week plan (about 2–3 hours a day)

| Week | DSA (1.5 h/day, in C++) | Fundamentals (1 h/day) |
|---|---|---|
| 1 | Arrays, strings, hashing, two pointers, sliding window, sorting, binary search | **Networking:** OSI/TCP-IP layers, TCP vs UDP, handshake and teardown, flow vs congestion control, IP addressing and subnetting, ARP, DHCP, DNS, NAT |
| 2 | Linked lists, stacks, queues, heaps, intervals, prefix sums | **Routing and switching:** VLANs and trunking (802.1Q), STP, MAC learning, static vs dynamic routing, **OSPF** (link-state, areas, LSAs, Dijkstra), **BGP** (path-vector, eBGP/iBGP, AS path, attributes), ACLs, QoS basics |
| 3 | Trees, BST, BFS/DFS, graphs, shortest paths (Dijkstra, BFS), topological sort, union-find | **OS:** processes vs threads, scheduling, **mutex, semaphore, deadlock**, producer–consumer, virtual memory and paging, interrupts vs polling, system calls, IPC |
| 4 | Dynamic programming (1D/2D, knapsack, LIS), greedy, bit manipulation; **2 timed mock tests** (2 problems in 60 min) | **C/C++:** pointers, memory layout, `malloc` vs `new`, virtual functions, constructors and destructors, references, STL containers, `std::thread` and `std::mutex`, output-prediction questions |

**Practice sources:** LeetCode (filter "Cisco", Easy and Medium), the Striver or NeetCode 150 list for coverage, GeeksforGeeks Cisco interview experiences for MCQ style.

**Why weeks 2 and 3 matter for you:** BGP/OSPF/VLAN and multithreading are on your résumé but not backed by a project. Interviewers will test them. Know them well enough to explain and draw.

### Questions on your own work (prepare a 2-minute answer for each)

**AQM paper (COMSNETS 2027)**
1. What is AQM, and why are DropTail, RED and CoDel not enough?
2. What is an echo state network, and why choose it over an LSTM here?
3. How do you infer the multiplicative-decrease factor at the router without help from end hosts?
4. How is the ECN-marking threshold set, and why is it stable?
5. What would it take to run this on a real switch? (Line-rate constraints, memory, a P4 or data-plane implementation.)

**Congestion-window inference (ICASSP 2027, under review)**
1. Why passive inference? Who would use it (operators, middleboxes, debugging)?
2. Why Mamba (a state-space model) over Transformers or LSTMs? (Linear time in sequence length, small model, latency.)
3. What features come from packet headers? How do you get ground truth in ns-3?
4. How does it generalise to RTTs not seen in training, and where does it fail?

**iitmandi.app**
1. Draw the architecture: client, Cloudflare Workers, Firebase, Supabase.
2. How does WebRTC connect two peers? What are STUN, TURN and NAT traversal, and why the WebSocket relay?
3. How does the token-bucket rate limiter work?
4. How does Ask Campus fail over between LLM providers? What breaks at 10× users?

**Cisco-flavoured questions**
- What happens when you type a URL in the browser? (DNS, TCP, TLS, HTTP, routing.)
- How does a switch learn MAC addresses? What does a router do when no route matches?
- OSPF vs BGP: where is each used, and why?
- How would you debug packet loss between two hosts? (ping, traceroute, tcpdump/Wireshark, interface counters.)
- Why do AI data centres care about congestion control? (Link this to your research: RoCE, ECN, DCQCN.)

### HR stories (STAR; prepare 4)
1. **Built something alone:** iitmandi.app, from idea to launch and users.
2. **A hard technical problem:** for example, getting the model to generalise to unseen RTTs.
3. **A setback:** a result that didn't work, or a rejected submission, and what you changed.
4. **Working with others:** your advisor, co-authors, or app users' feedback.

Also prepare short answers to "Why Cisco?" (networking is your research area; AI data-centre networking) and "Where do you see yourself in 3 years?".
