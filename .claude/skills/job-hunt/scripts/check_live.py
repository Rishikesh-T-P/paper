#!/usr/bin/env python3
"""Check whether job postings are still open. Standard library only.

  check_live.py URL [URL ...]        check these links
  check_live.py --file ranked.md     check every web link in a file
  check_live.py URL --expect 12345   also confirm this ID or title is on the page

Answers: OPEN (the job board or the page's own job data says so), LIKELY (the page is
up and mentions applying; read it to be sure), CLOSED, BLOCKED (the site refuses
automated reading; not retried) or UNSURE (open it in a browser).
"""
import argparse, concurrent.futures as cf, datetime as dt, gzip, html, json, re, sys
import urllib.error, urllib.parse, urllib.request

CLOSED = re.compile(
    r"no longer (accepting|available|open|active|posted)|(job|position|posting|vacancy|role|requisition)( you[^.]{0,40})? "
    r"(has been|is|was|has) (now )?(closed|filled|expired|removed|unavailable)|applications? (are|is|have) (now )?closed|"
    r"(job|page|position|posting) (was |could )?not (be )?found|this (job|vacancy|posting) has expired", re.I)
OPEN = re.compile(r"\bapply( now| for this| here| online| today)?\b|submit (your |an )?application", re.I)

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; job-link-check)"})
    with urllib.request.urlopen(req, timeout=25) as r:
        body = r.read(5_000_000)
        if body[:2] == b"\x1f\x8b":           # some sites compress even when not asked to
            body = gzip.decompress(body)
        return r.geturl(), body.decode("utf-8", "replace")

def text_of(page):
    page = re.sub(r"(?is)<(script|style|noscript)(?![^>]*ld\+json).*?</\1>", " ", page)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(html.unescape(page))))

def api_for(url):
    """The board's own public record, where one exists; it is firmer than the page."""
    u = urllib.parse.urlsplit(url)
    host, path = u.hostname or "", u.path
    m = re.search(r"/([\w.-]+)/jobs/(\d+)", path)
    if host.endswith("greenhouse.io") and m and m[1] != "embed":
        return f"https://boards-api.greenhouse.io/v1/boards/{m[1]}/jobs/{m[2]}", lambda j: j.get("title")
    m = re.match(r"/([\w.-]+)/([0-9a-f-]{36})", path)
    if host in ("jobs.lever.co", "jobs.eu.lever.co") and m:
        api = "api.eu.lever.co" if ".eu." in host else "api.lever.co"
        return f"https://{api}/v0/postings/{m[1]}/{m[2]}", lambda j: j.get("text")
    m = re.match(r"/([\w.-]+)/(\d{9,})", path)
    if host == "jobs.smartrecruiters.com" and m:
        return (f"https://api.smartrecruiters.com/v1/companies/{m[1]}/postings/{m[2]}",
                lambda j: j.get("name") if j.get("active", True) else None)
    return None

def check(url, expect=None):
    api = api_for(url)
    try:
        body = None
        if api:
            try:
                _, body = fetch(api[0])
            except urllib.error.HTTPError as e:
                if e.code in (404, 410, 429):
                    raise
        if body:
            title = api[1](json.loads(body))
            if not title:
                return "CLOSED", "the board marks it inactive"
            if expect and expect.lower() not in body.lower() and expect.lower() not in url.lower():
                return "UNSURE", f"open as '{title}', but '{expect}' is not in it: wrong link?"
            return "OPEN", title
        final, page = fetch(url)
    except urllib.error.HTTPError as e:
        if e.code in (404, 410):
            return "CLOSED", f"HTTP {e.code}"
        if e.code in (401, 403, 405, 429, 999):
            return "BLOCKED", f"HTTP {e.code}; open it in a browser"
        return "UNSURE", f"HTTP {e.code}"
    except Exception as e:
        return "UNSURE", f"{type(e).__name__}: {str(e)[:80]}"
    text = text_of(page)
    if re.search(r'"@type"\s*:\s*"JobPosting"', page):
        # Phenom career sites keep a hidden "has been filled" notice on open jobs too;
        # a job that is really gone there answers 410 and carries no job data
        text = re.sub(r"(?i)sorry\W+the job you are trying to appl\w+ for has been filled\W+maybe you would like to consider the categories below", " ", text)
    m = CLOSED.search(text)
    if m:
        return "CLOSED", f"page says: '{m.group(0)}'"
    a, b = urllib.parse.urlsplit(url), urllib.parse.urlsplit(final)
    site = lambda h: ".".join((h or "").split(".")[-2:])
    if site(a.hostname) != site(b.hostname):
        return "UNSURE", f"sent on to {b.hostname}; open it in a browser"
    if len(a.path.strip("/")) > 1 and len(b.path.strip("/")) < len(a.path.strip("/")) / 2:
        return "UNSURE", f"sent on to {final[:90]}; the posting may be gone"
    if expect and expect.lower() not in text.lower() and expect.lower() not in final.lower():
        return "UNSURE", f"'{expect}' is not on the page"
    t = re.search(r"(?is)<title[^>]*>(.*?)</title>", page)
    title = re.sub(r"\s+", " ", html.unescape(t[1])).strip()[:100] if t else ""
    if re.search(r'"@type"\s*:\s*"JobPosting"', page):
        until = re.search(r'"validThrough"\s*:\s*"(\d{4}-\d\d-\d\d)', page)
        if until and until[1] < dt.date.today().isoformat():
            return "UNSURE", f"{title}; its closing date {until[1]} has passed"
        return "OPEN", (title or "the page carries live job data") + (f"; closes {until[1]}" if until else "")
    if OPEN.search(text):
        return "LIKELY", title or "page mentions applying"
    return "UNSURE", "the page needs a browser to show the job"

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("urls", nargs="*")
    ap.add_argument("--file", help="read links from this text or Markdown file")
    ap.add_argument("--expect", help="ID or title that must appear (use with one link)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    urls = list(a.urls)
    if a.file:
        with open(a.file, encoding="utf-8") as f:
            urls += [u.rstrip(".,;") for u in re.findall(r"https?://[^\s<>|\"'\])]+", f.read())]
    urls = list(dict.fromkeys(u for u in urls if u.startswith(("http://", "https://"))))
    if not urls:
        ap.error("no web links given")
    if a.expect and len(urls) > 1:
        ap.error("--expect works with one link at a time")
    with cf.ThreadPoolExecutor(6) as ex:
        rows = [(u, *r) for u, r in zip(urls, ex.map(lambda u: check(u, a.expect), urls))]
    if a.json:
        print(json.dumps([dict(zip(("url", "status", "detail"), r)) for r in rows], indent=1, ensure_ascii=False))
    else:
        for u, s, d in rows:
            print(f"{s:8} {u}\n         {d}")
    sys.exit(1 if any(r[1] == "CLOSED" for r in rows) else 0)

if __name__ == "__main__":
    main()
