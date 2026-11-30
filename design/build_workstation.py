import sys; sys.path.insert(0,'common'); from common import *
DIR="2-workstation"
CSS = r"""
:root{--desk:#56707f;--panel:#d3cec3;--panel2:#c3bdb0;--hi:#f4f1ea;--lo:#8a8476;--ink:#1f2326;--title:#33536b;--title2:#7d8b96;--red:#c0432c;--mono:'IBM Plex Mono',monospace;--sans:'IBM Plex Sans',sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;overflow:hidden;font:14px/1.5 var(--sans);color:var(--ink);background:var(--desk)}
body{background-image:radial-gradient(rgba(255,255,255,.07) 1px,transparent 1px);background-size:6px 6px}
.bev{background:var(--panel);box-shadow:inset 1px 1px 0 var(--hi),inset -1px -1px 0 var(--lo),0 10px 30px rgba(10,20,30,.28);border:1px solid #4a4a44}
.sunk{background:#ebe7de;box-shadow:inset 1px 1px 0 var(--lo),inset -1px -1px 0 var(--hi)}
.menubar{height:40px;display:flex;align-items:center;gap:4px;padding:0 16px;background:var(--panel);border-bottom:1px solid #4a4a44;box-shadow:inset 0 -1px 0 var(--lo),inset 0 1px 0 var(--hi)}
.menubar .logo{display:flex;align-items:center;gap:8px;font-weight:700;margin-right:18px;letter-spacing:.3px}
.menubar a{padding:6px 12px;font-size:13px;color:var(--ink)}
.menubar a.on{background:var(--title);color:#fff;box-shadow:inset 1px 1px 0 #1d3546}
.menubar .sp{flex:1}.menubar .st{font:12px var(--mono);color:#3d444a;display:flex;gap:16px;align-items:center}
.led{display:inline-block;width:8px;height:8px;border-radius:50%;background:#3fbf5f;box-shadow:0 0 6px #3fbf5f;margin-right:6px}
.win{position:absolute;display:flex;flex-direction:column}
.tb{height:30px;display:flex;align-items:center;gap:8px;padding:0 6px;background:var(--title);color:#fff;font-size:13px;font-weight:500;box-shadow:inset 1px 1px 0 #6f8ea6,inset -1px -1px 0 #1d3546;margin:4px 4px 0}
.tb.off{background:var(--title2);box-shadow:inset 1px 1px 0 #a9b4bd,inset -1px -1px 0 #56616a}
.tb .t{flex:1;text-align:center}
.tb i{width:18px;height:18px;display:inline-block;background:var(--panel);box-shadow:inset 1px 1px 0 var(--hi),inset -1px -1px 0 var(--lo);position:relative}
.tb i.min::after{content:"";position:absolute;left:7px;top:7px;width:4px;height:4px;box-shadow:inset 1px 1px 0 var(--lo),inset -1px -1px 0 var(--hi)}
.tb i.max::after{content:"";position:absolute;left:4px;top:4px;width:10px;height:10px;box-shadow:inset 1px 1px 0 var(--lo),inset -1px -1px 0 var(--hi)}
.body{padding:18px 20px;flex:1}
.btn{display:inline-flex;align-items:center;gap:8px;padding:8px 20px;background:var(--panel);font:600 13px var(--sans);color:var(--ink);box-shadow:inset 1px 1px 0 var(--hi),inset -1px -1px 0 var(--lo),0 0 0 1px #4a4a44}
.btn.def{box-shadow:inset 1px 1px 0 var(--hi),inset -1px -1px 0 var(--lo),0 0 0 1px #4a4a44,0 0 0 3px var(--panel),0 0 0 4px #4a4a44}
.btn.red{background:var(--red);color:#fff;box-shadow:inset 1px 1px 0 #e8806c,inset -1px -1px 0 #7a2416,0 0 0 1px #3a1a12}
.btn.sm{padding:3px 14px;font-size:12px}
h1{font:600 46px/1.05 var(--sans);letter-spacing:-1px}
h2{font:600 13px var(--sans);text-transform:uppercase;letter-spacing:1.2px;color:#545b60;margin-bottom:10px}
.lede{font-size:16px;color:#33393d;margin:14px 0 22px;max-width:470px}
.shot{border:1px solid #4a4a44;box-shadow:inset 0 0 0 1px #000}
.shot img{display:block;width:100%}
.news li{list-style:none;padding:10px 0;border-bottom:1px solid #b5ae9f}.news li:last-child{border:0}
.news .d{font:11px var(--mono);color:#6c665a;text-transform:uppercase}.news b{display:block;font-size:14px}.news p{font-size:13px;color:#3d4347}
.lines td{padding:6px 8px;font-size:12.5px;border-bottom:1px solid #b5ae9f;vertical-align:top}.lines td:first-child{font-weight:600;white-space:nowrap}
.lines td:last-child{color:#5a5f63}
.dock{position:absolute;left:50%;bottom:18px;transform:translateX(-50%);display:flex;gap:2px;padding:6px}
.dock .ic{width:86px;height:70px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;font-size:11px;background:var(--panel);box-shadow:inset 1px 1px 0 var(--hi),inset -1px -1px 0 var(--lo)}
.dock .ic.on{background:#bfb8aa;box-shadow:inset 1px 1px 0 var(--lo),inset -1px -1px 0 var(--hi)}
.dock .clock{width:110px;font:600 20px var(--mono)}
.frame{position:relative;border:1px solid var(--lo);box-shadow:1px 1px 0 var(--hi),inset 1px 1px 0 var(--hi);padding:16px 12px 8px;margin-top:14px}
.frame>.lg{position:absolute;top:-10px;left:12px;background:var(--panel);padding:0 6px;font-weight:600;font-size:13px}
.frame>.lg span{font-weight:400;color:#5d6367;font-size:12px;margin-left:6px}
.frame>.cnt{position:absolute;top:-9px;right:12px;background:var(--panel);padding:0 6px;font:11px var(--mono);color:#3a7a4a}
table.sv{width:100%;border-collapse:collapse}
table.sv th{font:600 11px var(--sans);text-transform:uppercase;letter-spacing:.8px;color:#5d6367;text-align:left;padding:2px 8px 6px}
table.sv td{padding:6px 8px;font-size:13px;border-top:1px solid #bdb6a7}
table.sv td.n{white-space:nowrap;text-align:right;font:12.5px var(--mono)}
table.sv tr.sel td{background:var(--title);color:#fff}table.sv tr.sel td .hst{color:#c8d6e0}
.hst{font:11.5px var(--mono);color:#6c665a;display:inline-block;max-width:290px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;vertical-align:bottom}
.field{display:flex;gap:10px;align-items:center;font-size:13px}
.field .in{padding:5px 10px;min-width:220px;font:13px var(--mono)}
.keys{display:grid;grid-template-columns:auto 1fr;gap:8px 12px;font-size:13px;align-items:center}
kbd{font:600 11.5px var(--mono);padding:3px 8px;background:var(--panel);box-shadow:inset 1px 1px 0 var(--hi),inset -1px -1px 0 var(--lo),0 0 0 1px #6b665c;text-align:center}
.status{font:11.5px var(--mono);color:#4f565b;padding:4px 10px;margin:0 4px 4px;display:flex;justify-content:space-between}
"""
def ship(c="#1f2326",s=1,w=1.6): return f'<svg width="{26*s}" height="{30*s}" viewBox="-13 -18 26 32"><path d="{SHIP}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/></svg>'
def menubar(on):
    items=["Play","Servers","Gameplay","Development","Community","About"]
    return f"""<div class="menubar"><span class="logo">{ship(s=.8)} XPilot</span>{''.join(f'<a class="{"on" if i==on else ""}">{i}</a>' for i in items)}<span class="sp"></span>
<span class="st"><span><span class="led"></span>meta.xpilot.org · 8 up</span><span>Mon 10:46</span></span></div>"""
def win(x,y,w,hgt,title,body,off=False,status=""):
    st=f'<div class="status">{status}</div>' if status else ""
    return f'<div class="win bev" style="left:{x}px;top:{y}px;width:{w}px;height:{hgt}px"><div class="tb{" off" if off else ""}"><i class="min"></i><span class="t">{title}</span><i class="min"></i><i class="max"></i></div><div class="body">{body}</div>{st}</div>'
