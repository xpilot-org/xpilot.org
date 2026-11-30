import sys; sys.path.insert(0,'common'); from common import *
DIR="4-hangar"
CSS = r"""
:root{--bg:#0b0d12;--rail:#0f1218;--card:#141821;--card2:#1a1f2a;--line:#232a36;--txt:#e7ebf2;--mut:#8b94a5;--acc:#ff5a1f;--acc2:#ffb020;--ok:#3ddc84;--sans:'Inter',sans-serif;--head:'Space Grotesk',sans-serif;--mono:'JetBrains Mono',monospace}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;overflow:hidden;background:var(--bg);color:var(--txt);font:14px/1.5 var(--sans)}
.app{display:grid;grid-template-columns:232px 1fr;height:100%}
.rail{background:var(--rail);border-right:1px solid var(--line);padding:22px 16px;display:flex;flex-direction:column;gap:4px}
.rail .logo{display:flex;align-items:center;gap:10px;font:700 20px var(--head);letter-spacing:.5px;padding:0 10px 22px}
.rail a{display:flex;align-items:center;gap:12px;padding:10px 12px;border-radius:10px;color:var(--mut);font-weight:500}
.rail a.on{background:var(--card2);color:var(--txt)}.rail a.on svg{stroke:var(--acc)}
.rail a svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.8}
.rail .sp{flex:1}
.pcard{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;display:flex;gap:12px;align-items:center}
.av{width:38px;height:38px;border-radius:10px;background:linear-gradient(135deg,#2a3242,#1a1f2a);display:flex;align-items:center;justify-content:center;border:1px solid var(--line)}
.pcard b{display:block;font-size:14px}.pcard span{font-size:12px;color:var(--mut)}
.main{overflow:hidden;position:relative}
.top{height:64px;display:flex;align-items:center;gap:16px;padding:0 36px;border-bottom:1px solid var(--line)}
.top h1{font:600 20px var(--head)}.top .sp{flex:1}
.pill{display:inline-flex;align-items:center;gap:8px;padding:6px 12px;border-radius:999px;background:var(--card);border:1px solid var(--line);font-size:12.5px;color:var(--mut)}
.dot{width:7px;height:7px;border-radius:50%;background:var(--ok);box-shadow:0 0 8px var(--ok)}
.btn{display:inline-flex;align-items:center;gap:10px;padding:12px 22px;border-radius:12px;font:600 14px var(--sans);background:var(--card2);color:var(--txt);border:1px solid var(--line)}
.btn.p{background:var(--acc);border-color:var(--acc);color:#fff;box-shadow:0 8px 30px rgba(255,90,31,.35)}
.btn.sm{padding:7px 16px;border-radius:9px;font-size:13px}
.hero{position:relative;margin:28px 36px 0;height:400px;border-radius:22px;overflow:hidden;border:1px solid var(--line)}
.hero img{position:absolute;right:-60px;top:-90px;width:900px;opacity:.9;filter:saturate(1.1)}
.hero::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#0b0d12 30%,rgba(11,13,18,.75) 55%,rgba(11,13,18,.1) 100%);z-index:1}
.hero .in{position:relative;z-index:2;padding:52px 52px;max-width:600px}
.eyebrow{font:600 12px var(--mono);letter-spacing:2px;color:var(--acc);text-transform:uppercase}
.hero h2{font:700 52px/1.02 var(--head);letter-spacing:-1.5px;margin:14px 0 16px}
.hero p{color:#b8c0cf;font-size:16px;max-width:480px}
.hero .ctas{display:flex;gap:12px;margin-top:28px;align-items:center}
.hero .ctas small{color:var(--mut);font-size:12px;margin-left:8px}
.wire{position:absolute;z-index:2;opacity:.5}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin:20px 36px}
.stat{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px 20px}
.stat b{display:block;font:700 28px var(--head)}.stat span{color:var(--mut);font-size:13px}
.cols{display:grid;grid-template-columns:1.3fr 1fr;gap:16px;margin:0 36px}
.box{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px 20px}
.box h3{font:600 15px var(--head);margin-bottom:10px;display:flex;justify-content:space-between}.box h3 a{font:500 12px var(--sans);color:var(--mut)}
.nitem{display:grid;grid-template-columns:110px 1fr;gap:12px;padding:9px 0;border-top:1px solid var(--line);font-size:13px}.nitem:first-of-type{border:0}
.nitem .d{color:var(--mut);font:12px var(--mono)}.nitem b{font-weight:600}.nitem p{color:var(--mut)}
.tag{display:inline-block;padding:3px 10px;border-radius:999px;background:var(--card2);border:1px solid var(--line);font-size:12px;margin:0 6px 8px 0}
/* servers */
.sgrid{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:22px;padding:24px 36px}
.grp{margin-bottom:18px}
.grp .gh{display:flex;align-items:center;gap:12px;margin-bottom:8px}
.grp .gh h3{font:600 16px var(--head)}.grp .gh span{color:var(--mut);font-size:12.5px}.grp .gh .c{margin-left:auto}
.badge{width:28px;height:28px;border-radius:8px;display:flex;align-items:center;justify-content:center;font:700 11px var(--mono)}
.tbl{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden}
.r{display:grid;grid-template-columns:minmax(0,1fr) 100px 86px 80px;gap:14px;align-items:center;padding:11px 16px;border-top:1px solid var(--line)}.r:first-child{border:0}
.r.sel{background:linear-gradient(90deg,rgba(255,90,31,.12),transparent);box-shadow:inset 3px 0 0 var(--acc)}
.r .m{font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.r .hs{font:11.5px var(--mono);color:var(--mut);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.cap{font:12px var(--mono);color:var(--mut)}.cap i{display:block;height:4px;border-radius:2px;background:var(--line);margin-top:5px;overflow:hidden}.cap i::after{content:"";display:block;height:100%;width:6%;background:var(--ok)}
.sig{white-space:nowrap;display:flex;align-items:flex-end;gap:2px;font:12px var(--mono);color:var(--mut)}.sig i{width:4px;background:var(--line);border-radius:1px}.sig i.on{background:var(--ok)}
.empty{padding:16px;color:var(--mut);font-size:13px}
.detail{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;align-self:start}
.detail .pv{height:200px;background:url(../common/radar.png) center/150px no-repeat,linear-gradient(#1a1f2a 1px,transparent 1px) 0 0/20px 20px,linear-gradient(90deg,#1a1f2a 1px,#07090d 1px) 0 0/20px 20px;position:relative;image-rendering:pixelated}
.detail .pv::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,var(--card),transparent 60%)}
.detail .bd{padding:4px 22px 22px}
.detail h2{font:700 26px var(--head)}
.kv{display:grid;grid-template-columns:auto 1fr;gap:6px 16px;font-size:13px;margin:14px 0 20px}.kv span:nth-child(odd){color:var(--mut)}
/* game */
.pg-game .main{display:flex;flex-direction:column;background:#000}.gwrap{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:10px 0}
.gwrap img{height:100%;max-width:100%;object-fit:contain}
.gbar{margin:14px 24px 0;display:flex;align-items:center;gap:12px;padding:10px 14px;border-radius:14px;background:rgba(15,18,24,.78);backdrop-filter:blur(12px);border:1px solid rgba(255,255,255,.08)}
.gkeys{align-self:center;margin-bottom:16px;display:flex;gap:6px;padding:8px;border-radius:14px;background:rgba(15,18,24,.78);border:1px solid rgba(255,255,255,.08);backdrop-filter:blur(12px)}
.gkeys span{white-space:nowrap;display:flex;align-items:center;gap:8px;padding:4px 10px;font-size:12.5px;color:#b8c0cf}
kbd{font:600 11.5px var(--mono);padding:3px 8px;border-radius:6px;background:#232a36;border:1px solid #333c4c;border-bottom-width:2px;color:var(--txt)}
"""
ICON={"Play":f'<path d="M6 4l14 8-14 8z"/>',"Servers":'<rect x="3" y="4" width="18" height="6" rx="2"/><rect x="3" y="14" width="18" height="6" rx="2"/>',"Learn":'<path d="M4 5h7a3 3 0 013 3v12a2 2 0 00-2-2H4zM20 5h-5a3 3 0 00-3 3"/>',"Maps":'<path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2z"/>',"Develop":'<path d="M8 6l-6 6 6 6M16 6l6 6-6 6"/>',"Community":'<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-4 3-6 6-6s6 2 6 6M15 14c3 0 6 2 6 5"/>',"About":'<circle cx="12" cy="12" r="9"/><path d="M12 8v.5M12 11v5"/>'}
def ship(c="#ff5a1f",sz=22,w=2): return f'<svg width="{sz}" height="{sz*1.15:.0f}" viewBox="-13 -18 26 32"><path d="{SHIP}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/></svg>'
def rail(on):
    return f'<aside class="rail"><div class="logo">{ship()} XPilot</div>'+''.join(f'<a class="{"on" if k==on else ""}"><svg viewBox="0 0 24 24">{v}</svg>{k}</a>' for k,v in ICON.items())+f'<div class="sp"></div><div class="pcard"><div class="av">{ship("#8b94a5",16,2.4)}</div><div><b>{PILOT}</b><span>pilot name · edit</span></div></div></aside>'
