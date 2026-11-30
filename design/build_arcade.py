import sys, random; sys.path.insert(0,'common'); from common import *
DIR="3-vector-arcade"
CSS = r"""
:root{--c:#3df5ff;--m:#ff3ea5;--y:#ffe14d;--w:#e9f6ff;--bg:#020208;--disp:'Audiowide',sans-serif;--mono:'Share Tech Mono',monospace}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;overflow:hidden;background:var(--bg);color:var(--w);font:15px/1.5 var(--mono)}
body{background:radial-gradient(ellipse at 50% 120%,rgba(255,62,165,.18),transparent 55%),radial-gradient(ellipse at 50% -20%,rgba(61,245,255,.12),transparent 50%),var(--bg)}
.glow-c{color:var(--c);text-shadow:0 0 4px var(--c),0 0 18px rgba(61,245,255,.7)}
.glow-m{color:var(--m);text-shadow:0 0 4px var(--m),0 0 18px rgba(255,62,165,.7)}
.glow-y{color:var(--y);text-shadow:0 0 4px var(--y),0 0 18px rgba(255,225,77,.6)}
.nav{height:56px;display:flex;align-items:center;gap:30px;padding:0 44px;border-bottom:1px solid rgba(61,245,255,.25);box-shadow:0 1px 18px rgba(61,245,255,.15)}
.nav .logo{font:22px var(--disp);letter-spacing:3px}
.nav a{font:13px var(--disp);letter-spacing:2px;color:#8aa3b8}.nav a.on{color:var(--c);text-shadow:0 0 10px var(--c)}
.nav .sp{flex:1}.nav .fp{font:13px var(--disp);letter-spacing:2px}
.hero{position:relative;height:844px;overflow:hidden}
.hero svg.land{position:absolute;inset:0;width:100%;height:100%}
.logo-big{position:absolute;top:120px;width:100%;text-align:center;font:150px/1 var(--disp);letter-spacing:18px;color:transparent;-webkit-text-stroke:2px var(--c);filter:drop-shadow(0 0 6px var(--c)) drop-shadow(0 0 26px rgba(61,245,255,.6))}
.sub{position:absolute;top:300px;width:100%;text-align:center;font:18px var(--disp);letter-spacing:8px}
.start{position:absolute;top:380px;left:50%;transform:translateX(-50%);display:flex;gap:22px;align-items:center}
.btn{white-space:nowrap;font:15px var(--disp);letter-spacing:3px;padding:14px 30px;border:2px solid var(--c);color:var(--c);box-shadow:0 0 12px rgba(61,245,255,.6),inset 0 0 12px rgba(61,245,255,.35);text-shadow:0 0 8px var(--c);border-radius:4px}
.btn.m{border-color:var(--m);color:var(--m);box-shadow:0 0 12px rgba(255,62,165,.6),inset 0 0 12px rgba(255,62,165,.35);text-shadow:0 0 8px var(--m)}
.btn.y{border-color:var(--y);color:var(--y);box-shadow:0 0 10px rgba(255,225,77,.5),inset 0 0 10px rgba(255,225,77,.3);text-shadow:0 0 8px var(--y)}
.btn.sm{font-size:11px;padding:6px 10px;letter-spacing:1.5px}
.blink{position:absolute;top:470px;width:100%;text-align:center;font:13px var(--disp);letter-spacing:5px;color:var(--y);text-shadow:0 0 10px var(--y)}
.ticker{position:absolute;left:0;right:0;bottom:0;height:64px;display:flex;align-items:center;gap:60px;padding:0 44px;border-top:1px solid rgba(255,62,165,.4);background:rgba(2,2,8,.8);font-size:14px;white-space:nowrap;overflow:hidden}
.ticker b{font:12px var(--disp);letter-spacing:2px;color:var(--m);text-shadow:0 0 8px var(--m);margin-right:12px}
/* servers */
.wrap{padding:34px 60px}
.head{display:flex;align-items:flex-end;gap:30px;margin-bottom:26px}
.head h1{font:44px var(--disp);letter-spacing:6px}
.pilot{display:flex;align-items:center;gap:12px;font:12px var(--disp);letter-spacing:2px;color:#8aa3b8;margin-left:auto}
.pilot span.in{font:18px var(--mono);color:var(--y);border-bottom:2px solid var(--y);padding:2px 10px;min-width:200px;text-shadow:0 0 8px rgba(255,225,77,.6);letter-spacing:1px}
.lane{display:grid;grid-template-columns:240px repeat(4,1fr);gap:18px;margin-bottom:24px;align-items:stretch}
.lane .lab{display:flex;flex-direction:column;justify-content:center;border-left:3px solid currentColor;padding-left:14px}
.lane .lab h2{font:20px var(--disp);letter-spacing:2px}.lane .lab span{font-size:12px;color:#7d93a8}
.card{border:1px solid currentColor;border-radius:8px;padding:12px 12px;position:relative;box-shadow:0 0 10px rgba(255,255,255,.04),inset 0 0 20px rgba(255,255,255,.02);display:grid;grid-template-columns:64px 1fr;gap:14px;align-items:center;min-height:128px}
.card svg{width:64px;height:64px}
.card .mp{font:14px var(--disp);letter-spacing:.5px;color:var(--w);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.card .hs{font-size:11.5px;color:#7d93a8;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.card .st{display:flex;gap:10px;align-items:center;margin-top:14px;font-size:13px}
.card .st .btn{margin-left:auto}.card .st span{white-space:nowrap}
.bottomland{position:fixed;left:0;bottom:0;width:100%;height:170px;opacity:.5;pointer-events:none}
.card.hot{box-shadow:0 0 18px currentColor,inset 0 0 18px rgba(61,245,255,.15)}
.c-c{color:var(--c)}.c-m{color:var(--m)}.c-y{color:var(--y)}.c-w{color:#cfe3f2}
.ghost{border:1px dashed currentColor;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:13px;opacity:.55;grid-column:span 4;min-height:70px}
.foot{display:flex;gap:30px;font-size:12px;color:#6c8296;margin-top:10px}
/* game */
.cab{display:grid;grid-template-columns:200px 1fr 200px;grid-template-rows:auto 1fr;gap:12px 26px;padding:10px 40px 0;height:calc(100% - 56px)}
.marq{grid-column:1/-1;text-align:center;font:30px var(--disp);letter-spacing:10px;padding:6px 0 0}
.marq small{display:block;font:12px var(--mono);letter-spacing:2px;color:#7d93a8}
.screen{border:2px solid var(--c);border-radius:14px;padding:8px;max-width:910px;justify-self:center;box-shadow:0 0 22px rgba(61,245,255,.5),inset 0 0 22px rgba(61,245,255,.25);align-self:start}
.screen img{display:block;width:100%;border-radius:6px}
.panel{display:flex;flex-direction:column;gap:14px;padding-top:20px}
.panel h3{font:13px var(--disp);letter-spacing:3px;margin-bottom:4px}
.ab{display:flex;align-items:center;gap:14px;font-size:14px;color:#cfe3f2}
.ab i{width:46px;height:46px;border-radius:50%;border:2px solid currentColor;display:flex;align-items:center;justify-content:center;font:600 11px var(--mono);font-style:normal;box-shadow:0 0 10px currentColor,inset 0 0 10px rgba(255,255,255,.12)}
"""
def ship(c,sc=1,rot=0,x=0,y=0,w=2): return f'<g transform="translate({x},{y}) rotate({rot}) scale({sc})"><path d="{SHIP}" fill="none" stroke="{c}" stroke-width="{w/sc}" stroke-linejoin="round"/></g>'
def nav(on):
    it=["PLAY","SERVERS","LEARN","DEVELOP","COMMUNITY","ABOUT"]
    return f'<div class="nav"><span class="logo glow-c">XPILOT</span>{"".join(f"<a class={chr(34)}{"on" if i==on else ""}{chr(34)}>{i}</a>" for i in it)}<span class="sp"></span><span class="fp glow-y">FREE PLAY · 8 SERVERS</span></div>'
