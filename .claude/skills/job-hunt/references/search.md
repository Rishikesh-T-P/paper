# Finding jobs

## Contents
1. Plan the search
2. Sources, best first
3. Using the board scanner
4. Coverage checklist
5. "Anything new?"
6. When something blocks you

The usual failure is a narrow search: a few queries on one site, then a short list, then the user has to ask again and again. Go wide the first time, verify hard, and deliver one ranked list.

## 1. Plan the search

If the work needs a licence, or the user is moving country, first read section 6 of `ranking.md`. The route decides which jobs are worth searching for.

From the profile, write down:

- **Titles.** Employers name the same job differently. List five to ten, including the local ones ("staff nurse" and "registered nurse", "graduate engineer" and "engineer I" and "new college grad").
- **Level words.** intern, trainee, graduate, junior, "0-1 years", 2027 batch, returnship, senior.
- **Kinds of opening.** Full-time, paid internship, internship that can lead to a job, fixed contract, fellowship, research post, funded PhD, public service.
- **Places.** Home cities, remote, and each country where they could get the right to work.
- **Kinds of employer.** Well-known names, their direct competitors, suppliers and customers, mid-size firms, startups, public bodies, universities. Competitors and suppliers of a company the user likes are the best source of names they hadn't thought of.

If the user says "consider I have two years' experience", search that range too, but judge eligibility on their true record and say which postings would count their background.

## 2. Sources, best first

1. **Connected job tools.** If a job-board connector such as Indeed is available, use it. Follow its rules on links. If none is connected, carry on without it.
2. **Employers' own career pages.** The most reliable. Many publish an open listing that the scanner below can read.
3. **Web search.** Use it to discover employers and postings: `"graduate" "software engineer" 2027 Dublin`, `site:` queries on career sites, "[field] employers in [city]". Run several different queries, not one reworded.
4. **Boards for the profession or country.** Find them with a search such as "official nursing jobs portal Ireland". Health services, universities, governments and charities often post only there. For research posts, look at university pages, EURAXESS, jobs.ac.uk and national fellowship schemes.
   Starting points, to be checked because sites change:

   | Place | Try |
   |---|---|
   | India | Internshala, Unstop, Naukri, National Career Service, summer fellowships at IITs, IISc and national labs |
   | UK, Ireland | Prospects, Gradcracker, NHS Jobs, Civil Service Jobs, publicjobs.ie, GradIreland |
   | US, Canada | Handshake (through the college), USAJOBS, Job Bank |
   | Europe | EURES, EURAXESS, each country's public employment service |
   | Philippines, Singapore, Australia | JobStreet, MyCareersFuture, SEEK |
   | Gulf | Bayt, employers' own sites |

5. **Aggregators and "off-campus" blogs.** Good for leads, poor for facts. Always trace back to the employer. If a post has no employer link and you can't find the job there, leave it out.
6. **People.** Alumni, former colleagues, supervisors, professional bodies. Suggest searches the user can run on LinkedIn while signed in. Don't scrape it.

Watch for scams, above all with work abroad and remote work. Warning signs are fees, requests for passport or bank details before an interview, an interview only by chat, and an email domain that doesn't match the employer. Never include such a posting without a warning.

## 3. Using the board scanner

```bash
python3 scripts/scan_boards.py --companies "stripe, gitlab, greenhouse:databricks" \
  --title "engineer|developer" --level entry --location "dublin|ireland|remote" \
  --seen job-hunt/seen-jobs.json --out scan.md
```

It reads public listings on Greenhouse, Lever, Ashby, SmartRecruiters, Workable and Recruitee, which serve many technology, finance, media and startup employers. It finds little for hospitals, schools, government, traditional manufacturing or small local firms. If the first run finds boards for only a few of your companies, stop scanning and go to career pages and the profession's boards.

- Give it many companies (30 to 100) when the field suits. It is quick.
- A plain name is tried on every system except Workable, which limits calls tightly, so write `workable:name` for that one. The board found may belong to another company with the same name, so check before recommending.
- A board with 0 jobs often means the company has moved to another system. Look at its own site.
- "Not found" means the company uses another system. It doesn't mean there are no jobs.
- Filters work on titles and places, so skim one run without `--level` to see whether you're missing local wording.
- For very large employers on SmartRecruiters add `--country in` (or another two-letter code), or only the first 500 jobs are read.
- `--seen` remembers everything it lists, so filter well before using it.
- Old dates are often standing adverts that stay up all year. Prefer recent ones, and use `--since` to cut the rest.
- The scan gives leads. Read each posting you plan to recommend.

## 4. Coverage checklist

Before writing the list, check that you have looked at:

- [ ] every target role under several titles
- [ ] every target place, and remote
- [ ] each kind of opening the user would accept
- [ ] big names and lesser-known employers
- [ ] at least one board specific to the profession or country
- [ ] schemes that open on a fixed yearly date, even if not open yet
- [ ] recent postings (last two to four weeks) and closing dates soon
- [ ] the tracker, so nothing already applied to is listed

Then verify the likely ones: open the employer's page, read the requirements in full, and run `scripts/check_live.py` on the links just before you deliver.

Stop when new searches mostly return jobs you've already seen.

## 5. "Anything new?"

Compare with last time, using `--seen` and the previous list. Show only new jobs, jobs that closed, and deadlines now close. If nothing changed, say so and offer to widen one thing (a place, a title, a level). Don't repeat the old list as if it were new.

## 6. When something blocks you

- **Rate limit on a tool:** wait the time it states and use another source meanwhile. Send fewer requests at once. Repeating the call in a burst only extends the block.
- **403, 429, CAPTCHA or login:** leave the site alone. Give the user the link and what to look for.
- **Large careers systems such as Workday:** pages often load only in a browser. If you can't read them, say so and look for the same job elsewhere as a lead.

List what you couldn't check at the end, by name.
