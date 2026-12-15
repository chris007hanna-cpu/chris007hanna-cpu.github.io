#!/usr/bin/env python3
"""Academy member reader on our website. Irish ruling 2026-12-13: gated
delivery on our site for Academy lessons 2 to 24. Owner Dev + Build.
Backend is Supabase. Lesson bodies live only in the Supabase lessons
table and are returned by row level security only to entitled members.
No lesson body is read by this generator and none is written into the
public repo or page source. No fake paywall: until the config below is
filled in, the page honestly says member sign in is being connected and
enrollment is via message.

CONFIG PLUG IN STEP (the only step left once Supabase keys are supplied):
set SUPABASE_URL and SUPABASE_ANON_KEY below to the project URL and the
public anon key, rerun this generator (or a full build-site.py run), and
push academy-member.html. The anon key is safe to publish because row
level security decides which rows return. Never put a service role key
in this file or in the page.
"""
import html, json, os, re
ROOT = os.path.dirname(os.path.abspath(__file__))
MSG = "https://m.me/Irish00007"

# ---- Supabase config: fill these two values in, then rerun this file ----
# SUPABASE_URL example shape: https://YOURPROJECTREF.supabase.co
# SUPABASE_ANON_KEY: the public anon key only, never the service role key.
SUPABASE_URL = "https://bsxkzkljkhlqnismhfub.supabase.co"
SUPABASE_ANON_KEY = "sb_publishable__T8wNzg_x0cXSnQ_Z4UbFg_I4L6QkVh"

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
    if 'property="og:url"' in h:
        h = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="https://chris007hanna-cpu.github.io/%s">' % fname, h, count=1)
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
LEGAL = card("legal.html", "CERTIFICATE, TERMS, AND DISCLAIMERS",
  "Our certificate is a certificate of completion only. It is not accredited, it is not a degree, and it carries no college credit or professional license. Our prep and training are not accredited prep or training, and official exams, cards, and licenses come only from their official issuers. We make no income, job, savings, pass, or results promise. Tool terms and pricing are controlled by each tool provider. Review AI output before sending it to customers or filing anything.")

STYLE = """<style>
.am-box{background:linear-gradient(165deg,#151a13,#0f120e);border:1px solid #2c352a;border-radius:14px;padding:17px 19px;margin:12px 0}
.am-box .t{font-family:'Oswald',sans-serif;font-size:1.16rem;font-weight:600;letter-spacing:.03em;color:#fff}
.am-box .s{color:#a3b5a4;font-size:.94rem;margin-top:4px;line-height:1.5}
.am-row{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.am-row input{flex:1 1 220px;min-width:0;background:#0b0e0a;color:#ece9e0;border:1px solid #37402f;border-radius:10px;padding:12px 14px;font-size:1rem;font-family:'Barlow',sans-serif}
.am-row input:disabled{opacity:.45}
.am-btn{background:#d4af37;color:#111;border:0;border-radius:10px;padding:12px 18px;font-family:'Oswald',sans-serif;font-size:.95rem;letter-spacing:.06em;cursor:pointer;text-transform:uppercase}
.am-btn:disabled{opacity:.45;cursor:not-allowed}
.am-btn.ghost{background:transparent;color:#ffd95e;border:1px solid #d4af37}
.am-status{color:#ffd95e;font-size:.95rem;margin-top:10px;line-height:1.5}
.am-lesson{display:block;width:100%;text-align:left;background:#10130f;color:#ece9e0;border:1px solid #2c352a;border-radius:12px;padding:13px 15px;margin:8px 0;cursor:pointer;font-family:'Barlow',sans-serif;font-size:1rem}
.am-lesson:hover{border-color:#d4af37}
.am-lesson.on{border-color:#d4af37;background:#171c12}
.am-reader{line-height:1.65;color:#ece9e0}
.am-reader h2,.am-reader h3,.am-reader h4{font-family:'Oswald',sans-serif;color:#fff;margin:18px 0 8px;letter-spacing:.03em}
.am-reader p{margin:10px 0}
.am-reader ul,.am-reader ol{margin:10px 0 10px 22px}
.am-reader li{margin:5px 0}
.am-reader code{background:#0b0e0a;border:1px solid #2c352a;border-radius:6px;padding:1px 6px;font-size:.92em}
.am-reader pre{background:#0b0e0a;border:1px solid #2c352a;border-radius:10px;padding:14px;overflow-x:auto;white-space:pre-wrap;margin:12px 0}
.am-reader pre code{border:0;padding:0;background:transparent}
.am-reader blockquote{border-left:3px solid #d4af37;margin:12px 0;padding:4px 0 4px 14px;color:#c9d4c6}
.am-reader table{border-collapse:collapse;margin:12px 0;width:100%}
.am-reader th,.am-reader td{border:1px solid #2c352a;padding:8px 10px;text-align:left;font-size:.94rem}
.am-reader a{color:#ffd95e}
.am-hidden{display:none}
</style>"""

