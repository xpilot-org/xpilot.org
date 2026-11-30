import sys, os; sys.path.insert(0,'common'); from common import h, D
V = {
 "6a-phosphor-grotesk": dict(gf="family=Space+Grotesk:wght@400;500;700&family=JetBrains+Mono:wght@400;500", ff="",
   head="'Space Grotesk',sans-serif", mono="'JetBrains Mono',monospace", disp="'Space Grotesk',sans-serif", dw="700", dls="-0.04em", wm=112,
   bg="#070a08", txt="#dfe8e2", mut="#7d8f84", faint="#1a221d", acc="#6ff0a0", on="#04140a", scr="#020403"),
 "6b-amber-departure": dict(gf="family=Inter:wght@400;500;600", ff="@font-face{font-family:'Departure Mono';src:url(../fonts/DepartureMono-Regular.woff2) format('woff2')}@font-face{font-family:'Commit Mono';src:url(../fonts/commit-mono-latin-400-normal.woff2) format('woff2')}",
   head="'Inter',sans-serif", mono="'Commit Mono',monospace", disp="'Departure Mono',monospace", dw="400", dls="-0.02em", wm=96,
   bg="#0b0907", txt="#ece5da", mut="#8f8475", faint="#221c15", acc="#ffb547", on="#1a0f00", scr="#040302"),
 "6c-cyan-vt": dict(gf="family=IBM+Plex+Sans:wght@400;500&family=IBM+Plex+Mono:wght@400;500&family=VT323", ff="",
   head="'IBM Plex Sans',sans-serif", mono="'IBM Plex Mono',monospace", disp="'VT323',monospace", dw="400", dls="0.04em", wm=128,
   bg="#060a0c", txt="#dde9ea", mut="#7c9196", faint="#16222600", acc="#5ef2d6", on="#02140f", scr="#020405"),
}
V["6c-cyan-vt"]["faint"]="#162226"
TOP5=[("Tournament",2),("Hemet Petroglyph from Maze Sto",17),("Planet X",72),("XPilot-Tournament Map (Bloods",100),("New Dark Hell-Next Generation",113)]
GROUPS=[("CLASSIC",[("Tournament",2),("Hemet Petroglyph from Maze Sto",17),("Planet X",72),("XPilot-Tournament Map (Bloods",100)]),
        ("XPILOT NG / TNG",[("New Dark Hell-Next Generation",113),("Grand Prix II",116),("The Killing Field",117),("Blood's vs Smartbots",117)]),
        ("BLOODSPILOT",[])]
