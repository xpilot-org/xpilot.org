#!/usr/bin/env python3
"""Build the production Editorial www.xpilot.org site into htdocs, preserving legacy static files."""
from __future__ import annotations
import os, re, sys, shutil, subprocess, html as htmlmod
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WWW = Path(__file__).resolve().parent.parent
HTDOCS = WWW / "htdocs"
DIST = ROOT / "dist"
OUTJS = ROOT / "out"

PAGES = [
    ("home", "/", "XPilot — Multiplayer space action since 1991",
     "XPilot is a multiplayer 2D space action game, played over the Internet since 1991. Join a live server in your browser."),
    ("gameplay", "/gameplay/", "Gameplay — XPilot",
     "How XPilot plays: thrust, gravity, fuel and shields; server families (Classic, NG/TNG, BloodsPilot, xpilot.io); maps, recordings and Blood's Music."),
    ("development", "/development/", "Development — XPilot",
     "XPilot source code on GitHub, modern HTTPS and WebTransport protocol specs, development lines and remakes, the classic FAQ, and the history of the project."),
    ("community", "/community/", "Community — XPilot",
     "The XPilot community: live servers, tournaments from 1994 to 2002, Kogi's guide, and players' pages."),
    ("about", "/about/", "About — XPilot",
     "The origin of XPilot, its authors, milestones since 1991, and the site news archive."),
    ("modern", "/modern/", "Bringing XPilot to the web era",
     "Bringing XPilot to the web era: modern protocols for hosting and connecting, and fast browser play at play.xpilot.org, without breaking Classic, NG, TNG, or Infinity."),
]

ANCHOR_PAGE = {
    "pg-gameplay": "gameplay", "xp-rules": "gameplay", "xp-families": "gameplay", "xp-clients": "gameplay",
    "xp-guides": "gameplay", "xp-ongoing": "gameplay", "xp-maps": "gameplay", "xp-ranking": "gameplay",
    "xp-recordings": "gameplay", "xp-bm": "gameplay", "classic": "gameplay", "ng": "gameplay",
    "bloodspilot": "gameplay", "xpilot-io": "gameplay", "families": "gameplay",
    "pg-development": "development", "xp-source": "development", "xp-protocols": "development", "xp-forks": "development",
    "xp-faq": "development", "xp-future": "development", "xp-history": "development",
    "pg-community": "community", "xp-live": "community", "xp-users": "community", "xp-devs": "community",
    "xp-community": "community", "xp-advice": "community", "xp-pages": "community",
    "pg-about": "about", "xp-story": "about", "xp-description": "about", "xp-authors": "about",
    "xp-milestones": "about", "xp-identity": "about", "xp-contact": "about", "xp-updates": "about",
    "pg-modern": "modern", "xp-web": "modern", "xp-transport": "modern", "xp-https-meta": "modern",
    "xp-unkernel": "modern", "xp-vision": "modern", "xp-maintainers": "modern", "xp-repos": "modern",
    "modern-protocols": "modern", "xpilot-web-protocols": "modern", "browser-play": "modern", "xp-infinity": "development",
}

# (path_under_htdocs, destination, preserve_hash)
REDIRECTS = [
    ("gaming/index.html", "/gameplay/", True),
    ("gaming/bloods_music.html", "/gameplay/#xp-bm", False),
    ("gaming/bloodsmusic.html", "/gameplay/#xp-bm", False),
    ("gaming/faq.html", "/development/#xp-faq", False),
    ("gaming/recordings.html", "/gameplay/#xp-recordings", False),
    ("about/identity/index.html", "https://github.com/xpilot-org/xpilot.org/blob/main/docs/identity-guide.md", False),
    ("about/authors.html", "/about/#xp-authors", False),
    ("about/milestones.html", "/about/#xp-milestones", False),
    ("about/identity.html", "https://github.com/xpilot-org/xpilot.org/blob/main/docs/identity-guide.md", False),
    ("community/tournament_advice.html", "/community/#xp-advice", False),
    ("community/tournaments.html", "/community/#xp-community", False),
    ("community/daimi.html", "/community/#xp-advice", False),
    ("development/faq.html", "/development/#xp-faq", False),
    ("development/classic/credits.html", "/about/#xp-authors", False),
    ("news/index.html", "/about/#xp-updates", True),
    ("play/index.html", "https://play.xpilot.org/", False),
    ("download/index.html", "https://github.com/xpilot-org/xpilot-classic/releases/latest", False),
]

CF_REDIRECTS = """\
# Legacy pretty-URL aliases. HTML redirect pages handle hash targets.
/play https://play.xpilot.org/ 301
/play/ https://play.xpilot.org/ 301
/gaming /gameplay/ 301
/gaming/ /gameplay/ 301
/gaming/index.html /gameplay/ 301
/favicon.ico /shared/favicon.ico 301
/download https://github.com/xpilot-org/xpilot-classic/releases/latest 301
/download/ https://github.com/xpilot-org/xpilot-classic/releases/latest 301
"""


