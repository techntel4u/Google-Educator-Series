import html, re, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import *

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BY_SLUG = {w["slug"]: w for w in WORKSHOPS}
e = html.escape

NAV = [("index.html", "Home", "home"), ("index.html#badges", "My badges", "badges"),
       ("workshops.html", "Workshops", "workshops"), ("prompt-builder.html", "Build your own tool", "builder")]


def shell(title, body, current, depth=0, desc=""):
    p = "../" * depth
    links = "".join(
        f'<li><a href="{p}{href}"{" aria-current=\"page\"" if key == current else ""}>{label}</a></li>'
        for href, label, key in NAV)
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)} | Google AI Educator Series</title>
<meta name="description" content="{e(desc or 'Follow-along activities, badges and links for Google AI Educator Series workshops, delivered by Happy2Host Education.')}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}css/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="nav">
  <div class="container nav-inner">
    <a class="brand" href="{p}index.html"><span class="brand-dots" aria-hidden="true"><span></span><span></span><span></span><span></span></span>AI Educator Series</a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav-links">Menu</button>
    <ul class="nav-links" id="nav-links">{links}</ul>
  </div>
</header>
<main id="main">
{body}
</main>
<footer>
  <div class="container">
    <span>&copy; 2026 Happy2Host Education. Delivered as part of the Google AI Educator Series.</span>
    <span><a href="mailto:hello@happy2host.education">hello@happy2host.education</a></span>
  </div>
</footer>
<script src="{p}js/main.js"></script>
</body>
</html>
"""


def emblem(w, size=""):
    return (f'<div class="badge-emblem {size} c-{w["colour"]}" data-badge-id="{w["ges"]}" aria-hidden="true">'
            f'{ICONS[w["icon"]]}<span class="claimed-tick">&#10003;</span></div>')


def blanks(text):
    t = e(text)
    return re.sub(r"\[([^\]]+)\]", r'<span class="blank">[\1]</span>', t)


def subject_examples(items, label="Your subject", choose="Choose your subject"):
    placeholder = f'<option value="">{choose}</option>' if choose else ""
    options = "".join(f'<option value="subject-{n}">{e(it[0])}</option>' for n, it in enumerate(items, 1))
    panels = "".join(f"""
          <div class="subject s-{colour}" id="subject-{n}">
            <div class="subject-head"><span class="subject-tag">{e(subject)}</span><strong>{e(tool)}</strong></div>
            <p>{e(summary)}</p>
            <div class="prompt">
              <div class="prompt-label"><span>Prompt</span><button class="copy-btn" data-copy="s{n}" aria-label="Copy the {e(subject)} prompt">Copy</button></div>
              <p class="prompt-text" id="s{n}">{re.sub(r"[{]([^}]+)[}]", r'<span class="blank">\1</span>', e(text))}</p>
            </div>
          </div>""" for n, (subject, colour, tool, summary, text) in enumerate(items, 1))
    return f"""
        <div class="subject-picker" data-subject-picker>
          <div class="field"><label for="subject-select">{label}</label>
          <select id="subject-select" autocomplete="off">{placeholder}{options}</select></div>
          <div class="subject-panels" aria-live="polite">{panels}
          </div>
        </div>"""


# ---------- Home ----------
def home():
    wall = "".join(f"""
    <a class="badge-tile c-{w['colour']}" href="workshops/{w['slug']}.html#badge" data-badge-id="{w['ges']}">
      {emblem(w, 'sm')}
      <div><h3>{e(w['title'])}</h3><div class="meta">{w['category']} badge &middot; goo.gle/{w['ges']}</div></div>
    </a>""" for w in WORKSHOPS)
    body = f"""
<section class="hero">
  <div class="container">
    <span class="eyebrow">Google AI Educator Series</span>
    <h1>Learn it, build it, then earn the badge.</h1>
    <p class="lead">Every workshop is practical. You watch a short demo, build something you can use in your own teaching, then take a short quiz to earn an official Google badge.</p>
    <div class="hero-actions">
      <a class="btn btn-light" href="workshops.html">Choose a workshop</a>
      <a class="btn btn-ghost" href="#badges">See the badges</a>
    </div>
  </div>
</section>

