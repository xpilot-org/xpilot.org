import sys, os; sys.path.insert(0,'common'); from common import h, SHIP, KEYS, NEWS, LINES, D
SERV = [
 dict(id="classic", name="Classic", sub="4.5.x · classic 4.5.5 client", clients=[("Classic 4.5.5","default"),("other compatible","")], servers=[
  ("Tournament","157.230.15.236",15345,"4.5.5",9,2),("Hemet Petroglyph from Maze Sto","xpilot.terminus-games.org",15345,"4.5.4",25,17),
  ("Planet X","xpilot.netarbeiter.com",15345,"4.5.5",16,72),("XPilot-Tournament Map (Bloods","xpilot.sschwss.cloud",15345,"4.5.5",8,100)]),
 dict(id="ng", name="XPilot NG / TNG", sub="4.7.x ng · 5.x tng · NG client", clients=[("XPilot NG","default"),("Classic 4.5.5","walls approximate")], servers=[
  ("The Killing Field","maximegalon.chickenkiller.com",15345,"5.1.0tng",22,117),("New Dark Hell-Next Generation","pguhl2.nine.ch",15345,"4.7.3ng",16,113),
  ("Grand Prix II","maximegalon.chickenkiller.com",15346,"5.1.0tng",14,116),("Blood's vs Smartbots","maximegalon.chickenkiller.com",15347,"5.1.0tng",10,117)]),
 dict(id="bp", name="BloodsPilot", sub="BloodsPilot client", clients=[], servers=[]),
]
CREDITS=["XPilot","XPilot NG","BloodsPilot","meta probing","unkernel","wisp-js","Debian"]
V = {
 "6a-phosphor-grotesk": dict(label="A · Phosphor Grotesk",
   gf="family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700",
   ff="", head="'Space Grotesk',sans-serif", ui="'Space Grotesk',sans-serif", mono="'JetBrains Mono',monospace", disp="'Space Grotesk',sans-serif", dispw="700", displs="-2px", logo="'Space Grotesk',sans-serif",
   bg="#060a08", panel="#0b120e", panel2="#101a14", line="#18271e", acc="#6ff0a0", acc2="#b7ffd2", txt="#e3efe7", mut="#8aa595", dim="#4d6a58", scr="#030806", onacc="#04140a",
   rail=212, side=290, rowpad=9, fs=14, gtfs=13, gtcase="uppercase", gtls="1.5px"),
 "6b-amber-departure": dict(label="B · Amber Departure",
   gf="family=Inter:wght@400;500;600;700",
   ff="@font-face{font-family:'Departure Mono';src:url(../fonts/DepartureMono-Regular.woff2) format('woff2')}@font-face{font-family:'Commit Mono';src:url(../fonts/commit-mono-latin-400-normal.woff2) format('woff2');font-weight:400}@font-face{font-family:'Commit Mono';src:url(../fonts/commit-mono-latin-700-normal.woff2) format('woff2');font-weight:700}",
   head="'Departure Mono',monospace", ui="'Inter',sans-serif", mono="'Commit Mono',monospace", disp="'Departure Mono',monospace", dispw="400", displs="-1px", logo="'Departure Mono',monospace",
   bg="#0b0906", panel="#14100b", panel2="#1b160f", line="#2b2217", acc="#ffb547", acc2="#ffd89a", txt="#f3ebdf", mut="#a89a86", dim="#6b5d4a", scr="#080603", onacc="#1a0f00",
   rail=196, side=280, rowpad=7, fs=13, gtfs=13, gtcase="uppercase", gtls="1px"),
 "6c-cyan-vt": dict(label="C · Cyan VT",
   gf="family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&family=VT323&family=Major+Mono+Display",
   ff="", head="'IBM Plex Sans',sans-serif", ui="'IBM Plex Sans',sans-serif", mono="'IBM Plex Mono',monospace", disp="'VT323',monospace", dispw="400", displs="1px", logo="'Major Mono Display',monospace",
   bg="#050a0d", panel="#0a1216", panel2="#0f1a1f", line="#16272d", acc="#5ef2d6", acc2="#b5fff1", txt="#e2f1f2", mut="#87a3a8", dim="#4a6469", scr="#03080a", onacc="#02140f",
   rail=220, side=300, rowpad=8, fs=14.5, gtfs=20, gtcase="uppercase", gtls="1.5px"),
}
ICON={"Play":'<path d="M6 4l14 8-14 8z"/>',"Servers":'<rect x="3" y="4" width="18" height="6" rx="2"/><rect x="3" y="14" width="18" height="6" rx="2"/>',"Learn":'<path d="M4 5h7a3 3 0 013 3v12a2 2 0 00-2-2H4zM20 5h-5a3 3 0 00-3 3"/>',"Maps":'<path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2z"/>',"Develop":'<path d="M8 6l-6 6 6 6M16 6l6 6-6 6"/>',"Community":'<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-4 3-6 6-6s6 2 6 6M15 14c3 0 6 2 6 5"/>',"About":'<circle cx="12" cy="12" r="9"/><path d="M12 8v.5M12 11v5"/>'}
CSS = r"""
%(ff)s
:root{--bg:%(bg)s;--panel:%(panel)s;--panel2:%(panel2)s;--line:%(line)s;--acc:%(acc)s;--acc2:%(acc2)s;--txt:%(txt)s;--mut:%(mut)s;--dim:%(dim)s;--scr:%(scr)s;--onacc:%(onacc)s;
--head:%(head)s;--ui:%(ui)s;--mono:%(mono)s;--disp:%(disp)s;--logo:%(logo)s;--rail:%(rail)spx;--side:%(side)spx;--rp:%(rowpad)spx}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%%;overflow:hidden;background:var(--bg);color:var(--txt);font:%(fs)spx/1.5 var(--ui);-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.app{display:grid;grid-template-columns:var(--rail) 1fr;height:100%%}
.rail{border-right:1px solid var(--line);padding:20px 14px;display:flex;flex-direction:column;gap:2px;background:linear-gradient(180deg,var(--panel),var(--bg))}
.logo{display:flex;align-items:center;gap:10px;font:%(dispw)s 21px var(--logo,var(--head));padding:0 10px 22px;color:var(--txt)}
.logo svg path{stroke:var(--acc)}
.rail a{display:flex;align-items:center;gap:12px;padding:9px 12px;border-radius:9px;color:var(--mut);font-weight:500}
.rail a svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:1.8}
.rail a.on{background:var(--panel2);color:var(--txt);box-shadow:inset 2px 0 0 var(--acc)}.rail a.on svg{stroke:var(--acc)}
.rail .sp{flex:1}
.rail .live{font:11.5px var(--mono);color:var(--dim);padding:10px 12px;line-height:1.7}
.dot{display:inline-block;width:7px;height:7px;border-radius:50%%;background:var(--acc);box-shadow:0 0 8px var(--acc);margin-right:7px;vertical-align:1px}
.main{display:flex;flex-direction:column;min-width:0;height:100%%}
.top{height:56px;flex:none;display:flex;align-items:center;gap:12px;padding:0 24px;border-bottom:1px solid var(--line)}
.top h1{font:600 17px var(--head)}.top .crumb{color:var(--mut);font-size:13px}.top .sp{flex:1}
.btn{display:inline-flex;align-items:center;gap:8px;padding:10px 20px;border-radius:10px;font:600 14px var(--ui);border:1px solid var(--line);background:var(--panel2);color:var(--txt);white-space:nowrap}
.btn.p{background:var(--acc);border-color:var(--acc);color:var(--onacc);box-shadow:0 0 0 1px var(--acc),0 6px 26px color-mix(in srgb,var(--acc) 35%%,transparent)}
.btn.sm{padding:6px 14px;border-radius:8px;font-size:13px}
.btn.ghost{background:transparent}
.body{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1fr) var(--side);gap:24px;padding:22px 24px 0}
/* CRT screen */
.crt{position:relative;border-radius:22px;background:radial-gradient(ellipse at 50%% 40%%,color-mix(in srgb,var(--acc) 7%%,var(--scr)),var(--scr) 75%%);border:1px solid color-mix(in srgb,var(--acc) 22%%,var(--line));box-shadow:0 0 0 5px var(--panel),0 0 0 6px var(--line),0 0 60px color-mix(in srgb,var(--acc) 10%%,transparent),inset 0 0 90px rgba(0,0,0,.75);overflow:hidden;height:100%%}
.crt::after{content:"";position:absolute;inset:0;pointer-events:none;background:repeating-linear-gradient(0deg,rgba(0,0,0,.09) 0 1px,transparent 1px 4px);border-radius:22px}
.crt .glass{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 30%% 0%%,rgba(255,255,255,.05),transparent 45%%)}
.scr{position:absolute;inset:0;padding:26px 34px;overflow:hidden;font-family:var(--mono)}
.stage{display:flex;flex-direction:column;gap:12px;min-height:0;height:100%%}
.stage .crtwrap{flex:1;min-height:0}
.credits{flex:none;height:38px;display:flex;align-items:center;gap:6px 14px;flex-wrap:wrap;font:11.5px var(--mono);color:var(--dim)}
.credits b{font-weight:500;color:var(--mut);letter-spacing:1.5px;text-transform:uppercase;font-size:10.5px;margin-right:4px}
.credits a{color:var(--mut)}.credits i{font-style:normal;color:var(--line)}
/* list */
.pilot{display:flex;align-items:baseline;gap:14px;margin:0 auto 22px;max-width:720px}
.pilot label{font:500 12px var(--mono);color:var(--dim);letter-spacing:1px;text-transform:uppercase}
.pilot .nm{font:500 18px var(--mono);color:var(--acc2);border-bottom:1px solid color-mix(in srgb,var(--acc) 22%%,transparent);padding:0 4px 3px;min-width:230px}
.pilot .nm::after{content:"";display:inline-block;width:9px;height:18px;background:var(--acc);margin-left:3px;vertical-align:-3px;opacity:.85}
.grp{max-width:720px;margin:0 auto 16px}
.gt{display:flex;align-items:baseline;gap:12px;background:var(--acc);color:var(--onacc);padding:5px 12px;border-radius:5px 5px 0 0}
.gt h3{font:700 %(gtfs)spx var(--disp);text-transform:%(gtcase)s;letter-spacing:%(gtls)s;line-height:1.25}
.gt span{font-size:11.5px;opacity:.75}
.rows{border:1px solid color-mix(in srgb,var(--acc) 18%%,transparent);border-top:0;border-radius:0 0 5px 5px}
.r{display:grid;grid-template-columns:minmax(0,1fr) 54px 64px 92px;gap:12px;align-items:center;padding:var(--rp) 12px;border-top:1px solid color-mix(in srgb,var(--acc) 8%%,transparent);position:relative}
.r:first-child{border-top:0}
.r .m{color:color-mix(in srgb,var(--txt) 72%%,var(--acc) 10%%);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.r .hs{font-size:11px;color:var(--dim);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.r .n{text-align:right;font-size:12.5px;color:var(--mut);white-space:nowrap}
.r.hover{background:color-mix(in srgb,var(--acc) 7%%,transparent)}.r.hover .m{color:var(--txt)}
.split{display:flex;justify-self:end}
.split a{border:1px solid color-mix(in srgb,var(--acc) 55%%,transparent);color:var(--acc);font:500 12.5px var(--mono);padding:4px 12px}
.split a:first-child{border-radius:5px 0 0 5px}.split a:last-child{border-radius:0 5px 5px 0;border-left:0;padding:4px 7px}
.split.solo a:first-child{border-radius:5px}
.r.hover .split a{background:var(--acc);color:var(--onacc);border-color:var(--acc)}.r.hover .split a:last-child{border-left:1px solid color-mix(in srgb,var(--onacc) 30%%,transparent)}
.menu{position:absolute;right:12px;top:calc(100%% - 4px);z-index:5;min-width:250px;background:var(--panel);border:1px solid color-mix(in srgb,var(--acc) 40%%,transparent);border-radius:8px;padding:5px;box-shadow:0 12px 40px rgba(0,0,0,.6);font-size:12.5px}
.menu div{display:flex;justify-content:space-between;gap:16px;padding:7px 10px;border-radius:5px;color:var(--txt)}
.menu div span{color:var(--dim);font-size:11.5px}
.menu div.on{background:color-mix(in srgb,var(--acc) 14%%,transparent)}
.menu .h{font-size:10.5px;letter-spacing:1px;text-transform:uppercase;color:var(--dim);padding:5px 10px 3px}
.empty{padding:var(--rp) 12px;font-size:12.5px;color:var(--dim)}
.io{display:flex;align-items:center;gap:12px;padding:var(--rp) 12px;font-size:12.5px;color:var(--mut)}
.io .split{margin-left:auto}
/* side */
.side{display:flex;flex-direction:column;gap:14px;min-height:0}
.card{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:16px 18px}
.card h4{font:600 11px var(--mono);letter-spacing:1.5px;text-transform:uppercase;color:var(--dim);margin-bottom:10px}
.card h2{font:600 22px var(--head);margin-bottom:2px}
.radar{height:150px;margin:-16px -18px 14px;border-radius:14px 14px 0 0;background:url(../common/radar.png) center/120px no-repeat,radial-gradient(circle,color-mix(in srgb,var(--acc) 8%%,var(--scr)),var(--scr));image-rendering:pixelated;border-bottom:1px solid var(--line);filter:saturate(.9)}
.kv{display:grid;grid-template-columns:auto 1fr;gap:5px 14px;font-size:13px}.kv span:nth-child(odd){color:var(--mut)}
.kv .mo{font:12px var(--mono)}
.note{font-size:12.5px;color:var(--mut);line-height:1.55}
.keys{display:grid;grid-template-columns:auto 1fr;gap:9px 12px;align-items:center;font-size:13px;color:var(--mut)}
kbd{font:500 11.5px var(--mono);min-width:54px;text-align:center;padding:3px 8px;border-radius:6px;background:var(--panel2);border:1px solid var(--line);border-bottom-width:2px;color:var(--txt)}
/* game */
.gscr{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;padding:18px}
.gscr img{max-width:100%%;max-height:100%%;border-radius:6px;display:block}
/* home */
.home{flex:1;min-height:0;padding:22px 24px 0;display:grid;grid-template-rows:auto auto 1fr auto;gap:18px}
.hero{display:grid;grid-template-columns:1fr 1.05fr;gap:34px;align-items:center}
.eyebrow{font:500 12px var(--mono);letter-spacing:2px;text-transform:uppercase;color:var(--acc)}
.hero h2{font:%(dispw)s %(herofs)spx/%(herolh)s var(--disp);letter-spacing:%(displs)s;margin:14px 0 14px;color:var(--txt)}
.hero h2 em{font-style:normal;color:var(--acc);text-shadow:0 0 24px color-mix(in srgb,var(--acc) 45%%,transparent)}
.hero p{font-size:16px;color:var(--mut);max-width:500px}
.ctas{display:flex;gap:12px;align-items:center;margin-top:24px}.ctas small{font:11.5px var(--mono);color:var(--dim);margin-left:6px}
.hero .crt{height:380px}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.stat{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:14px 18px}
.stat b{display:block;font:%(dispw)s 26px var(--disp);color:var(--txt)}.stat span{font-size:12.5px;color:var(--mut)}
.cols{display:grid;grid-template-columns:1.35fr 1fr;gap:14px;min-height:0}
.ni{display:grid;grid-template-columns:120px 1fr;gap:12px;padding:8px 0;border-top:1px solid var(--line);font-size:13px}.ni:first-of-type{border:0}
.ni .d{font:11.5px var(--mono);color:var(--dim)}.ni b{font-weight:600}.ni p{color:var(--mut)}
.tag{display:inline-block;padding:3px 10px;border-radius:999px;border:1px solid var(--line);background:var(--panel2);font-size:12px;margin:0 6px 8px 0}
/* home v2 */
.hbody{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1fr) 380px;grid-template-rows:minmax(0,1fr);overflow:hidden;gap:22px;padding:22px 24px 0}
.hcrt{flex:1;min-height:0}
.hframe{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;object-position:50%% 45%%;filter:saturate(1.05) contrast(1.05)}
.hshade{position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.85) 0%%,rgba(0,0,0,.5) 38%%,transparent 62%%),linear-gradient(0deg,rgba(0,0,0,.85),transparent 45%%)}
.hcopy{position:absolute;left:44px;bottom:48px;z-index:2;max-width:520px}
.wm{font:%(dispw)s %(wmfs)spx/0.9 var(--disp);letter-spacing:%(wmls)s;color:var(--acc);text-shadow:0 0 30px color-mix(in srgb,var(--acc) 50%%,transparent)}
.hcopy p{font-size:18px;color:var(--txt);margin:14px 0 24px}
.hcta{display:flex;align-items:center;gap:16px;flex-wrap:wrap}.hcta small{font:12px var(--mono);color:var(--mut)}
.btn.big{padding:14px 30px;font-size:16px;border-radius:12px}
.hcap{position:absolute;right:22px;top:18px;z-index:2;font:500 11px var(--mono);letter-spacing:1.5px;color:var(--acc);background:rgba(0,0,0,.55);padding:5px 10px;border-radius:6px;border:1px solid color-mix(in srgb,var(--acc) 30%%,transparent)}
.hcap::before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%%;background:var(--acc);box-shadow:0 0 8px var(--acc);margin-right:8px}
.hside{display:flex;flex-direction:column;gap:14px;min-height:0;overflow:hidden}
.hlist{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:14px 16px;font-family:var(--mono)}
.hlh{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:10px}.hlh h4{font:600 11px var(--mono);letter-spacing:1.5px;text-transform:uppercase;color:var(--dim)}.hlh a{font:12px var(--ui);color:var(--acc)}
.mg{margin-bottom:10px}.mg .gt{padding:3px 10px}.mg .gt h3{font-size:%(mgfs)spx}
.mr{display:grid;grid-template-columns:minmax(0,1fr) auto auto;gap:10px;align-items:center;padding:6px 10px;border-top:1px solid color-mix(in srgb,var(--acc) 8%%,transparent)}.mr:first-child{border-top:0}
.mm{font-size:12.5px;color:color-mix(in srgb,var(--txt) 72%%,var(--acc) 10%%);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.mp{font-size:11.5px;color:var(--dim);white-space:nowrap}
.mr .split a{padding:2px 9px;font-size:12px}.mr .split a:last-child{padding:2px 6px}
.thumbs{flex:1;min-height:0;display:grid;grid-template-columns:1fr;grid-template-rows:minmax(0,1fr) minmax(0,1fr);gap:12px;padding-bottom:50px}
.thumbs figure{position:relative;border-radius:10px;overflow:hidden;border:1px solid var(--line);min-height:0;background:#000}
.thumbs img{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;object-position:100%% 50%%;display:block}
.thumbs figcaption{position:absolute;left:0;right:0;bottom:0;padding:16px 8px 6px;font:500 10px var(--mono);letter-spacing:1px;color:var(--txt);background:linear-gradient(0deg,rgba(0,0,0,.85),transparent)}
/* mobile */
@media (max-width:600px){
 .app{display:block}.rail{display:none}.side{display:none}
 .top{height:52px;padding:0 14px}.top .mlogo{display:flex!important}
 .body{display:block;padding:12px 10px 0;height:calc(100%% - 52px)}
 .stage{height:100%%}
 .crt{border-radius:16px}.crt::after{border-radius:16px}
 .scr{padding:16px 14px}
 .pilot{margin-bottom:16px}.pilot .nm{min-width:0;flex:1}
 .r{grid-template-columns:minmax(0,1fr) 48px 74px;gap:8px;padding:9px 10px}.r .pl{display:none}
 .gt span{display:none}
 .credits{height:auto;padding:8px 2px 14px;font-size:10.5px}
 .menu{min-width:220px}
 .hbody{display:block;padding:12px 10px 0;overflow:hidden;height:calc(100%% - 52px)}
 .pg-home .stage{height:auto}
 .hcrt{height:440px;flex:none}.hcopy{left:20px;right:20px;bottom:22px}.hcopy p{font-size:15px;margin:8px 0 16px}
 .wm{font-size:calc(%(wmfs)spx * .62)}
 .hframe{object-position:58%% 40%%}.hcap{right:12px;top:12px;font-size:9.5px}
 .hside{margin-top:12px}.thumbs{display:none}
 .pg-home .credits{display:none}
 .dtop{display:none}
}
"""
def ship(sz=22,w=2): return f'<svg width="{sz}" height="{sz*1.15:.0f}" viewBox="-13 -18 26 32"><path d="{SHIP}" fill="none" stroke-width="{w}" stroke-linejoin="round"/></svg>'
def rail(on): return f'<aside class="rail"><div class="logo">{ship()}XPilot</div>'+''.join(f'<a class="{"on" if k==on else ""}"><svg viewBox="0 0 24 24">{v}</svg>{k}</a>' for k,v in ICON.items())+'<div class="sp"></div><div class="live"><span class="dot"></span>meta.xpilot.org<br>play.xpilot.org</div></aside>'
def credits(): return '<div class="credits"><b>Credits</b>'+'<i>·</i>'.join(f'<a>{c}</a>' for c in CREDITS)+'</div>'
def menu(clients):
    return '<div class="menu"><div class="h">Join with</div>'+''.join(f'<div class="{"on" if i==0 else ""}">{c}<span>{n}</span></div>' for i,(c,n) in enumerate(clients))+'</div>'
