# Résumé and CV

## Contents
1. Decide the format
2. Write it
3. Make it readable by software
4. Check it
5. Role-play audit
6. Tailor to one job
7. Which résumé to send

## 1. Decide the format

Norms differ, so check a recent local source for the target country and profession instead of assuming. Settle these first:

- **Name and length.** One page suits most students and early-career people in the US, Canada and India. Two pages are normal in the UK, Ireland, Australia and much of Europe. Academic and medical CVs run longer.
- **Photo, date of birth, marital status.** Leave them out for the US, UK, Ireland, Canada and Australia. Some countries still expect a photo. Leave them out if unsure.
- **Required templates.** Some placement offices, public services and Europass applications insist on their own form. Use it, and supply the content.
- **Exact numbers or general wording.** Numbers usually help, but some people prefer not to show them, or can't for confidentiality. Ask once if it isn't clear, then follow it everywhere.

Make one version per kind of target role, not one per job. Two or three versions from a single set of facts is usually enough.

## 2. Write it

**Order.** Name and contact details, one-sentence headline, then the strongest section first. Students lead with education. Experienced people lead with work. Licensed professions put the registration near the top.

**Headline.** One sentence naming the target role and the two or three strongest true reasons to hire them. A recruiter's first look lasts seconds, and this is the line they read.

**Bullets.** Start with what changed or what they were responsible for, then how. One idea each, two lines at most.

| Weak | Better |
|---|---|
| Responsible for social media | Ran the company's Instagram and email campaigns, planning, writing and reporting alone |
| Worked on ward | Cared for up to eight surgical patients a shift, including wound care and discharge teaching |
| Helped with Python script | Wrote the Python script that replaced the team's weekly manual report |

Use only figures the user supplied. The "Better" column shows the shape. It isn't content to copy.

- Avoid praise words such as "passionate", "dynamic" and "results-driven". They carry no information.
- Name tools where they were used, not only in a skills list.
- List a skill only if they say they can use it and could answer simple questions on it tomorrow. A skill that another one plainly requires (JavaScript for Node.js) can go on, but tell them you added it.
- State the status of anything unfinished: "expected 2027", "under review".
- Coursework earns space only for students applying to a job that names those subjects.
- Keep spelling consistent with the target country.

**Missing facts.** Don't wait for them. Deliver a draft with short [brackets] where a fact is needed, call it a draft, and list the brackets in your reply so they can answer in one message. Never fill one with a likely guess.

**A thin résumé** is normal early on. Deliver it at its true length and don't pad it. Then ask three to five specific questions whose answers would fill it, such as "what did the client do before you built this?"

**Contact line.** City and country, phone with country code, a personal email that will still work in a year (student addresses expire), and LinkedIn or a portfolio if they have one. Make every link clickable. Show a long address as a short label.

## 3. Make it readable by software

Many employers read résumés through applicant tracking software (ATS). It sees the text inside the file, not the design. So:

- one column, with normal section names such as Experience, Education and Skills;
- no text inside images, text boxes, or page headers and footers;
- dates on the same line as the job or school they belong to, so they don't drift to another entry;
- real text, not a scan. PDF is safe unless the form asks for Word;
- no hidden or white text and no keyword stuffing. Screeners look for it, and it is dishonest.

`assets/resume-template.html` follows these rules. Copy it, fill it in, delete unused sections, and turn it into a PDF with a browser's print function or a headless one (the program may be called `chromium`, `google-chrome` or a full path):

```bash
chromium --headless --no-sandbox --no-pdf-header-footer --print-to-pdf=resume.pdf resume.html
```

Offer a Word file as well when the user is likely to edit it themselves, or the employer asks for one. Keep the same single column and real headings.

If the user already has a layout in Word, LaTeX or Google Docs, improve that one instead of replacing it. In LaTeX, turn ligatures off (`microtype`, `\DisableLigatures`) and load `glyphtounicode`, or "fi" may be read as a single broken character.

## 4. Check it

```bash
python3 scripts/ats_check.py resume.pdf --max-pages 1 --keywords keywords.txt
```

Write `keywords.txt` yourself from the posting they want, or from two or three typical ones for the role, one term a line, with `|` between spellings (`JavaScript|JS`). If there is no time to look, write the usual terms from what you know of the role and say so. Your reading of the postings beats automatic counting, which picks up filler. A term that is missing and true should be added where it is shown in use. A term that is missing and untrue stays missing. Tell the user it is a gap.

Then look at the page as an image. The script can't judge spacing, balance or a lonely last word.

## 5. Role-play audit

Do this when they ask for an audit, or for a final version they are about to send widely. For a quick draft, read it as the recruiter and the sceptical interviewer only, and fix what you find without a report.

Read the finished file as each of these people in turn. Write what each would object to, then fix it:

1. **Scanning software:** is every section, date and link in the right order?
2. **AI screener:** does it clearly match a real posting for this role?
3. **Recruiter with ten seconds:** what role is this person for, and why them?
4. **Hiring manager in the field:** what is impressive, what is vague, what would I ask?
5. **Sceptical interviewer:** which line would fall apart under two questions?
6. **Verifier** (placement office, licensing body, background check): can each claim be proved?

Report findings as a short table: reader, problem, fix. Mark what only the user can settle as open.

## 6. Tailor to one job

1. List the posting's must-haves in its own words.
2. For each one that is true, use the same word, and make sure a bullet shows it.
3. Move the most relevant work up. Cut the least relevant.
4. Run the check again. Save as `Name_Company_Role.pdf`.

This should take minutes. If a job needs a rewrite, it is probably the wrong job.

## 7. Which résumé to send

Name the file, give the reason in one line, and mention anything in it that doesn't suit this job. If none fits well, say so and offer the small change that fixes it.
