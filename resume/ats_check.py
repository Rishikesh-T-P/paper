#!/usr/bin/env python3
"""ATS self-check for a résumé PDF.

Checks what applicant-tracking and AI screeners actually see: the text
layer.  Run:  python3 ats_check.py out/X.pdf --keywords keywords/Y.txt
Add --jd job.txt to measure coverage against a real job description.
Exit code 1 if a hard check fails.
"""
import argparse, re, subprocess, sys
import pdfplumber
from pypdf import PdfReader

HEADINGS = ["Education", "Research Experience", "Publications", "Projects",
            "Technical Skills"]
STOP = set("""a an the and or of for to in on with by from as at is are be this that
we you your our will can able strong experience knowledge understanding skills good
work working team role years year using use plus etc job candidate""".split())

def ok(flag, msg):
    print(("  PASS  " if flag else "  FAIL  ") + msg)
    return flag

def warn(msg):
    print("  WARN  " + msg)

def load_terms(path):
    terms = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if line and not line.startswith("#"):
            terms.append(line)
    return terms

def has(term, low):
    for alt in term.split("|"):
        alt = alt.strip().lower()
        # whole-word match for short tokens such as "C" or "P4"
        if re.fullmatch(r"[a-z0-9+#/.-]{1,4}", alt):
            if re.search(r"(?<![a-z0-9])" + re.escape(alt) + r"(?![a-z0-9])", low):
                return True
        elif alt in low or (alt.endswith("s") and alt[:-1] in low):
            return True
    return False

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("--keywords")
    ap.add_argument("--jd", help="plain-text job description")
    ap.add_argument("--min-coverage", type=float, default=0.85)
    a = ap.parse_args()
    print(f"\n== ATS check: {a.pdf}")
    hard = True

    pages = len(PdfReader(a.pdf).pages)
    hard &= ok(pages == 1, f"page count = {pages} (want 1)")

    text = subprocess.run(["pdftotext", "-layout", a.pdf, "-"],
                          capture_output=True, text=True).stdout
    raw = subprocess.run(["pdftotext", a.pdf, "-"],
                         capture_output=True, text=True).stdout
    low = raw.lower()

    # 1. headings present, in order, extracted as whole words
    pos = [raw.find(h) for h in HEADINGS]
    hard &= ok(all(p >= 0 for p in pos) and pos == sorted(pos),
               "section headings present and in reading order")

    # 2. glyph problems: replacement chars, ligature code points, split caps
    bad = [c for c in raw if c in "�ﬀﬁﬂﬃﬄ"]
    hard &= ok(not bad, f"no broken glyphs or ligatures ({len(bad)} found)")
    split = re.findall(r"\b[A-Z] [A-Z]{2,}\b", raw)
    hard &= ok(not split, f"no split small-caps words {split[:3]}")

    # 3. contact details parse
    hard &= ok(bool(re.search(r"[\w.+-]+@[\w-]+(\.[\w-]+)+", raw)), "email parses")
    hard &= ok("linkedin.com/in/" in low, "LinkedIn URL present")
    if not re.search(r"(\+91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}", raw):
        warn("no Indian phone number found yet")
    if "github.com/" not in low:
        warn("no GitHub URL found yet")
    if "iit mandi" not in low or "indian institute of technology" not in low:
        hard &= ok(False, "both 'IIT Mandi' and 'Indian Institute of Technology' present")
    else:
        ok(True, "both 'IIT Mandi' and 'Indian Institute of Technology' present")

    # 4. no hidden text: white fill or tiny font
    with pdfplumber.open(a.pdf) as pdf:
        hidden = []
        for ch in pdf.pages[0].chars:
            col = ch.get("non_stroking_color")
            white = col is not None and (tuple(col) in [(1,), (1, 1, 1), (0, 0, 0, 0)])
            if white or ch["size"] < 6:  # 7 pt = superscripts such as R²
                hidden.append(ch["text"])
        sizes = sorted({round(c["size"], 1) for c in pdf.pages[0].chars})
    hard &= ok(not hidden, f"no hidden or tiny text (font sizes: {sizes})")

    # 4b. orphan lines: a wrapped line holding only one or two short words
    with pdfplumber.open(a.pdf) as pdf:
        pg = pdf.pages[0]
        lines = {}
        for w in pg.extract_words(extra_attrs=["fontname", "size"]):
            if w["size"] < 8:   # superscripts such as the 2 in R²
                continue
            lines.setdefault(round(w["top"] / 2), []).append(w)
        orphans = []
        for key in sorted(lines):
            ws = sorted(lines[key], key=lambda w: w["x0"])
            txt = " ".join(w["text"] for w in ws)
            width = ws[-1]["x1"] - ws[0]["x0"]
            bold = all("Bold" in w["fontname"] for w in ws)
            if not bold and width < 0.22 * pg.width and ws[0]["x0"] > 40:
                orphans.append(txt)
        links = [an.get("uri") for an in (pg.annots or []) if an.get("uri")]
    hard &= ok(not orphans, f"no orphan lines {orphans}")
    for want in ["linkedin.com/in/", "github.com/", "mailto:", "tel:"]:
        hard &= ok(any(want in (u or "") for u in links), f"clickable link: {want}")

    # 5. every bullet carries a number
    bullets = re.split(r"\n\s*•", raw)[1:]
    bullets = [re.sub(r"\s+", " ", b.split("\n\n")[0]) for b in bullets]
    no_num = [b[:70] for b in bullets if not re.search(r"\d", b) and "“" not in b]
    if no_num:
        warn(f"{len(no_num)} bullet(s) without a number: {no_num}")
    else:
        ok(True, f"all {len(bullets)} bullets carry a number")

    # 6. unfilled placeholders
    todos = re.findall(r"\[TODO:[^\]]*\]", raw)
    if todos:
        warn(f"{len(todos)} placeholder(s) to fill: " + "; ".join(t[6:-1].strip() for t in todos))

    # 7. skills backed by evidence in a bullet
    m = re.search(r"Technical Skills(.*?)(Achievements|$)", raw, re.S)
    if m:
        body = raw.replace(m.group(1), "").lower()
        block = re.sub(r"\([^)]*\)", "", re.sub(r"\s+", " ", m.group(1)))
        block = re.sub(r"\[TODO:[^\]]*\]", "", block)
        block = re.sub(r"(Machine learning|Languages|Networking|Tools|Relevant coursework):", "|", block)
        skills = [s.strip() for s in re.split(r"[|:]", block) if s.strip()]
        skills = [re.sub(r"^(Machine learning|Languages|Networking|Tools|Relevant coursework)\s*", "", s, flags=re.I).strip() for s in skills]
        heads = {"machine learning", "languages", "networking", "tools", "relevant coursework"}
        unbacked = [s for s in skills if s.lower() not in heads and s and not s.startswith("[")
                    and not has(s, body)]
        if unbacked:
            warn("skills listed but not shown in any bullet (be ready to defend): " + ", ".join(unbacked))

    # 8. keyword coverage
    def coverage(terms, label):
        hit = [t for t in terms if has(t, low)]
        miss = [t for t in terms if not has(t, low)]
        cov = len(hit) / max(1, len(terms))
        flag = cov >= a.min_coverage
        print(("  PASS  " if flag else "  WARN  ") +
              f"{label} keyword coverage {cov:.0%} ({len(hit)}/{len(terms)})")
        if miss:
            print("        missing: " + ", ".join(miss))
    if a.keywords:
        coverage(load_terms(a.keywords), "bank")
    if a.jd:
        words = re.findall(r"[A-Za-z][A-Za-z0-9+#/.-]{1,}", open(a.jd, encoding="utf-8").read())
        freq = {}
        for w in words:
            k = w.lower().strip(".")
            if k not in STOP and len(k) > 1:
                freq[k] = freq.get(k, 0) + 1
        top = [w for w, _ in sorted(freq.items(), key=lambda x: -x[1])[:40]]
        coverage(top, "JD top-40 term")

    print("  RESULT " + ("all hard checks passed" if hard else "hard check failed"))
    return 0 if hard else 1

if __name__ == "__main__":
    sys.exit(main())
