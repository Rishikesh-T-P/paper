#!/usr/bin/env python3
"""Check what résumé-scanning software will read in a PDF or DOCX.

  ats_check.py resume.pdf --max-pages 1 --keywords terms.txt
  ats_check.py resume.docx --jd posting.txt

terms.txt: one term per line, "|" between spellings (JavaScript|JS), # for comments.
--jd lists frequent words of a posting that the résumé lacks. Treat them as words to
think about, not a score. PDFs need pdfplumber; DOCX needs only the standard library.
Exit code 1 if a FAIL is found. WARN lines need a person's judgment.
"""
import argparse, collections, re, sys, zipfile
import xml.etree.ElementTree as ET

SECTIONS = {
    "experience": r"(work |professional |clinical |teaching |research |relevant |industry )*(experience|employment( history)?|work history|career history)",
    "education": r"education( and (training|qualifications))?|academic (background|qualifications)|qualifications",
    "skills": r"(technical |key |core |clinical |professional )*(skills|competenc(ies|es))( and .{2,25})?|expertise",
}
STOP = set("""a about above across all also an and any apply applicant applicants application are as at be been being benefits
best both but by can candidate candidates career company competitive could day days degree deliver do does each employee
employees employer ensure environment equal etc every excellent experience experienced for from full good great has have help
high highly how if in include includes including into is it its job join key knowledge like looking make many may more most
must need needs new no not of offer on one opportunities opportunity or other our out over own part people per plus position
preferred provide required requirement requirements responsibilities role salary should skills so some strong such support
team teams than that the their them they this those through time to together understanding up us use using want we well what
when where which who will with within work working world would year years you your able ability across responsible
qualification qualifications minimum looking ideal seeking welcome please contact office based hours week month""".split())

class Report:
    failed = False
    def fail(self, m): self.failed = True; print("  FAIL  " + m)
    def ok(self, m): print("  PASS  " + m)
    def warn(self, m): print("  WARN  " + m)
    def test(self, good, m): (self.ok if good else self.fail)(m)

def read_docx(path):
    w = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        def text(n):
            return "\n".join("".join(t.text or "" for t in p.iter(w + "t")) for p in ET.fromstring(z.read(n)).iter(w + "p"))
        body = ET.fromstring(z.read("word/document.xml"))
        edges = " ".join(text(n) for n in names if re.match(r"word/(header|footer)\d*\.xml", n))
        links = []
        if "word/_rels/document.xml.rels" in names:
            links = [r.get("Target") for r in ET.fromstring(z.read("word/_rels/document.xml.rels")) if r.get("TargetMode") == "External"]
        return {"text": text("word/document.xml"), "pages": None, "links": links, "edges": edges.strip(),
                "tables": sum(1 for _ in body.iter(w + "tbl")), "boxes": sum(1 for _ in body.iter(w + "txbxContent")),
                "images": sum(n.startswith("word/media/") for n in names), "hidden": [], "columns": False, "orphans": [], "fill": 1}

def is_white(c):
    if c is None: return False
    c = tuple(c) if isinstance(c, (list, tuple)) else (c,)
    return c in ((1,), (1, 1, 1), (0, 0, 0, 0)) or (len(c) == 3 and min(c) > 0.97)