def dock(on):
    icons=[("Play","M0,-16 L11,12 L0,6 L-11,12 Z"),("Servers",""),("Maps",""),("Manual",""),("Source",""),("Community","")]
    glyph={"Servers":'<rect x="-10" y="-12" width="20" height="7"/><rect x="-10" y="-3" width="20" height="7"/><rect x="-10" y="6" width="20" height="7"/>',
      "Maps":'<path d="M-12,10 L-6,-2 L0,4 L6,-10 L12,10 Z"/>',"Manual":'<path d="M-10,-12 h14 l6,6 v18 h-20 Z M-6,-4 h12 M-6,1 h12 M-6,6 h8"/>',
      "Source":'<path d="M-4,-10 L-12,0 L-4,10 M4,-10 L12,0 L4,10"/>',"Community":'<circle cx="-5" cy="-5" r="4"/><circle cx="6" cy="-5" r="4"/><path d="M-12,10 q7,-10 14,0 M0,10 q7,-10 14,0"/>'}
    out=""
    for n,_ in icons:
        g=f'<path d="{SHIP}"/>' if n=="Play" else glyph[n]
        out+=f'<div class="ic{" on" if n==on else ""}"><svg width="30" height="30" viewBox="-15 -16 30 32" fill="none" stroke="#1f2326" stroke-width="1.7">{g}</svg>{n}</div>'
    return f'<div class="dock bev">{out}<div class="ic clock">10:46</div></div>'
