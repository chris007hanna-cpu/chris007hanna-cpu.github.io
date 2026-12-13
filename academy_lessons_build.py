#!/usr/bin/env python3
"""Academy lessons on our website. Irish ruling 2026-12-13: move the 24
Associate lessons onto our website, Academy as the be all end all of AI,
built track by track, roadmap honest. Owner Build/Channels.
Gate: live read back, SEO set, prices match, no unverified claim.
Static site honesty: full paid bodies are NOT published public, a public
static page is copyable by anyone. Lesson 1 ships full as free preview.
Lessons 2 to 24 ship as full public curriculum detail pages, bodies
delivered to enrolled members until a real gated backend exists.
No fake paywall."""
import html, os, re, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.expanduser("~/workspace/your_files/empire/academy-buildout/associate-mvp/08-LESSON-BODIES-WHOP-PASTE.md")
CUR = os.path.expanduser("~/workspace/your_files/empire/academy-buildout/associate-mvp/01-CURRICULUM-24-LESSONS.md")
MSG = "https://m.me/Irish00007"
def esc(s): return html.escape(s, quote=True)
bodies = open(SRC).read()
cur = open(CUR).read()
lessons = []
for m in re.finditer(r"## Lesson (\d+): (.+)\nModule: (.+)\n\n\*\*What you will be able to do:\*\* (.+)", bodies):
    n, title, module, outcome = int(m.group(1)), m.group(2).strip(), m.group(3).strip(), m.group(4).strip()
    lessons.append(dict(n=n, title=title, module=module, outcome=outcome))
assert len(lessons) == 24, len(lessons)
for m in re.finditer(r"## Lesson (\d+): .+\n- Source asset: .+\n- Skill: (.+)\n- Do it now artifact: (.+)", cur):
    L = lessons[int(m.group(1)) - 1]
    L["skill"], L["artifact"] = m.group(2).strip(), m.group(3).strip()
assert all("artifact" in L for L in lessons)
# Lesson 1 full body text between its heading and Lesson 2
l1 = bodies.split("## Lesson 1:")[1].split("## Lesson 2:")[0]
l1 = l1.split("\n", 2)[-1].strip()
def md_to_html(md):
    out, incode = [], False
    for line in md.splitlines():
        if line.strip() == "```":
            out.append("</pre></div>" if incode else '<div class="card"><pre style="white-space:pre-wrap">')
            incode = not incode; continue
        if incode:
            out.append(esc(line)); continue
        line = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", esc(line))
        if line.strip():
            out.append('<div class="card"><div class="s">%s</div></div>' % line)
    return "\n".join(out)
shell = open(os.path.join(ROOT, "academy.html")).read()
head, rest = shell.split("</head>", 1)
pre_header, rest2 = rest.split("<header", 1)
_, after_header = rest2.split("</header>", 1)
_, footer = after_header.split("<footer>", 1)
def make(fname, title, desc, h1, tag, body):
    assert 150 <= len(desc) <= 160, (fname, len(desc), desc)
    h = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), head, count=1)
    h = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), h, count=1)
    h = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % esc(title), h, count=1)
    h = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % esc(desc), h, count=1)
    if "canonical" not in h:
        h += '<link rel="canonical" href="https://chris007hanna-cpu.github.io/%s">' % fname
    else:
        h = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="https://chris007hanna-cpu.github.io/%s">' % fname, h, count=1)
    page = h + "</head>" + pre_header + '<header><h1>%s</h1><p class="tag">%s</p></header>' % (h1, tag) + body + "<footer>" + footer
    assert "\u2014" not in page and "\u2013" not in page, fname
    assert "og:title" in page and "og:description" in page and "<h1>" in page
    open(os.path.join(ROOT, fname), "w").write(page)
    return fname
def card(href, t, s, hero=False):
    return '<a class="card%s" href="%s"><div class="t">%s</div><div class="s">%s</div></a>' % (" hero" if hero else "", href, esc(t), esc(s))
def detail(summary, text):
    return '<details class="wyg"><summary>%s</summary><div class="wygb"><p>%s</p></div></details>' % (esc(summary), esc(text))