def read_pdf(path):
    try:
        import pdfplumber
    except ImportError:
        sys.exit("PDF checks need pdfplumber: pip install pdfplumber")
    out = {"links": [], "hidden": [], "orphans": [], "images": 0, "tables": 0, "boxes": 0, "edges": "", "columns": False, "fill": 1}
    texts = []
    with pdfplumber.open(path) as pdf:
        out["pages"] = len(pdf.pages)
        for pg in pdf.pages:
            texts.append(pg.extract_text(x_tolerance_ratio=0.15) or "")
            out["images"] += len(pg.images)
            out["links"] += [n.get("uri") for n in pg.annots or [] if n.get("uri")]
            dark = [r for r in pg.rects if r.get("fill") and not is_white(r.get("non_stroking_color"))]
            for ch in pg.chars:
                if not ch["text"].strip(): continue
                on_dark = any(r["x0"] <= ch["x0"] <= r["x1"] and r["top"] <= ch["top"] <= r["bottom"] for r in dark)
                if (is_white(ch.get("non_stroking_color")) and not on_dark) or ch["size"] < 4:
                    out["hidden"].append(ch["text"])
            rows = collections.defaultdict(list)
            for wd in pg.extract_words(x_tolerance_ratio=0.15, extra_attrs=["fontname", "size"]):
                rows[round(wd["bottom"] / 3)].append(wd)
            rows = [sorted(r, key=lambda x: x["x0"]) for _, r in sorted(rows.items())]
            if not rows: continue
            left, right = min(r[0]["x0"] for r in rows), max(r[-1]["x1"] for r in rows)
            # an upright strip that few lines cross, with plenty of words on each side, is a gap between columns
            words = [w for r in rows for w in r]
            out["fill"] = max(w["bottom"] for w in words) / pg.height
            for x in range(int(left + 0.2 * (right - left)), int(left + 0.8 * (right - left)), 3):
                crossed = sum(any(w["x1"] > x - 3 and w["x0"] < x + 3 for w in r) for r in rows)
                after = [w for w in words if w["x0"] >= x + 3]
                if len(rows) >= 10 and crossed < 0.2 * len(rows) and 0.06 < len(after) / len(words) < 0.94:
                    out["columns"] = True
            prev = None
            for r in rows:
                full = prev and prev[-1]["x1"] > right - 0.12 * (right - left) and abs(prev[-1]["size"] - r[0]["size"]) < 0.3
                close = prev and 0 < r[0]["top"] - prev[0]["top"] < 1.7 * r[0]["size"]
                bullet = re.match(r"[•\-–*▪◦]", r[0]["text"])
                if full and close and not bullet and len(r) <= 2 and r[-1]["x1"] - r[0]["x0"] < 0.18 * (right - left):
                    out["orphans"].append(" ".join(x["text"] for x in r))
                prev = r
    out["text"] = "\n".join(texts)
    return out

