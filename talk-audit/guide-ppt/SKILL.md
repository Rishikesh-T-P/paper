---
name: "guide-ppt"
description: "Plan, build, audit and polish any research-talk deck (theory plus experiments or simulation) as a Claude Slides artifact in this presenter's style: readable for senior audiences, animated on click, fully speaker-noted."
---

# guide-ppt: research-talk decks the way this presenter thinks

For any conference, seminar, viva or group-meeting talk built from a paper, thesis chapter or an existing (often Beamer) deck, in any field. Output is a Claude Slides artifact (files `project/deck.json`, `project/deck.css`, `project/slides/<id>.html`), never a PPTX unless asked. Everything needed to reproduce the look is in this file: copy the stylesheet (section 10), the maths script (section 11) and the slide skeletons (section 9).

The reference deck this was distilled from is an SDN/TCP stability talk; examples below come from it and are marked "e.g.". Replace them with the user's own content; never carry its wording, numbers or topic into another talk.

## 1. How this presenter thinks (apply by default)
1. The audience may include senior professors and newcomers. Everything must be readable and understandable without the speaker explaining it.
2. Name every component on the slide itself (e.g. "End hosts", "Control plane"). Never rely on the speaker to say what a box is.
3. Do not add content that is not in the source paper, deck or notes. No invented numbers, no filler, no extra claims.
4. Simple form first, formal one on click (e.g. expanded equation, then compact). Plain meaning, then technical statement, then expert hook.
5. Every equation, and every symbol with a subscript or superscript, is a rendered MathJax SVG image, never typed text such as "(tau_c)".
6. Plots come from the source (vector-cropped, section 12), never redrawn as native charts. Side-by-side plots share one card format and equal heights. One colour means "proposed" and one means "baseline" everywhere (default Blue and Orange; the legend word is "Orange").
7. Reject gimmicks: cartoon native charts, synthetic waves, decoration that carries no information.
8. One message per slide; the h2 states the message as a sentence, not the topic.
9. State trade-offs honestly (e.g. a cost the method pays) before a reviewer asks.
10. British spelling unless the user says otherwise.
11. User edits are final. "Remove it" means remove fully and do not re-propose.
12. Try before committing: when the user asks "how would X look" or "try with X", make it, show a preview of that one slide, and be ready to revert completely.
13. Vague request ("make these 3 plots the same size"): find the slide by inference (grep the files, match the screenshot) before asking; ask "which slide?" only if still ambiguous. Users often say "page N": that is the Nth slide in `deck.json` order.
14. Change only what was asked; neighbouring content stays exactly as it is.
15. Never fill gaps with placeholders or invented facts (set-up values, symbol meanings, reasons). If a fact is missing, ask once; if not answered, leave the slide as the source had it.
16. Text I wrote that is not in the source (a reason, a bridge line, a takeaway) is listed for the user to confirm, every time.
17. Plain-word cues decode as: "do it" / "do all" = apply the plan or IDs just proposed; "don't fix" / "audit" = report only; "try with X" = preview, may be reverted; "not this" = revert fully, then ask which of 2-3 readings was meant.
18. The user often edits slides by hand in the editor between turns. Those edits win: re-read the live file before every change and never publish a stale local copy over them.
19. When asked "is X correct?", check it against the source data or paper and say exactly which parts match.
20. When asked for a rating, give a short scorecard by area (design, story, animation, rigour, Q&A readiness) with the one fix that would lift each.
21. When the user asks for token optimisation, cheaper helpers do mechanical work (asset extraction, batch edits) and the main model does design, wording and final review. Never let two writers touch the same file at once.
22. Titles are one line, compact and brief. "The heading is big" means too many words: cut words, keep the h2 size.
23. Results slides: the plots get the space, at equal area; the text under them is one short line of main points only. The speaker explains the rest.
24. Balance every slide. If one area is dense while another is empty, rebalance: centre the equation, enlarge the figure, move definitions or a legend into the empty column, or add a summary row in the empty band. Keep layouts symmetrical: equal halves, centred headers, equal card padding, content centred vertically.
25. One concept, one slide. Remove redundancy across slides and "Why:" lines that restate the obvious. Put each concept where the story first needs it (e.g. a queue's drop/mark rule goes with the drawing of that queue, not on the model slide), and update the notes of both slides when it moves.
26. Revisit in the familiar form. When a later slide uses an earlier result, show the same equation with the new quantity substituted and highlighted in the accent colour, so newcomers recognise it. Do not swap in a special-case form, and do not bring equations from another step (e.g. training) onto a slide about something else.
27. Open every black box. A learned model or estimator gets a "how it works" slide: its steps, each with the paper's equation (training equation included), revealed on click, beside an animated diagram that separates fixed parts (grey) from trained parts (accent), with a legend saying so. Note in the speaker notes that the animation is an illustration, not data.
28. Show repetition as repetition. A periodic update gets a timeline with the updated symbol labelled at each update point and a pulse that moves from point to point.
29. The deck reads as one flow from the speaker's point of view. Every slide's notes end with a "Link →" sentence that leads into the next slide, named by title.
30. Future work ("What's next") goes on the slide before Thank you, as bullets, never on the thank-you slide.
31. If the user says to keep the paper's plot colours, do not recolour plots. The deck's proposed accent then takes the paper's colour for the proposed method.

## 2. Intake (ask once, only what is missing)
Title, speaker, supervisor, institute and group logos, venue and date, slot length, audience level, the source paper or deck PDF, result plots, references, brand colours if any, a talk script if one exists, and how it will be presented (from the deck link, offline, or as PowerPoint). Slot length fixes slide count: about one main slide per minute, then thanks, references and backups.

## 3. Standing rules
- Canvas 1920x1080. Minimum text 28 px, dark text. Reference lists may use 26 px only if the user agrees. If the user sets a floor (e.g. 26 px), nothing anywhere goes below it: labels, footnotes and SVG text included.
- Readable from the back row: no pale text on a dark card for content (e.g. light blue on navy). Callouts such as "The gap" are a light card, dark text and a 10 px accent left edge. Keep dark backgrounds for dividers and the thank-you slide.
- Define every acronym and symbol on the slide where it first appears (e.g. "τ: round-trip time (RTT)"), and again in the legend of any later slide whose equation uses it.
- Nothing overlaps the footer: all content ends above y ≈ 975. Check the render, not the code.
- Contrast: every text/background pair at least 7:1 (WCAG AAA). Compute it, don't eyeball it. Body text #2B3646 or darker; never light grey text.
- One meaning per colour across the whole deck: blue = proposed / traffic / stable, orange = baseline / congestion / unstable. A highlighted element that is neither (e.g. the target node) gets an orange ring on a light fill, not a solid orange fill. Animated dots keep the colour of what they represent (traffic stays blue even through a highlighted node).
- Prefer flow layout (rows, columns, inline images next to their text) over absolute positioning; pin positions only inside diagrams. Pinned text drifts out of alignment in the real player.
- Tokens and fonts are in the stylesheet. To rebrand, change only the `:root` variables. IBM Plex Sans for prose, IBM Plex Mono only for eyebrows, labels, node numbers and numeric tables; one font family per slide body when the user asks.
- No `<text>` in inline SVG: labels are absolutely positioned HTML `<p>` overlays. `<sub>`/`<sup>` are dropped by the renderer, so use maths images.
- Every slide: `data-transition="fade"`, a `.head` (eyebrow + h2), `.prog`, `.foot`, and `<aside>` notes.
- Eyebrow format: `NN · Section` (e.g. "06 · Results"), "Backup", "References · 1/2".
- `.prog` width = 1664 × (slide position) / (number of main slides). Thanks reaches 1664. References and backups have no `.prog`.
- In notes, refer to other slides by title, never by number.

## 4. Planning (do this before building, and show it to the user)
1. Storyline as sections in `deck.json` `sections` (one-line description and start slide each). Generic research-talk arc:
   Introduction: cover, outline (sections with sub-topics), the problem in plain words, the context, related work and the gap.
   Method/model: the system and its parts named, the model or proposed technique, the analysis method.
   Analysis or theory: the main result (theorem, condition, bound), what it means, a numerical illustration.
   Design: how the result is turned into an algorithm or choice.
   Evaluation: set-up table, one slide per metric family, honest trade-off slide.
   Close: takeaways (five lines), what's next and publications, thanks; references; backups.
   Drop or merge sections the talk does not need; split a section if it runs past about six slides.
2. Time budget per slide in the first notes line; one "If time is short, skip these" list in the cover notes.
3. Backups: derivations, matrices or proofs, a worked numeric example, extra plots, a plain "traditional vs proposed" comparison. Backups get notes too.
4. Fix notation once and use it everywhere, slides and notes.
5. Asset list: every equation (LaTeX) and every plot (source page + crop box).
6. Show the plan and get a yes before building all slides. Plan format: design direction (palette, type, maths, plots, layout); a table of every slide with columns Slide | Redesign | Animation | Trigger (arrival or click); the work split if helpers are used; and at most four questions (theme, finding-as-title, dividers, slot length).

### Content rules (from the supervisor's feedback)
- Motivate stability or any core property with one cited line linking it to performance.
- Show model parts symmetrically: if a model has increase and decrease terms, show both, e.g. i(w) and d(w).
- Mark what this work proposes against what exists: a "Proposed" label and a "this work" tag on the proposed law or algorithm.
- Introduce the method before its concepts are used. E.g. before talking about roots, show a step flow chart (closed-loop model, linearise, Laplace transform to the characteristic equation, all roots in the left half-plane means stable) as words, not equations.
- Order slides by logical dependence: conditions come before the result that needs them.
- Axes must be labelled correctly; a time response is plotted against time, not against a parameter.
- Define every quantity on the slide where it first appears, e.g. put the drop/mark probability equation where p first appears.
- Symbols in figures, plots, tables and notes match the equations exactly. One symbol per concept, decided once (e.g. K or h, never both); no symbol used for two things.
- Draw both directions when a graph has edges both ways (two separate curved arrows, each with its own weight).
- Titles say precisely what is shown: "Numerical illustration" not "Numerical set-up"; "Load balancing improves RTT tolerance" not an overgeneralised claim.
- Before the results, add a performance-evaluation slide: the simulation topology, the metrics list (each against the swept variable), and one click card on why that variable is swept.
- Use real simulation traces rather than drawn sketches to show behaviours (settles vs oscillates).
- Outline items carry one line of sub-topics.
- Every number on a slide (e.g. "2-3 ms") is checked against the plotted data; if the data says otherwise, flag it and use the data's wording.

## 5. Animation guide
- Entrances: `a-rise` for text blocks, `a-fade` for figures, `a-pop` for nodes; stagger with `style="--i:N"` (120 ms each).
- Bullets, second equations, metric formulas: `class="fragment"` (one click each), in speaking order.
- Plots: wrap in `.plot.wipe-host` with an inner `<div class="wipe" style="--i:N">` so they wipe in left to right.
- Diagram edges draw once with SVG `stroke-dasharray` = length and `<animate attributeName="stroke-dashoffset" values="L;L;0" dur="1.5s">`, durations increasing 0.06 s per edge.
- Flows, packets or particles loop: `<circle r="9"><animateMotion path="..." dur="3.2s" begin="0.8s" repeatCount="indefinite"/></circle>`, mixed proposed/baseline colours.
- SMIL: no keyTimes; each value step at least 0.36 s.
- Nothing that must be read moves.
- Loop policy: diagrams of a continuing process loop for ever with `repeatCount="indefinite"`, e.g. the network on the cover and thank-you slides, flow dots on graphs, feedback loops, and a queue in steady state that keeps filling and dropping. A build-up that ends on its point plays once and holds, e.g. the queue filling to the first drop, a race, a number line or a growing bar. A loop must start and end in the same state, so it doesn't jump.
- Each timed diagram gets a time table in the notes (time, what is on screen, what to say).

### Player rules (the Slides player, tested)
- `keyTimes`, `calcMode` and `animateTransform type="scale"` freeze the whole drawing on its final frame. Resample to evenly spaced `values` instead.
- If any value step is shorter than 0.36 s, the anti-flash rule freezes the drawing.
- A fragment cannot start a SMIL animation on click. Put the finished state inside the fragment instead.
- Everything that belongs to a click step must sit inside that fragment. A floating copy outside it shows too early.
- "Magic move" with pinned elements misaligns. Don't use it.
- If no animation plays at all, the viewer's reduce-motion setting is on. If keys don't advance the slides, the slide has lost focus: click it once while in Present.

## 6. Speaker notes (every slide)
First line `~2 min` (plus a cue such as "· be honest here"). Then bullets: Plain, Technical, Why, Expert hook; where useful Say aloud (an exact sentence), Tip (anticipated challenge), Link → (bridge to the next slide). Results notes cover axes → colours → what you see → why → what it means. Thanks notes hold "Likely questions" with one-line answers pointing to slides by title.
If the user gives a talk script, its content becomes the notes, as bullets in this pattern. Correct the script to the current deck (slide order, colour names, numbers) and list every addition or correction for the user to confirm.

## 7. Build workflow on the Slides artifact
1. `list_types` → create from the Slides type once the material is ready; follow the returned instructions.
2. Write `deck.css` (section 10) and `deck.json` (order, cover, sections).
3. Render all maths (section 11) and plots (section 12); `upload_asset` with `files:[{name,path}]`; use `/_blob/<id>` with explicit `width`/`height` px and alt text that spells out the full expression.
4. Write slides from the skeletons; publish with `publish_files`.
5. Preview with the script below: render the changed slide ids at their final state (T=8), and at mid-animation times for timed diagrams. Look at every image before publishing. A broken image in the preview usually means the blob isn't registered in `assets.json`; register it before calling the slide broken.
6. After publishing, send the user a rendered PNG of the changed slide when they asked to see it ("how does it look", "try with X").
7. Before every publish run the mechanical checks below; fix every line they print. Then scan each changed render for dark pixels (< 140) between y = 800 and 976 to confirm nothing reaches the footer.
8. When slides are added, removed or moved: update `deck.json` order and section starts, every `.prog` width, the outline, the cover timing checkpoints and the notes' time budget. Keep a short change log per published version (what changed, per slide) and back up the project folder before each round of edits.

Mechanical checks (run from the deck folder; main slides end at `thanks`):
```python
import json,re
o=json.load(open('project/deck.json'))['order'];N=o.index('thanks')+1;tot=0
for i,s in enumerate(o):
    h=open(f'project/slides/{s}.html').read();b=re.sub(r'<aside>.*?</aside>','',h,flags=re.S)
    for m in re.findall(r'font-size:\s*(\d+)px',b):
        if int(m)<26: print(s,'font',m)
    if re.search(r'<img(?![^>]*alt=)',b): print(s,'img without alt')
    if re.search(r'<su[bp]>|_[{a-zA-Z]',re.sub(r'(alt|src|class|id)="[^"]*"','',b)): print(s,'typed sub/sup')
    fr=len(re.findall(r'class="[^"]*\bfragment\b',b));n=re.search(r'(\d+) clicks?',h)
    if (int(n.group(1)) if n else 0)!=fr: print(s,'notes clicks vs fragments',n and n.group(1),fr)
    if re.search(r'[Ss]lide \d',h): print(s,'slide number in text')
    w=re.search(r'class="prog" style="width:(\d+)px',b)
    if i<N and (not w or int(w.group(1))!=round(1664*(i+1)/N)): print(s,'prog',w and w.group(1),round(1664*(i+1)/N))
    t=re.search(r'<aside>~(\d+):(\d+)',h)
    if t and i<N: tot+=int(t.group(1))*60+int(t.group(2))
print('budget %d:%02d'%(tot//60,tot%60))
```

Preview script (`tools/preview.js`). Usage: `T=8 node tools/preview.js <outdir> [ids...]`. It reads `project/deck.json`, `project/deck.css`, `project/slides/*.html` and `tools/assets.json` (`{"name": {"url": "/_blob/<id>", "file": "/abs/path.svg"}}`). Install once with `npm i playwright && npx playwright install chromium`:
```js
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const R=process.cwd(),D=JSON.parse(fs.readFileSync(R+'/project/deck.json','utf8')),A=JSON.parse(fs.readFileSync(R+'/tools/assets.json','utf8'));
const B={};for(const a of Object.values(A))B[a.url.split('/').pop()]=a.file;
const out=process.argv[2],ids=process.argv.slice(3).length?process.argv.slice(3):D.order,T=parseFloat(process.env.T||'8');
let body='',shown=[];for(const id of ids){const f=R+'/project/slides/'+id+'.html';if(fs.existsSync(f)){body+=fs.readFileSync(f,'utf8');shown.push(id);}}
const css='*{margin:0}body>section{width:1920px!important;height:1080px!important;overflow:hidden!important;position:relative;isolation:isolate}aside{display:none!important}';
const html=`<!doctype html><meta charset=utf-8><style>${css}</style><link rel=stylesheet href=/project/deck.css><body>${body}`;
(async()=>{fs.mkdirSync(out,{recursive:true});const b=await chromium.launch(),p=await(await b.newContext({javaScriptEnabled:false,viewport:{width:1920,height:1080}})).newPage();let first=true;
await p.route('**/*',r=>{const u=new URL(r.request().url());if(r.request().isNavigationRequest()){if(first){first=false;return r.fulfill({contentType:'text/html',body:html});}return r.abort();}
 if(u.pathname==='/project/deck.css')return r.fulfill({contentType:'text/css',body:fs.readFileSync(R+'/project/deck.css')});const m=u.pathname.match(/^\/_blob\/(\w+)$/);if(m&&B[m[1]])return r.fulfill({path:B[m[1]]});return r.abort();});
await p.goto('http://deck.local/');
await p.evaluate(T=>{document.querySelectorAll('.fragment').forEach(e=>e.classList.add('visible'));document.getAnimations().forEach(a=>{a.pause();a.currentTime=T*1000});document.querySelectorAll('svg').forEach(s=>{try{s.pauseAnimations();s.setCurrentTime(T)}catch(e){}});},T);
const s=await p.$$('body > section');for(let i=0;i<s.length;i++){await s[i].scrollIntoViewIfNeeded();await s[i].screenshot({path:path.join(out,shown[i]+'.png')});}await b.close();console.log('rendered',shown.join(' '));})();
```
The preview uses fallback fonts, so leave a little slack in widths; the real player's text is slightly narrower.

## 8. Editing safely
- Re-read the live file first (`read_file`); local copies go stale.
- `edit_version` with exact unique `old_text` and `path` (409 = stale base version, 422 = no match or no path). Smallest possible edit.
- Report what changed in one or two lines; offer one next step.
- User-made stray elements (empty paragraphs, extra labels) are reported in audits, never deleted without a yes.
- Before every publish, check for edits made in the editor since the last version (`get_artifact`, then `list_files` and hash comparison). Pull the changed files and edit those. If a multi-file publish might overwrite a recent manual edit, say so.
- Artifact comments: when the user comments on a slide, read the comment (`read_comments`), reply in its thread with what you will change, then edit.
- Removing slides: update `deck.json` order, section starts and every `.prog` width; delete the removed files with `remove`.

## 9. Slide skeletons (copy, then fill)
Content slide:
```html
<section id="ID" data-transition="fade">
<div class="head a-rise"><p class="eyebrow">02 · Model</p><h2>Message as a sentence</h2></div>
<div class="row" style="gap:64px; flex:1; align-items:center;">
  <div class="col a-fade" style="--i:1; width:820px; flex:none;"><!-- figure or eq --></div>
  <div class="col grow" style="gap:28px;">
    <div class="point a-rise" style="--i:2;"><p class="strong">First point</p></div>
    <div class="point fragment"><p class="strong">Second point on click</p></div>
  </div>
</div>
<div class="prog" style="width:NNNpx;"></div>
<div class="foot"><p>Short talk title</p><p class="pg"></p></div>
<aside>~1.5 min
• Plain: ...
• Technical: ...</aside>
</section>
```
Results slide: two `.plot.a-fade.wipe-host` cards (equal heights) + a 340 px `.col` with `.point` takeaways (first `a-rise`, rest `fragment`) and a legend `<p class="small"><span class="hl-blue">Blue</span>: proposed<br><span class="hl-amber">Orange</span>: baseline<br>Lighter lines: right axis</p>`; below, a `.row-c.fragment` holding the derived metric's formula image.
Equation card: `<div class="eq"><img ...></div>` (blue left rule); main result in `.card.card-blue`; caveat in `.card.card-amber`; symbol inside prose: `<div class="row-c" style="gap:10px; flex-wrap:wrap;"><p>text</p><img ... style="flex:none"><p>text</p></div>`.
Node/system diagram: a `.graph` box (position:relative) with one inline SVG for edges (unique marker ids per SVG; ink, orange and blue arrowheads) and HTML overlays `<p class="node">`, `node-src` (filled ink), `node-target` (orange ring), edge labels `<p class="w">0.6</p>` at edge midpoints.
Divider slide: `<section class="dark divider">` with `.div-num` ("03"), `.div-title`, `.div-sub`, and `.track` of `.tick` / `.tick-done` / `.tick-now`.
Takeaways: `.cols-3` of five `.point`s, each `<p class="num">01</p>` + 36 px strong line.
Next: future-work list + publications as `.card` with a `.tag` (venue year).
Thanks: "Thank you" h1, "Questions and discussion", name · email over a rule, logos, and a faint looping version of the talk's main diagram on the right.
References: rows of `<p class="num" style="width:84px">[n]</p>` + entry, seven per slide.
Method slide: four `.card`s in a row joined by small arrow SVGs (01 Closed-loop model, 02 Linearise, 03 Laplace transform, 04 Locate the roots, the last in `card-blue` with a small complex-plane sketch). Each arrow and card appears on a click, then a `card-amber` line defines the critical delay.
Performance evaluation: the topology figure in a `.plot` card on the left; on the right a `card-blue` "Metrics vs <swept variable>" list and a click `card-amber` "Why <swept variable>?".
Centrality figure (e.g. Katz): the target at the centre with neighbours in dashed rings, nodes shrinking and fading with hop distance, a legend pairing 1, 2, 3 hops with the weights γ, γ², γ³, and the weighting equation beside it.
Outline: six numbered `.point`s in `.cols-2`, each with a 28 px sub-topic line.

## 10. Stylesheet (`project/deck.css`, copy verbatim; rebrand via `:root` only)
```css
:root{--paper:#F5F3EE;--paper-2:#ECE8DF;--card:#FBFAF7;--ink:#15233B;--ink-soft:#2B3646;--rule:#D5CFC2;--blue:#2D6CDF;--blue-text:#1E4A9E;--blue-tint:#E3EBFA;--amber:#E07A2E;--amber-text:#7A3710;--amber-tint:#F8E6D6;--navy:#15233B;--navy-soft:#A9B8CF;--sans:'IBM Plex Sans',Arial,sans-serif;--mono:'IBM Plex Mono','Courier New',monospace}
body{font-family:var(--sans);color:var(--ink)}
section{background:var(--paper);color:var(--ink);font-family:var(--sans);padding:120px 128px 160px;box-sizing:border-box;display:flex;flex-direction:column;gap:40px;counter-increment:page}
h1{font-size:96px;font-weight:600;line-height:1.04;letter-spacing:-2px;color:var(--ink)}
h2{font-size:60px;font-weight:600;line-height:1.1;letter-spacing:-1px;color:var(--ink)}
h3{font-size:40px;font-weight:600;line-height:1.2;color:var(--ink)}
p,li{font-size:30px;line-height:1.4;color:var(--ink-soft);font-weight:450}
ul,ol{padding-left:40px;margin:0}li{margin:0 0 12px}
.head{display:flex;flex-direction:column;gap:14px}
.eyebrow{font-family:var(--mono);font-size:26px;font-weight:600;letter-spacing:3px;text-transform:uppercase;color:var(--blue-text)}
.lead{font-size:30px;line-height:1.45;color:var(--ink-soft);max-width:1400px}
.label{font-family:var(--mono);font-size:26px;font-weight:500;letter-spacing:1px;color:var(--ink)}
.small{font-size:28px;line-height:1.4;color:var(--ink-soft)}
.strong{color:var(--ink);font-weight:600}
.hl-blue{color:var(--blue-text);font-weight:600}.hl-amber{color:var(--amber-text);font-weight:600}
.foot{position:absolute;left:128px;bottom:56px;width:1664px;height:40px;display:flex;justify-content:space-between;align-items:center;border-top:2px solid var(--rule);padding-top:14px;box-sizing:border-box}
.foot p{font-family:var(--mono);font-size:24px;font-weight:500;letter-spacing:1px;color:#4A5568}
.pg::after{content:counter(page,decimal-leading-zero)}
.row{display:flex;gap:48px;align-items:flex-start}.row-c{display:flex;gap:48px;align-items:center}
.col{display:flex;flex-direction:column;gap:24px}.grow{flex:1}
.cols-2{display:grid;grid-template-columns:1fr 1fr;gap:48px}.cols-3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:40px}
.card{background:var(--card);border:2px solid var(--rule);border-radius:20px;padding:36px 40px;display:flex;flex-direction:column;gap:16px;box-sizing:border-box}
.card h3{font-size:40px}.card p,.card li{font-size:30px}
.card-blue{background:var(--blue-tint);border-color:#B9CCF2}.card-amber{background:var(--amber-tint);border-color:#EFC7A6}
.card-ink{background:var(--navy);border-color:var(--navy)}.card-ink h3{color:#F5F3EE}.card-ink p,.card-ink li{color:#DCE4F0}
.card .tag{align-self:flex-start}
.tag{font-family:var(--mono);font-size:26px;font-weight:500;letter-spacing:1px;padding:6px 16px;border-radius:999px;background:var(--paper-2);color:var(--ink)}
.tag-blue{background:#1E4A9E;color:#FBFAF7}.tag-amber{background:var(--amber);color:#15233B}
.eq{display:flex;align-items:center;padding:28px 36px;background:var(--card);border-left:6px solid var(--blue);border-radius:0 16px 16px 0}
.eq-plain{display:flex;align-items:center}
.plot{background:var(--card);border:2px solid var(--rule);border-radius:20px;padding:24px;display:flex;flex-direction:column;align-items:center;gap:8px;box-sizing:border-box}
.plot img{object-fit:contain}
.caption{font-family:var(--mono);font-size:26px;font-weight:500;color:var(--ink);text-align:center}
.num{font-family:var(--mono);font-size:26px;font-weight:500;color:var(--blue-text);letter-spacing:1px}
.point{display:flex;flex-direction:column;gap:8px;border-top:2px solid var(--ink);padding-top:20px}.point p{font-size:30px}
table{font-family:var(--sans);font-size:30px;color:var(--ink)}
.dark{background:var(--navy);color:#F5F3EE}.dark h1,.dark h2,.dark h3{color:#F5F3EE}.dark p{color:#C9D4E5}.dark .eyebrow{color:#8FB0EE}
.dark .foot{border-top-color:#2E3F5C}.dark .foot p{color:#A9B8CF}
.divider{justify-content:flex-end;padding-bottom:200px;gap:28px}
.div-num{font-family:var(--mono);font-size:200px;font-weight:400;line-height:1;color:#7FA6F2;letter-spacing:-4px}
.div-title{font-size:96px}.div-sub{font-size:32px;color:#C9D4E5;max-width:1200px}
.hero-num{font-size:200px;font-weight:600;line-height:1;letter-spacing:-6px;color:var(--blue)}
.hero-vs{font-size:200px;font-weight:300;line-height:1;letter-spacing:-6px;color:var(--amber-text)}
.code{background:var(--navy);border-radius:20px;padding:36px 44px;display:flex;flex-direction:column;gap:4px}
.code p{font-family:var(--mono);font-size:28px;line-height:1.5;color:#D7E0EE;white-space:nowrap;padding:0 16px;border-radius:8px}
.code .ln{color:#6F81A0}.code .kw{color:#8FB0EE}
.node{position:absolute;width:84px;height:84px;border-radius:42px;background:var(--card);border:3px solid var(--ink);box-sizing:border-box;font-family:var(--mono);font-size:32px;font-weight:500;color:var(--ink);text-align:center;line-height:78px}
.node-target{background:var(--card);border:7px solid var(--amber);color:var(--ink);font-weight:600;line-height:70px}
.node-src{background:var(--ink);color:#F5F3EE}
.w{position:absolute;font-family:var(--mono);font-size:26px;font-weight:500;color:var(--ink);background:var(--paper);padding:0 6px}
@keyframes rise{from{opacity:0;transform:translateY(28px)}to{opacity:1;transform:translateY(0)}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes slide-r{from{opacity:0;transform:translateX(-32px)}to{opacity:1;transform:translateX(0)}}
@keyframes pop{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:scale(1)}}
@keyframes pulse-amber{0%{box-shadow:0 0 0 0 rgba(224,122,46,.55)}100%{box-shadow:0 0 0 26px rgba(224,122,46,0)}}
@keyframes glow-blue{from{background-color:#FBFAF7;border-color:#D5CFC2}to{background-color:#E3EBFA;border-color:#2D6CDF}}
.a-rise{animation:rise 640ms cubic-bezier(.2,.7,.2,1) both;animation-delay:calc(var(--i,0)*120ms)}
.a-fade{animation:fade 700ms ease-out both;animation-delay:calc(var(--i,0)*120ms)}
.a-slide{animation:slide-r 600ms cubic-bezier(.2,.7,.2,1) both;animation-delay:calc(var(--i,0)*120ms)}
.a-pop{animation:pop 480ms cubic-bezier(.2,.7,.2,1) both;animation-delay:calc(var(--i,0)*90ms)}
.a-pulse{animation:pop 480ms cubic-bezier(.2,.7,.2,1) both,pulse-amber 1400ms ease-out 3;animation-delay:calc(var(--i,0)*90ms),1400ms}
.a-glow{animation:rise 640ms cubic-bezier(.2,.7,.2,1) both,glow-blue 600ms ease-out both;animation-delay:calc(var(--i,0)*120ms),1300ms}
.fragment{opacity:0;transform:translateY(18px);transition:opacity 650ms cubic-bezier(.25,.6,.3,1),transform 650ms cubic-bezier(.2,.7,.2,1)}
.fragment.visible{opacity:1;transform:translateY(0)}
.fragment.dim.visible{opacity:.4}.fragment.dim.current-fragment{opacity:1}
.code .fragment.hl{opacity:1;transform:none;background-color:rgba(45,108,223,0);transition:background-color 300ms ease}
.code .fragment.hl.current-fragment{background-color:rgba(45,108,223,.35)}
.wipe-host{position:relative;overflow:hidden}
.wipe{position:absolute;left:0;top:0;width:100%;height:100%;background:var(--card);opacity:0;animation:wipe 1100ms cubic-bezier(.45,0,.2,1) both;animation-delay:calc(var(--i,0)*120ms + 200ms)}
@keyframes wipe{0%{opacity:1;transform:translateX(0)}99%{opacity:1;transform:translateX(1900px)}100%{opacity:0;transform:translateX(1900px)}}
.track{display:flex;gap:12px;margin-top:8px}
.tick{width:96px;height:8px;border-radius:4px;background:#2E3F5C}.tick-done{background:#8FB0EE}
.tick-now{background:#2D6CDF;animation:tick-in 700ms cubic-bezier(.2,.7,.2,1) both;animation-delay:300ms}
@keyframes tick-in{from{opacity:0;transform:scaleX(.1)}to{opacity:1;transform:scaleX(1)}}
.bar{height:72px;border-radius:8px;transform-origin:left center;animation:bar-grow 1100ms cubic-bezier(.2,.7,.2,1) both;animation-delay:calc(var(--i,0)*120ms)}
@keyframes bar-grow{from{transform:scaleX(.01)}to{transform:scaleX(1)}}
.ph{color:var(--amber-text);font-weight:600}
.prog{position:absolute;left:128px;top:982px;height:4px;border-radius:2px;background:#2D6CDF}
.dark .prog{background:#7FA6F2}
```

## 11. Maths images (MathJax to SVG)
Install once: `mkdir -p ~/mj && cd ~/mj && npm i mathjax-full`. Save as `~/mj/inl.js`, run `node ~/mj/inl.js items.json outdir` where items.json is `{"name": "LaTeX", ...}`:
```js
const B=require('path').join(process.env.HOME,'mj/node_modules/mathjax-full/js'),fs=require('fs');
const {mathjax}=require(B+'/mathjax.js'),{TeX}=require(B+'/input/tex.js'),{SVG}=require(B+'/output/svg.js');
const {liteAdaptor}=require(B+'/adaptors/liteAdaptor.js'),{RegisterHTMLHandler}=require(B+'/handlers/html.js'),{AllPackages}=require(B+'/input/tex/AllPackages.js');
const [,,IN,OUT]=process.argv,EQS=JSON.parse(fs.readFileSync(IN,'utf8')),EX=18,a=liteAdaptor();RegisterHTMLHandler(a);
const doc=mathjax.document('',{InputJax:new TeX({packages:AllPackages}),OutputJax:new SVG({fontCache:'none'})});
fs.mkdirSync(OUT,{recursive:true});
for(const [n,tex] of Object.entries(EQS)){const s=a.firstChild(doc.convert(tex,{display:false}));
 const w=+(parseFloat(a.getAttribute(s,'width'))*EX).toFixed(1),h=+(parseFloat(a.getAttribute(s,'height'))*EX).toFixed(1);
 a.setAttribute(s,'width',String(w));a.setAttribute(s,'height',String(h));a.removeAttribute(s,'style');a.setAttribute(s,'xmlns','http://www.w3.org/2000/svg');
 const ink=n.endsWith('_l')?'#E6ECF5':'#15233B';const m=a.outerHTML(s).replace(/currentColor/g,ink);if(/merror/.test(m))console.error('ERROR in',n);
 fs.writeFileSync(`${OUT}/${n}.svg`,m);console.log(n,w,h);}
```
EX=18 gives about 30 px body-size maths. Scale width and height together (×1.2 for 36 px headline maths, ×0.85 next to 30 px text, ×0.8 in 28 px cards). Inline images use `flex:none`. Name an item with the suffix `_l` (e.g. `tau_l`) to render it in light ink for dark slides and code cards. Headings cannot hold images, so phrase maths in titles as words ("the critical delay"). Table cells cannot hold images, so build tables that contain maths as div grids.

## 12. Plots from the source PDF (vector, recoloured)
1. `pdftocairo -svg -f P -l P source.pdf pageP.svg` per page holding a plot; render the same page at 300 dpi PNG to find crop boxes.
2. Crop by rewriting the SVG `viewBox` to the plot's box (in pt; px300 × 72/300), pad 3 pt, drop full-page background and title-bar paths, set width/height = 4 × box.
3. Recolour the source's pure plot colours to the deck's: e.g. `rgb(100%, 0%, 0%)`→#E07A2E, `rgb(0%, 0%, 100%)`→#2D6CDF, `rgb(0%, 0%, 0%)`→#15233B. Report any other colours left.
4. If the source has only raster plots or raw data, ask before producing new figures; match the card format and colours.
5. Upload; size paired plots to equal heights; widths follow the aspect ratio.
6. Never reuse the same plot on two main slides.
7. To hide part of a page inside the crop box (a stray label, a neighbouring panel), clip it out: wrap the content in a `<clipPath>` with `clip-rule="evenodd"` that excludes those rectangles.
8. Dense grids (2x2 plots on one slide) are split into one row per slide so the axis numbers are readable from the back of the room. Recolour secondary series too (e.g. green and brown to light blue and light orange) so colour meaning holds.
9. Redrawing plots as native or minimalist charts was rejected ("cringe"). Keep the source plots; restyle only colour, size and card.
10. A low-resolution screenshot (e.g. a topology picture) is redrawn as a clean vector diagram in the deck style. List every label and ratio redrawn by hand for the user to check against their code.
11. Plot callouts (pointer plus label) are optional. Check each against the curve at full size, and remove any that cover data or a legend.

## 13. Role-play audit (read-only: edit nothing)
Walk the deck once per persona. The user's own set comes first:
1. Speaker: click count per slide, a click map, what to say during timed animations, slides that risk a blank screen.
2. Senior professor: readable from the front row, why it matters, colour meaning.
3. IEEE reviewer: claims backed by data, local vs global claims, precise titles, consistent terms (e.g. marking vs dropping), baselines, reference format.
4. Research student: every symbol and term defined before use; why each parameter value was chosen.
5. Normal conference audience: run of equations before any payoff, apparent contradictions between slides, where attention dips.
6. Supervisor: matches the paper and the content rules in section 4.
7. Session chair: fits the slot; a cut list exists.

End the audit with what works well, then the IDs.

## 14. Comprehensive audit checklist
1. Story: each slide earns its place; no duplicate plots.
2. Labels match content (a slide's title matches the data it shows).
3. Notation identical on slides and in notes.
4. Numbers agree across slides, notes, takeaways and the data.
5. Equations rendered and complete: read every alt text for missing symbols; every symbol defined.
6. Text ≥ 28 px, contrast, font family; eyebrows match sections.
7. Plots: card format, equal heights, legend colours.
8. Animation: speaking order, click points, SMIL step ≥ 0.36 s, one loop at most.
9. Notes on every slide, backups included; slide references by title.
10. References complete (report numbers, venues), all cited items listed.
11. Timing sums to the slot; one cut list.
12. Stray or empty elements, transitions all fade, unique SVG ids.
13. Unverified items flagged as open caveats.
14. Player rules (section 5): no keyTimes or calcMode, steps at least 0.36 s, click content inside its fragment, no magic move.
15. Loop policy: continuing processes loop, build-ups play once, loops are seamless.
16. Colour meaning: one meaning per colour, animated dots coloured by what they represent, legend word "Orange".
17. Contrast at least 7:1 for every text colour used.
18. Diagram numbers (weights, node labels, ratios) match the simulation or analysis code.
19. Worked examples and tables are recomputed from their inputs.
20. Content rules from section 4: method before concepts, conditions before results, both directions drawn, proposed vs existing marked, correct axes.
21. Alignment: no pinned text that should sit inline with its value.
22. Wording: when the talk is for the supervisor's group, also run the guide-style skill's audit on slide text and notes.
23. One concept, one slide: no repeated definitions, equations or "Why:" lines across slides; each concept sits where the story first needs it.
24. Balance: no dense region beside an empty one; halves symmetrical; titles one line.
25. Back-row readability: no pale text on dark cards; plots dominate results slides with one short line beneath.
26. Black boxes opened (steps, equations, fixed vs trained), revisited equations shown in their familiar form, periodic updates shown repeating.
27. Flow: every notes block ends with a "Link →" to the next slide by title; acronyms and symbols defined on first use; nothing touches the footer.
Report numbered findings grouped as must fix / should fix / nice to have, each with slide id, persona, evidence and proposed fix; ask which ids to apply; apply only those.

## 15. Handing over
Artifact link, slide count and timing, open caveats, one next step. No recap of steps.

### Presenting and export (tell the user when they ask how to present or download)
- Best: present from the deck link with Present. Everything animates.
- Offline: Share, then Export, then Web page, opened in Chrome or Edge. It keeps animations and clicks; test it once on the presenting laptop. IBM Plex falls back to Arial offline; offer to swap to a bundlable font.
- The built-in PowerPoint and PDF downloads are still pictures with no animation. Keep one only as a backup.
- If a .pptx with animation is required, offer two routes. (A) Native rebuild: editable text, simplified motion. (B) Hybrid: each slide is a picture of the live design, animated parts are embedded video clips that autoplay, and click steps are PowerPoint fades. Build B with the pptx skill: render frames with the preview script, encode with ffmpeg (H.264, -preset veryfast), add autoplay media timing and fade click effects in the slide XML, then validate. Rebuild after every deck change.