"""Build the study website from the repo's Markdown.

    python3 site/build.py            # writes _site/
Needs: pandoc. Deployed by .github/workflows/pages.yml on every push to main.
The site only reads the repo; edit the .md files, never _site/.
"""
import html, os, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"
REPO = "https://github.com/ironhide777/Freecad_Tutorial"
SKIP_DIRS = {".git", "_site", "site", ".github", "tools"}  # tools/*.py get viewer pages via links
TEXT_VIEW = {".py", ".csv", ".txt", ".sh"}


def md_to_html(text, fmt="gfm"):
    return subprocess.run(["pandoc", "-f", fmt, "-t", "html5", "--no-highlight"],
                          input=text, capture_output=True, text=True, check=True).stdout


def out_name(rel):  # repo-relative md path -> site-relative html path
    p = Path(rel)
    return str(p.with_name("index.html")) if p.name.lower() == "readme.md" else str(p.with_suffix(".html"))


def title_of(text, fallback):
    m = re.search(r"^# (.+)$", text, re.M)
    return re.sub(r"[*`]", "", m.group(1)).strip() if m else fallback


# ---------- collect pages: (site path, title, html body, source path) ----------
pages = []

def add_md(rel, fmt="gfm"):
    text = (ROOT / rel).read_text(encoding="utf-8")
    pages.append(dict(path=out_name(rel), title=title_of(text, Path(rel).stem), body=md_to_html(text, fmt), src=rel))

add_md("README.md")

# Workbook: one page per chapter
wb = (ROOT / "workbook/workbook.md").read_text(encoding="utf-8")
wb = re.sub(r"\A---\n.*?\n---\n", "", wb, flags=re.S)
parts = re.split(r"(?m)^(?=# Chapter \d+)", wb)
intro, chapters = parts[0], parts[1:]
ch_list = "\n".join(f"{i}. [{title_of(c, '')}](ch{i:02d}.md)" for i, c in enumerate(chapters, 1))
intro_md = ("# Beginner Workbook (Part 1)\n\nCAD from zero, one small step at a time. Every step has a real FreeCAD 1.1.4 picture.\n\n"
            "**Download:** [Workbook.pdf](../Workbook.pdf) (print it) · [Workbook.odt](../Workbook.odt) (edit in LibreOffice)\n\n"
            "## Chapters\n\n" + ch_list + "\n\n" + intro)
pages.append(dict(path="workbook/index.html", title="Beginner Workbook", body=md_to_html(intro_md, "markdown"), src="workbook/workbook.md"))
for i, c in enumerate(chapters, 1):
    pages.append(dict(path=f"workbook/ch{i:02d}.html", title=title_of(c, f"Chapter {i}"),
                      body=md_to_html(c, "markdown"), src="workbook/workbook.md"))

# Engineer track
et = sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "engineer-track").rglob("*.md"))
def et_key(r):  # README first in each folder
    d, n = r.rsplit("/", 1)
    return (d, 0 if n.lower() == "readme.md" else 1, n)
for rel in sorted(et, key=et_key):
    add_md(rel)

# ---------- viewer pages for scripts / data linked from pages ----------
viewers = {}
def link_fix(page):
    base = Path(page["path"]).parent
    def repl(m):
        attr, url = m.group(1), html.unescape(m.group(2))
        if re.match(r"^(https?:|mailto:|#)", url):
            return m.group(0)
        u, _, frag = url.partition("#")
        frag = "#" + frag if frag else ""
        target = (base / u).as_posix() if u else ""
        target = os.path.normpath(target).replace("\\", "/") if target else ""
        if u.lower().endswith(".md"):
            new = os.path.relpath(out_name(target), base).replace("\\", "/")
            return f'{attr}="{html.escape(new)}{frag}"'
        if u.endswith("/") and (ROOT / target / "README.md").exists():
            return f'{attr}="{html.escape(u)}index.html{frag}"'
        if Path(u).suffix.lower() in TEXT_VIEW and (ROOT / target).is_file():
            viewers[target] = True
            return f'{attr}="{html.escape(u)}.html{frag}"'
        return m.group(0)
    page["body"] = re.sub(r'(href|src)="([^"]+)"', repl, page["body"])

# workbook chapter links in the intro were written as chNN.md
for p in pages:
    link_fix(p)

# also give a viewer to every script/data file in the engineer track
for f in (ROOT / "engineer-track").rglob("*"):
    if f.is_file() and f.suffix.lower() in TEXT_VIEW:
        viewers[f.relative_to(ROOT).as_posix()] = True
for rel in sorted(viewers):
    code = (ROOT / rel).read_text(encoding="utf-8", errors="replace")
    name = Path(rel).name
    body = (f"<h1>{html.escape(name)}</h1><p><a href=\"{html.escape(name)}\" download>Download {html.escape(name)}</a> · "
            f"<a href=\"{REPO}/blob/main/{rel}\">View on GitHub</a></p><pre><code>{html.escape(code)}</code></pre>")
    pages.append(dict(path=rel + ".html", title=name, body=body, src=rel, viewer=True))

