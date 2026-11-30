import sys; sys.path.insert(0,'common'); from common import *
DIR="5-flight-manual"
CSS = r"""
:root{--paper:#f3eee3;--ink:#16295e;--ink2:#4b5b86;--rule:#c7cfdf;--red:#d23a2a;--cond:'Barlow Condensed',sans-serif;--mono:'IBM Plex Mono',monospace;--serif:'Source Serif 4',serif}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;overflow:hidden;background:var(--paper);color:var(--ink);font:15px/1.55 var(--serif)}
body{background-image:linear-gradient(rgba(22,41,94,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(22,41,94,.06) 1px,transparent 1px);background-size:24px 24px}
.nav{display:flex;align-items:stretch;height:58px;border-bottom:2px solid var(--ink);margin:0 40px;background:var(--paper)}
.nav .logo{display:flex;align-items:center;gap:10px;font:700 24px var(--cond);letter-spacing:3px;padding-right:26px;border-right:1px solid var(--ink)}
.nav .logo small{font:500 11px var(--mono);letter-spacing:1px;color:var(--ink2)}
.nav a{display:flex;align-items:center;gap:6px;padding:0 18px;font:600 15px var(--cond);letter-spacing:1.5px;text-transform:uppercase;border-right:1px solid var(--rule)}
.nav a i{font:500 10px var(--mono);font-style:normal;color:var(--ink2)}
.nav a.on{background:var(--ink);color:var(--paper)}.nav a.on i{color:#9fb0d8}
.nav .sp{flex:1}.nav .rev{display:flex;align-items:center;font:11px var(--mono);color:var(--ink2);letter-spacing:1px}
.btn{display:inline-flex;align-items:center;gap:10px;padding:11px 22px;font:700 16px var(--cond);letter-spacing:2px;text-transform:uppercase;border:2px solid var(--ink);color:var(--ink);background:var(--paper)}
.btn.red{background:var(--red);border-color:var(--red);color:#fff;box-shadow:4px 4px 0 var(--ink)}
.btn.sm{padding:3px 12px;font-size:13px;letter-spacing:1.5px;border-width:1.5px}
.sec{font:500 11px var(--mono);letter-spacing:2px;color:var(--red);text-transform:uppercase}
h1{font:800 168px/.82 var(--cond);letter-spacing:-2px;margin:18px 0 10px}
h2{font:700 30px var(--cond);letter-spacing:1px;text-transform:uppercase}
.home{display:grid;grid-template-columns:1fr 1fr;gap:50px;padding:40px 80px 0}
.lede{font-size:18px;max-width:520px;margin:12px 0 26px}
.ctas{display:flex;gap:16px;align-items:center}.ctas small{font:11px var(--mono);color:var(--ink2)}
.fig{border:1.5px solid var(--ink);background:rgba(243,238,227,.7);position:relative;padding:18px}
.fig .cap{position:absolute;left:18px;bottom:12px;font:11px var(--mono);letter-spacing:1px}
.fig .cap b{color:var(--red)}
.below{display:grid;grid-template-columns:1.25fr 1fr;gap:50px;padding:26px 80px}
table.t{width:100%;border-collapse:collapse;margin-top:8px}
table.t td,table.t th{padding:7px 10px 7px 0;border-bottom:1px solid var(--rule);text-align:left;vertical-align:top;font-size:14px}
table.t th{font:500 10.5px var(--mono);letter-spacing:1.5px;text-transform:uppercase;color:var(--ink2);border-bottom:1.5px solid var(--ink)}
table.t td.mono{font:12.5px var(--mono)}
table.t td.n{text-align:right;font:13px var(--mono);white-space:nowrap}
table.t tr.sel td{background:rgba(210,58,42,.08)}
/* servers */
.sv{padding:30px 60px 0}
.svhead{display:flex;align-items:flex-end;gap:30px;border-bottom:1.5px solid var(--ink);padding-bottom:14px}
.field{display:flex;align-items:center;gap:12px;font:500 11px var(--mono);letter-spacing:1.5px;text-transform:uppercase;color:var(--ink2);margin-left:auto}
.field span.in{font:500 17px var(--mono);letter-spacing:0;text-transform:none;color:var(--ink);border-bottom:2px solid var(--ink);min-width:220px;padding:2px 6px}
.g4{display:grid;grid-template-columns:1fr 1fr;gap:26px 46px;margin-top:22px}
.gt{display:flex;align-items:baseline;gap:12px}
.gt h3{font:700 22px var(--cond);letter-spacing:1px;text-transform:uppercase}.gt .no{font:12px var(--mono);color:var(--red)}.gt span{font:11.5px var(--mono);color:var(--ink2)}.gt .c{margin-left:auto}
.hst{font:11px var(--mono);color:var(--ink2);display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:330px}
.note{font:12px var(--mono);color:var(--ink2);padding:10px 0;border-bottom:1px solid var(--rule)}
/* game */
.gv{display:grid;grid-template-columns:1fr 300px;gap:40px;padding:26px 60px 0}
.gframe{position:relative;width:1000px}
.gframe img{display:block;width:860px;margin-left:70px;border:1.5px solid var(--ink)}
.gframe svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.keys td:first-child{width:90px}
kbd{font:600 12px var(--mono);border:1.5px solid var(--ink);padding:1px 8px;display:inline-block;min-width:56px;text-align:center;background:var(--paper)}
"""
def nav(on):
    it=["Play","Servers","Manual","Develop","Community","About"]
    return f'<div class="nav"><span class="logo"><svg width="20" height="24" viewBox="-13 -18 26 32"><path d="{SHIP}" fill="none" stroke="#16295e" stroke-width="2.2"/></svg>XPILOT <small>PILOT\'S HANDBOOK</small></span>'+''.join(f'<a class="{"on" if x==on else ""}"><i>{i+1:02d}</i>{x}</a>' for i,x in enumerate(it))+'<span class="sp"></span><span class="rev">REV. 4.5.5 · NOV 2026 · 8 SERVERS UP</span></div>'
