import json, os, html
import os.path as _p; D = _p.dirname(_p.dirname(_p.abspath(__file__)))
GROUPS = [
  dict(id="classic", name="Classic", sub="4.5.x · classic 4.5.5 client", servers=[
    dict(map="Tournament", host="157.230.15.236", port=15345, ver="4.5.5", users=0, bases=9, ping=2),
    dict(map="Hemet Petroglyph from Maze Sto", host="xpilot.terminus-games.org", port=15345, ver="4.5.4", users=0, bases=25, ping=15),
    dict(map="New Dark Hell", host="xpilot.netarbeiter.com", port=15345, ver="4.5.5", users=0, bases=16, ping=76),
    dict(map="XPilot-Tournament Map (Bloods", host="xpilot.sschwss.cloud", port=15345, ver="4.5.5", users=0, bases=8, ping=97)]),
  dict(id="ng", name="XPilot NG / TNG", sub="4.7.x ng · 5.x tng · NG client", servers=[
    dict(map="The Killing Field", host="maximegalon.chickenkiller.com", port=15345, ver="5.1.0tng", users=0, bases=22, ping=114),
    dict(map="New Dark Hell-Next Generation", host="pguhl2.nine.ch", port=15345, ver="4.7.3ng", users=0, bases=16, ping=107),
    dict(map="Grand Prix II", host="maximegalon.chickenkiller.com", port=15346, ver="5.1.0tng", users=0, bases=14, ping=114),
    dict(map="Blood's vs Smartbots", host="maximegalon.chickenkiller.com", port=15347, ver="5.1.0tng", users=0, bases=10, ping=112)]),
  dict(id="bp", name="BloodsPilot", sub="BloodsPilot client", servers=[]),
]
KEYS = [("A","turn left"),("S","turn right"),("Shift","thrust"),("Enter","fire"),("Space","shield"),("F","refuel"),("M","message"),("Quit","leave server")]
SHIP = "M0,-16 L11,12 L0,6 L-11,12 Z"
PILOT = "CosmicWolf"
NEWS = [
  ("November 2026", "XPilot is back online", "meta.xpilot.org and meta2.xpilot.org list the running games again, and you can play right in your browser."),
  ("November 2026", "Source moved to GitHub", "From CVS on SourceForge to git, with the full history back to 1992: github.com/xpilot-org/xpilot."),
  ("January 2010", "XPilot Classic 4.5.5 released", "This release reflects the changed IP of the meta servers."),
]
LINES = [
  ("Classic", "Conservative gameplay, the original line", "XPilot Core Team"),
  ("XPilot NG", "Polygon maps, textures, higher frame rates", "Uoti Urpala"),
  ("BloodsPilot", "Tuned for Bloods Music team play", "Peter Majorin, Kristian Söderblom, Piotr Kamisiński"),
  ("XPilot5", "Rewritten in C++", "Dick Balaska"),
  ("XPilot-AI", "Library for robot pilots", "Gary B. Parker, Matt Parker"),
]
def h(s): return html.escape(str(s))
def write(direction, name, body, css, fonts, extra_head=""):
    os.makedirs(f"{D}/{direction}", exist_ok=True)
    f = "&".join("family="+x for x in fonts)
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><title>XPilot — {name}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?{f}&display=block" rel="stylesheet">
<link rel="stylesheet" href="style.css">{extra_head}</head><body class="pg-{name}">{body}</body></html>"""
    open(f"{D}/{direction}/{name}.html","w").write(doc)
    open(f"{D}/{direction}/style.css","w").write(css)