APP = """
<div class="sec">Member sign in</div>
<div class="am-box" id="am-signin-box">
<div class="t">SIGN IN WITH YOUR EMAIL</div>
<div class="s">Enrolled members sign in here with a magic link sent to your email. No password to remember. Your full lessons open only to accounts with an active enrollment or a redeemed grant code. Lesson 1 stays free for everyone on our site.</div>
<div class="am-row">
<input id="am-email" type="email" autocomplete="email" placeholder="you@example.com" aria-label="Email address" disabled>
<button class="am-btn" id="am-send-link" type="button" disabled>Email me a sign in link</button>
</div>
<div class="am-status" id="am-auth-status" role="status">Member sign in is being connected. Enrollment is via message for now: tap the enrollment card below, tell us your name, your work, and your plan, and we confirm your founding rate in writing before any payment.</div>
<div class="am-row am-hidden" id="am-session-row">
<button class="am-btn ghost" id="am-sign-out" type="button">Sign out</button>
</div>
</div>
<div class="sec">Grant code</div>
<div class="am-box">
<div class="t">REDEEM A GRANT CODE</div>
<div class="s">If we sent you a grant code, sign in first, then enter it here exactly as sent. The code opens the lessons tied to it on your account.</div>
<div class="am-row">
<input id="am-grant-code" type="text" autocomplete="off" placeholder="Grant code" aria-label="Grant code" disabled>
<button class="am-btn" id="am-redeem" type="button" disabled>Redeem code</button>
</div>
<div class="am-status" id="am-grant-status" role="status"></div>
</div>
<div class="sec">Your lessons</div>
<div class="am-box">
<div class="t">LESSON READER</div>
<div class="s" id="am-reader-note">Sign in to load the lessons open to your account. Lessons are delivered from our member system after sign in. They are not published on this public page, and this page holds no copy of them.</div>
<div id="am-lesson-list"></div>
<div class="am-reader" id="am-lesson-body"></div>
</div>
"""