random.seed(4)
sparks=''.join(f'<circle cx="{880+random.gauss(0,1)*30+i*1.5}" cy="{585+i*2.2+random.gauss(0,1)*8}" r="{random.choice([1,1.5,2])}" fill="{random.choice(["#ffe14d","#ff3ea5","#ff9a3d"])}"/>' for i in range(40))
stars=''.join(f'<circle cx="{random.randint(0,1440)}" cy="{random.randint(0,600)}" r="{random.choice([.8,1,1.3])}" fill="#bfe8ff" opacity="{random.choice([.4,.7,1])}"/>' for _ in range(90))
land=f'''<svg class="land" viewBox="0 0 1440 844" preserveAspectRatio="none"><defs><filter id="g"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>{stars}
<g filter="url(#g)" fill="none" stroke-width="2.2"><path stroke="#ff3ea5" d="M0,700 L120,640 L220,660 L300,590 L420,590 L470,640 L600,640 L660,700 L780,700 L820,660 L960,660 L1010,600 L1120,600 L1200,650 L1320,620 L1440,680"/>
<path stroke="#3df5ff" opacity=".7" d="M0,760 L180,730 L260,760 L420,740 L560,770 L720,750 L900,770 L1080,745 L1260,770 L1440,750"/>
<path stroke="#ffe14d" d="M1010,600 L1010,585 L1060,585 L1060,600"/><text x="1035" y="580" fill="#ffe14d" stroke="none" font-family="Audiowide" font-size="14" text-anchor="middle">F</text>
{ship("#3df5ff",2.2,-28,900,560,2.4)}{ship("#ff3ea5",1.6,150,320,575,2.2)}<path stroke="#3df5ff" stroke-dasharray="2 10" d="M880,535 L380,590"/></g>{sparks}</svg>'''
news=''.join(f'<span><b>{d.upper()}</b>{t} — {b}</span>' for d,t,b in NEWS[:2])
home = nav("PLAY") + f'''<section class="hero">{land}<div class="logo-big">XPILOT</div><div class="sub glow-m">MULTIPLAYER SPACE ACTION · SINCE 1991</div>
<div class="start"><a class="btn">▶ PLAY IN BROWSER</a><a class="btn m">DOWNLOAD 4.5.5</a><a class="btn y">HOW TO FLY</a></div>
<div class="blink">CLASSIC · NG · BLOODSPILOT — BUILT FROM SOURCE, RUNNING IN THE PAGE</div><div class="ticker">{news}</div></section>'''
def glyph(seed,col):
    r=random.Random(seed); pts=[]
    for i in range(7):
        a=i/7*6.283; d=r.uniform(14,26); import math; pts.append(f"{28+d*math.cos(a):.0f},{28+d*math.sin(a):.0f}")
    return f'<svg viewBox="0 0 56 56"><polygon points="{" ".join(pts)}" fill="none" stroke="currentColor" stroke-width="1.5" style="filter:drop-shadow(0 0 3px currentColor)"/><rect x="25" y="25" width="6" height="6" fill="none" stroke="currentColor"/></svg>'
