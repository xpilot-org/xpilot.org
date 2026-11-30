import sys; sys.path.insert(0,'common'); from common import *
DIR="1-phosphor"
CSS = r"""
:root{--bg:#030806;--panel:#06110b;--g:#5dff9a;--g2:#2fd172;--dim:#1d5a37;--faint:#0e2a1a;--amber:#ffb84d;--txt:#b9f5cf;--mono:'JetBrains Mono',monospace;--disp:'VT323',monospace}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;background:radial-gradient(ellipse at 50% 0%,#0a1f13 0%,var(--bg) 60%);color:var(--txt);font:14px/1.6 var(--mono);overflow:hidden}
body::after{content:"";position:fixed;inset:0;pointer-events:none;background:repeating-linear-gradient(0deg,rgba(0,0,0,.18) 0 1px,transparent 1px 3px);mix-blend-mode:multiply}
a{color:var(--g);text-decoration:none}
.nav{height:52px;display:flex;align-items:center;gap:28px;padding:0 40px;border-bottom:1px solid var(--faint);background:rgba(3,8,6,.85)}
.nav .logo{font:28px var(--disp);color:var(--g);text-shadow:0 0 12px rgba(93,255,154,.6);letter-spacing:2px;display:flex;gap:10px;align-items:center}
.nav .prompt{color:var(--dim)}
.nav a.i{color:#7fbf98;font-size:13px}.nav a.i.on{color:var(--g);text-shadow:0 0 8px rgba(93,255,154,.5)}
.nav a.i.on::before{content:"> "}
.nav .sp{flex:1}
.nav .stat{font-size:12px;color:var(--dim)}.nav .stat b{color:var(--g);font-weight:500}
.btn{display:inline-flex;align-items:center;gap:10px;border:1px solid var(--g);color:var(--g);padding:10px 22px;font:500 14px var(--mono);letter-spacing:1px;text-transform:uppercase;box-shadow:0 0 0 1px rgba(93,255,154,.15),0 0 24px rgba(93,255,154,.18) inset}
.btn.solid{background:var(--g);color:#02140a;box-shadow:0 0 28px rgba(93,255,154,.45)}
.btn.sm{padding:4px 0;width:58px;justify-content:center;font-size:12px}
.io .btn.sm{width:auto;padding:4px 12px}
.title .cursor{width:.32em;height:.62em;vertical-align:0;margin-left:10px}
.cursor{display:inline-block;width:.6em;height:1em;background:var(--g);vertical-align:-2px;animation:b 1s steps(1) infinite;box-shadow:0 0 8px var(--g)}
/* home */
.hero{display:grid;grid-template-columns:1.1fr .9fr;gap:40px;padding:70px 90px 40px;align-items:center}
.kick{color:var(--amber);font-size:13px;letter-spacing:2px;text-transform:uppercase}
.title{font:150px/0.85 var(--disp);color:var(--g);text-shadow:0 0 6px rgba(93,255,154,.9),0 0 40px rgba(93,255,154,.35);margin:14px 0 18px;letter-spacing:4px}
.lede{font-size:17px;color:var(--txt);max-width:560px}
.lede em{color:var(--g);font-style:normal}
.ctas{display:flex;gap:16px;margin-top:30px;align-items:center}
.ctas .note{font-size:12px;color:var(--dim)}
.scope{border:1px solid var(--faint);border-radius:18px;aspect-ratio:1.2;position:relative;background:radial-gradient(circle at 50% 50%,#0b2716,#040c07 70%);box-shadow:0 0 60px rgba(93,255,154,.08) inset;overflow:hidden}
.scope svg{position:absolute;inset:0;width:100%;height:100%}
.scope .lbl{position:absolute;left:18px;top:14px;font-size:11px;color:var(--dim);letter-spacing:1px}
.scope .lbl2{position:absolute;right:18px;bottom:14px;font-size:11px;color:var(--g2)}
.strip{display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin:10px 90px;border:1px solid var(--faint)}
.strip>div{padding:22px 26px;border-right:1px solid var(--faint)}.strip>div:last-child{border:0}
.strip h3{font:26px var(--disp);color:var(--g);letter-spacing:1px;font-weight:400}
.strip p{font-size:13px;color:#8fcfa8;margin-top:4px}
.strip .meta{color:var(--amber);font-size:11px;letter-spacing:1px;text-transform:uppercase}
/* screen */
.stage{display:grid;grid-template-columns:1fr 230px;gap:28px;padding:26px 40px 0;height:calc(100% - 52px)}
.screen{position:relative;border:1px solid #1a4a2e;border-radius:22px;background:var(--panel);box-shadow:0 0 0 6px #04100a,0 0 0 7px #133a24,0 0 80px rgba(93,255,154,.08),inset 0 0 120px rgba(0,0,0,.6);overflow:hidden;height:810px}
.screen .bar{display:flex;justify-content:space-between;padding:12px 22px;font-size:11px;color:var(--dim);letter-spacing:1px;border-bottom:1px solid var(--faint)}
.screen .bar b{color:var(--g);font-weight:500}
.side h4{font:22px var(--disp);color:var(--g);font-weight:400;margin:4px 0 8px;letter-spacing:1px}
.side p{font-size:12px;color:#7fbf98;margin-bottom:16px}
.side .k{display:flex;align-items:center;gap:12px;margin:7px 0;font-size:12px;color:#8fcfa8}
.side kbd{min-width:52px;text-align:center;border:1px solid var(--dim);border-bottom-width:3px;border-radius:5px;padding:2px 6px;color:var(--g);font:12px var(--mono)}
.list{padding:22px 34px}
.pilot{display:flex;align-items:center;gap:14px;margin-bottom:20px;font-size:13px;color:#8fcfa8}
.pilot .in{border:1px solid var(--dim);padding:6px 14px;color:var(--g);min-width:240px;background:#03100a}
.pilot .count{margin-left:auto;color:var(--dim)}.pilot .count b{color:var(--g);font-weight:500}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:22px}
.grp{border:1px solid var(--faint);border-radius:10px;overflow:hidden}
.grp .gh{display:flex;align-items:baseline;gap:10px;padding:10px 16px;background:#0a1d12;border-bottom:1px solid var(--faint)}
.grp .gh h3{font:24px var(--disp);color:var(--g);font-weight:400;letter-spacing:1px}
.grp .gh span{font-size:11px;color:var(--dim)}.grp .gh .n{margin-left:auto;color:var(--g2)}
.row{display:grid;grid-template-columns:minmax(0,1fr) 40px 52px 58px;align-items:center;gap:8px;padding:9px 14px;border-bottom:1px dashed #0f2a1a}
.row:last-child{border:0}
.row .m{color:#d6ffe4;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.row .hst{display:block;font-size:11px;color:var(--dim);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.row .p,.row .pg{text-align:right;font-size:12px;color:#8fcfa8}
.row.hi{background:rgba(93,255,154,.06)}
.empty{padding:14px 16px;font-size:12px;color:var(--dim)}
.io{display:flex;align-items:center;gap:14px;padding:14px 16px;font-size:12px;color:#8fcfa8}
.io .btn{margin-left:auto}
.game{padding:16px 22px;display:flex;justify-content:center}
.game img{height:740px;border-radius:6px;filter:saturate(.95) contrast(1.05);box-shadow:0 0 40px rgba(80,140,255,.15)}
.foot{position:absolute;left:0;right:0;bottom:0;display:flex;gap:26px;padding:12px 22px;border-top:1px solid var(--faint);font-size:11px;color:var(--dim)}.foot b{color:var(--g);font-weight:500}
@keyframes b{50%{opacity:0}}
"""
def nav(on):
    items=["play","servers","learn","develop","community","about"]
    return f"""<div class="nav"><div class="logo"><svg width="22" height="24" viewBox="-13 -18 26 32"><path d="{SHIP}" fill="none" stroke="#5dff9a" stroke-width="2"/></svg>XPILOT</div>
<span class="prompt">~/</span>{''.join(f'<a class="i{" on" if i==on else ""}">{i}</a>' for i in items)}<span class="sp"></span>
<span class="stat">meta.xpilot.org · <b>8</b> servers up</span></div>"""
def scope():
    walls = "M40,330 L120,250 L200,250 L240,210 L330,210 L360,240 L460,240 L500,190 L560,190 L560,400 L40,400 Z"
    return f"""<div class="scope"><span class="lbl">RADAR · TOURNAMENT · 80×80</span><span class="lbl2">● LIVE 2 ms</span>
<svg viewBox="0 0 600 500"><defs><filter id="gl"><feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<pattern id="gr" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#0e2a1a"/></pattern></defs>
<rect width="600" height="500" fill="url(#gr)"/><circle cx="300" cy="230" r="170" fill="none" stroke="#123b23"/><circle cx="300" cy="230" r="90" fill="none" stroke="#123b23"/>
<g filter="url(#gl)" fill="none" stroke="#5dff9a" stroke-width="1.6"><path d="{walls}"/><path d="M80,90 L150,60 L200,90 L170,140 L100,140 Z"/>
<g transform="translate(300,150) rotate(28) scale(2.4)"><path d="{SHIP}"/></g><path d="M330,180 L420,110" stroke-dasharray="3 6" stroke="#ffb84d"/>
<g transform="translate(470,100) rotate(-120) scale(1.6)" stroke="#ffb84d"><path d="{SHIP}"/></g></g>
<g fill="#5dff9a">{''.join(f'<circle cx="{x}" cy="{y}" r="1.2"/>' for x,y in [(60,40),(520,60),(430,300),(90,200),(250,90),(540,140),(380,40),(160,300)])}</g></svg></div>"""
home = nav("play") + f"""<section class="hero"><div><div class="kick">Multiplayer space action · since 1991</div>
<div class="title">XPILOT<span class="cursor"></span></div>
<p class="lede">Thrust, shields and <em>real physics</em> on a 2D battlefield shared with pilots around the world. The original X11 game, now <em>playable in your browser</em>: classic 4.5.5, NG and BloodsPilot clients built from source.</p>
<div class="ctas"><a class="btn solid">▶ Play now</a><a class="btn">Download 4.5.5</a><span class="note">desktop + keyboard · ~14 MB first load</span></div></div>{scope()}</section>
<div class="strip">{''.join(f'<div><div class="meta">{d}</div><h3>{t}</h3><p>{b}</p></div>' for d,t,b in NEWS)}</div>"""
def rows(g):
    if not g["servers"]: return '<div class="empty">// no BloodsPilot servers answering right now</div>'
    return ''.join(f'<div class="row{" hi" if i==0 and g["id"]=="classic" else ""}"><div><span class="m">{h(s["map"])}</span><span class="hst">{s["host"]}:{s["port"]} · {s["ver"]}</span></div><span class="p">0/{s["bases"]}</span><span class="pg">{s["ping"]} ms</span><a class="btn sm">Join</a></div>' for i,s in enumerate(g["servers"]))