PRICE = "Founding $12 per month locked, $99 per year, $199 lifetime, team $79 per month. We confirm your rate in writing before any payment."
LEGAL = card("legal.html", "CERTIFICATE, TERMS, AND DISCLAIMERS", "Our certificate is a certificate of completion only. It is not accredited, it is not a degree, and it carries no college credit or professional license. We make no income, job, savings, or results promise. Tool terms and pricing are controlled by each tool provider. Review AI output before sending it to customers or filing anything.")
ROADMAP = [
 ("ASSOCIATE FOUNDATION, 24 LESSONS, BUILT", "Our foundation track is built and listed lesson by lesson below. Prompting, tools, AI at work, content, and safety, each lesson proved by an artifact you make and save."),
 ("PROMPTING DEEP TRACK, BUILDING", "Advanced prompting systems, evaluation, and prompt libraries for a trade. Building next in demand order, not finished yet, and we label it that way until it is."),
 ("TOOLS AND AGENTS TRACK, BUILDING", "Choosing, testing, and running AI tools and agents with honest cost math and safety checks. Building after prompting, in demand order."),
 ("AUTOMATION TRACK, COMING", "Workflows that run themselves, with human checks where money, customers, or filings are touched. Coming, labeled honestly until lessons exist."),
 ("MEDIA TRACK, COMING", "Images, audio, and video made with AI, with disclosure and quality checks built in. Coming, in demand order."),
 ("AI FOR BUSINESS TRACK, COMING", "AI inside a real business: replies, quotes, content, follow up, and books, with owners keeping control of accounts and data. Coming."),
 ("BUILD AND TRAIN YOUR OWN AI MODEL, COMING", "Our deep track, the Under the Hood path: how models learn, how to fine tune and evaluate, and what it really costs. Coming last because it needs the foundation first."),
]
made = []
# Index
body = card(MSG, "ONE ACADEMY FOR ALL OF AI, BUILT TRACK BY TRACK.", "We are building our Academy to be the one place for AI, foundation first, then prompting, tools, agents, automation, media, business, and building your own model. The Associate foundation of 24 lessons is built and listed here on our website. Later tracks are labeled building or coming until their lessons exist. No hype, no fake coverage.", True)
body += '<div class="sec">Our roadmap, honest labels</div>'
for t, s in ROADMAP:
    body += card("academy.html", t, s)

TOOLS = [
 ("CHAT ASSISTANTS, USING EACH ONE, BUILDING", "One module per major chat assistant: setup, settings, core workflows, real tasks, templates, limits, and when we pick it over the others. Building, not finished yet."),
 ("RESEARCH TOOLS, USING EACH ONE, BUILDING", "Search and research assistants taught hands on: asking, checking sources, and verifying claims before we trust an answer. Building."),
 ("WRITING TOOLS, USING EACH ONE, COMING", "Drafting, editing, and document tools, with templates for email, posts, and business writing. Coming in demand order."),
 ("IMAGE TOOLS, USING EACH ONE, COMING", "Image generators taught by task: prompts, edits, consistency, disclosure, and honest limits. Coming."),
 ("VIDEO TOOLS, USING EACH ONE, COMING", "Video generation and editing tools, short form and long form workflows, captions, and quality checks. Coming."),
 ("AUDIO AND MUSIC TOOLS, USING EACH ONE, COMING", "Voice, narration, and music tools, rights and disclosure included. Coming."),
 ("CODE TOOLS, USING EACH ONE, COMING", "Coding assistants and app builders, from first prompt to a working page, with testing habits. Coming."),
 ("AUTOMATION AND AGENT TOOLS, USING EACH ONE, COMING", "Automation and agent tools with human checks where money, customers, or filings are touched. Coming."),
 ("BUSINESS OPS TOOLS, USING EACH ONE, COMING", "Tools for replies, quotes, scheduling, content, and books inside a real business. Coming."),
]
body += '<div class="sec">Using each tool, hands on, tool by tool</div>'
body += card("academy.html", "EVERY MAJOR TOOL, TAUGHT BY USING IT", "Our tool track gives each major AI tool its own module: what it is, setup, core workflows, real tasks, templates you keep, limits, cost notes we verify before we publish them, and when to use it versus the alternatives. Modules are labeled building or coming until they exist. We teach public tools. Our internal systems stay ours.")
for t_, s_ in TOOLS:
    body += card("academy.html", t_, s_)