CSS=r"""%(ff)s
:root{--bg:%(bg)s;--txt:%(txt)s;--mut:%(mut)s;--faint:%(faint)s;--acc:%(acc)s;--on:%(on)s;--scr:%(scr)s;--head:%(head)s;--mono:%(mono)s;--disp:%(disp)s}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%%;overflow:hidden;background:var(--bg);color:var(--txt);font:15px/1.5 var(--head);-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.nav{height:76px;display:flex;align-items:center;padding:0 64px;gap:36px}
.nav .wm{font:%(dw)s 22px var(--disp);letter-spacing:%(dls)s;color:var(--txt)}
.nav .sp{flex:1}
.nav a.i{font-size:14px;color:var(--mut)}.nav a.i.on{color:var(--txt)}
.nav a.leave{color:var(--acc);font-size:14px}
.screen{background:var(--scr);border-radius:18px;overflow:hidden;position:relative}
.screen::after{content:"";position:absolute;inset:0;pointer-events:none;background:repeating-linear-gradient(0deg,rgba(0,0,0,.12) 0 1px,transparent 1px 4px)}
.screen img{display:block;width:100%%;height:100%%;object-fit:cover}
/* home */
.home{display:grid;grid-template-columns:minmax(0,1fr) 380px;gap:88px;padding:28px 64px 0 64px;align-items:center;height:calc(100%% - 76px - 60px)}
.home .screen{height:100%%;max-height:680px}
.hero .big{font:%(dw)s %(wm)spx/0.9 var(--disp);letter-spacing:%(dls)s;color:var(--acc)}
.hero p{color:var(--mut);font-size:17px;margin:18px 0 34px}
.play{display:inline-block;background:var(--acc);color:var(--on);font:600 16px var(--head);padding:15px 34px;border-radius:12px}
.req{display:block;margin-top:12px;font:12px var(--mono);color:var(--mut);opacity:.75}
.mini{margin-top:56px;font-family:var(--mono)}
.mini div{display:grid;grid-template-columns:minmax(0,1fr) auto 48px;gap:18px;padding:9px 0;font-size:13.5px;align-items:baseline}
.mini .m{color:var(--mut);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mini .p{color:var(--mut);opacity:.6;font-size:12.5px}
.mini a.j{color:var(--acc);text-align:right}
.more{display:inline-block;margin-top:14px;font-size:13px;color:var(--mut)}
/* servers + game share one stage */
.stage{display:flex;justify-content:center;padding:16px 64px 0;height:calc(100%% - 76px - 60px)}
.stage .screen{width:1000px;height:100%%}
.list{padding:48px 0;max-width:600px;margin:0 auto;font-family:var(--mono)}
.pilot{display:flex;align-items:baseline;gap:16px;margin-bottom:44px;font-size:13px;color:var(--mut)}
.pilot span{color:var(--txt);font-size:17px;border-bottom:1px solid var(--faint);padding:0 2px 4px;min-width:220px}
.g{margin-bottom:30px}
.g h3{font:500 12px var(--mono);letter-spacing:.14em;color:var(--acc);margin-bottom:8px}
.g div{display:grid;grid-template-columns:minmax(0,1fr) 70px 64px;gap:16px;padding:7px 0;font-size:14px}
.g .m{color:var(--mut);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.g .p{color:var(--mut);opacity:.6;text-align:right;font-size:13px}
.g a{color:var(--acc);text-align:right}
.g .none{display:block;color:var(--mut);opacity:.5;font-size:13px}
.foot{height:60px;display:flex;align-items:center;justify-content:center;font:12px var(--mono);color:var(--mut);opacity:.6;gap:22px}
.game img{object-fit:contain}
@media (max-width:600px){
 .nav{height:60px;padding:0 20px;gap:20px}.nav .wm{font-size:19px}
 .home{display:block;padding:8px 20px 0;height:auto}
 .home .screen{height:250px;border-radius:14px}
 .hero{padding-top:34px}.hero .big{font-size:calc(%(wm)spx * .6)}.hero p{font-size:15px;margin:12px 0 24px}
 .mini{margin-top:40px}
 .stage{padding:4px 12px 0;height:calc(100%% - 60px - 60px)}.stage .screen{width:100%%}
 .list{padding:28px 18px}.pilot span{min-width:0;flex:1}
 .g div{grid-template-columns:minmax(0,1fr) 56px 44px;gap:10px}
 .foot{font-size:10.5px;gap:12px;flex-wrap:wrap;padding:0 12px;text-align:center}
}
"""
def nav(on, leave=False):
    items=[("Play","home"),("Servers","servers"),("About","about")]
    r='<a class="leave">Leave</a>' if leave else ''.join(f'<a class="i{" on" if k==on else ""}">{k}</a>' for k,_ in items)
    return f'<div class="nav"><span class="wm">XPILOT</span><span class="sp"></span>{r}</div>'
FOOT='<div class="foot"><span>XPilot · XPilot NG · BloodsPilot · unkernel · wisp-js · Debian</span></div>'
for key,v in V.items():
    css=CSS%v
    head=f'<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link href="https://fonts.googleapis.com/css2?{v["gf"]}&display=block" rel="stylesheet"><style>{css}</style></head>'
    mini=''.join(f'<div><span class="m">{h(m)}</span><span class="p">{p} ms</span><a class="j">Join</a></div>' for m,p in TOP5)
    home=f'''{head}<body>{nav("Play")}<div class="home"><div class="screen"><img src="../common/f-hero-clean.png"></div>
<div class="hero"><div class="big">XPILOT</div><p>Multiplayer space combat, in your browser.</p><a class="play">Play</a><span class="req">Desktop browser · keyboard</span>
<div class="mini">{mini}</div><a class="more">All servers →</a></div></div>{FOOT}</body></html>'''
    gl=''
    for name,rows in GROUPS:
        body=''.join(f'<div><span class="m">{h(m)}</span><span class="p">{p} ms</span><a>Join</a></div>' for m,p in rows) or '<span class="none">None online</span>'
        gl+=f'<div class="g"><h3>{name}</h3>{body}</div>'
    servers=f'''{head}<body>{nav("Servers")}<div class="stage"><div class="screen"><div class="list"><div class="pilot">PILOT <span>CosmicWolf</span></div>{gl}</div></div></div>{FOOT}</body></html>'''
    game=f'''{head}<body>{nav("Servers",leave=True)}<div class="stage"><div class="screen game"><img src="../common/game.png"></div></div><div class="foot"><span>A S turn</span><span>Shift thrust</span><span>Enter fire</span><span>Space shield</span><span>Tournament · 2 ms</span></div></body></html>'''
    for n,b in [("home",home),("servers",servers),("game",game)]: open(f"{D}/{key}/{n}.html","w").write(b)