def grp(g): return f'<div class="grp"><div class="gh"><h3>{g["name"]}</h3><span>{g["sub"]}</span><span class="n">{len(g["servers"])} up</span></div>{rows(g)}</div>'
side_servers = """<div class="side"><h4>Pick a server</h4><p>Each group joins with its own client, built from source and running inside this page.</p><p>Ping is measured from play.xpilot.org, not from your computer.</p><p>Servers that stop answering for 5 minutes are hidden.</p><h4>Needs</h4><p>Desktop browser and a keyboard. About 14 MB on first load.</p></div>"""
servers = nav("servers") + f"""<div class="stage"><div class="screen"><div class="bar"><span>META ▸ <b>meta.xpilot.org:4401</b></span><span>updated every 60 s</span></div><div class="list">
<div class="pilot">Pilot name <span class="in">{PILOT}<span class="cursor"></span></span><span class="count"><b>8</b> online · 11 hidden</span></div>
<div class="cols"><div style="display:grid;gap:22px;align-content:start">{grp(GROUPS[0])}{grp(GROUPS[2])}</div><div style="display:grid;gap:22px;align-content:start">{grp(GROUPS[1])}
<div class="grp"><div class="gh"><h3>xpilot.io</h3><span>separate game</span></div><div class="io">An XPilot-style browser game with its own servers. <a class="btn sm">Open ↗</a></div></div></div></div></div><div class="foot"><span><b>↑↓</b> select</span><span><b>Enter</b> join</span><span><b>/</b> filter</span><span style="margin-left:auto">BloodsPilot servers appear here when one registers with the meta</span></div></div>{side_servers}</div>"""
keys = ''.join(f'<div class="k"><kbd>{k}</kbd>{v}</div>' for k,v in KEYS)
game = nav("servers") + f"""<div class="stage"><div class="screen"><div class="bar"><span>CONNECTED ▸ <b>Tournament</b> · 157.230.15.236:15345 · classic 4.5.5</span><span><b>2 ms</b> · <a style="color:#ffb84d">[esc] leave</a></span></div>
<div class="game"><img src="../common/game.png"></div></div><div class="side"><h4>Controls</h4>{keys}<h4 style="margin-top:22px">Server</h4><p>Tournament by Ken Ronny Schouten · 80×80 · 9 bases</p></div></div>"""
for n,b in [("home",home),("servers",servers),("game",game)]: write(DIR,n,b,CSS,["JetBrains+Mono:wght@400;500;700","VT323"])