news=''.join(f'<li><span class="d">{d}</span><b>{t}</b><p>{b}</p></li>' for d,t,b in NEWS)
lines='<table class="lines">'+''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b,c in LINES)+'</table>'
welcome=f"""<div style="display:grid;grid-template-columns:1fr 1fr;gap:26px;align-items:center"><div><h2>Multiplayer space action since 1991</h2><h1>The X11 dogfight,<br>now in your browser.</h1>
<p class="lede">Thrust, shields and real physics, against pilots around the world. Classic 4.5.5, NG and BloodsPilot clients, built from source and running inside the page.</p>
<div style="display:flex;gap:16px;align-items:center"><a class="btn red def">▶ Play now</a><a class="btn">Download 4.5.5</a></div>
<p style="font:12px var(--mono);color:#5d6367;margin-top:18px">desktop browser + keyboard · ~14 MB first load</p></div>
<div class="shot sunk"><img src="../common/game.png"></div></div>"""
home = menubar("Play") + win(40,70,860,500,"xpilot — Welcome",welcome,status="<span>xpilot.org</span><span>Linux client and server: x86_64 and ARM64</span>") \
  + win(930,70,470,330,"News",f'<ul class="news">{news}</ul>',off=True) \
  + win(930,420,470,310,"Development lines",lines,off=True) \
  + win(40,590,860,140,"About",'<p style="font-size:13.5px;color:#33393d;max-width:780px">A true client/server game with a meta server listing games worldwide, ship-shape and map editors, and over 200 community maps. Borrowed from Asteroids, Gravitar, Thrust and Gravity Force. First authors: Bjørn Stabell, Ken Ronny Schouten and Bert Gijsbers; classic core team also Dick Balaska.</p>',off=True) + dock("Play")
