"""Build a styled HTML study site from the Markdown files.

Run:  python build.py
Open: site/index.html
"""
import os
import re
import html
import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")

# (source file, nav title, icon, group)
PAGES = [
    ("README.md", "Start Here", "🏠", "Overview"),
    ("class12/01-cpp-oop.md", "C++ and OOP", "💻", "Class 12 Notes"),
    ("class12/02-data-structures.md", "Data Structures", "🧱", "Class 12 Notes"),
    ("class12/03-database-sql.md", "Database and SQL", "🗄️", "Class 12 Notes"),
    ("class12/04-boolean-algebra.md", "Boolean Algebra", "🔣", "Class 12 Notes"),
    ("class12/05-networking.md", "Networking", "🌐", "Class 12 Notes"),
    ("class12/qa/unit1-cpp-qa.md", "Unit 1: C++ Q&A", "❓", "Class 12 Questions"),
    ("class12/qa/unit2-data-structures-qa.md", "Unit 2: Data Structures Q&A", "❓", "Class 12 Questions"),
    ("class12/qa/unit3-database-sql-qa.md", "Unit 3: SQL Q&A", "❓", "Class 12 Questions"),
    ("class12/qa/unit4-boolean-algebra-qa.md", "Unit 4: Boolean Q&A", "❓", "Class 12 Questions"),
    ("class12/qa/unit5-networking-qa.md", "Unit 5: Networking Q&A", "❓", "Class 12 Questions"),
    ("class11/class11-notes.md", "Class 11 Notes", "📘", "Class 11"),
    ("2025-paper-solved.md", "2025 Paper Solved", "📝", "Practice"),
    ("practice-questions.md", "Practice Questions", "🎯", "Practice"),
]

CSS = r"""
:root{--bg:#f5f7fb;--card:#fff;--text:#1f2937;--muted:#6b7280;--brand:#4f46e5;--brand2:#06b6d4;
--border:#e5e7eb;--code:#0f172a;--codefg:#e2e8f0;--side:#111827;--sidefg:#cbd5e1;--ok:#16a34a;--warn:#f59e0b}
[data-theme=dark]{--bg:#0b1020;--card:#141b2f;--text:#e5e7eb;--muted:#94a3b8;--border:#26304d;--side:#070b17}
*{box-sizing:border-box}
body{margin:0;font-family:"Segoe UI",system-ui,-apple-system,Roboto,sans-serif;background:var(--bg);color:var(--text);line-height:1.7}
.layout{display:flex;min-height:100vh}
nav.side{width:290px;background:var(--side);color:var(--sidefg);position:sticky;top:0;height:100vh;overflow-y:auto;padding:22px 16px;flex-shrink:0}
nav.side .logo{font-size:1.15rem;font-weight:700;color:#fff;margin-bottom:4px}
nav.side .sub{font-size:.8rem;color:#94a3b8;margin-bottom:18px}
nav.side h4{font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;color:#64748b;margin:20px 8px 6px}
nav.side a{display:block;padding:8px 12px;border-radius:8px;color:var(--sidefg);text-decoration:none;font-size:.92rem}
nav.side a:hover{background:#1f2937;color:#fff}
nav.side a.active{background:linear-gradient(90deg,var(--brand),var(--brand2));color:#fff;font-weight:600}
main{flex:1;min-width:0;padding:34px 44px 70px;max-width:1050px;margin:0 auto}
.topbar{display:flex;justify-content:flex-end;margin-bottom:10px}
button.theme{border:1px solid var(--border);background:var(--card);color:var(--text);padding:6px 14px;border-radius:999px;cursor:pointer}
.hero{background:linear-gradient(135deg,var(--brand),var(--brand2));color:#fff;border-radius:18px;padding:28px 32px;margin-bottom:28px;box-shadow:0 10px 30px rgba(79,70,229,.25)}
.hero h1{margin:0;font-size:2rem;color:#fff;border:0;padding:0}
.hero p{margin:6px 0 0;opacity:.9}
article{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:10px 34px 30px;box-shadow:0 2px 10px rgba(0,0,0,.04)}
h1{display:none}
h2{margin-top:2.2rem;padding:10px 16px;border-left:6px solid var(--brand);background:linear-gradient(90deg,rgba(79,70,229,.10),transparent);border-radius:6px;font-size:1.4rem}
h3{margin-top:1.8rem;color:var(--brand);font-size:1.15rem}
h3::before{content:"▸ "}
h4{margin-top:1.4rem}
p strong:first-child{color:var(--brand)}
a{color:var(--brand)}
table{border-collapse:separate;border-spacing:0;width:100%;margin:16px 0;font-size:.93rem;border:1px solid var(--border);border-radius:10px;overflow:hidden;display:block;overflow-x:auto}
th{background:linear-gradient(90deg,var(--brand),#6366f1);color:#fff;text-align:left;padding:10px 12px;white-space:nowrap}
td{padding:9px 12px;border-top:1px solid var(--border);vertical-align:top}
tr:nth-child(even) td{background:rgba(127,127,127,.06)}
code{background:rgba(79,70,229,.10);color:var(--brand);padding:2px 6px;border-radius:5px;font-family:Consolas,"Fira Code",monospace;font-size:.9em}
pre{background:var(--code);color:var(--codefg);padding:16px 18px;border-radius:12px;overflow-x:auto;position:relative;border:1px solid #1e293b}
pre code{background:none;color:inherit;padding:0}
pre::before{content:attr(data-lang);position:absolute;top:6px;right:12px;font-size:.7rem;color:#64748b;text-transform:uppercase}
blockquote{margin:18px 0;padding:12px 18px;border-left:5px solid var(--warn);background:rgba(245,158,11,.12);border-radius:8px}
blockquote p{margin:4px 0}
hr{border:0;height:2px;background:linear-gradient(90deg,var(--brand),var(--brand2),transparent);margin:28px 0}
ul,ol{padding-left:1.4rem}
li{margin:3px 0}
li::marker{color:var(--brand)}
.card-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:16px;margin:10px 0 26px}
.card{display:block;text-decoration:none;color:var(--text);background:var(--card);border:1px solid var(--border);border-radius:14px;padding:18px;transition:.2s}
.card:hover{transform:translateY(-3px);box-shadow:0 10px 24px rgba(79,70,229,.18);border-color:var(--brand)}
.card .ic{font-size:1.8rem}
.card .t{font-weight:700;margin-top:6px}
.card .g{font-size:.78rem;color:var(--muted)}
.qa-q{background:rgba(79,70,229,.07);border:1px solid var(--border);border-left:5px solid var(--brand);padding:6px 16px;border-radius:10px;margin:14px 0}
.answer-key{background:rgba(22,163,74,.10);border:1px solid rgba(22,163,74,.4);border-left:5px solid var(--ok);padding:10px 16px;border-radius:10px;margin:14px 0}
.mcq{background:var(--card);border:1px solid var(--border);border-radius:10px;padding:10px 16px;margin:10px 0}
.mcq .mq{margin:2px 0 6px;font-size:1.02rem}
.mcq p:last-child{margin:4px 0 2px;color:var(--muted)}
.mcq:hover{border-color:var(--brand)}
.pager{display:flex;justify-content:space-between;margin-top:26px;gap:12px}
.pager a{flex:1;padding:12px 16px;border:1px solid var(--border);border-radius:12px;background:var(--card);text-decoration:none;color:var(--text)}
.pager a:hover{border-color:var(--brand)}
.pager .next{text-align:right}
footer{text-align:center;color:var(--muted);font-size:.8rem;margin-top:24px}
@media(max-width:860px){.layout{flex-direction:column}nav.side{position:static;width:100%;height:auto;max-height:280px}main{padding:18px}article{padding:6px 16px 20px}}
@media print{nav.side,.topbar,.pager,button{display:none!important}main{padding:0;max-width:none}article{border:0;box-shadow:none}.hero{box-shadow:none}pre{white-space:pre-wrap}}
"""