SCRIPT = """
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<script>
(function () {
  "use strict";
  // ---- Academy member config. PLUG IN STEP: fill in the project URL and
  // the public anon key in academy_member_build.py, then rerun it. The
  // anon key is safe to publish: row level security in Supabase decides
  // which lesson rows return, and only entitled members get bodies back.
  // Never put a service role key here.
  var SUPABASE_URL = __SUPABASE_URL__;
  var SUPABASE_ANON_KEY = __SUPABASE_ANON_KEY__;
  var MSG_URL = "https://m.me/Irish00007";

  var emailInput = document.getElementById("am-email");
  var sendBtn = document.getElementById("am-send-link");
  var authStatus = document.getElementById("am-auth-status");
  var sessionRow = document.getElementById("am-session-row");
  var signOutBtn = document.getElementById("am-sign-out");
  var grantInput = document.getElementById("am-grant-code");
  var redeemBtn = document.getElementById("am-redeem");
  var grantStatus = document.getElementById("am-grant-status");
  var readerNote = document.getElementById("am-reader-note");
  var lessonList = document.getElementById("am-lesson-list");
  var lessonBody = document.getElementById("am-lesson-body");

  function setStatus(el, text) { el.textContent = text; }

  // Safe minimal markdown: every character from the database is escaped
  // first, then only our own tags are added back. Raw HTML in a lesson
  // body renders as plain text, never as markup.
  function escHtml(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  }
  function inlineMd(escaped) {
    var out = escaped.replace(/`([^`]+)`/g, "<code>$1</code>");
    out = out.replace(/\\*\\*([^*]+)\\*\\*/g, "<b>$1</b>");
    out = out.replace(/\\*([^*]+)\\*/g, "<i>$1</i>");
    out = out.replace(/\\[([^\\]]+)\\]\\((https?:\\/\\/[^\\s)]+|mailto:[^\\s)]+)\\)/g,
      function (m, label, url) {
        if (url.indexOf("&quot;") !== -1 || url.indexOf("&#39;") !== -1) return label;
        return '<a href="' + url + '" rel="noopener noreferrer">' + label + "</a>";
      });
    return out;
  }
  function renderMarkdown(md) {
    var lines = String(md == null ? "" : md).split(/\\r?\\n/);
    var html = [], para = [], listTag = null, inCode = false, codeBuf = [];
    function flushPara() {
      if (para.length) { html.push("<p>" + inlineMd(escHtml(para.join(" "))) + "</p>"); para = []; }
    }
    function closeList() {
      if (listTag) { html.push("</" + listTag + ">"); listTag = null; }
    }
    function cells(line) {
      return line.replace(/^\\s*\\|/, "").replace(/\\|\\s*$/, "").split("|").map(function (c) { return c.trim(); });
    }
    for (var i = 0; i < lines.length; i++) {
      var line = lines[i], trimmed = line.trim();
      if (/^```/.test(trimmed)) {
        if (inCode) {
          html.push("<pre><code>" + escHtml(codeBuf.join("\\n")) + "</code></pre>");
          codeBuf = []; inCode = false;
        } else { flushPara(); closeList(); inCode = true; }
        continue;
      }
      if (inCode) { codeBuf.push(line); continue; }
      if (!trimmed) { flushPara(); closeList(); continue; }
      var h = trimmed.match(/^(#{1,4})\\s+(.*)$/);
      if (h) {
        flushPara(); closeList();
        var level = Math.min(h[1].length + 1, 4);
        html.push("<h" + level + ">" + inlineMd(escHtml(h[2])) + "</h" + level + ">");
        continue;
      }
      if (/^(-{3,}|\\*{3,})$/.test(trimmed)) { flushPara(); closeList(); html.push("<hr>"); continue; }
      if (trimmed.charAt(0) === "|" && i + 1 < lines.length &&
          /^\\s*\\|[\\s:|-]+\\|?\\s*$/.test(lines[i + 1])) {
        flushPara(); closeList();
        var headCells = cells(trimmed), rows = [];
        i += 2;
        while (i < lines.length && lines[i].trim().charAt(0) === "|") { rows.push(cells(lines[i].trim())); i++; }
        i--;
        var table = "<table><thead><tr>" + headCells.map(function (c) {
          return "<th>" + inlineMd(escHtml(c)) + "</th>"; }).join("") + "</tr></thead><tbody>";
        rows.forEach(function (r) {
          table += "<tr>" + r.map(function (c) {
            return "<td>" + inlineMd(escHtml(c)) + "</td>"; }).join("") + "</tr>";
        });
        html.push(table + "</tbody></table>");
        continue;
      }
      var ul = trimmed.match(/^[-*+]\\s+(.*)$/);
      var ol = trimmed.match(/^\\d+[.)]\\s+(.*)$/);
      if (ul || ol) {
        flushPara();
        var want = ul ? "ul" : "ol";
        if (listTag !== want) { closeList(); html.push("<" + want + ">"); listTag = want; }
        html.push("<li>" + inlineMd(escHtml((ul || ol)[1])) + "</li>");
        continue;
      }
      closeList();
      if (trimmed.charAt(0) === ">") {
        flushPara();
        html.push("<blockquote>" + inlineMd(escHtml(trimmed.replace(/^>\\s?/, ""))) + "</blockquote>");
        continue;
      }
      para.push(trimmed);
    }
    if (inCode) html.push("<pre><code>" + escHtml(codeBuf.join("\\n")) + "</code></pre>");
    flushPara(); closeList();
    return html.join("\\n");
  }

  function pick(row, names) {
    for (var i = 0; i < names.length; i++) {
      if (row[names[i]] !== undefined && row[names[i]] !== null && row[names[i]] !== "") return row[names[i]];
    }
    return null;
  }
  function lessonNumber(row, idx) {
    var n = pick(row, ["n", "lesson_number", "number", "lesson_no", "sort_order", "position"]);
    n = parseInt(n, 10);
    return isNaN(n) ? idx + 1 : n;
  }

  var configured = Boolean(SUPABASE_URL && SUPABASE_ANON_KEY);
  if (!configured) {
    // Honest unconfigured state. The page already says this in plain
    // HTML, so it holds even with scripts off. Nothing here pretends
    // sign in works before the backend keys are plugged in.
    return;
  }
  if (!window.supabase || !window.supabase.createClient) {
    setStatus(authStatus, "Member sign in could not load right now. Enrollment and access help are via message: " + MSG_URL);
    return;
  }

  var client = window.supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);
  var currentUser = null;
  emailInput.disabled = false;
  sendBtn.disabled = false;
  setStatus(authStatus, "Enter the email on your enrollment and we will send you a sign in link.");

  function renderLessons(rows) {
    lessonList.innerHTML = "";
    lessonBody.innerHTML = "";
    if (!rows.length) {
      setStatus(readerNote, "No lessons are open to this account yet. If you enrolled or were sent a grant code, redeem the code above, or message us and we will check your access: " + MSG_URL);
      return;
    }
    setStatus(readerNote, rows.length + (rows.length === 1 ? " lesson is" : " lessons are") + " open to your account. Pick one to read it here.");
    rows.forEach(function (row, idx) {
      var n = lessonNumber(row, idx);
      var title = pick(row, ["title", "name", "heading"]) || ("Lesson " + n);
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "am-lesson";
      btn.textContent = "Lesson " + n + ": " + title;
      btn.addEventListener("click", function () {
        var all = lessonList.querySelectorAll(".am-lesson");
        for (var j = 0; j < all.length; j++) all[j].classList.remove("on");
        btn.classList.add("on");
        var body = pick(row, ["body_md", "body_markdown", "markdown", "body", "content", "lesson_body", "text"]) || "";
        var moduleName = pick(row, ["module", "track", "section"]);
        var headHtml = "<h2>" + escHtml("Lesson " + n + ": " + title) + "</h2>";
        if (moduleName) headHtml += "<p><b>" + escHtml(moduleName) + "</b></p>";
        lessonBody.innerHTML = headHtml + renderMarkdown(body);
        lessonBody.scrollIntoView({ behavior: "smooth", block: "start" });
      });
      lessonList.appendChild(btn);
    });
  }

  function loadLessons() {
    if (!currentUser) return;
    setStatus(readerNote, "Loading your lessons.");
    // Row level security returns only the rows this member is entitled
    // to. This page never decides entitlement and holds no lesson copy.
    client.from("lessons").select("*").then(function (res) {
      if (res.error) {
        setStatus(readerNote, "Your lessons could not load right now. Try again in a minute, or message us for access help: " + MSG_URL);
        return;
      }
      var rows = (res.data || []).slice().sort(function (a, b) {
        return lessonNumber(a, 0) - lessonNumber(b, 0);
      });
      renderLessons(rows);
    });
  }

  function applySession(session) {
    currentUser = session && session.user ? session.user : null;
    if (currentUser) {
      emailInput.disabled = true;
      sendBtn.disabled = true;
      grantInput.disabled = false;
      redeemBtn.disabled = false;
      sessionRow.classList.remove("am-hidden");
      setStatus(authStatus, "Signed in as " + (currentUser.email || "your account") + ". Your open lessons are below.");
      loadLessons();
    } else {
      emailInput.disabled = false;
      sendBtn.disabled = false;
      grantInput.disabled = true;
      redeemBtn.disabled = true;
      sessionRow.classList.add("am-hidden");
      lessonList.innerHTML = "";
      lessonBody.innerHTML = "";
      setStatus(authStatus, "Enter the email on your enrollment and we will send you a sign in link.");
      setStatus(readerNote, "Sign in to load the lessons open to your account.");
    }
  }

  sendBtn.addEventListener("click", function () {
    var email = emailInput.value.trim();
    if (!email || email.indexOf("@") === -1) {
      setStatus(authStatus, "Enter a valid email address first.");
      return;
    }
    sendBtn.disabled = true;
    setStatus(authStatus, "Sending your sign in link.");
    client.auth.signInWithOtp({
      email: email,
      options: { emailRedirectTo: window.location.origin + window.location.pathname }
    }).then(function (res) {
      sendBtn.disabled = false;
      if (res.error) {
        setStatus(authStatus, "That link could not be sent. Check the email address, try again, or message us: " + MSG_URL);
      } else {
        setStatus(authStatus, "Check your email. Tap the sign in link we sent and you will land back here signed in.");
      }
    });
  });

  signOutBtn.addEventListener("click", function () {
    client.auth.signOut().then(function () { applySession(null); });
  });

  redeemBtn.addEventListener("click", function () {
    var code = grantInput.value.trim();
    if (!code) { setStatus(grantStatus, "Enter your grant code first."); return; }
    if (!currentUser) { setStatus(grantStatus, "Sign in first, then redeem your code."); return; }
    redeemBtn.disabled = true;
    setStatus(grantStatus, "Redeeming your code.");
    // The schema lane owns the exact argument name. A signature mismatch
    // means the function never ran, so trying the next name is safe. A
    // real result, good or bad, stops the chain at once.
    var argNames = ["p_code", "code", "grant_code"];
    function attempt(i) {
      var args = {};
      args[argNames[i]] = code;
      client.rpc("redeem_grant_code", args).then(function (res) {
        var msg = res.error ? String(res.error.message || "") : "";
        var signatureMiss = res.error && (res.error.code === "PGRST202" ||
          /could not find the function|function .* does not exist/i.test(msg));
        if (signatureMiss && i + 1 < argNames.length) { attempt(i + 1); return; }
        redeemBtn.disabled = false;
        if (res.error) {
          setStatus(grantStatus, "That code did not redeem. Check it exactly as sent, or message us and we will sort your access: " + MSG_URL);
        } else {
          grantInput.value = "";
          setStatus(grantStatus, "Code redeemed. Your lessons are reloading below.");
          loadLessons();
        }
      });
    }
    attempt(0);
  });

  client.auth.getSession().then(function (res) {
    applySession(res.data ? res.data.session : null);
  });
  client.auth.onAuthStateChange(function (_event, session) { applySession(session); });
})();
</script>
"""
SCRIPT = SCRIPT.replace("__SUPABASE_URL__", json.dumps(SUPABASE_URL))
SCRIPT = SCRIPT.replace("__SUPABASE_ANON_KEY__", json.dumps(SUPABASE_ANON_KEY))