def lane(g,cls):
    lab=f'<div class="lab {cls}"><h2>{g["name"].upper().replace("XPILOT NG / TNG","NG / TNG")}</h2><span>{g["sub"]}</span></div>'
    if not g["servers"]: return f'<div class="lane">{lab}<div class="ghost {cls}">NO BLOODSPILOT ARENAS ONLINE · INSERT SERVER</div></div>'
    cards=''.join(f'<div class="card {cls}{" hot" if g["id"]=="classic" and i==0 else ""}">{glyph(s["map"],cls)}<div style="min-width:0"><div class="mp">{h(s["map"])}</div><div class="hs">{s["host"]}:{s["port"]} · {s["ver"]}</div><div class="st"><span>0/{s["bases"]}</span><span style="color:#7d93a8">{s["ping"]} ms</span><a class="btn sm {"m" if cls=="c-m" else ""}">JOIN</a></div></div></div>' for i,s in enumerate(g["servers"]))
    return f'<div class="lane">{lab}{cards}</div>'
servers = nav("SERVERS") + f'''<div class="wrap"><div class="head"><h1 class="glow-c">SELECT ARENA</h1><span style="color:#7d93a8;font-size:13px;padding-bottom:8px">8 online · 11 hidden · ping from play.xpilot.org</span>
<div class="pilot">PILOT <span class="in">{PILOT}_</span></div></div>{lane(GROUPS[0],"c-c")}{lane(GROUPS[1],"c-m")}{lane(GROUPS[2],"c-y")}
<div class="lane"><div class="lab c-w"><h2>XPILOT.IO</h2><span>separate game · own servers</span></div><div class="ghost c-w" style="opacity:.9;justify-content:space-between;padding:0 20px;border-style:solid"><span>An XPilot-style browser game by Matt Parker</span><a class="btn sm y">OPEN ↗</a></div></div>
<div class="foot"><span>Each lane joins with its own client</span><span>Servers silent for 5 min are hidden</span><span>Desktop browser + keyboard</span></div></div>'''+land.replace('class="land"','class="bottomland"').replace('viewBox="0 0 1440 844"','viewBox="0 560 1440 284"')
L=KEYS[:4]; R=KEYS[4:]
ab=lambda ks,c: ''.join(f'<div class="ab"><i class="{c}">{k.upper()}</i>{v}</div>' for k,v in ks)
game = nav("SERVERS") + f'''<div class="cab"><div class="marq glow-m">TOURNAMENT<small>157.230.15.236:15345 · CLASSIC 4.5.5 · 2 MS</small></div><div class="panel"><h3 class="glow-c">FLY</h3>{ab(L,"c-c")}<h3 class="glow-m" style="margin-top:20px">ARENA</h3><div style="font-size:13px;color:#a9bccc">Tournament<br>Ken Ronny Schouten<br>80×80 · 9 bases · 2 ms</div></div>
<div class="screen"><img src="../common/game.png"></div><div class="panel"><h3 class="glow-m">FIGHT</h3>{ab(R,"c-m")}<a class="btn y sm" style="margin-top:26px;align-self:flex-start">◀ BACK TO ARENAS</a></div></div>'''
for n,b in [("home",home),("servers",servers),("game",game)]: write(DIR,n,b,CSS,["Audiowide","Share+Tech+Mono"])