<section class="block">
  <div class="container">
    <div class="section-head">
      <h2>How you earn a badge</h2>
      <p>Each badge takes one workshop. You can collect them in any order.</p>
    </div>
    <div class="grid grid-3 steps">
      <div class="card step-card c-blue"><h3>Watch</h3><p>A short demonstration shows one way Gemini can help with a real teaching job.</p></div>
      <div class="card step-card c-red"><h3>Build</h3><p>Follow the activities on the workshop page and make something for your own classes.</p></div>
      <div class="card step-card c-green"><h3>Quiz and claim</h3><p>Take the short quiz at the end. Pass it and the badge is yours to download and share on LinkedIn.</p></div>
    </div>
  </div>
</section>

<section class="block tight" id="badges">
  <div class="container">
    <div class="section-head">
      <h2>Your badges</h2>
      <p>Six badges, one for each workshop. Tick each one off on its workshop page when you've claimed it and watch your collection grow.</p>
    </div>
    <div class="card progress-card" style="margin-bottom:24px">
      <div><div class="progress-count" id="badge-count">0 of 6</div><div style="color:var(--text-3);font-size:14px">badges claimed</div></div>
      <div class="progress-bar" role="presentation"><span id="badge-bar"></span></div>
    </div>
    <div class="badge-wall">{wall}
    </div>
    <p style="color:var(--text-3);font-size:14px;margin-top:16px">Your ticks are saved in this browser only. Your official badges live in your Google account.</p>
  </div>
</section>

<section class="block">
  <div class="container">
    <div class="grid grid-2">
      <div class="card"><h3>Why the badges matter</h3><p>Each badge shows you've learned a specific way to use Gemini in education and passed Google's check on it. The content lines up with the ISTE+ASCD standards for educators, so the badges carry weight beyond your own school.</p></div>
      <div class="card"><h3>Want more badges?</h3><p>The full series has dozens of free sessions for teachers, leaders and support staff, each with its own badge. Most take 10 to 15 minutes, so you can fit one into a free period. <a href="{ALL_SESSIONS}" target="_blank" rel="noopener">Browse all sessions</a> or <a href="{LIBRARY}" target="_blank" rel="noopener">download the content library</a>.</p></div>
    </div>
  </div>
</section>

<section class="block tight">
  <div class="container">
    <div class="section-head"><h2>After the badges</h2><p>Where to go once you've collected a few.</p></div>
    <div class="grid grid-3">
      <a class="card workshop-card c-blue" href="{CERTS}" target="_blank" rel="noopener"><h3>Become a Google Certified Educator</h3><p>Take your skills further with Google's educator certifications, which give you a badge for your CV, portfolio or website.</p><span class="go">See the certifications &rarr;</span></a>
      <a class="card workshop-card c-green" href="{COMMUNITIES}" target="_blank" rel="noopener"><h3>Join a Google community</h3><p>Connect with other educators using Google tools, share what you've built and pick up new ideas.</p><span class="go">Find a community &rarr;</span></a>
      <a class="card workshop-card c-red" href="{SERIES}" target="_blank" rel="noopener"><h3>The series on Google for Education</h3><p>Google's home for the series, with how it works, who it's for and the latest sessions.</p><span class="go">Visit the series page &rarr;</span></a>
    </div>
  </div>
</section>

<section class="block tight">
  <div class="container">
    <div class="callout">
      <div><h2>Build your own interactive tool</h2><p>Pick from the lists, fill in a few blanks and copy a ready-made prompt into Gemini Canvas. Useful in the Vibe Coding workshop and any time after.</p></div>
      <a class="btn btn-light" href="prompt-builder.html">Open the Prompt Builder</a>
    </div>
  </div>
</section>

<section class="block tight">
  <div class="container">
    <div class="card progress-card">
      <img src="assets/qr-code.png" alt="QR code linking to bit.ly/ges-cpd" width="140" height="140" style="border-radius:12px">
      <div style="flex:1;min-width:220px"><h3>Open this site on your phone</h3><p>Scan the code to follow along on any device. Or type bit.ly/ges-cpd into your browser.</p></div>
    </div>
  </div>