body += '<div class="sec">Associate foundation: all 24 lessons</div>'
for L in lessons:
    free = " Free full preview on our site." if L["n"] == 1 else " Full lesson delivered to enrolled members."
    body += card("academy-lesson-%02d.html" % L["n"], "LESSON %d: %s" % (L["n"], L["title"].upper()),
                 "%s. You will make: %s.%s" % (L["outcome"], L["artifact"], free))
body += '<div class="sec">Enroll</div>'
body += card(MSG, "FOUNDING ENROLLMENT, $12 PER MONTH LOCKED", PRICE + " Message us your name, your work, and your plan. Certificate of completion only, not accredited.")
body += detail("Founding monthly, $12 per month locked, what you get", "Full Associate track access, all 24 lessons delivered to enrolled members, prompt templates you keep, and message support on business days while enrolled. How it works: message us, we confirm rate and start date in writing, then lessons open to you. Timeline: start the week enrollment confirms, learn at your own pace. Fit: anyone who wants AI skills for work. Excluded: tool subscription fees and any accredited credential.")
body += LEGAL
body += card("academy.html", "AI BLACK BELT ACADEMY HOME", "Pricing, plans, and how our Academy works, all on our website.")
made.append(make("academy-lessons.html",
  "AI Academy Lessons: 24 Associate Lessons and Roadmap | Irish + Nova",
  "Our AI Academy on our website: 24 Associate lessons listed in full, Lesson 1 free, roadmap to agents, automation, media, business and model building today.",
  "Academy Lessons and Roadmap",
  "Our one place for AI, built track by track. <b>Associate foundation: 24 lessons. Founding $12 per month locked.</b>", body))
# Lesson pages
for L in lessons:
    n = L["n"]
    b = card("academy-lessons.html", "LESSON %d OF 24, %s" % (n, L["module"].upper()),
             "%s Skill: %s." % (L["outcome"], L["skill"]), True)
    b += '<div class="sec">What you make</div>'
    b += card(MSG, "YOUR ARTIFACT: %s" % L["artifact"].upper(),
              "Every lesson in our Academy ends with work you do yourself and save. This lesson artifact is %s. Your artifacts build your final portfolio, alongside our 25 question final exam, 20 correct to pass." % L["artifact"])
    if n == 1:
        b += '<div class="sec">Lesson 1, free full preview</div>' + md_to_html(l1)
    else:
        b += '<div class="sec">Full lesson</div>'
        b += card(MSG, "FULL LESSON DELIVERED TO ENROLLED MEMBERS",
                  "We list every lesson here on our website so you can see exactly what you get before you join. The full lesson body, worked example, exercise, and quiz open to enrolled members, because a public page can be copied by anyone and we will not fake a paywall. " + PRICE)
    b += detail("What enrollment includes, in full", "All 24 Associate lessons in order, worked examples, do it now exercises, quizzes, prompt templates you keep, message support on business days while enrolled, and a certificate of completion when you finish the track and pass the final exam. How it works: message us, we confirm your founding rate and start date in writing before any payment, then lessons open to you. Timeline: start the week enrollment confirms. Excluded: tool subscription fees paid direct to each provider, and any accredited credential, degree, or license.")
    if n < 24:
        nx = lessons[n]
        b += card("academy-lesson-%02d.html" % (n + 1), "NEXT, LESSON %d: %s" % (n + 1, nx["title"].upper()), nx["outcome"])
    b += card("academy-lessons.html", "ALL 24 LESSONS AND OUR ROADMAP", "Back to our full Associate curriculum and the tracks we are building next.")
    b += LEGAL
    desc = ("Lesson %d of our AI Academy Associate track: %s. %s Founding $12 monthly locked, certificate of completion only, not accredited, join on our site." % (n, L["title"], L["outcome"]))
    if len(desc) > 160: desc = desc[:157].rsplit(" ", 1)[0] + "."
    while len(desc) < 150: desc = desc[:-1] + " Learn with us on our website today."
    if len(desc) > 160: desc = desc[:157].rsplit(" ", 1)[0] + "."
    made.append(make("academy-lesson-%02d.html" % n,
      "Lesson %d: %s | AI Academy, Irish + Nova" % (n, L["title"]), desc,
      "Lesson %d: %s" % (n, esc(L["title"])),
      "%s. <b>Associate foundation, founding $12 per month locked.</b>" % esc(L["module"]), b))
print("academy lesson pages:", len(made), made[0], made[-1])