def top(t,extra=""): return f'<div class="top"><h1>{t}</h1><span class="sp"></span>{extra}<span class="pill"><span class="dot"></span>8 servers online</span></div>'
wire=f'<svg class="wire" style="left:540px;top:260px" width="200" height="140" viewBox="0 0 200 140"><g fill="none" stroke="#ff5a1f" stroke-width="1"><path d="M0,120 L40,80 L90,80 L120,50 L200,50"/><path d="M0,130 L50,90 L95,90 L125,60 L200,60" opacity=".5"/></g></svg>'
home = f'<div class="app">{rail("Play")}<main class="main">{top("Home")}<section class="hero"><img src="../common/game.png"><div class="in"><div class="eyebrow">Multiplayer space action · since 1991</div><h2>Thrust. Shield.<br>Outfly everyone.</h2><p>The classic X11 dogfight with real physics, now in your browser. Classic 4.5.5, NG and BloodsPilot clients, built from source.</p><div class="ctas"><a class="btn p">▶ Play now</a><a class="btn">Download 4.5.5</a><small>Desktop + keyboard · ~14 MB</small></div></div></section>' \
 + '<div class="stats"><div class="stat"><b>1991</b><span>first flight</span></div><div class="stat"><b>3</b><span>clients in the browser</span></div><div class="stat"><b>8</b><span>servers answering now</span></div><div class="stat"><b>200+</b><span>community maps</span></div></div>' \
 + '<div class="cols"><div class="box"><h3>News <a>All news →</a></h3>'+''.join(f'<div class="nitem"><span class="d">{d}</span><div><b>{t}</b><p>{b}</p></div></div>' for d,t,b in NEWS[:2])+'</div><div class="box"><h3>Development lines <a>Compare →</a></h3>'+''.join(f'<span class="tag">{a}</span>' for a,b,c in LINES)+'<p style="color:var(--mut);font-size:13px;margin-top:4px">Full history back to 1992 on github.com/xpilot-org/xpilot.</p></div></div></main></div>'