def has(term, low):
    """Whole-word match, tolerant of punctuation in terms such as C++ and of a plural s."""
    for alt in term.lower().split("|"):
        alt = re.sub(r"\s+", " ", alt.strip())
        if alt and re.search(r"(?<![a-z0-9+#])" + re.escape(alt).replace(r"\ ", r"[\s-]+") + r"(?:e?s)?(?![a-z0-9+#])", low):
            return True
    return False

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--max-pages", type=int, default=2, help="most pages allowed (default 2)")
    ap.add_argument("--name", help="full name that must be readable near the top")
    ap.add_argument("--require", action="append", default=[], metavar="TEXT", help="text that must be present, e.g. a licence number; repeatable")
    ap.add_argument("--keywords", help="file of terms for the target role")
    ap.add_argument("--jd", help="text file of a job posting")
    ap.add_argument("--other-language", action="store_true", help="résumé is not in English: skip English section names")
    ap.add_argument("--show-text", action="store_true", help="print the text as software reads it")
    a = ap.parse_args()
    if not a.file.lower().endswith((".pdf", ".docx")):
        sys.exit("give a .pdf or .docx file")
    d, r = (read_docx if a.file.lower().endswith(".docx") else read_pdf)(a.file), Report()
    text = d["text"]; low = re.sub(r"\s+", " ", text.lower())
    print(f"\n== {a.file}")
    if len(low) < 200:
        r.fail("almost no readable text: this looks like a scan or an image")
        sys.exit(1)
    if d["pages"]:
        r.test(d["pages"] <= a.max_pages, f"{d['pages']} page(s), limit {a.max_pages}")
    else:
        r.warn("page count can't be read from DOCX; check it in Word")

    lines = [re.sub(r"[^a-z &/]", "", l.lower()).replace("&", "and").strip() for l in text.splitlines()]
    if not a.other_language:
        for name, pat in SECTIONS.items():
            if any(re.fullmatch(pat, l) for l in lines): r.ok(f"section found: {name}")
            else: r.warn(f"no usual heading for: {name}")
    r.test(not re.search(r"[\ufffd\ufb00-\ufb06\ue000-\uf8ff]|\(cid:\d+\)", text), "letters and symbols read correctly")
    if re.search(r"\b[A-Z] [A-Z]{3,}\b", text): r.warn("a heading may be read as split letters, e.g. 'E DUCATION'; see --show-text")
    r.test(bool(re.search(r"[\w.+-]+@[\w-]+(\.[\w-]+)+", text)), "email can be read")
    phones = [m for m in re.findall(r"\+?\(?\d[\d ().\-/]{6,}\d", text) if 8 <= len(re.sub(r"\D", "", m)) <= 15
              and not re.fullmatch(r"\s*(19|20)\d\d\D+(19|20)\d\d\s*", m)]
    if not phones: r.warn("no phone number found")
    elif not any(p.strip().startswith("+") for p in phones): r.warn("phone has no country code; add one for jobs abroad")
    else: r.ok("phone can be read")
    if a.name: r.test(a.name.lower() in low[:400], f"name '{a.name}' is near the top")
    for t in a.require: r.test(t.lower() in low, f"contains '{t}'")
    r.test(not d["hidden"], f"no hidden or tiny text ({len(d['hidden'])} characters)")
    todo = re.findall(r"\[[^\]\n]{4,60}\]|\bTODO\b|\bTBD\b|lorem ipsum", text, re.I)
    r.test(not todo, "no unfilled placeholders" + (f": {todo[:4]}" if todo else ""))
    if d["fill"] < (0.6 if d["pages"] == 1 else 0.25):
        r.warn(f"the last page is only {d['fill']:.0%} full; " + ("ask for more true facts, don't pad" if d["pages"] == 1 else "trim to one page fewer, or ask for more true facts"))
    if d["columns"]: r.warn("looks like two columns; text may be read across them. See --show-text")
    if d["tables"]: r.warn(f"{d['tables']} table(s); some systems read cells in the wrong order")
    if d["boxes"]: r.warn("text boxes are often skipped; move their text into the page")
    if d["images"]: r.warn(f"{d['images']} image(s); any text in them is invisible to software")
    if d["edges"]: r.warn(f"text in the page header or footer may be skipped: '{d['edges'][:60]}'")
    if d["orphans"]: r.warn(f"lines ending in one or two lonely words: {d['orphans'][:6]}")
    shown = re.findall(r"(?:https?://|www\.)\S+|\b(?:linkedin|github)\.com/\S+", text)
    if shown and not d["links"]: r.warn("web addresses are shown but not clickable")
    elif d["links"]: r.ok(f"{len(d['links'])} clickable link(s)")

    if a.keywords:
        with open(a.keywords, encoding="utf-8") as f:
            terms = [l.strip() for l in f if l.strip() and not l.lstrip().startswith("#")]
        miss = [t for t in terms if not has(t, low)]
        print(f"  INFO  {len(terms) - len(miss)} of {len(terms)} chosen terms found")
        if miss: print("        missing (add only if true): " + ", ".join(miss))
    if a.jd:
        with open(a.jd, encoding="utf-8") as f:
            words = [w.lower().rstrip(".-/") for w in re.findall(r"[^\W\d_][\w+#./-]*", f.read())]
        n = collections.Counter(w for w in words if w not in STOP and (len(w) > 2 or re.search(r"[+#]", w)))
        top = [w for w, c in n.most_common(60) if c > 1]
        print("  INFO  frequent in the posting, not in the résumé: " + (", ".join(w for w in top if not has(w, low)) or "none"))
    if a.show_text: print("\n--- text as read ---\n" + text)
    print("  RESULT " + ("fix the FAIL lines" if r.failed else "no hard problems; read the WARN lines"))
    sys.exit(1 if r.failed else 0)

if __name__ == "__main__":
    main()
