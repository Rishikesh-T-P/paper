#!/usr/bin/env python3
"""Search the public job boards of many companies at once. Standard library only.

  scan_boards.py --companies "stripe, lever:spotify" --title "engineer" \\
                 --level entry --location "dublin|remote" --seen seen.json --out scan.md

A company is either a plain name (every system but workable is tried) or system:slug, where
system is greenhouse, lever, ashby, smartrecruiters, workable or recruitee and
slug is the company's part of its board address. Results are leads: read each
posting before recommending it.
"""
import argparse, concurrent.futures as cf, datetime as dt, json, os, re, sys
import threading, time, urllib.error, urllib.parse, urllib.request

UA = {"User-Agent": "job-search/1.0", "Accept": "application/json"}
MAX_PAGES = 5          # pages of 100 read per SmartRecruiters company
COUNTRY = ""           # set by --country; only SmartRecruiters can filter before sending

LEVELS = {
    "intern": r"\bintern(ship)?s?\b|trainee|apprentice|placement|working student|werkstudent|stagiaire|co-?op\b",
    "entry": r"graduate|new[ -]?grad|university|campus|early[ -]career|entry[ -]level|junior|\bjr\b|associate|"
             r"trainee|fresher|apprentice|\b(engineer|developer|analyst|scientist) (i|1)\b",
    "senior": r"senior|\bsr\b|staff|principal|\blead\b|head of|director|manager|architect|\bvp\b",
}

class Blocked(Exception):
    pass

_lock, _last, _blocked = threading.Lock(), {}, set()

def get(url, delay):
    """Fetch JSON politely: space out calls to one host, stop using a host that refuses."""
    host = urllib.parse.urlsplit(url).hostname
    with _lock:
        if host in _blocked:
            raise Blocked(host)
        at = max(time.monotonic(), _last.get(host, 0) + delay)
        _last[host] = at
    time.sleep(max(0, at - time.monotonic()))
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=25) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 429 or e.code == 403:
            with _lock:
                _blocked.add(host)
            raise Blocked(host)
        raise

def job(title, place, date, url):
    return {"title": (title or "").strip(), "location": (place or "").strip(" ,"),
            "date": (date or "")[:10], "url": url or ""}

def greenhouse(c, d):
    js = get(f"https://boards-api.greenhouse.io/v1/boards/{c}/jobs", d)["jobs"]
    return [job(j["title"], (j.get("location") or {}).get("name"),
                j.get("first_published") or j.get("updated_at"), j["absolute_url"]) for j in js]

def lever(c, d):
    for host in ("api.lever.co", "api.eu.lever.co"):
        try:
            js = get(f"https://{host}/v0/postings/{c}?mode=json", d)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                continue
            raise
        out = []
        for j in js:
            cat, ms = j.get("categories") or {}, j.get("createdAt")
            places = cat.get("allLocations") or [cat.get("location") or ""]
            day = dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).date().isoformat() if ms else ""
            out.append(job(j["text"], "; ".join(p for p in places if p), day, j["hostedUrl"]))
        return out
    return None

def ashby(c, d):
    js = get(f"https://api.ashbyhq.com/posting-api/job-board/{c}", d)["jobs"]
    out = []
    for j in js:
        places = [j.get("location") or ""] + [s.get("location") or "" for s in j.get("secondaryLocations") or []]
        if j.get("isRemote"):
            places.append("Remote")
        out.append(job(j["title"], "; ".join(p for p in places if p), j.get("publishedAt"), j["jobUrl"]))
    return out

def smartrecruiters(c, d):
    out, total = [], 1
    for page in range(MAX_PAGES):
        if page * 100 >= total:
            break
        r = get(f"https://api.smartrecruiters.com/v1/companies/{c}/postings?limit=100&offset={page * 100}"
                + (f"&country={COUNTRY}" if COUNTRY else ""), d)
        total = r.get("totalFound", 0)
        for j in r.get("content", []):
            loc = j.get("location") or {}
            place = loc.get("fullLocation") or ", ".join(x for x in (loc.get("city"), loc.get("country")) if x)
            out.append(job(j["name"], place + ("; Remote" if loc.get("remote") else ""), j.get("releasedDate"),
                           f"https://jobs.smartrecruiters.com/{c}/{j['id']}"))
    if total > len(out):
        print(f"note: {c} has {total} postings on SmartRecruiters; only the first {len(out)} were read; --country narrows it", file=sys.stderr)
    return out or None      # this system answers "0 jobs" for unknown names too