</section>
"""
    return shell("Home", body, "home")


# ---------- Workshops list ----------
def workshops_page():
    cards = "".join(f"""
    <a class="card workshop-card c-{w['colour']}" href="workshops/{w['slug']}.html">
      <div class="top">{emblem(w, 'sm')}<div class="pill-row" style="margin:0"><span class="pill">{w['category']}</span></div></div>
      <h3>{e(w['title'])}</h3>
      <p>{e(w['summary'])}</p>
      <span class="go">Open workshop &rarr;</span>
    </a>""" for w in WORKSHOPS)
    body = f"""
<section class="hero small">
  <div class="container">
    <span class="eyebrow">Workshops</span>
    <h1>Choose your workshop</h1>
    <p class="lead">Each page has the activities to follow during the session, the badge to claim at the end and links to keep exploring.</p>
  </div>
</section>
<section class="block">
  <div class="container">
    <div class="grid grid-3">{cards}
    </div>
  </div>
</section>
"""
    return shell("Workshops", body, "workshops")


# ---------- Workshop page ----------
def workshop(w):
    pid = 0
    acts = []
    for i, a in enumerate(w["activities"], 1):
        prompts = ""
        for n, ptxt in enumerate(a.get("prompts", []), 1):
            pid += 1
            if isinstance(ptxt, tuple):
                label, ptxt = f"Prompt {n}: {e(ptxt[0])}", ptxt[1]
            else:
                label = "Prompt" if len(a.get("prompts", [])) == 1 else f"Prompt {n}"
            prompts += f"""
        <div class="prompt">
          <div class="prompt-label"><span>{label}</span><button class="copy-btn" data-copy="p{pid}">Copy</button></div>
          <p class="prompt-text" id="p{pid}">{blanks(ptxt)}</p>
        </div>"""
        tip = f'<div class="tip"><span aria-hidden="true">&#9733;</span><span>{e(a["tip"])}</span></div>' if a.get("tip") else ""
        time = f'<div class="time">About {a["time"]}</div>' if a.get("time") else ""
        acts.append(f"""
      <article class="activity">
        <div class="activity-head"><div class="activity-num">{i}</div><div><h3>{e(a['title'])}</h3>{time}</div></div>
        {a['body']}{subject_examples(a['subjects'], *a.get('picker', ())) if a.get('subjects') else ''}{a.get('after', '')}{prompts}{tip}
      </article>""")
    intro = "".join(f"<p>{e(p)}</p>" for p in w["intro"])
    explore = "".join(f"""
        <li><a class="link-item" href="{href}"{' target="_blank" rel="noopener"' if href.startswith('http') else ''}><span class="ico">&rarr;</span><span><strong>{e(t)}</strong><span>{e(d)}</span></span></a></li>"""
                      for t, href, d in w["explore"])
    series_links = "".join(f"""
        <li><a class="link-item" href="{h}" target="_blank" rel="noopener"><span class="ico">G</span><span><strong>{t}</strong><span>{d}</span></span></a></li>"""
        for t, h, d in [
            ("All Google AI Educator Series sessions", ALL_SESSIONS, "Every session in the series, each with its own badge to earn."),
            ("Gemini for Education", GEMINI_EDU, "What Gemini for Education includes and how schools use it."),
            ("AI ideas for primary and secondary teachers", USE_CASES, "Google's collection of classroom use cases."),
            ("Facilitator guide (PDF)", FAC_GUIDE, "Run a session like this one with colleagues in your own school."),
            ("Frequently asked questions", FAQ, "Google's answers on sessions, badges and the Learning Centre."),
        ])
    related = "".join(f"""
        <li><a class="link-item c-{BY_SLUG[s]['colour']}" href="{s}.html"><span class="ico">&rarr;</span><span><strong>{e(BY_SLUG[s]['title'])}</strong><span>{e(BY_SLUG[s]['summary'])}</span></span></a></li>"""
                      for s in w["related"])
    link = f"https://goo.gle/{w['ges']}"
    body = f"""
<section class="hero small">
  <div class="container">
    <div class="crumbs"><a href="../workshops.html">Workshops</a></div>
    <h1>{e(w['title'])}</h1>
    <p class="lead">{e(w['summary'])}</p>
  </div>
