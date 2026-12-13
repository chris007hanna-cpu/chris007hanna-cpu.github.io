#!/usr/bin/env python3
"""Academy expansion tracks. Irish ruling 2026-12-13 12:41 CST, N1413.
AI exhaust first, then ServSafe, bartending, OSHA, then CBT Nuggets
breadth. PMP, ITIL, ITSM, Nova picks. Prep only, never accredited,
never a license issuer, no exam dumps. OSHA outreach cards are 10 and
30 hour, issued only by authorized trainers, not a certification.
No OSHA 60 exists in that program and we do not invent one."""
import html, os, re
ROOT = os.path.dirname(os.path.abspath(__file__))
MSG = "https://m.me/Irish00007"
def esc(s): return html.escape(s, quote=True)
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
PRICE = "Academy founding pricing stays $12 per month locked, $99 per year, $199 lifetime, team $79 per month. We confirm your rate in writing before any payment. Track specific pricing, if any ever differs, gets stated in writing before enrollment, never after."
LEGAL = card("legal.html", "PREP ONLY, TERMS, AND DISCLAIMERS", "We prep people to pass. We do not issue licenses, certifications, cards, or degrees, and our certificate is a certificate of completion only, not accredited, no college credit. Official exams, cards, and licenses come only from their official issuers. Requirements vary by state and employer. We make no income, job, pass, or results promise. Exam names belong to their owners and we use them only to say what our prep covers. No exam dumps, ever.")
# title, status, who, covers, timeline, fit, exclusions
TRACKS = [
 ("AI, ASSOCIATE AND USING EACH TOOL", "BUILT AND BUILDING",
  "Anyone who wants AI skills for work, starting from zero.",
  "Our 24 lesson Associate foundation is built and listed on our site, Lesson 1 free in full. Prompting, tools and agents, automation, media, business, and building your own model follow, plus a hands on module for each major tool by category.",
  "Start the week enrollment confirms, learn at your own pace.",
  "Our first track and our front door. We exhaust AI before the later tracks open.",
  "Tool subscription fees paid direct to each provider, and any accredited credential."),
 ("SERVSAFE AND FOOD HANDLER PREP", "COMING, FAST HIRE WAVE",
  "Kitchen, restaurant, and food service workers and managers who need food safety prep fast.",
  "Food safety principles, hygiene, time and temperature control, contamination prevention, cleaning and sanitizing, and practice questions in the style of the real exam, built from public study outlines.",
  "Short prep sprint once the track opens, sized to study in days, not months.",
  "One of the fastest hire credentials in food service, which is why it leads our second wave.",
  "The official exam, proctoring, and certification fees, paid to the official issuer. Food handler and manager requirements vary by state and city, and we tell you to check yours before you test."),
 ("BARTENDING PREP", "COMING, FAST HIRE WAVE",
  "Aspiring bartenders, servers moving behind the bar, and owners training staff.",
  "Bar setup, pours and measures, classic builds, speed and accuracy drills, guest service, cash handling basics, and responsible alcohol service principles.",
  "Short practical prep once the track opens, with drills you practice at home or on shift.",
  "Pairs with ServSafe for a full hospitality hire package.",
  "Any state or local alcohol server permit, age requirements, and employer rules. Alcohol laws vary by state and we never teach anyone to break them. No license is issued by us."),
 ("OSHA 10 AND OSHA 30 PREP", "COMING, FAST HIRE WAVE",
  "Construction and general industry workers, leads, and supervisors who need hazard awareness prep.",
  "Hazard recognition, avoidance, and prevention across the topic areas the OSHA Outreach program covers, in plain language, with practice checks. OSHA outreach cards are 10 hour and 30 hour. There is no OSHA 60 card in that program and we will not invent one.",
  "Prep sized to the 10 or 30 hour path once the track opens.",
  "A card many job sites ask for by name, which is why it sits in our fast hire wave.",
  "The official card itself. Only OSHA authorized outreach trainers and authorized online providers can issue 10 and 30 hour completion cards, and OSHA states a card is not a certification or license. Our prep gets you ready, the authorized trainer issues the card."),
 ("PMP PREP", "COMING, PRO WAVE",
  "Project managers and team leads preparing for the PMP exam who already meet or are working toward its experience requirements.",
  "Project management domains, process and agile approaches, practice questions, and exam strategy, built from the public exam outline.",
  "Structured study plan once the track opens, paced to your exam date.",
  "The flagship project credential, leading our professional wave.",
  "Exam application, eligibility audit, exam fees, and the credential itself, all through PMI. Eligibility rules are theirs and we state them plainly before you enroll."),
 ("ITIL AND ITSM PREP", "COMING, PRO WAVE",
  "IT support, service desk, and operations staff who want service management language and practice.",
  "ITIL concepts, service value system, practices, and ITSM workflows, with practice questions and workplace examples.",
  "Structured study plan once the track opens.",
  "The language of IT service work, paired with our tech cert tracks.",
  "Official exams and certificates through their exam bodies and fees. We prep, they certify."),
 ("COMPTIA PREP, A PLUS, NETWORK PLUS, SECURITY PLUS", "COMING, TECH WAVE",
  "People breaking into IT support, networking, and security roles.",
  "Hardware, operating systems, networking, and security fundamentals with hands on labs in plain language and practice questions.",
  "Track by track in demand order once the wave opens.",
  "The classic IT entry ladder, our CBT Nuggets style breadth in tech.",
  "Official exams and fees through CompTIA. No exam dumps, ever."),
 ("CISCO, MICROSOFT, AND APPLE PREP", "COMING, TECH WAVE",
  "Network, systems, and support staff aiming at vendor certifications.",
  "Networking, Windows and cloud administration, and Apple device support concepts, taught by task with practice checks.",
  "In demand order once the wave opens.",
  "Vendor skills employers list by name.",
  "Official exams, labs, and fees through each vendor."),
 ("CONSTRUCTION AND TRADES PREP", "COMING",
  "Trades workers and leads who want safety, math, plan reading, and license exam prep.",
  "Construction safety, trade math, blueprint basics, and written exam prep for fast hire licenses, state by state where rules differ.",
  "In demand order once the wave opens.",
  "Pairs with OSHA prep for a full job site package.",
  "State licenses, apprenticeships, and hands on requirements, which no online prep replaces."),
 ("FAST HIRE LICENSE PREP", "COMING",
  "People who need a hireable credential fast: CDL written, real estate, insurance, notary, forklift and warehouse safety.",
  "Written exam prep, key terms, practice questions, and the exact official next steps for each license, state by state.",
  "Short sprints, one license at a time, in demand order.",
  "Speed to a paycheck is the whole point of this wave.",
  "State exams, background checks, fees, and the licenses themselves. Rules vary by state and we say so on every track."),
 ("HEALTH PREP", "COMING",
  "People aiming at CNA, phlebotomy, medical billing, CPR and first aid pathways.",
  "Terminology, anatomy basics, billing concepts, and exam prep in plain language.",
  "In demand order once the wave opens.",
  "Health care hires constantly, and prep is the first step.",
  "Clinical hours, state registries, hands on skills checks, and official certifications. CPR and first aid cards require their official hands on routes."),
 ("FINANCE PREP", "COMING",
  "People who want personal finance, investing literacy, and securities exam prep basics.",
  "Personal finance, stock, options, and futures basics, crypto literacy with risk stated plainly, and Series exam prep concepts.",
  "In demand order once the wave opens.",
  "Money literacy first, speculation never sold as a plan.",
  "Licenses through their regulators, sponsorship requirements, and any financial advice. We teach concepts, we do not advise your money."),
 ("TEST PREP WING", "COMING",
  "Students facing SAT, ACT, GRE, GMAT, LSAT, MCAT, NCLEX, USMLE, bar, and paralegal exams.",
  "Study systems, subject refreshers, and practice questions built from public outlines, one exam at a time in demand order.",
  "Long horizon wave, opened after the hire and cert tracks.",
  "The full breadth promise: nothing left out, built in demand order.",
  "Official exams, applications, and fees. No leaked questions, ever."),
]
body = card(MSG, "ONE ACADEMY, EVERY TRACK, BUILT IN DEMAND ORDER.", "We start with AI and exhaust it: our 24 lesson Associate foundation, prompting, tools and agents, automation, media, business, building your own model, and a hands on module for using each major tool. Then our fast hire wave: ServSafe, bartending, and OSHA prep. Then our professional wave: PMP, ITIL, and ITSM. Then the full breadth: CompTIA, Cisco, Microsoft, Apple, construction, fast hire licenses, health, finance, and test prep. Every track is labeled built, building, or coming, honestly, until its lessons exist. We prep people to pass. Official issuers issue the cards, certs, and licenses.", True)
body += '<div class="sec">Our track order, honest labels</div>'
for title, status, who, covers, timeline, fit, excl in TRACKS:
    body += card("academy-lessons.html" if title.startswith("AI,") else MSG,
                 "%s, %s" % (title, status), "%s %s" % (who, covers))
    body += detail("%s, full breakdown" % title.title(),
        "Who it is for: %s What our prep covers: %s Timeline: %s Fit: %s Excluded: %s %s" % (who, covers, timeline, fit, excl, PRICE))