shipfig=f'''<svg viewBox="0 0 560 400" width="100%"><defs><marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#16295e"/></marker></defs>
<g fill="none" stroke="#16295e"><circle cx="280" cy="190" r="140" stroke-dasharray="4 5" stroke="#4b5b86"/>
<g transform="translate(280,190) scale(7)"><path d="{SHIP}" stroke-width=".32" stroke-linejoin="round" fill="rgba(22,41,94,.05)"/></g>
<path d="M280,302 L280,372" stroke="#d23a2a" stroke-width="2" marker-end="url(#a)"/><path d="M280,78 L280,30" stroke-width="1.2" marker-end="url(#a)"/>
<path d="M203,290 L203,350 M357,290 L357,350" stroke-width=".8"/><path d="M210,340 L350,340" stroke-width="1" marker-start="url(#a)" marker-end="url(#a)"/>
<path d="M380,110 L470,70" stroke-width=".8"/><path d="M180,230 L95,270" stroke-width=".8"/></g>
<g font-family="IBM Plex Mono" font-size="11" fill="#16295e"><text x="288" y="40">GUN · NOSE</text><text x="250" y="332">WINGSPAN 22u</text><text x="290" y="370" fill="#d23a2a">THRUST VECTOR</text><text x="474" y="66">SHIELD</text><text x="474" y="80">RADIUS</text><text x="20" y="275">HULL · ship-shape</text><text x="20" y="289">editable (shipshape.txt)</text></g></svg>'''
home = nav("Play") + f'''<div class="home"><div><div class="sec">§ 0 · Multiplayer space action · since 1991</div><h1>XPILOT</h1><p class="lede">A client/server dogfight with real physics: thrust, shields and recoil, on maps built by the community. Fly it in your browser with the classic 4.5.5, NG or BloodsPilot client, built from source.</p>
<div class="ctas"><a class="btn red">▶ Play now</a><a class="btn">Download 4.5.5</a><small>DESKTOP + KEYBOARD<br>~14 MB FIRST LOAD</small></div></div>
<div class="fig">{shipfig}<span class="cap"><b>FIG. 1</b> — STANDARD HULL, PLAN VIEW</span></div></div>
<div class="below"><div><h2>§ 1 · Bulletin</h2><table class="t"><tr><th>Date</th><th>Notice</th></tr>{''.join(f'<tr><td class="mono" style="width:130px">{d}</td><td><b>{t}.</b> {b}</td></tr>' for d,t,b in NEWS)}</table></div>
<div><h2>§ 2 · Lines of development</h2><table class="t"><tr><th>Line</th><th>Notes</th></tr>{''.join(f'<tr><td style="white-space:nowrap"><b>{a}</b></td><td>{b}</td></tr>' for a,b,c in LINES)}</table></div></div>'''
def gtable(g,no):
    head=f'<div class="gt"><span class="no">2.{no}</span><h3>{g["name"]}</h3><span>{g["sub"]}</span><span class="c" style="font:11.5px var(--mono)">{len(g["servers"])} UP</span></div>'
    if not g["servers"]: return f'<div>{head}<div class="note" style="border-top:1.5px solid var(--ink);margin-top:8px">No BloodsPilot servers answering right now. They appear here when one registers with the meta.</div></div>'
    rows=''.join(f'<tr class="{"sel" if g["id"]=="classic" and i==0 else ""}"><td><b>{h(s["map"])}</b><span class="hst">{s["host"]}:{s["port"]} · {s["ver"]}</span></td><td class="n">0/{s["bases"]}</td><td class="n">{s["ping"]} ms</td><td style="text-align:right;width:70px"><a class="btn sm{" red" if g["id"]=="classic" and i==0 else ""}" style="{"box-shadow:2px 2px 0 #16295e" if g["id"]=="classic" and i==0 else ""}">Join</a></td></tr>' for i,s in enumerate(g["servers"]))
    return f'<div>{head}<table class="t"><tr><th>Map / host</th><th style="text-align:right">Pilots</th><th style="text-align:right">Ping</th><th></th></tr>{rows}</table></div>'