body = STYLE
body += card(MSG, "YOUR FULL LESSONS, OPEN TO ENROLLED MEMBERS.",
  "This is the member door for our Academy. Enrolled members sign in with an email magic link and read the full Associate lessons here on our website. Lesson 1 is free in full for everyone. Lessons 2 to 24 open to enrolled members only, delivered after sign in, never published on a public page anyone can copy. " + PRICE, True)
body += APP
body += '<div class="sec">Enroll or renew</div>'
body += card(MSG, "FOUNDING ENROLLMENT, $12 PER MONTH LOCKED",
  PRICE + " Message us your name, your work, and your plan: founding monthly, yearly, lifetime, or team. We confirm your rate and start date in writing before any payment, then your member access opens here. Certificate of completion only, not accredited.")
body += detail("Founding monthly, $12 per month locked, what you get",
  "Full Associate track access in this member reader, all 24 lessons, prompt templates you keep, and message support on business days while enrolled. How it works: message us, we confirm rate and start date in writing, then lessons open to your signed in account. Timeline: start the week enrollment confirms, learn at your own pace. Fit: anyone who wants AI skills for work. Excluded: tool subscription fees paid direct to each provider, and any accredited credential.")
body += detail("Founding yearly $99, lifetime $199, team $79 per month, what you get",
  "Yearly is everything in founding monthly billed once a year at $99 locked while your membership stays active. Lifetime is one payment of $199 for lifetime Academy access with no monthly bill. Team is founding $79 per month for your crew on the same Associate track, seats confirmed in writing at enrollment. How it works for each: message us, we confirm rate, seats where relevant, and start date in writing before any payment, then member access opens here. Excluded: tool subscription fees and any accredited credential. Certificates are certificates of completion only.")