JS = r"""
const t=localStorage.getItem('theme');if(t)document.documentElement.setAttribute('data-theme',t);
function toggleTheme(){const d=document.documentElement;const n=d.getAttribute('data-theme')==='dark'?'light':'dark';d.setAttribute('data-theme',n);localStorage.setItem('theme',n)}
"""


def rel(from_dir, target):
    return os.path.relpath(target, from_dir).replace("\\", "/")


def out_path(src):
    return os.path.join(OUT, src[:-3] + ".html")


def decorate(body):
    """Add styling hooks to question blocks, MCQs and answer keys."""
    # Answer key block: heading "Answer Key" followed by a paragraph
    body = re.sub(
        r"(<h3>Answer Key</h3>\s*)(<p>.*?</p>)",
        lambda m: m.group(1) + '<div class="answer-key">' + m.group(2) + "</div>",
        body, flags=re.S)
    # Short questions: <p><strong>12. ...</strong><br>answer</p>
    body = re.sub(
        r"<p>(<strong>\d+\. .*?</strong>)(.*?)</p>",
        lambda m: '<div class="qa-q"><p>' + m.group(1) + m.group(2) + "</p></div>",
        body, flags=re.S)
    # MCQ questions should not get the short-answer box
    body = re.sub(
        r'(<div class="mcq">\s*)<div class="qa-q"><p>(.*?)</p></div>',
        r'\1<p class="mq">\2</p>', body, flags=re.S)
    # code language label
    body = re.sub(
        r'<pre><code class="language-(\w+)">',
        lambda m: '<pre data-lang="%s"><code class="language-%s">' % (m.group(1), m.group(1)),
        body)
    return body


def make_mcqs(md_text):
    """Turn MCQ lines '1. Question\\n(A) .. (B) ..' into blocks (Markdown source level)."""
    lines = md_text.split("\n")
    out = []
    in_mcq = False
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("## Part C"):
            in_mcq = True
        elif ln.startswith("## ") and in_mcq:
            in_mcq = False
        if in_mcq and re.match(r"^\d+\.\s", ln) and i + 1 < len(lines) and lines[i + 1].startswith("(A)"):
            opts = lines[i + 1]
            opts = re.sub(r"\s*\(([B-D])\)", r"  \n**(\1)**", opts, 0)
            opts = re.sub(r"^\(A\)", "**(A)**", opts)
            out.append('<div class="mcq" markdown="1">\n')
            out.append("**" + ln + "**\n")
            out.append(opts.replace("  \n", " &nbsp;&nbsp; ").replace("**(A)**", "**(A)**"))
            out.append("\n</div>\n")
            i += 2
            continue
        out.append(ln)
        i += 1
    return "\n".join(out)