def compile_ts() -> None:
    OUTJS.mkdir(exist_ok=True)
    r = subprocess.run(
        ["npx", "--yes", "-p", "typescript@5.9.3", "tsc", "-p", "tsconfig.json"],
        cwd=ROOT, capture_output=True, text=True,
    )
    if r.returncode != 0:
        sys.stderr.write(r.stdout + r.stderr)
        raise SystemExit("TypeScript compile failed")
    assert (OUTJS / "app.js").exists() and (OUTJS / "cave.js").exists()
    print("compiled TS", (OUTJS / "app.js").stat().st_size, (OUTJS / "cave.js").stat().st_size)


def run_base_build() -> str:
    src = (ROOT / "build.py").read_text()
    src = src.replace("/workspace/xpilot/design/experiments-v2", str(ROOT))
    src = src.replace(
        '    <div class="stylesw" role="group" aria-label="Page style"><span class="swl">Page style</span><div class="swb"><button class="sty" data-style="la">Living archive</button><button class="sty" data-style="ed">Editorial</button></div></div>\n',
        "",
    )
    src = src.replace(
        '<section class="view inner" data-v="inner">',
        '<section class="view inner ed" data-v="inner">',
    )
    src = src.replace("+obar+'\\n'+jump", "+obar")
    src = src.replace(
        "js=open('/tmp/tsb/out2/cave.js').read()+'\\n'+open('/tmp/tsb/out2/app.js').read()",
        "js=open(%r).read()+'\\n'+open(%r).read()" % (str(OUTJS / "cave.js"), str(OUTJS / "app.js")),
    )
    src = src.replace(
        "open('index.html','w').write(html)",
        "open(%r,'w').write(html)" % str(ROOT / "raw.html"),
    )
    src = re.sub(
        r"open\([^)]*body\.html[^)]*\)\.write\([^)]*\)",
        "pass  # body.html not written for production",
        src,
        count=1,
    )
    src = src.replace(
        "</table>\n  </div>\n</section>'''",
        "</table>\n    <p class=\"listnote\">Loading the server list\u2026</p>\n"
        "    <p class=\"listalt\" hidden>Or open <a class=\"xl\" href=\"https://play.xpilot.org/\">play.xpilot.org</a> directly.</p>\n"
        "  </div>\n</section>'''",
    )
    tmp = ROOT / "_build_run.py"
    tmp.write_text(src)
    r = subprocess.run([sys.executable, str(tmp)], cwd=str(ROOT), capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(r.stdout + "\n" + r.stderr)
        raise SystemExit("base build failed")
    html = (ROOT / "raw.html").read_text()
    print("base html", len(html), r.stdout.strip())
    return html


def href_for(go: str, anchor: str | None, filt: str | None) -> str:
    if go == "home":
        return "/"
    if go == "lobby":
        fmap = {"classic": "classic", "ng": "ng", "bloods": "bp", "io": "io"}
        q = fmap.get(filt or "", "") 
        return "https://play.xpilot.org/" + (("?f=" + q) if q else "")
    if go == "game":
        return "/gameplay/#xp-rules"
    if go == "inner":
        page = ANCHOR_PAGE.get(anchor or "", "gameplay")
        path = f"/{page}/"
        if anchor and not anchor.startswith("pg-"):
            return path + "#" + anchor
        return path
    return "#"


def rewrite_links(s: str) -> str:
    def tag(m: re.Match) -> str:
        t = m.group(0)
        g = re.search(r'\bdata-go="([^"]*)"', t)
        if not g:
            return t
        an = re.search(r'\bdata-anchor="([^"]*)"', t)
        fi = re.search(r'\bdata-filter="([^"]*)"', t)
        href = href_for(g.group(1), an.group(1) if an else None, fi.group(1) if fi else None)
        if re.search(r'\bhref="', t):
            t = re.sub(r'\bhref="[^"]*"', 'href="%s"' % href, t, count=1)
        else:
            t = re.sub(r"<a\b", '<a href="%s"' % href, t, count=1)
        if g.group(1) == "lobby":
            t = re.sub(r'\sdata-go="lobby"', "", t)
            t = re.sub(r'\sdata-filter="[^"]*"', "", t)
        return t
    return re.sub(r"<a\b[^>]*>", tag, s)


def add_family_ids(s: str) -> str:
    pairs = [
        ("classic", "classic"),
        ("ng", "ng"),
        ("bloods", "bloodspilot"),
        ("io", "xpilot-io"),
    ]
    for filt, fid in pairs:
        q = {"classic": "classic", "ng": "ng", "bloods": "bp", "io": "io"}[filt]
        needle = '<div class="fam"><h3><a class="fl" href="https://play.xpilot.org/?f=%s"' % q
        repl = '<div class="fam" id="%s"><h3><a class="fl" href="https://play.xpilot.org/?f=%s"' % (fid, q)
        if needle in s:
            s = s.replace(needle, repl, 1)
    if 'id="classic"' not in s:
        s = s.replace(
            'id="xp-families">',
            'id="xp-families"><span id="classic" hidden></span><span id="ng" hidden></span>'
            '<span id="bloodspilot" hidden></span><span id="xpilot-io" hidden></span>'
            '<span id="families" hidden></span>',
            1,
        )
    else:
        s = s.replace('id="xp-families">', 'id="xp-families"><span id="families" hidden></span>', 1)
    return s



def make_stage_link(s: str) -> str:
    """The CRT Play control must be a real link so clicks work without relying on a div handler."""
    old = '<div class="stage" tabindex="0" data-stage data-go="lobby" role="button" aria-label="Play XPilot in your browser">'
    new = '<a class="stage" href="https://play.xpilot.org/" tabindex="0" data-stage aria-label="Play XPilot in your browser">'
    if old not in s:
        raise SystemExit("stage markup not found")
    s = s.replace(old, new, 1)
    oldc = '<div class="play"></div></div></div><div class="badge">'
    newc = '<div class="play"></div></a></div><div class="badge">'
    if oldc not in s:
        raise SystemExit("stage close markup not found")
    return s.replace(oldc, newc, 1)


def strip_lobby(s: str) -> str:
    s2, n = re.subn(
        r'<section class="view lobby"[^>]*>.*?</section>\s*',
        "",
        s,
        count=1,
        flags=re.S,
    )
    if n != 1:
        raise SystemExit("lobby section not found")
    return s2


def polish_css(s: str) -> str:
    extra = """
.home .line{display:block !important;margin-top:24px;font-size:17px;line-height:1.45;color:#f1f5f9;font-weight:600;letter-spacing:-0.015em;max-width:36rem}
.inner.ed .rail{display:none}
.inner details.more>summary{list-style:none}
.inner details.more>summary::-webkit-details-marker{display:none}
.inner details.more>summary::marker{content:""}
.listnote{margin:16px 0 0;font-size:13.5px;color:#a3afc2}
.listnote.err{color:#ffb4b4}
.listalt{margin:8px 0 0;font-size:13px;color:#8e99ad}
.jump{display:none !important}
.stylesw{display:none !important}
.oleg{display:none !important}
a.stage{display:block;color:inherit;text-decoration:none}
.srv .city{display:block;margin-top:2px;font-size:12px;line-height:1.3;color:#8e99ad}
.srv tr.ghead,.srv tr.ghead:hover,.srv tr.ghead:focus-visible{background:transparent;cursor:default}
.srv tr.ghead th{padding:16px 0 0;border-bottom:0;font-weight:inherit;text-transform:none;letter-spacing:0;color:inherit}
.srv tr.ghead:first-child th{padding-top:10px}
.srv tr.ghead a{display:flex;align-items:baseline;gap:10px;padding:8px 12px;background:#0c151c;border:1px solid #1a2833;border-left:3px solid #67d4ff;border-radius:4px;text-decoration:none;color:#8fdcff}
.srv tr.ghead a:hover{background:#101820;color:#d8f5ff}
.srv .gn{font-size:12px;font-weight:650;letter-spacing:.08em;text-transform:uppercase;color:#8fdcff}
.srv .gv{font-size:12px;font-weight:500;letter-spacing:0;text-transform:none;color:#8e99ad}
.srv .cnt{margin-left:auto;font-size:12px;font-weight:600;color:#8fdcff;font-variant-numeric:tabular-nums}
.srv tr.erow td{border-bottom:1px solid #141a26;color:#8e99ad;font-size:13.5px;padding:12px 16px 12px 15px}
.srv .jb{display:inline-flex;align-items:center;justify-content:flex-end;position:relative;vertical-align:middle}
.srv .jb .join{width:78px;min-width:78px}
.srv .jb .join.tog{width:28px;min-width:28px;margin-left:4px;padding:0;background:transparent;color:#8fdcff;border-color:rgba(103,212,255,.55)}
.srv .jb .join.tog:hover,.srv tr.row:hover .join.tog{background:rgba(103,212,255,.14);border-color:#bdf0ff;color:#e6f8ff;box-shadow:none}
.srv .menu{position:absolute;right:0;top:calc(100% + 4px);z-index:8;min-width:13em;display:flex;flex-direction:column;padding:4px;background:#0b0d12;border:1px solid #2a3242;border-radius:8px;box-shadow:0 .4em 1.2em #000d}
.srv .menu[hidden]{display:none !important}
.srv .menu .mi{display:block;padding:.4em .8em;color:#eef2f8;text-decoration:none;border-radius:5px;font-size:13px;white-space:nowrap;text-align:left}
.srv .menu .mi small{color:#8e99ad;margin-left:.4em}
.srv .menu .mi:hover{background:#67d4ff;color:#04121a}
.srv .menu .mi:hover small{color:#04121a}
/* Reclaim the 44px oleg footer so the CRT can be taller */
.split{padding:24px 64px 52px}
.split .monitor{width:min(620px,calc(100vw - 600px),calc((min(100vh,960px) - 126px) * 1.14))}
@media (max-width:1180px){.split{padding:20px 32px 44px}.split .monitor{width:min(620px,calc(100vw - 452px),calc((min(100vh,960px) - 126px) * 1.14))}}
@media (max-width:1060px){.split{padding:28px 32px 52px}.split .monitor{justify-self:center;width:min(100%,560px)}}
@media (max-width:900px){.split{padding:24px 24px 46px}.split .monitor{justify-self:center;width:min(100%,560px)}}

/* Compact lobby: location under ping, more width for map names */
.lobby .lob{padding:16px 28px 24px !important;max-width:none}
.lobby .lhead{gap:10px;align-items:flex-end}
.lobby .lhead h1{font-size:22px;line-height:1.15}
.lobby .lhead p{margin-top:4px;font-size:13px;line-height:1.4;max-width:36rem}
.lobby .tabs{margin-top:10px;gap:16px}
.lobby .tabs button{padding:6px 0 8px;font-size:13px}
.lobby .srv{margin-top:2px;table-layout:fixed;width:100%}
.lobby .srv th{padding:6px 10px 6px 0}
.lobby .srv td{padding:7px 10px 7px 0;vertical-align:top}
.lobby .srv th:first-child,.lobby .srv td.c-srv{width:auto}
.lobby .srv th:nth-child(2),.lobby .srv td.c-ver{width:6em;white-space:nowrap}
.lobby .srv th:nth-child(3),.lobby .srv td.c-pl{width:6.4em;white-space:nowrap}
.lobby .srv th.ping,.lobby .srv td.c-ping{width:14.5em}
.lobby .srv th.r,.lobby .srv td.c-join{width:118px}
.lobby .c-ping,.lobby .srv th.ping{display:table-cell !important}
.lobby .c-ping span{margin-left:0}
.lobby .c-ping .ms{display:block;margin:0;font-variant-numeric:tabular-nums;white-space:nowrap}
.lobby .c-ping .city,.lobby .srv .city{display:block;margin:2px 0 0;font-size:12px;line-height:1.3;color:#8e99ad;white-space:nowrap}
.lobby .c-pl,.lobby .c-ver{white-space:nowrap}
.lobby .srv .map{white-space:normal;overflow:visible;text-overflow:unset;word-break:break-word}
.lobby .srv .host{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.lobby .srv tr.ghead th{padding:8px 0 0}
.lobby .srv tr.ghead:first-child th{padding-top:6px}
.lobby .srv tr.ghead a{padding:5px 10px}
.lobby .listnote{margin:8px 0 0;font-size:13px}
.lobby .listalt{margin:6px 0 0}
.lobby .listalt[hidden]{display:none !important}
/* Inner pages: full document scroll, no 960px stage cap, unclipped sticky sidebar */
html:has(.inner.on),body:has(.inner.on){height:auto !important;min-height:100vh;overflow:visible !important;overflow-x:hidden !important;display:block !important;align-items:unset !important;margin:0 !important}
#app:has(.inner.on){height:auto !important;min-height:100vh;max-height:none !important;overflow:visible !important}
.view.inner.on{position:relative !important;inset:auto !important;top:auto !important;right:auto !important;bottom:auto !important;left:auto !important;overflow:visible !important;min-height:100vh;display:grid !important;grid-template-columns:minmax(16rem,18rem) minmax(0,1fr);align-items:start}
.inner.on .side2{position:sticky !important;top:0;align-self:start;left:auto !important;bottom:auto !important;width:auto !important;height:100vh;max-height:100vh;box-sizing:border-box;padding:28px 24px 28px max(28px, env(safe-area-inset-left, 0px) + 20px);overflow-x:visible !important;overflow-y:auto}
.inner.on .side2 .brand,.inner.on .side2 .word,.inner.on .side2 svg,.inner.on .back,.inner.on .snav{overflow:visible}
.inner.on .back{max-width:100%;padding-left:2px}
.inner.on .back:hover b{transform:none}
.inner.on .art{position:relative !important;inset:auto !important;left:auto !important;right:auto !important;top:auto !important;bottom:auto !important;overflow:visible !important;min-height:100vh;transform:none !important;padding:28px 36px 64px 8px;box-sizing:border-box}
.inner.on .rail{display:none}
@media (max-width:900px){
  .view.inner.on{grid-template-columns:1fr}
  .inner.on .side2{position:relative !important;height:auto;max-height:none;padding:22px max(24px, env(safe-area-inset-left, 0px) + 16px) 16px}
  .inner.on .art{padding:8px max(24px, env(safe-area-inset-right, 0px) + 16px) 48px}
}

/* Play button morphs with the nav on home <-> inner (only the visible one is named) */
:root{view-transition-name:none}
@view-transition{navigation:auto}
.home.on .acts .cta.play2,.inner.on .side2 > a.cta.big{view-transition-name:xp-play-btn}
::view-transition-group(xp-play-btn){animation-duration:.5s;animation-timing-function:cubic-bezier(.2,.8,.2,1)}
.home.toinner .copy .top{opacity:1}
.home.toinner .copy .top > :not(.acts){opacity:0;transition:opacity .3s ease}
.side2 > a.cta.big{transform-origin:0 0}
"""
    s = s.replace(".home .line{display:none}", "")
    s = s.replace('<th class="ping">Ping</th>', '<th class="ping">Ping / Location</th>', 1)
    s = s.replace("</style>", extra + "\n</style>", 1)
    assert "Multiplayer space action since 1991" in s
    assert "view inner ed" in s
    assert "Ping / Location" in s
    assert "html:has(.inner.on)" in s
    return s


def head_for(path: str, title: str, desc: str) -> str:
    canon = "https://www.xpilot.org" + (path if path != "/" else "/")
    og = "https://www.xpilot.org/shared/bg/ship_with_hud.png"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{htmlmod.escape(title)}</title>
<meta name="description" content="{htmlmod.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="xpilot.org">
<meta property="og:title" content="{htmlmod.escape(title)}">
<meta property="og:description" content="{htmlmod.escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{htmlmod.escape(title)}">
<meta name="twitter:description" content="{htmlmod.escape(desc)}">
<link rel="icon" href="/shared/favicon.ico" sizes="48x48">
<link rel="icon" type="image/svg+xml" href="/shared/favicon.svg">
<link rel="apple-touch-icon" href="/shared/apple-touch-icon.png">
"""


def split_style_body(html: str) -> tuple[str, str]:
    m = re.search(r"<style>(.*?)</style>", html, re.S)
    assert m, "no style block"
    style = m.group(0)
    body = html[html.find("<body>"):]
    return style, body


def js_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def redirect_page(dest: str, preserve_hash: bool) -> str:
    if preserve_hash:
        js = "var t=%s;if(location.hash)t=t.split('#')[0]+location.hash;location.replace(t);" % js_str(dest)
        refresh = dest
    else:
        js = "location.replace(%s);" % js_str(dest)
        refresh = dest
    canon = dest if dest.startswith("http") else "https://www.xpilot.org" + dest
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="refresh" content="0;url={htmlmod.escape(refresh, quote=True)}">
<link rel="canonical" href="{htmlmod.escape(canon, quote=True)}">
<title>Redirecting\u2026</title>
<script>{js}</script>
</head>
<body>
<p>This page has moved to <a href="{htmlmod.escape(dest, quote=True)}">{htmlmod.escape(dest)}</a>.</p>
</body>
</html>
"""


def page_404(style: str) -> str:
    return head_for("/404", "Not found — XPilot", "This page was not found on xpilot.org.") + style + """</head>
<body>
<div id="app" style="padding:48px 32px;max-width:40rem;margin:0 auto">
  <p style="font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#8e99ad">404</p>
  <h1 style="margin:8px 0 0;font-size:28px">This page is not here.</h1>
  <p style="margin:12px 0 0;color:#cbd5e1">It may have moved when the site was updated. Try the home page, or jump into a live game.</p>
  <p style="margin:22px 0 0"><a href="/">xpilot.org</a> &nbsp; <a class="xl" href="https://play.xpilot.org/">Server list at play.xpilot.org</a></p>
</div>
</body>
</html>
"""



def initial_view(body: str, kind: str) -> str:
    body = body.replace('class="view home on"', 'class="view home"')
    body = body.replace('class="view inner ed on"', 'class="view inner ed"')
    body = body.replace('class="view lobby on"', 'class="view lobby"')
    if kind == "home":
        body = body.replace('class="view home"', 'class="view home on"', 1)
    else:
        body = body.replace('class="view inner ed"', 'class="view inner ed on"', 1)
    return body


def write_pages(html: str) -> None:
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    style, body = split_style_body(html)
    for kind, path, title, desc in PAGES:
        doc = head_for(path, title, desc) + style + "</head>\n" + initial_view(body, kind)
        if path == "/":
            dest = DIST / "index.html"
        else:
            dest = DIST / path.strip("/") / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(doc)
        print("wrote", dest.relative_to(DIST), dest.stat().st_size)
    (DIST / "404.html").write_text(page_404(style))
    for rel, dest, preserve in REDIRECTS:
        p = DIST / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(redirect_page(dest, preserve))
    (DIST / "_redirects").write_text(CF_REDIRECTS)
    (DIST / "_headers").write_text(
        "/shared/*\n  Cache-Control: public, max-age=86400\n"
        "/community/matches/*\n  Cache-Control: public, max-age=86400\n"
    )


def sync_htdocs() -> None:
    for src in DIST.rglob("*"):
        if src.is_dir():
            continue
        rel = src.relative_to(DIST)
        dest = HTDOCS / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
        print("install", rel)
    required = [
        "community/matches/2-left-bounce-down-left-113.xpr.gz",
        "community/matches/BM_obi_vs_adamel.xpr.gz",
        "about/authors.png",
        "community/clubhouse.jpg",
        "about/identity/templates/blank_128x128.png",
        "about/identity/templates/blank_240x240.png",
        "shared/favicon.ico",
        "shared/favicon.svg",
        "shared/apple-touch-icon.png",
        "shared/css/site.css",
        "shared/bg/ship_with_hud.png",
        "FAQ.html",
        "NM/index.html",
        "project/index.html",
        "project/index.php",
        "home/meta_listing.png",
    ]
    missing = [r for r in required if not (HTDOCS / r).exists()]
    if missing:
        raise SystemExit("missing required legacy files: " + ", ".join(missing))
    home = (HTDOCS / "index.html").read_text()
    assert "Multiplayer space action since 1991" in home
    assert ".home .line{display:none}" not in home
    assert "ACTIVE" not in home
    assert "view inner ed" in home
    assert 'class="view home on"' in home
    gp = (HTDOCS / "gameplay" / "index.html").read_text()
    assert "https://github.com/kekyo/xpilot-infinity" in gp
    assert "XPilot Infinity" in gp
    assert 'class="view inner ed on"' in gp
    assert 'class="view home on"' not in gp
    assert "html:has(.inner.on)" in gp
    assert 'class="view lobby"' not in home
    assert 'data-go="lobby"' not in home
    assert 'href="/play/' not in home
    assert 'href="https://play.xpilot.org/"' in home
    assert "Play in browser" in home
    assert "is live: a native browser client" in home
    assert 'class="announce"' in home
    assert "/about/#xp-updates" in home
    assert "/modern/" in home
    assert "How is this possible?" in home
    assert 'data-anchor="pg-modern">How is this possible?</a>' in home
    assert 'data-anchor="pg-modern">Modern</a>' in home
    assert 'data-anchor="modern-protocols">web protocols</a>' in home
    assert 'data-anchor="browser-play">web apps</a>' in home
    assert 'data-anchor="xp-maintainers">maintainers</a>' in home
    assert "/modern/#modern-protocols" in home
    assert "/modern/#browser-play" in home
    assert "/modern/#xp-maintainers" in home
    assert "/development/#xp-protocols" in home
    assert "font-weight:600" in home
    assert "#f1f5f9" in home
    assert "margin-top:24px" in home
    assert "view-transition-name:xp-play-btn" in home
    assert "view-transition-name:xp-play-btn" in gp
    about = (HTDOCS / "about" / "index.html").read_text()
    assert "How XPilot began, who wrote it, and what happened next." in about
    assert "Identity guide" not in about and "Classic colors" not in about and "colours" not in about
    assert "https://en.wikipedia.org/wiki/Gravitar" in about and "https://en.wikipedia.org/wiki/Gravity_Force" in about and "Asteroids_(video_game)" in about
    assert "Bert Gijsbers" in about
    assert "https://github.com/birgander2/Xpilot-TNG" in about and "Sri Synadasti (birgander2)" in about
    assert "https://github.com/kekyo/xpilot-infinity" in about
    assert "XPilot Infinity 5.4.0" in about
    assert "XPilot JS 0.5, direct WebTransport, and a new HTTPS meta server" in about
    assert "1 December 2026" in about
    assert "https://github.com/xpilot-org/xpilot-js" in about
    assert "https://github.com/xpilot-org/xpilot-web/tree/main/sidecar" in about
    assert "https://github.com/xpilot-org/xpilot-edge" not in about
    assert "https://github.com/xpilot-org/xpilot-meta" in about
    assert "https://github.com/xpilot-org/xpilot-servers" not in about
    assert "https://github.com/pithings/unkernel" in about
    assert "https://github.com/kekyo/xpilot-infinity" in about
    assert "https://meta2.xpilot.org/v1/servers.json" in about
    assert "December 2026" in about and "xpilot-edge" in about
    assert "How is this possible?" in about
    modern = (HTDOCS / "modern" / "index.html").read_text()
    import re as _re
    def _art(html, name):
        m = _re.search(r'<article class="page" data-page="%s"[^>]*>.*?</article>' % name, html, _re.S)
        assert m, name
        return m.group(0)
    modern_art = _art(modern, "modern")
    assert 'class="view inner ed on"' in modern
    assert 'class="view home on"' not in modern
    assert "<title>Bringing XPilot to the web era</title>" in modern
    assert '<h1 class="pg">Bringing XPilot to the web era</h1>' in modern_art
    assert '<h1 class="pg">How is this possible?</h1>' not in modern_art
    assert "XPilot was built in 1991, before the web even existed. The game clients and servers:" in modern_art
    assert '<p class="body">XPilot was built in 1991, before the web even existed.' in modern_art and '<p class="lede">XPilot was built' not in modern_art
    assert "make rich use of protocols and ports" in modern_art and "primarily built for Unix workstations" in modern_art and "predate modern transport encryption" in modern_art
    assert "</a> is an effort to modernize XPilot for the web era, making it easy to host and play while being more secure and interoperable" in modern_art and "The goal is now" not in modern_art and "addresses this without breaking" not in modern_art
    assert "The problems" not in modern_art
    assert "Where it falls short today" not in modern_art
    assert "How 2026 builds on it" not in modern_art
    assert modern_art.find("predate modern transport encryption") < modern_art.find('class="pillars"')
    assert modern_art.count('</a></b> — <span class="pdesc">') == 2
    assert "What was wrong" not in modern_art
    assert "How 2026 fixes it" not in modern_art
    assert "predate modern transport encryption" in modern_art
    assert "daily DNS re-lookup" in modern_art
    assert "list-style: disc outside" in modern
    assert 'class="plain points"' in modern_art
    assert "easy to play and easy to host" not in modern
    assert "before the web even existed" in modern_art
    assert "XPilot Web 0.5" not in modern_art
    assert "Align protocols with modern standards" in modern_art
    assert "Leverage modern browsers for fast, easy play" in modern_art
    assert "Web protocols" in modern_art
    assert "move from unencrypted TCP/UDP meta and raw ephemeral UDP ports to HTTPS, WebTransport, and WebSocket" in modern_art
    assert "four repos" not in modern_art and "Two parts</h3>" in modern_art and "xpilot-edge</a></b> — a drop-in sidecar" in modern_art
    assert "Web apps" in modern_art
    assert "pilot accounts" in modern_art
    assert "ship editor" in modern_art
    assert "map editor" in modern_art
    assert "auto-rotating 13-day pinned ECDSA" in modern
    assert "https://github.com/xpilot-org/xpilot-web" in modern
    assert "https://github.com/xpilot-org/xpilot-js" in modern
    assert "https://github.com/xpilot-org/xpilot-web/tree/main/sidecar" in modern
    assert "https://github.com/xpilot-org/xpilot-edge" not in modern
    assert "XPilot Web" not in modern_art
    assert "https://github.com/xpilot-org/xpilot-meta" in modern
    assert "https://github.com/xpilot-org/xpilot-play" in modern
    assert "https://github.com/xpilot-org/xpilot-servers" not in modern
    assert "https://github.com/xpilot-org/xpilot-infra" not in modern
    assert "https://github.com/xpilot-org/xpilot-meta-classic" not in modern
    assert "https://github.com/xpilot-org/xpilot-classic" in modern
    assert "https://github.com/pithings/unkernel" in modern
    assert "https://meta2.xpilot.org/v1/servers.json" in modern
    assert "/development/#xp-protocols" in modern
    assert 'id="modern-protocols"' in modern_art
    assert 'id="browser-play"' in modern_art
    assert "Vision and roadmap" not in modern_art
    assert "Why now." not in modern_art
    assert modern_art.find('id="modern-protocols"') < modern_art.find("Old Architecture (1991")
    assert modern_art.find("Old Architecture (1991") < modern_art.find('id="browser-play"')
    assert modern_art.find('id="browser-play"') < modern_art.find('id="xp-maintainers"')
    assert modern_art.find('data-anchor="modern-protocols"') < modern_art.find('data-anchor="browser-play"')
    assert "POST /v1/heartbeat" in modern_art
    assert "GET /v1/servers.json" in modern_art
    assert "daily DNS re-lookup" in modern_art
    assert "single-binary" in modern_art
    assert "built-in transport" in modern_art
    assert "optional sidecar" in modern_art
    assert "no sidecar" in modern_art
    assert "Modern clients" in modern_art
    assert "Classic &amp; NG desktop" in modern_art
    assert "Desktop clients" in modern_art
    assert "XPilot JS speaks" in modern_art
    assert "0.5.5" not in modern_art
    assert "native desktop, mobile, or custom" in modern_art
    assert "Why WebTransport over WebSocket?" in modern_art
    assert "head-of-line blocking" in modern_art
    assert "serverCertificateHashes" in modern_art
    assert "True UDP-like datagrams" in modern_art
    assert modern_art.find('id="xp-https-meta"') < modern_art.find('id="xp-transport"')
    assert modern_art.find('id="xp-transport"') < modern_art.find("Why WebTransport over WebSocket?")
    assert modern_art.find("Why WebTransport over WebSocket?") < modern_art.find('id="browser-play"')
    assert "ship-shape editor" not in modern_art
    assert "home for pilot accounts" in modern_art
    assert "/development/#xp-forks" in modern_art
    assert "https://github.com/xpilot-org/xpilot-web/tree/main/patches" in modern_art
    assert "xpilot-meta/patches" not in modern_art
    assert "classic-4.5.5-https-meta.patch" in modern_art
    assert "ng-https-meta.patch" in modern_art
    assert "tng-https-meta.patch" in modern_art
    assert "infinity-https-meta-and-multiorigin.patch" in modern_art
    assert 'viewBox="0 0 720 ' in modern_art
    assert 'viewBox="0 0 1000 ' not in modern_art
    assert "class=\"pillars\"" in modern_art or 'class="pillars"' in modern_art
    assert "xpilot-infinity-v1" in modern_art
    assert 'id="xp-maintainers"' in modern_art
    assert "For maintainers: how to upgrade" in modern_art
    assert "Zero code changes" in modern_art
    assert "Happy to help" in modern_art
    assert "Single port" in modern_art
    assert "4433" in modern_art
    assert "-clientPortStart" in modern_art
    assert "-clientPortEnd" in modern_art
    assert "Zero-config TLS on raw IPs" in modern_art
    assert "/info" in modern_art
    assert "Listed with its transports" in modern_art
    assert "Built-in HTTPS meta heartbeats" not in modern_art
    assert "https://meta.xpilot.org" in modern_art
    assert "https://meta2.xpilot.org" in modern_art
    assert "just as classic XPilot always queried both meta servers" in modern_art
    assert "HTTPS Meta API v1" in modern_art
    assert "Query both hosts" in modern_art
    assert "Switch to HTTPS meta" in modern_art
    assert "Switch to HTTPS Meta2" not in modern_art
    assert "Dual transport and localhost isolation" in modern_art
    assert "127.0.0.1" in modern_art
    assert "-webOrigin" in modern_art
    assert modern_art.find('id="xp-unkernel"') < modern_art.find('id="xp-maintainers"')
    assert modern_art.find('id="xp-maintainers"') < modern_art.find('id="xp-repos"')
    assert "end of 2027" in modern_art
    assert "Two paths to a game server" not in modern_art
    assert '<h2 class="pg" id="xp-infinity"' not in modern_art
    assert "Transports in the C server" not in modern_art
    assert "href=\"https://play.xpilot.org/\"" in modern
    assert "Old Architecture (1991–2025)" in modern
    assert "XPilot was built in 1991," in modern and "built in 1992" not in modern and "(1992" not in modern
    assert "New Architecture" in modern and "(2026)" not in modern_art and "2026:" not in modern_art
    assert 'class="archs"' in modern
    assert 'class="arch-wide"' in modern
    assert 'class="arch-narrow"' in modern
    assert "until the end of 2027" in modern
    assert "3–6 month" not in modern
    dev = (HTDOCS / "development" / "index.html").read_text()
    dev_art = _art(dev, "development")
    assert "https://github.com/kekyo/xpilot-infinity" in dev_art
    assert "Kouji Matsui (kekyo)" in dev_art
    assert "xpilot-infinity-v1" in dev_art
    assert "15347" in dev_art
    assert "30-second session resumption" in dev_art
    assert "Emscripten WASM" in dev_art
    assert "0x4F15" in dev_art
    assert "SDL3, OpenGL 3.3, OpenAL" in dev_art
    assert "retire raw UDP meta by the end of 2027" in dev
    assert "3–6 month" not in dev
    assert "until the end of 2027" in about
    assert "3–6 month" not in about
    for pg_ in (home, gp, about, modern):
        assert 'class="chip' not in pg_ and "Mostly for historical interest" not in pg_ and 'class="rh"' not in pg_
        assert '<div class="intro">' not in pg_
        assert "summary::-webkit-details-marker{display:none}" in pg_
    assert "Where XPilot came from, who made it" not in about
    assert "A game first written in 1991" not in about
    assert "Read the origin story and the authors" not in about
    playp = (HTDOCS / "play" / "index.html").read_text()
    assert "https://play.xpilot.org/" in playp
    assert "location.replace" in playp
    redir = (HTDOCS / "_redirects").read_text()
    assert "/play https://play.xpilot.org/ 301" in redir
    assert "/play/ https://play.xpilot.org/ 301" in redir
    assert "data-style=" not in home
    assert "data-swap" not in home
    assert "Prototype states" not in home
    print("htdocs sync ok")


def main() -> None:
    compile_ts()
    html = run_base_build()
    html = rewrite_links(html)
    html = add_family_ids(html)
    html = make_stage_link(html)
    html = polish_css(html)
    html = strip_lobby(html)
    if "data-style=" in html:
        raise SystemExit("style switcher still present")
    if 'class="view lobby"' in html:
        raise SystemExit("lobby markup still present")
    if 'data-go="lobby"' in html:
        raise SystemExit("data-go=lobby still present")
    if 'href="/play/' in html:
        raise SystemExit("internal /play/ href still present")
    write_pages(html)
    sync_htdocs()


if __name__ == "__main__":
    main()