body += card(MSG, "REFUNDS, BILLING, AND ACCESS HELP",
  "For refunds, billing questions, sign in trouble, or access help, message us on Messenger and we will confirm the outcome in writing. Your founding rate is agreed in writing before any payment, so there are no surprise charges to unwind.")
body += LEGAL
body += card("academy-lessons.html", "ALL 24 LESSONS AND OUR ROADMAP",
  "See every Associate lesson listed in full before you join, Lesson 1 free, plus the tracks we are building next.")
body += card("academy.html", "AI BLACK BELT ACADEMY HOME",
  "Pricing, plans, and how our Academy works, all on our website.")
body += SCRIPT

page = make("academy-member.html",
  "Academy Member Sign In and Lesson Reader | Irish + Nova",
  "Irish + Nova Academy member sign in and lesson reader. Enrolled members open the full 24 Associate lessons here. Founding $12 monthly locked, join today.",
  "Academy Member Sign In",
  "Your full lessons, open to enrolled members. <b>Founding $12 per month locked.</b>", body)
built = open(os.path.join(ROOT, page)).read()
for needle in ("$12", "$99", "$199", "$79", MSG, "certificate of completion only",
               "not accredited", "no income", "signInWithOtp", "redeem_grant_code",
               'from("lessons")', "signOut", "SUPABASE_URL", "SUPABASE_ANON_KEY",
               "Member sign in is being connected", "Enrollment is via message"):
    assert needle in built, needle