def frame(g):
    if g["servers"]:
        rows=''.join(f'<tr class="{"sel" if (g["id"]=="classic" and i==0) else ""}"><td><b style="font-weight:600">{h(s["map"])}</b><br><span class="hst">{s["host"]}:{s["port"]} · {s["ver"]}</span></td><td class="n">0/{s["bases"]}</td><td class="n">{s["ping"]} ms</td><td style="text-align:right"><a class="btn sm{" def" if (g["id"]=="classic" and i==0) else ""}">Join</a></td></tr>' for i,s in enumerate(g["servers"]))
        inner=f'<table class="sv"><tr><th>Map / host</th><th style="text-align:right">Players</th><th style="text-align:right">Ping</th><th></th></tr>{rows}</table>'
    else: inner='<p style="font-size:13px;color:#5d6367;padding:4px 8px 6px">No BloodsPilot servers answering right now.</p>'
    return f'<div class="frame"><span class="lg">{g["name"]}<span>{g["sub"]}</span></span><span class="cnt">{len(g["servers"])} up</span>{inner}</div>'
sv_body=f"""<div style="display:flex;align-items:center;gap:20px;margin-bottom:6px"><div class="field">Pilot name <span class="in sunk">{PILOT}</span></div><span style="margin-left:auto;font:12px var(--mono);color:#5d6367">8 online · 11 hidden · ping from play.xpilot.org</span></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px"><div>{frame(GROUPS[0])}{frame(GROUPS[2])}</div><div>{frame(GROUPS[1])}
<div class="frame"><span class="lg">xpilot.io<span>separate game</span></span><div style="display:flex;align-items:center;gap:12px;padding:6px 8px;font-size:13px">An XPilot-style browser game with its own servers.<a class="btn sm" style="margin-left:auto">Open ↗</a></div></div></div></div>"""
servers = menubar("Servers") + win(40,70,1080,500,"xpilot — Server browser · meta.xpilot.org:4401",sv_body,status="<span>Each group joins with its own client</span><span>refreshed 12 s ago</span>") \
  + win(40,590,560,190,"Selected: Tournament",'<div style="display:flex;gap:18px"><img src="../common/radar.png" class="sunk" style="width:118px;height:118px;padding:3px"><table class="lines"><tr><td>Author</td><td>Ken Ronny Schouten</td></tr><tr><td>Size</td><td>80×80 · 9 bases</td></tr><tr><td>Server</td><td>4.5.5 · 14 fps</td></tr><tr><td>Players</td><td>robots only right now</td></tr></table></div>',off=True) \
  + win(1150,70,250,300,"Help",'<p style="font-size:13px;color:#33393d">Double-click a row or press Join. Servers that stop answering for 5 minutes are hidden.</p><p style="font-size:13px;color:#33393d;margin-top:10px">Needs a desktop browser and a keyboard.</p>',off=True) + dock("Servers")
keys='<div class="keys">'+''.join(f'<kbd>{k}</kbd><span>{v}</span>' for k,v in KEYS)+'</div>'
game = menubar("Servers") + win(40,58,940,760,"xpilot — Tournament · 157.230.15.236:15345 · classic 4.5.5",'<div class="shot"><img src="../common/game.png"></div>',status="<span>connected · 2 ms</span><span>Esc or Quit returns to the server browser</span>").replace('class="body"','class="body" style="padding:8px"',1) \
  + win(1010,58,390,380,"Keys",keys,off=True) + win(1010,458,390,200,"Server info",'<table class="lines"><tr><td>Map</td><td>Tournament</td></tr><tr><td>Author</td><td>Ken Ronny Schouten</td></tr><tr><td>Size</td><td>80×80 · 9 bases</td></tr><tr><td>Version</td><td>4.5.5 · 14 fps</td></tr></table>',off=True) \
  + '<div style="position:absolute;left:1010px;top:690px;width:390px;display:flex;gap:12px"><a class="btn">← Server browser</a><a class="btn red">Leave</a></div>'
for n,b in [("home",home),("servers",servers),("game",game)]: write(DIR,n,b,CSS,["IBM+Plex+Sans:wght@400;500;600;700","IBM+Plex+Mono:wght@400;600"])