# ---------- navigation ----------
by_path = {p["path"]: p for p in pages}
def short(t):
    return re.sub(r"^M\d+ · ", "", t)

nav = [("Start", [("index.html", "Home")])]
nav.append(("Part 1 · Beginner workbook", [("workbook/index.html", "Overview + downloads")] +
            [(f"workbook/ch{i:02d}.html", short(title_of(c, ""))) for i, c in enumerate(chapters, 1)]))
eng = [("engineer-track/index.html", "Overview"),
       ("engineer-track/cheatsheets/creo-inventor-to-freecad.html", "Creo / Inventor → FreeCAD"),
       ("engineer-track/LEARNING-LOG.html", "Learning log")]
groups = []
for d in sorted({Path(r).parent.as_posix() for r in et if r.count("/") == 2 and "cheatsheets" not in r}):
    idx = f"{d}/index.html"
    kids = [(out_name(r), short(title_of((ROOT / r).read_text(encoding="utf-8"), r)))
            for r in sorted(et, key=et_key) if Path(r).parent.as_posix() == d and not r.lower().endswith("readme.md")]
    groups.append((idx, by_path[idx]["title"].split(" — ")[0] + " — " + by_path[idx]["title"].split(" — ", 1)[-1], kids))
nav.append(("Part 2 · Engineer track", eng, groups))

order = [l for sec in nav for l, _ in sec[1]] + [x for g in groups for x in [g[0]] + [k for k, _ in g[2]]]

def nav_html(cur):
    base = Path(cur).parent
    rel = lambda t: os.path.relpath(t, base).replace("\\", "/")
    on = ' class="on"'
    a = lambda t, label: f'<a href="{rel(t)}"{on if t == cur else ""}>{html.escape(label)}</a>'
    out = []
    for sec in nav:
        out.append(f"<h4>{html.escape(sec[0])}</h4><ul>")
        out += [f"<li>{a(t, l)}</li>" for t, l in sec[1]]
        for g in (sec[2] if len(sec) > 2 else []):
            out.append(f"<li>{a(g[0], g[1])}<ul>" + "".join(f"<li>{a(t, l)}</li>" for t, l in g[2]) + "</ul></li>")
        out.append("</ul>")
    return "".join(out)

TPL = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · FreeCAD Tutorial</title>
<link rel="stylesheet" href="{r}assets/github-markdown-dark.css"><link rel="stylesheet" href="{r}assets/layout.css">
</head><body>
<header><button id="menu" onclick="document.querySelector('nav.side').classList.toggle('open')">☰</button>
<a class="brand" href="{r}index.html">FreeCAD Tutorial</a><span class="sp"></span>
<a class="btn gh" href="{src}">View source on GitHub</a></header>
<div class="wrap"><nav class="side">{nav}</nav>
<main><article class="markdown-body">{body}</article>{pager}
<footer>Free to study, no account needed. Built from <a href="{repo}">{repo_short}</a>. FreeCAD 1.1.4.</footer></main></div>
</body></html>"""

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
for p in pages:
    dest = OUT / p["path"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    depth = p["path"].count("/")
    r = "../" * depth
    pager = ""
    if p["path"] in order:
        i = order.index(p["path"])
        base = Path(p["path"]).parent
        lk = lambda t, lab: f'<a href="{os.path.relpath(t, base)}"><small>{lab}</small>{html.escape(by_path[t]["title"])}</a>'
        prev = lk(order[i - 1], "← Previous") if i > 0 else "<span></span>"
        nxt = lk(order[i + 1], "Next →") if i + 1 < len(order) else "<span></span>"
        pager = f'<div class="pager">{prev}{nxt}</div>'
    dest.write_text(TPL.format(title=html.escape(p["title"]), r=r, nav=nav_html(p["path"]), body=p["body"], pager=pager,
                               src=f"{REPO}/blob/main/{p['src']}", repo=REPO, repo_short="ironhide777/Freecad_Tutorial"),
                    encoding="utf-8")

# static files: assets, images, downloads, data/scripts
shutil.copytree(ROOT / "site/assets", OUT / "assets")
for f in ROOT.rglob("*"):
    rel = f.relative_to(ROOT)
    if f.is_dir() or rel.parts[0] in {".git", "_site", "site", ".github"} or f.suffix.lower() == ".md":
        continue
    if f.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".svg", ".pdf", ".odt", ".fcstd", ".step", ".stp", ".dxf"} | TEXT_VIEW:
        (OUT / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, OUT / rel)
(OUT / ".nojekyll").write_text("")
print(f"built {len(pages)} pages -> {OUT}")