print("academy member page built", page, len(built),
      "supabase configured" if (SUPABASE_URL and SUPABASE_ANON_KEY) else "supabase config empty, honest connecting state")

# Link member sign in from academy, lessons index, and lessons 2 to 24.
# Idempotent, same pattern as academy_tracks_build.py.
LINK = '<div class="sec">Member sign in</div>' + card(
  "academy-member.html", "ACADEMY MEMBER SIGN IN AND LESSON READER",
  "Enrolled members sign in here with an email magic link and read the full lessons on our website. Have a grant code? Redeem it on the member page after sign in. Not enrolled yet? Founding $12 per month locked, $99 per year, $199 lifetime, team $79 per month, enrollment via message.")
targets = ["academy.html", "academy-lessons.html"] + [
  "academy-lesson-%02d.html" % n for n in range(2, 25)]
for fname in targets:
    p = os.path.join(ROOT, fname)
    s = open(p).read()
    if "academy-member.html" not in s:
        assert "<footer>" in s, fname
        s = s.replace("<footer>", LINK + "<footer>", 1)
        assert "\u2014" not in s and "\u2013" not in s, fname
        open(p, "w").write(s)
        print("linked", fname)
    else:
        print("already linked", fname)

# Sitemap: a full build-site.py run rebuilds it by glob after this hook,
# so the member page lands there on its own. Insert it now as well so a
# standalone run of this generator keeps the live sitemap complete.
sm_path = os.path.join(ROOT, "sitemap.xml")
if os.path.exists(sm_path):
    sm = open(sm_path).read()
    url = "https://chris007hanna-cpu.github.io/academy-member.html"
    if url not in sm:
        assert "</urlset>" in sm
        sm = sm.replace("</urlset>", "<url><loc>%s</loc></url>\n</urlset>" % url, 1)
        open(sm_path, "w").write(sm)
        print("sitemap.xml + academy-member.html")
    else:
        print("sitemap.xml already lists academy-member.html")
print("academy member build done")