</section>
<div class="container c-{w['colour']}">
  <div class="tabs-bar">
    <div class="tablist" role="tablist" aria-label="Workshop sections">
      <button class="tab" role="tab" id="tab-follow" aria-controls="panel-follow" data-hash="follow" aria-selected="true">Follow along</button>
      <button class="tab" role="tab" id="tab-badge" aria-controls="panel-badge" data-hash="badge" aria-selected="false" tabindex="-1">Badge to claim</button>
      <button class="tab" role="tab" id="tab-explore" aria-controls="panel-explore" data-hash="explore" aria-selected="false" tabindex="-1">Keep exploring</button>
    </div>
  </div>

  <section class="tabpanel" role="tabpanel" id="panel-follow" aria-labelledby="tab-follow" tabindex="0">
    <div class="intro-card">{intro}</div>
    {''.join(acts)}
    <div class="callout c-{w['colour']}">
      <div><h2>Finished the activities?</h2><p>Head to the badge tab, take the short quiz and claim your badge.</p><ol class="partner-steps"><li><span class="ps-num" aria-hidden="true">1</span><span>Asked "Did you use a partner?" Choose <strong>Yes</strong></span></li><li><span class="ps-num" aria-hidden="true">2</span><span>Then select <strong>H2H</strong></span></li></ol></div>
      <a class="btn btn-light" href="#badge" data-open-tab="badge">Claim your badge</a>
    </div>
  </section>

  <section class="tabpanel" role="tabpanel" id="panel-badge" aria-labelledby="tab-badge" tabindex="0" hidden>
    <div class="card" style="margin-bottom:20px">
      <div class="badge-hero">
        {emblem(w, 'lg')}
        <div class="info">
          <span class="pill">{w['category']} badge</span>
          <h2>{e(w['title'])}</h2>
          <p style="color:var(--text-2);margin:0 0 18px">Earn this Google badge by completing the session and passing its short quiz. It shows you can {e(w['summary'][0].lower() + w['summary'][1:])}</p>
          <div class="hero-actions">
            <a class="btn btn-primary" href="{link}" target="_blank" rel="noopener">Go to the badge</a>
            <label class="claim-toggle"><input type="checkbox" data-claim="{w['ges']}"> I've claimed this badge</label>
          </div>
        </div>
      </div>
      <dl class="facts">
        <div class="fact"><dt>Badge type</dt><dd>{w['category']}</dd></div>
        <div class="fact"><dt>Who it's for</dt><dd>{e(w['band'])}</dd></div>
        <div class="fact"><dt>Badge link</dt><dd><a href="{link}" target="_blank" rel="noopener">goo.gle/{w['ges']}</a></dd></div>
      </dl>
    </div>
    <div class="card">
      <h3 style="margin-bottom:18px">How to claim it</h3>
      <ol class="claim-steps">
        <li><strong>Finish the activities</strong>The quiz checks the ideas from the session, so do the follow-along tasks first.</li>
        <li><strong>Open the badge page</strong>Use the Go to the badge button. It opens Google's page for this session, where you can also revisit the content later.</li>
        <li><strong>Take the short quiz</strong>It only takes a few minutes. You can try again if you don't pass first time.</li>
        <li><strong>Claim and share</strong>Download your badge and add it to your LinkedIn profile or email signature.</li>
        <li><strong>Tick it off here</strong>Tick the box above to add it to your collection on the <a href="../index.html#badges">My badges</a> page.</li>
      </ol>
    </div>
  </section>

  <section class="tabpanel" role="tabpanel" id="panel-explore" aria-labelledby="tab-explore" tabindex="0" hidden>
    <div class="link-group">
      <h3>Useful links for this workshop</h3>
      <ul class="link-list">{explore}
      </ul>
      <h3>More from the series</h3>
      <ul class="link-list">{series_links}
      </ul>
      <h3>Next workshops to try</h3>
      <ul class="link-list">{related}
      </ul>
    </div>
  </section>
</div>
"""
    return shell(w["title"], body, "workshops", depth=1, desc=w["summary"])


def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    write("index.html", home())
    write("workshops.html", workshops_page())
    for w in WORKSHOPS:
        write(f"workshops/{w['slug']}.html", workshop(w))
    from builder_page import builder
    write("prompt-builder.html", shell("Build your own interactive tool", builder(), "builder",
          desc="Fill in the blanks to write a Gemini Canvas prompt for an interactive tool for your subject."))
    print("built")
