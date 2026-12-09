# Résumé: Rishikesh T P

One LaTeX source produces two one-page, ATS-safe résumés:

| File | Use it for |
|---|---|
| `out/Rishikesh_TP_Resume_NetworkingSDE.pdf` | Networking software roles (Cisco, Juniper, Arista, Broadcom, Nokia, Qualcomm) |
| `out/Rishikesh_TP_Resume_MLEngineer.pdf` | ML / AI engineer and applied-scientist roles |
| `cnpc_content.md` | Text to paste into the **official IIT Mandi CnPC template** for on-campus placements (CnPC policy §2.3 requires its template) |

## Build
```bash
sudo apt-get install -y texlive-latex-recommended texlive-fonts-recommended texlive-latex-extra
./build.sh
```
`build.sh` compiles both variants and runs `ats_check.py` on each. You can also build on Overleaf: upload `resume.tex`. For the ML variant, add `\def\MLVARIANT{}` as the first line.

## Placeholders to fill (red `[TODO: …]` on the page)
1. Phone number and GitHub URL.
2. M.Tech CGPA, **exactly as on the transcript**, with no rounding.
3. B.Tech college, branch, years, city and CGPA.
4. MambaTS paper: co-authors, title and venue.
5. iitmandi.app backend or database, and the Campus World 3D engine (e.g. Three.js).
6. Relevant coursework you actually took. Add *Data Structures and Algorithms* and *Operating Systems* if true, because networking JDs screen for them.
7. An award, scholarship or TA duty. If you have none, delete the TODO.

**Prune skills you can't defend for 5 minutes at a whiteboard.** The checker lists skills that no bullet backs up: TCP/IP, Wireshark, Bash, scikit-learn, Linux, Git. Keep each one only if you can explain how you used it.

Do **not** add a JEE or GATE rank or score; the AIPC 2026–27 directive asks IIT students to remove them.

## Why it is built this way (research summary)
- **Single column, standard headings, text PDF.** ATS failures come mostly from layout and reading order. Text PDFs parse well on Greenhouse, Lever and Workday. Columns, icons, tables and text in page headers break parsing.
- **Ligatures off, Unicode map on, no small caps.** Without these, "fi" can extract as one glyph and small caps extract as "A CHIEVEMENTS". The checker tests for both.
- **The IIT tag twice:** "Indian Institute of Technology (IIT) Mandi" appears in the header and in Education. Keyword filters search for either form, and LLM rankers read the full name.
- **Headline sentence under the name.** LLM and embedding screeners rank by how well the résumé matches the role. One sentence that names the role and the top three proofs drives that match. It also covers the 6–7 seconds a recruiter spends on the first look.
- **One bold number per bullet.** Recruiters skim the bold text.
- **No hidden keywords or white text.** Screeners now detect these, and recruiters disqualify for them (USENIX Security '26 study, recruiter reports).
- **Publications with explicit status** ("Accepted", "Under review").
- **"Vibe coded" is never written.** Write "built and launched solo". "AI-assisted development" under Tools is honest and, in 2026, a plus, provided you can explain the architecture of iitmandi.app yourself.

## Tailoring each application (5 minutes)
1. Save the job description as `jd.txt`.
2. Run `python3 ats_check.py out/<variant>.pdf --jd jd.txt`. It lists the JD's top terms that are missing from the résumé.
3. For each missing must-have that is **true for you**, add the JD's exact spelling to Skills **and** to one bullet as evidence.
4. Rebuild and aim for ≥ 85% coverage. Keep the PDF to one page.
5. Upload as `Rishikesh_TP_<Company>_<Role>.pdf`. Fill the portal's form fields too, because some recruiters see only those.

## LinkedIn alignment
- **Headline:** "M.Tech (Research) @ IIT Mandi | ML for networks: TCP congestion control, AQM | Built iitmandi.app (700+ installs)".
- **Featured:** the COMSNETS 2027 paper or slides, and iitmandi.app.
- **Skills:** the same terms as the résumé, in the same spelling.
- **Experience:** "Graduate Researcher, NetSys Research Group, IIT Mandi", with the same bullets.

## Interview prep
Prepare the 10-question project defence (`book/content/12-7-resume.md`, §12.13) for MambaTS, the ESN-based AQM and iitmandi.app. Have each number's conditions ready: RTTs, seeds, baselines and topology.

## Sources
[Tech Interview Handbook](https://techinterviewhandbook.org/resume) ·
[techinterview: ATS formatting](https://www.techinterview.org/post/3233474603/ats-friendly-resume-formatting-engineers/) ·
[CareerBldr ATS tests](https://careerbldr.com/blog/ats-resume-myths-vs-reality/) ·
[Jobscan: AI screening](https://www.jobscan.co/blog/blog-ai-resume-screening/) ·
[USENIX Sec '26: prompt injection in résumé screening](https://www.usenix.org/conference/usenixsecurity26/presentation/zhang-mohan) ·
[Careers360: AIPC JEE/GATE rule](https://news.careers360.com/iit-placement-guidelines-students-told-remove-jee-ranks-gate-scores-resumes-companies-job-offers-aipc-general-reserved-category) ·
[IITM résumé guidelines](https://internship.iitm.ac.in/downloads/Internship_Resume_Guidelines_2025-26.pdf) ·
[Cisco Master's new-grad JD](https://jobs.cisco.com/jobs/ProjectDetail/Software-Engineer-Master-s-New-Grad/1434769) ·
IIT Mandi CnPC Placement Policy Ver. 2021.