servers = nav("Servers") + f'''<div class="sv"><div class="svhead"><div><div class="sec">§ 2 · Live servers · meta.xpilot.org</div><h2 style="font-size:46px;line-height:1">Departures</h2></div><span style="font:12px var(--mono);color:var(--ink2);padding-bottom:6px">8 online · 11 hidden · ping from play.xpilot.org</span><div class="field">Pilot <span class="in">{PILOT}</span></div></div>
<div class="g4">{gtable(GROUPS[0],1)}{gtable(GROUPS[1],2)}{gtable(GROUPS[2],3)}<div><div class="gt"><span class="no">2.4</span><h3>xpilot.io</h3><span>separate game · own servers</span></div><div class="note" style="border-top:1.5px solid var(--ink);margin-top:8px;display:flex;align-items:center;gap:12px">An XPilot-style browser game by Matt Parker. Not compatible with the servers above.<a class="btn sm" style="margin-left:auto">Open ↗</a></div></div></div>
<p style="font:11.5px var(--mono);color:var(--ink2);margin-top:26px">NOTE — Each group joins with its own client. Servers silent for 5 minutes are hidden. Requires a desktop browser and a keyboard.</p></div>'''
S=860/1024; ox=70
def pt(x,y): return (ox+x*S, y*S)
calls=[("RADAR",127,104,-10,60,"start"),("SCORE LIST",131,347,-10,330,"start"),("YOUR SHIP",667,410,960,400,"end"),("FUEL STATION",838,276,960,250,"end"),("ENEMY · K9",778,263,960,150,"end"),("MESSAGES",399,682,960,600,"end")]
svg=''
for lab,x,y,tx,ty,anc in calls:
    px,py=pt(x,y)
    if anc=="end": lx=ox+860+18; svg+=f'<circle cx="{px:.0f}" cy="{py:.0f}" r="5" fill="none" stroke="#d23a2a" stroke-width="2"/><path d="M{px+5:.0f},{py:.0f} L{lx-10},{ty} L{lx},{ty}" fill="none" stroke="#d23a2a" stroke-width="1.2"/><text x="{lx+4}" y="{ty+4}" font-family="IBM Plex Mono" font-size="11" fill="#16295e">{lab}</text>'
    else: lx=ox-12; svg+=f'<circle cx="{px:.0f}" cy="{py:.0f}" r="5" fill="none" stroke="#d23a2a" stroke-width="2"/><path d="M{px-5:.0f},{py:.0f} L{lx+8},{ty} L{lx},{ty}" fill="none" stroke="#d23a2a" stroke-width="1.2"/><text x="{lx-4}" y="{ty+4}" text-anchor="end" font-family="IBM Plex Mono" font-size="11" fill="#16295e">{lab}</text>'
keys='<table class="t keys">'+''.join(f'<tr><td><kbd>{k}</kbd></td><td>{v}</td></tr>' for k,v in KEYS)+'</table>'
game = nav("Servers") + f'''<div class="gv"><div><div style="display:flex;align-items:baseline;gap:18px;margin-bottom:10px;padding-left:70px"><span class="sec">FIG. 7 — Live view</span><h2>Tournament</h2><span style="font:12px var(--mono);color:var(--ink2)">157.230.15.236:15345 · classic 4.5.5 · 2 ms</span></div>
<div class="gframe"><img src="../common/game.png"><svg>{svg}</svg></div></div>
<div style="padding-top:34px"><div class="sec">§ 4.1</div><h2>Controls</h2>{keys}<div style="display:flex;gap:12px;margin-top:22px"><a class="btn">← Departures</a><a class="btn red" style="box-shadow:3px 3px 0 #16295e">Leave</a></div>
<p style="font:11.5px var(--mono);color:var(--ink2);margin-top:18px">Map by Ken Ronny Schouten · 80×80 · 9 bases</p></div></div>'''
for n,b in [("home",home),("servers",servers),("game",game)]: write(DIR,n,b,CSS,["Barlow+Condensed:wght@500;600;700;800","IBM+Plex+Mono:wght@400;500;600","Source+Serif+4:opsz,wght@8..60,400;8..60,600;8..60,700"])