def build():
    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "md_in_html", "attr_list"])
    pages = []
    for idx, (src, title, icon, group) in enumerate(PAGES):
        with open(os.path.join(ROOT, src), encoding="utf-8") as f:
            text = f.read()
        text = make_mcqs(text)
        md.reset()
        body = md.convert(text)
        body = decorate(body)
        body = re.sub(r'href="([^"]+)\.md"', r'href="\1.html"', body)
        pages.append((src, title, icon, group, body))

    for idx, (src, title, icon, group, body) in enumerate(pages):
        path = out_path(src)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        here = os.path.dirname(path)
        nav = ['<div class="logo">📚 Bihar Board CS</div><div class="sub">Class 12 board exam prep</div>',
               '<a href="%s">🏠 Home</a>' % rel(here, os.path.join(OUT, "index.html"))]
        last = None
        for s, t, ic, g, _ in pages:
            if g != last:
                nav.append("<h4>%s</h4>" % html.escape(g))
                last = g
            cls = ' class="active"' if s == src else ""
            nav.append('<a%s href="%s">%s %s</a>' % (cls, rel(here, out_path(s)), ic, html.escape(t)))
        prev_l = next_l = ""
        if idx > 0:
            p = pages[idx - 1]
            prev_l = '<a href="%s">← %s</a>' % (rel(here, out_path(p[0])), html.escape(p[1]))
        else:
            prev_l = "<span></span>"
        if idx < len(pages) - 1:
            n = pages[idx + 1]
            next_l = '<a class="next" href="%s">%s →</a>' % (rel(here, out_path(n[0])), html.escape(n[1]))
        page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | Bihar Board CS</title>
<style>{CSS}</style><script>{JS}</script></head><body>
<div class="layout"><nav class="side">{''.join(nav)}</nav>
<main><div class="topbar"><button class="theme" onclick="toggleTheme()">🌓 Theme</button></div>
<div class="hero"><h1>{icon} {html.escape(title)}</h1><p>{html.escape(group)}</p></div>
<article>{body}</article>
<div class="pager">{prev_l}{next_l}</div>
<footer>Bihar Board Computer Science study material</footer></main></div></body></html>"""
        # hero h1 must show: override the global h1 hide
        page = page.replace("h1{display:none}", "article h1{display:none}")
        with open(path, "w", encoding="utf-8") as f:
            f.write(page)

    # Home page
    here = OUT
    nav = ['<div class="logo">📚 Bihar Board CS</div><div class="sub">Class 12 board exam prep</div>',
           '<a class="active" href="index.html">🏠 Home</a>']
    last = None
    cards = []
    for s, t, ic, g, _ in pages:
        if g != last:
            nav.append("<h4>%s</h4>" % html.escape(g))
            last = g
        link = rel(here, out_path(s))
        nav.append('<a href="%s">%s %s</a>' % (link, ic, html.escape(t)))
        cards.append('<a class="card" href="%s"><div class="ic">%s</div><div class="t">%s</div><div class="g">%s</div></a>'
                     % (link, ic, html.escape(t), html.escape(g)))
    stats = ("<table><tr><th>Section</th><th>Questions</th><th>Attempt</th><th>Marks</th></tr>"
             "<tr><td>A: Objective (MCQ)</td><td>70</td><td>35</td><td>35</td></tr>"
             "<tr><td>B: Short answer</td><td>20</td><td>10</td><td>20</td></tr>"
             "<tr><td>B: Long answer</td><td>6</td><td>3</td><td>15</td></tr>"
             "<tr><td><b>Total</b></td><td></td><td></td><td><b>70</b></td></tr></table>")
    home = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Bihar Board Computer Science</title><style>{CSS}</style><script>{JS}</script></head><body>
<div class="layout"><nav class="side">{''.join(nav)}</nav>
<main><div class="topbar"><button class="theme" onclick="toggleTheme()">🌓 Theme</button></div>
<div class="hero"><h1>📚 Bihar Board Computer Science</h1>
<p>Class 12 board exam preparation with Class 11 notes, solved 2025 paper, and unit-wise questions.</p></div>
<h2>Pick a topic</h2><div class="card-grid">{''.join(cards)}</div>
<article><h2>Exam pattern</h2>{stats}
<blockquote><p><b>Tip:</b> Attempt exactly 35 MCQs. Practise the stack, queue, 2D array, class and file programs.</p></blockquote>
</article><footer>Bihar Board Computer Science study material</footer></main></div></body></html>"""
    home = home.replace("h1{display:none}", "article h1{display:none}")
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(home)
    print("Built", len(pages) + 1, "pages in", OUT)


if __name__ == "__main__":
    build()