def grp(g, hover=None, open_=None):
    if g["servers"]:
        rows=""
        for i,(m,hst,port,ver,bases,ping) in enumerate(g["servers"]):
            solo = len(g["clients"])<2
            sp = f'<span class="split{" solo" if solo else ""}"><a>Join</a>{"" if solo else "<a>▾</a>"}</span>'
            rows+=f'<div class="r{" hover" if (g["id"],i)==hover else ""}"><div style="min-width:0"><div class="m">{h(m)}</div><div class="hs">{hst}:{port} · {ver}</div></div><span class="n pl">0/{bases}</span><span class="n">{ping} ms</span>{sp}{menu(g["clients"]) if (g["id"],i)==open_ else ""}</div>'
    else: rows='<div class="empty">No BloodsPilot servers answering right now.</div>'
    return f'<div class="grp"><div class="gt"><h3>{g["name"]}</h3><span>{g["sub"]}</span></div><div class="rows">{rows}</div></div>'
def iogrp(): return '<div class="grp"><div class="gt"><h3>xpilot.io</h3><span>separate game · its own servers</span></div><div class="rows"><div class="io">An XPilot-style browser game by Matt Parker. <span class="split solo"><a>Open ↗</a></span></div></div></div>'
def mlogo(): return f'<span class="mlogo logo" style="display:none;padding:0;font-size:18px">{ship(18)}XPilot</span>'
def build(key, v):
    v=dict(v); v["herofs"]={"6a-phosphor-grotesk":60,"6b-amber-departure":50,"6c-cyan-vt":84}[key]; v["herolh"]={"6a-phosphor-grotesk":"1.0","6b-amber-departure":"1.08","6c-cyan-vt":".86"}[key]
    v["wmfs"]={"6a-phosphor-grotesk":120,"6b-amber-departure":104,"6c-cyan-vt":170}[key]; v["wmls"]={"6a-phosphor-grotesk":"-5px","6b-amber-departure":"-2px","6c-cyan-vt":"6px"}[key]; v["mgfs"]={"6a-phosphor-grotesk":11,"6b-amber-departure":12,"6c-cyan-vt":17}[key]
    css = CSS % v
    if key=="6c-cyan-vt": css += ".logo{font-size:19px;letter-spacing:1px}.gt h3{font-weight:400}.stat b{font-size:34px;line-height:1}"
    if key=="6b-amber-departure": css += ".gt h3{font-weight:400}.top h1{font-family:var(--head);font-weight:400}.card h2{font-family:var(--head);font-weight:400}"
    head=f'<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link href="https://fonts.googleapis.com/css2?{v["gf"]}&display=block" rel="stylesheet"><style>{css}</style></head>'
    os.makedirs(f"{D}/{key}", exist_ok=True)
    side_sel = f'''<aside class="side"><div class="card"><div class="radar"></div><h4>Classic · 4.5.5</h4><h2>Tournament</h2><div class="kv" style="margin-top:10px"><span>Author</span><span>Ken Ronny Schouten</span><span>Size</span><span>80×80 · 9 bases</span><span>Host</span><span class="mo">157.230.15.236:15345</span><span>Ping</span><span>2 ms from play.xpilot.org</span></div></div>
<div class="card note">Each group joins with its own client; ▾ lists the other clients that can join. Ping is measured from play.xpilot.org. Needs a desktop browser and a keyboard.</div></aside>'''
    keys='<div class="keys">'+''.join(f'<kbd>{k}</kbd><span>{t}</span>' for k,t in KEYS)+'</div>'
    side_game = f'''<aside class="side"><div class="card"><h4>Controls</h4>{keys}</div><div class="card"><h4>Server</h4><div class="kv"><span>Map</span><span>Tournament</span><span>Author</span><span>Ken Ronny Schouten</span><span>Client</span><span>Classic 4.5.5</span><span>Ping</span><span>2 ms</span></div></div></aside>'''
    lst = f'<div class="pilot"><label>Pilot name</label><span class="nm">CosmicWolf</span></div>{grp(SERV[0],hover=("classic",0))}{grp(SERV[1],open_=("ng",0))}{grp(SERV[2])}{iogrp()}'
    servers = f'{head}<body><div class="app">{rail("Servers")}<main class="main"><div class="top">{mlogo()}<h1>Servers</h1><span class="sp"></span><a class="btn sm ghost">www.xpilot.org</a></div><div class="body"><div class="stage"><div class="crtwrap"><div class="crt"><div class="scr">{lst}</div><div class="glass"></div></div></div>{credits()}</div>{side_sel}</div></main></div></body></html>'
    game = f'{head}<body><div class="app">{rail("Servers")}<main class="main"><div class="top"><a class="crumb">Servers</a><span class="crumb">›</span><h1>Tournament</h1><span class="crumb" style="font-family:var(--mono);font-size:12px">157.230.15.236:15345 · classic 4.5.5</span><span class="sp"></span><span class="crumb"><span class="dot"></span>2 ms</span><a class="btn sm p">Leave</a></div><div class="body"><div class="stage"><div class="crtwrap"><div class="crt"><div class="gscr"><img src="../common/game.png"></div><div class="glass"></div></div></div>{credits()}</div>{side_game}</div></main></div></body></html>'
    TOP={"classic":[0,1,2],"ng":[1,2,0]}
    def mini(g):
        rows="".join(f'<div class="mr"><span class="mm">{h(g["servers"][i][0])}</span><span class="mp">{g["servers"][i][5]} ms</span><span class="split{" solo" if len(g["clients"])<2 else ""}"><a>Join</a>{"" if len(g["clients"])<2 else "<a>▾</a>"}</span></div>' for i in TOP[g["id"]])
        return f'<div class="mg"><div class="gt"><h3>{g["name"]}</h3></div><div class="rows">{rows}</div></div>'
    slist=f'<div class="hlist"><div class="hlh"><h4>Live servers</h4><a>All servers →</a></div>{mini(SERV[0])}{mini(SERV[1])}<div class="mg"><div class="gt"><h3>xpilot.io</h3></div><div class="rows"><div class="mr"><span class="mm">Separate browser game</span><span class="split solo"><a>Open ↗</a></span></div></div></div></div>'
    line={"6a-phosphor-grotesk":"The 1991 multiplayer space game, in your browser.","6b-amber-departure":"The 1991 multiplayer space game, in your browser.","6c-cyan-vt":"The 1991 multiplayer space game, in your browser."}[key]
    hero=f'<div class="hcrt crt"><img class="hframe" src="../common/f-ng-killing-hero.png"><div class="hshade"></div><div class="hcopy"><div class="wm">XPILOT</div><p>{line}</p><div class="hcta"><a class="btn p big">▶ Play now</a><small>Desktop browser + keyboard · ~14 MB first load</small></div></div><div class="hcap">LIVE · THE KILLING FIELD · XPILOT NG CLIENT</div><div class="glass"></div></div>'
    thumbs='<div class="thumbs"><figure><img src="../common/game.png"><figcaption>TOURNAMENT · CLASSIC</figcaption></figure><figure><img src="../common/f-ng-gp2.png"><figcaption>GRAND PRIX II · NG</figcaption></figure></div>'
    home = f'''{head}<body class="pg-home"><div class="app">{rail("Play")}<main class="main"><div class="top">{mlogo()}<h1 class="dtop">Home</h1><span class="sp"></span><a class="btn sm ghost">Download</a><a class="btn sm ghost">GitHub</a></div><div class="hbody"><div class="stage">{hero}{credits()}</div><aside class="hside">{slist}{thumbs}</aside></div></main></div></body></html>'''
    for n,b in [("home",home),("servers",servers),("game",game)]: open(f"{D}/{key}/{n}.html","w").write(b)
for k,v in V.items(): build(k,v)