body += '<div class="sec">Enroll</div>'
body += card(MSG, "FOUNDING ENROLLMENT, $12 PER MONTH LOCKED", PRICE + " Message us your name, your work, and the track you want first. Certificate of completion only, not accredited.")
body += LEGAL
body += card("academy.html", "ACADEMY HOME", "Pricing, plans, and how our Academy works, all on our website.")
body += card("academy-lessons.html", "ALL 24 AI ASSOCIATE LESSONS", "Our built AI foundation, listed lesson by lesson, Lesson 1 free in full.")
make("academy-tracks.html",
  "Academy Tracks: AI, ServSafe, OSHA, PMP, ITIL Prep | Irish + Nova",
  "Our Academy tracks on our website: AI first, then ServSafe, bartending and OSHA prep, PMP, ITIL, ITSM, CompTIA and more. Prep only, honest labels, join today.",
  "Academy Tracks and Roadmap",
  "AI first, then fast hire prep, then the full breadth. <b>Prep only. Founding $12 per month locked.</b>", body)
# Link cards into academy.html and academy-lessons.html, idempotent
LINK = '<div class="sec">Every Academy track</div>' + card("academy-tracks.html", "ALL ACADEMY TRACKS, AI TO OSHA TO PMP", "Our full roadmap on our website: AI exhaust first, then ServSafe, bartending, and OSHA prep, then PMP, ITIL, and ITSM, then CompTIA, Cisco, Microsoft, Apple, construction, health, finance, and test prep. Honest built, building, and coming labels. Prep only, official issuers issue cards, certs, and licenses.")
for fname in ("academy.html", "academy-lessons.html"):
    p = os.path.join(ROOT, fname)
    s = open(p).read()
    if "academy-tracks.html" not in s:
        assert "<footer>" in s, fname
        s = s.replace("<footer>", LINK + "<footer>", 1)
        assert "\u2014" not in s and "\u2013" not in s, fname
        open(p, "w").write(s)
        print("linked", fname)
    else:
        print("already linked", fname)
print("academy tracks page built")