BADGE={"classic":("C","#ff5a1f"),"ng":("NG","#4da3ff"),"bp":("BP","#ffb020")}
def sig(p):
    n=4 if p<30 else 3 if p<90 else 2
    return '<span class="sig">'+''.join(f'<i class="{"on" if i<n else ""}" style="height:{5+i*3}px"></i>' for i in range(4))+f'&nbsp;{p} ms</span>'
def grp(g):
    b,c=BADGE[g["id"]]
    rows=''.join(f'<div class="r{" sel" if g["id"]=="classic" and i==0 else ""}"><div style="min-width:0"><div class="m">{h(s["map"])}</div><div class="hs">{s["host"]}:{s["port"]} · {s["ver"]}</div></div><div class="cap">0 / {s["bases"]}<i></i></div>{sig(s["ping"])}<a class="btn sm{" p" if g["id"]=="classic" and i==0 else ""}">Join</a></div>' for i,s in enumerate(g["servers"])) or '<div class="empty">No BloodsPilot servers answering right now.</div>'
    return f'<div class="grp"><div class="gh"><span class="badge" style="background:{c}22;color:{c}">{b}</span><h3>{g["name"]}</h3><span>{g["sub"]}</span><span class="c pill">{len(g["servers"])} up</span></div><div class="tbl">{rows}</div></div>'
servers = f'<div class="app">{rail("Servers")}<main class="main">{top("Servers","<span class=pill>11 hidden · ping from play.xpilot.org</span>")}<div class="sgrid"><div>{grp(GROUPS[0])}{grp(GROUPS[1])}' \
 + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">'+grp(GROUPS[2]).replace('class="grp"','class="grp" style="margin:0"')+'<div class="grp" style="margin:0"><div class="gh"><span class="badge" style="background:#ffffff14;color:#e7ebf2">io</span><h3>xpilot.io</h3><span>separate game</span></div><div class="tbl"><div class="empty" style="display:flex;align-items:center;gap:12px;color:#b8c0cf">Its own servers and client.<a class="btn sm" style="margin-left:auto">Open ↗</a></div></div></div></div></div>' \
 + '<aside class="detail"><div class="pv"></div><div class="bd"><div class="eyebrow">Classic · 4.5.5</div><h2>Tournament</h2><div class="kv"><span>Author</span><span>Ken Ronny Schouten</span><span>Size</span><span>80×80 · 9 bases</span><span>Host</span><span style="font-family:var(--mono);font-size:12px">157.230.15.236:15345</span><span>Ping</span><span>2 ms from play.xpilot.org</span><span>Players</span><span>robots only right now</span></div><a class="btn p" style="width:100%;justify-content:center">▶ Join Tournament</a><p style="color:var(--mut);font-size:12px;margin-top:12px;text-align:center">Opens with the classic 4.5.5 client</p></div></aside></div></main></div>'
keys=''.join(f'<span><kbd>{k}</kbd>{v}</span>' for k,v in KEYS)
game = f'<div class="app">{rail("Servers")}<main class="main"><div class="gbar"><a class="btn sm">← Servers</a><b style="font:600 15px var(--head)">Tournament</b><span style="color:var(--mut);font:12px var(--mono)">157.230.15.236:15345 · classic 4.5.5</span><span style="flex:1"></span><span class="pill"><span class="dot"></span>2 ms</span><a class="btn sm p">Leave</a></div><div class="gwrap"><img src="../common/game.png"></div><div class="gkeys">{keys}</div></main></div>'
for n,b in [("home",home),("servers",servers),("game",game)]: write(DIR,n,b,CSS,["Inter:wght@400;500;600;700","Space+Grotesk:wght@500;600;700","JetBrains+Mono:wght@400;600"])