def workable(c, d):
    js = get(f"https://apply.workable.com/api/v1/widget/accounts/{c}", d).get("jobs", [])
    return [job(j["title"], ", ".join(x for x in (j.get("city"), j.get("country")) if x)
                + ("; Remote" if j.get("telecommuting") else ""), j.get("published_on"), j.get("url")) for j in js]

def recruitee(c, d):
    js = get(f"https://{c}.recruitee.com/api/offers/", d).get("offers", [])
    return [job(j["title"], j.get("location"), j.get("published_at"), j.get("careers_url")) for j in js]

SYSTEMS = {f.__name__: f for f in (greenhouse, lever, ashby, smartrecruiters, recruitee, workable)}
GUESS = [s for s in SYSTEMS if s != "workable"]   # Workable limits calls tightly, so never guess there

def slugs(name):
    words = re.findall(r"[a-z0-9]+", name.lower())
    return list(dict.fromkeys(["".join(words), "-".join(words)])) if words else []

def scan(entry, delay):
    """Return (entry, board or None, jobs, problems)."""
    if ":" in entry:
        system, slug = (x.strip() for x in entry.split(":", 1))
        if system.lower() not in SYSTEMS:
            return entry, None, [], [f"unknown system '{system}'"]
        tries = [(system.lower(), slug)]
    else:
        tries = [(s, g) for g in slugs(entry) for s in GUESS]
    empty, problems = None, []
    for system, slug in tries:
        if not re.fullmatch(r"[A-Za-z0-9._-]+", slug):
            problems.append(f"bad slug '{slug}'")
            continue
        try:
            jobs = SYSTEMS[system](slug, delay)
        except Blocked as e:
            problems.append(f"{e} refused; not retried")
            continue
        except urllib.error.HTTPError as e:
            if e.code != 404:
                problems.append(f"{system}: HTTP {e.code}")
            continue
        except Exception as e:                       # one bad board must not stop the scan
            if not (system == "recruitee" and ":" not in entry):
                problems.append(f"{system}: {type(e).__name__}")
            continue
        if jobs:
            return entry, f"{system}:{slug}", jobs, []
        if jobs is None and ":" in entry:
            problems.append("no jobs there" + (f" in {COUNTRY}" if COUNTRY and system == "smartrecruiters" else "") + ", or the name is wrong")
        if jobs is not None and empty is None:
            empty = f"{system}:{slug}"
    return entry, empty, [], ([] if empty else list(dict.fromkeys(problems)))

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--companies", default="", help="comma-separated names or system:slug")
    ap.add_argument("--companies-file", help="one company per line; # starts a comment")
    ap.add_argument("--title", help="regex the title must match")
    ap.add_argument("--exclude", help="regex that removes a title")
    ap.add_argument("--location", help="regex the place must match")
    ap.add_argument("--country", default="", help="two-letter code such as in, ie, us: reads only that country on very "
                    "large SmartRecruiters boards; other systems still need --location")
    ap.add_argument("--level", choices=["any", "intern", "entry", "experienced", "senior"], default="any",
                    help="judged from title words only; 'experienced' drops intern, entry and senior titles")
    ap.add_argument("--since", help="only jobs dated on or after YYYY-MM-DD (undated jobs are kept)")
    ap.add_argument("--seen", help="JSON file remembering jobs already shown; only new ones are listed")
    ap.add_argument("--limit", type=int, default=40, help="most jobs shown per company (default 40)")
    ap.add_argument("--delay", type=float, default=0.25, help="seconds between calls to one host")
    ap.add_argument("--json", action="store_true", help="print JSON instead of Markdown")
    ap.add_argument("--out", help="write here instead of the screen")
    a = ap.parse_args()
    global COUNTRY
    COUNTRY = a.country.strip().lower()
    if COUNTRY and not re.fullmatch("[a-z]{2}", COUNTRY):
        ap.error("--country takes a two-letter code")

    names = [x.strip() for x in a.companies.split(",")]
    if a.companies_file:
        with open(a.companies_file, encoding="utf-8") as f:
            names += [line.split("#")[0].strip() for line in f]
    names = list(dict.fromkeys(n for n in names if n))
    if not names:
        ap.error("give --companies or --companies-file")
    try:
        want, drop, where = (re.compile(x, re.I) if x else None for x in (a.title, a.exclude, a.location))
    except re.error as e:
        ap.error(f"bad regex: {e}")
    if a.since:
        try:
            dt.date.fromisoformat(a.since)
        except ValueError:
            ap.error("--since must be YYYY-MM-DD")
    lv = {k: re.compile(v, re.I) for k, v in LEVELS.items()}

    seen = {}
    if a.seen and os.path.exists(a.seen):
        with open(a.seen, encoding="utf-8") as f:
            seen = json.load(f)

    def keep(j):
        t = j["title"]
        is_ = {k: bool(r.search(t)) for k, r in lv.items()}
        if want and not want.search(t): return False
        if drop and drop.search(t): return False
        if where and not where.search(j["location"]) and not where.search(t): return False
        if a.since and j["date"] and j["date"] < a.since: return False
        if a.level in ("intern", "senior") and not is_[a.level]: return False
        if a.level == "entry" and (not is_["entry"] or is_["senior"] or is_["intern"]): return False
        if a.level == "experienced" and any(is_.values()): return False
        return True

    found, missing, none, today = [], [], [], dt.date.today().isoformat()
    with cf.ThreadPoolExecutor(8) as ex:
        for entry, board, jobs, problems in ex.map(lambda n: scan(n, a.delay), names):
            if board is None:
                missing.append(f"{entry}" + (f" ({'; '.join(problems)})" if problems else ""))
                continue
            hits = [j for j in jobs if keep(j)]
            if a.seen:
                hits = [j for j in hits if j["url"] not in seen]
            hits.sort(key=lambda j: j["date"], reverse=True)
            shown = hits[:a.limit]
            for j in shown:
                seen[j["url"]] = today
            if hits:
                found.append({"company": entry, "board": board, "total": len(jobs), "matches": len(hits), "jobs": shown})
            else:
                none.append(f"{entry} [{board}, {len(jobs)} jobs]")

    if a.json:
        text = json.dumps({"date": today, "found": found, "no_match": none, "not_found": missing}, indent=1, ensure_ascii=False)
    else:
        cell = lambda s: s.replace("|", "/").replace("\n", " ")
        L = [f"# Board scan, {today}", "", "Leads only. Read each posting on the employer's page before recommending it.", ""]
        for f in found:
            more = f", first {len(f['jobs'])} shown" if f["matches"] > len(f["jobs"]) else ""
            L += [f"## {f['company']} ({f['board']}): {f['matches']} of {f['total']} jobs{more}", "",
                  "| Job | Place | Dated |", "|---|---|---|"]
            L += [f"| [{cell(j['title'])}]({j['url']}) | {cell(j['location'])} | {j['date']} |" for j in f["jobs"]] + [""]
        if none:
            L += ["**Board found, no matching " + ("new " if a.seen else "") + "jobs:** " + ", ".join(none), ""]
        if missing:
            L += ["**No board found here (check their own site):** " + ", ".join(missing), ""]
        text = "\n".join(L)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print(f"{sum(len(f['jobs']) for f in found)} jobs from {len(found)} companies written to {a.out}; "
              f"{len(missing)} companies without a readable board")
    else:
        print(text)
    if a.seen:
        os.makedirs(os.path.dirname(os.path.abspath(a.seen)), exist_ok=True)
        with open(a.seen, "w", encoding="utf-8") as f:
            json.dump(seen, f, indent=0, sort_keys=True)

if __name__ == "__main__":
    main()
