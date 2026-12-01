# v15: focused prototype. xpilot.org home -> play.xpilot.org servers -> game chrome, and back.
# The old 7-view experiment is kept in archive-v14/.
import re
A=open('archive-v14/index.html').read()
css0=A[A.find('<style>')+8:A.find('</style>')].split('\n')
keep=list(range(0,10))+[11,12,15,16]+list(range(18,24))+[25]+list(range(27,44))+list(range(93,107))+list(range(118,133))+[151,152,154]
css='\n'.join(css0[i] for i in keep).replace('.v4','.home').replace('.v3','.inner')
defs=A[A.find('<svg width="0" height="0"'):]; defs=defs[:defs.find('</svg>')+6]
defs=defs.replace('<filter id="xglow" x="-15%" y="-60%" width="130%" height="220%"><feGaussianBlur stdDeviation="8"/></filter>','<filter id="xglow" x="-30%" y="-120%" width="160%" height="340%"><feGaussianBlur stdDeviation="9"/></filter><filter id="xglow3" x="-40%" y="-160%" width="180%" height="420%"><feGaussianBlur stdDeviation="18"/></filter>')
defs=defs.replace('<filter id="xglow2" x="-10%" y="-40%" width="120%" height="180%">','<filter id="xglow2" x="-20%" y="-80%" width="140%" height="260%">')
defs=defs.replace('<use href="#wmp" stroke="#1aa8ff" opacity=".6" filter="url(#xglow)"/>','<use href="#wmp" stroke="#1f5bff" opacity=".75" filter="url(#xglow3)"/><use href="#wmp" stroke="#19b4ff" opacity=".9" filter="url(#xglow)"/>')
defs=defs.replace('<use href="#wmp" stroke="#38dcff" opacity=".45" filter="url(#xglow2)"/>','<use href="#wmp" stroke="#5fe6ff" opacity=".6" filter="url(#xglow2)"/>')
assert 'xglow3' in defs and 'opacity=".6" filter="url(#xglow2)"' in defs
v4=A[A.find('<section class="view v4'):]; v4=v4[:v4.find('</section>')]
split=v4[v4.find('<div class="split">'):].rstrip()
SNAV=None
MENU='<nav class="menu">\n        <div class="navlink"><a class="nt" href="#" data-go="inner" data-anchor="pg-gameplay">Gameplay</a><span class="nd"><a class="sl" href="#" data-go="inner" data-anchor="xp-rules">Rules</a>, <a class="sl" href="#" data-go="inner" data-anchor="xp-maps">maps</a> and <a class="sl" href="#" data-go="inner" data-anchor="xp-families">server families</a></span></div>\n        <div class="navlink"><a class="nt" href="#" data-go="inner" data-anchor="pg-development">Development</a><span class="nd"><a class="sl" href="#" data-go="inner" data-anchor="xp-source">Source code</a>, <a class="sl" href="#" data-go="inner" data-anchor="xp-forks">forks</a> and <a class="sl" href="#" data-go="inner" data-anchor="xp-source">servers</a></span></div>\n        <div class="navlink"><a class="nt" href="#" data-go="inner" data-anchor="pg-community">Community</a><span class="nd"><a class="sl" href="#" data-go="lobby">Live servers</a>, <a class="sl" href="#" data-go="inner" data-anchor="xp-community">tournaments</a>, <a class="sl" href="#" data-go="inner" data-anchor="xp-users">players</a></span></div>\n        <div class="navlink"><a class="nt" href="#" data-go="inner" data-anchor="pg-about">About</a><span class="nd"><a class="sl" href="#" data-go="inner" data-anchor="xp-story">Origin story</a>, <a class="sl" href="#" data-go="inner" data-anchor="xp-authors">authors</a> and <a class="sl" href="#" data-go="inner" data-anchor="xp-updates">news</a></span></div>\n        <div class="navlink"><a class="nt" href="#" data-go="inner" data-anchor="pg-modern">Modern</a><span class="nd"><a class="sl" href="#" data-go="inner" data-anchor="modern-protocols">xpilot-web-protocols</a>, <a class="sl" href="#" data-go="inner" data-anchor="browser-play">web apps</a> and <a class="sl" href="#" data-go="inner" data-anchor="xp-maintainers">maintainers</a></span></div>\n      </nav>'
split=split.replace('<div class="split">','<div class="split swap">',1)
split=split.replace('data-goto="inner"','data-go="inner"')
split=split.replace('<p class="line">Multiplayer space action</p>','<p class="line">Multiplayer space action since 1991</p>')
split=split.replace('Born in 1991, XPilot was one of the first action games played over the Internet, on Unix workstations running X11.','XPilot was one of the first Internet action games, made for Unix workstations running X11.')
split=split.replace('XPilot was one of the first Internet action games, made for Unix workstations running X11.','XPilot was one of the first action games played over the Internet, written for Unix workstations running X11.')
split=split.replace('It grew a worldwide community with ','It grew a worldwide community and ').replace('>live tournaments</a>, inspired ','>its own tournaments</a>, split into ').replace('This site is its home and archive, and a way to play the different versions today.','This is its home and archive, and the place to play it today.')
assert 'its own tournaments' in split and 'the place to play it today' in split and 'one of the first action games played over the Internet' in split
assert 'since 1991</p>' in split and 'Born in' not in split
split=re.sub(r'<nav class="menu">.*?</nav>',lambda m:MENU,split,flags=re.S)
SNAV='<div class="srow"><a class="nt" href="#" data-go="inner" data-anchor="xp-families">Gameplay</a><div class="subs"><a class="ss" href="#" data-go="inner" data-anchor="xp-families">Server families</a><a class="ss" href="#" data-go="inner" data-anchor="xp-clients">Which client joins</a><a class="ss" href="#" data-go="inner" data-anchor="xp-rules">How it plays</a></div></div><div class="srow"><a class="nt" href="#" data-go="inner" data-anchor="xp-forks">Development</a><div class="subs"><a class="ss" href="#" data-go="inner" data-anchor="xp-forks">Forks and ports</a><a class="ss" href="#" data-go="inner" data-anchor="xp-source">Source code and servers</a></div></div><div class="srow"><a class="nt" href="#" data-go="inner" data-anchor="xp-community">Community</a><div class="subs"><a class="ss" href="#" data-go="lobby">Live servers</a><a class="ss" href="#" data-go="inner" data-anchor="xp-community">Tournaments and players</a></div></div><div class="srow"><a class="nt" href="#" data-go="inner" data-anchor="xp-story">About</a><div class="subs"><a class="ss" href="#" data-go="inner" data-anchor="xp-story">Origin story</a><a class="ss" href="#" data-go="inner" data-anchor="xp-milestones">Milestones</a><a class="ss" href="#" data-go="inner" data-anchor="xp-updates">Updates</a></div></div>'
assert SNAV.count('srow')==4
assert 'server families' in split.replace(' data-stage ',' data-go="lobby" ')
assert split.count(' data-stage ')==1
split=split.replace(' data-stage ',' data-stage data-go="lobby" role="button" ')
split=split.replace('<a class="cta big" href="https://play.xpilot.org/" target="_blank" rel="noopener"><i></i>Play</a>','<a class="cta big play2" href="#" data-go="lobby"><i></i><span class="p2"><b>Play in browser</b><small class="p2-new">XPilot Web <em class="p2-badge">NEW!</em></small><small>Classic, NG, BloodsPilot, xpilot.io</small></span></a>')
assert 'play2' in split
_ann='<aside class="announce"><p><span class="when">1 December 2026</span><b>XPilot Web 0.5</b> is live: a native browser client, direct WebTransport, and a new HTTPS meta server. <a class="xl" href="#" data-go="inner" data-anchor="pg-modern">How is this possible?</a> · <a class="xl" href="#" data-go="inner" data-anchor="xp-updates">What\'s new</a></p></aside>'
assert '<div class="acts">' in split
split=split.replace('<div class="acts">', _ann+'<div class="acts">', 1)
assert 'announce' in split and "What's new" in split
v3=A[A.find('<section class="view v3'):]; v3=v3[:v3.find('</section>')]
wrap=v3[v3.find('<div class="wrap">'):].rstrip()
_o,_n=('<h1 class="pg">Server families</h1>','<h1 class="pg" id="xp-families">Server families</h1>')
assert _o in wrap,_o
wrap=wrap.replace(_o,_n,1)
_o,_n=("On play.xpilot.org each family has its own group, and Join uses that family's client.</p>",'On <a class="xl" href="#" data-go="lobby">play.xpilot.org</a> each family has its own group, and Join uses that family\'s client.</p>')
assert _o in wrap,_o
wrap=wrap.replace(_o,_n,1)
_o,_n=('<h3>Classic<span','<h3><a class="fl" href="#" data-go="lobby" data-filter="classic">Classic</a><span')
assert _o in wrap,_o
wrap=wrap.replace(_o,_n,1)
_o,_n=('<h3>XPilot NG and TNG<span','<h3><a class="fl" href="#" data-go="lobby" data-filter="ng">XPilot NG and TNG</a><span')
assert _o in wrap,_o
wrap=wrap.replace(_o,_n,1)
_o,_n=('<h3>BloodsPilot<span','<h3><a class="fl" href="#" data-go="lobby" data-filter="bloods">BloodsPilot</a><span')
assert _o in wrap,_o
wrap=wrap.replace(_o,_n,1)
_o,_n=('<h3>xpilot.io<span','<h3><a class="fl" href="#" data-go="lobby" data-filter="io">xpilot.io</a><span')
assert _o in wrap,_o
wrap=wrap.replace(_o,_n,1)
_o,_n=('<h2 class="pg">Which client joins which server</h2>','<h2 class="pg" id="xp-clients">Which client joins which server</h2>')
assert _o in wrap,_o
wrap=wrap.replace(_o,_n,1)
_o,_n=('<h2 class="pg" id="xp-story">','<h2 class="pg" id="xp-rules">How it plays</h2>\n    <p class="body">You fly a small ship with thrust, turn and fire, against gravity and your own momentum. Shields stop shots, fuel runs low and you refuel at fuel cells, and wall cannons guard the maps. Maps are hand-made, from tight caves to open team arenas, and each server sets its own rules. The <a class="xl" href="#" data-go="game">game screen</a> lists the controls.</p>\n    <h2 class="pg" id="xp-story">')
assert _o in wrap,_o
wrap=wrap.replace(_o,_n,1)
_o,_n=('Servers are still listed today, and play.xpilot.org joins them from the browser.','Servers are still listed today, and <a class="xl" href="#" data-go="lobby">play.xpilot.org</a> joins them from the browser. See the <a class="xl" href="#" data-go="lobby">live servers</a>.')
assert _o in wrap,_o
wrap=wrap.replace(_o,_n,1)
_o,_n=('and the classic clients now run in the browser.</p>','and the classic clients now run in the browser.</p>\n    <h2 class="pg" id="xp-source">Source code and servers</h2>\n    <p class="body">The source code is open, on <a class="xl" href="https://github.com/xpilot-org/xpilot-classic" target="_blank" rel="noopener">GitHub</a>, and anyone can run a server. Servers report to meta.xpilot.org, which is how they show up in the <a class="xl" href="#" data-go="lobby">server list</a>.</p>')
assert _o in wrap,_o
wrap=wrap.replace(_o,_n,1)
_o='<h2 class="pg" id="xp-story">The story</h2>'
assert _o in wrap
wrap=wrap.replace(_o,'<h2 class="pg" id="xp-story">Origin story</h2>',1)
_o='Releases continued through the 1990s, up to Classic 4.5.5.</p>'
assert _o in wrap
wrap=wrap.replace(_o,_o+'\n    <p class="body">It borrowed from Asteroids and Gravitar in the arcades and Thrust and Gravity Force at home, and added a client and server, a meta server listing games around the world, and maps anyone could make.</p>\n    <h2 class="pg" id="xp-milestones">Milestones</h2>\n    <ol class="log"><li><span class="when">1991</span><span class="what">The first XPilot, by Bjørn Stabell and Ken Ronny Schouten, for Unix workstations running X11.</span></li><li><span class="when">1990s</span><span class="what">Releases through the decade, with a meta server listing games around the world and world-wide rating servers.</span></li><li><span class="when">2000s</span><span class="what">XPilot NG and TNG carry the server on with polygon maps; BloodsPilot adds new X11 clients.</span></li><li><span class="when">July 2009</span><span class="what">XPilot for the iPhone, by 7b5labs, with touch steering and thrust.</span></li><li><span class="when">January 2010</span><span class="what">XPilot Classic 4.5.5, the last classic release.</span></li><li><span class="when">November 2026</span><span class="what">Play in the browser at play.xpilot.org, with the classic clients.</span></li></ol>\n    <h2 class="pg" id="xp-updates">Updates</h2>\n    <p class="body">Site and service log, from the xpilot.org news archive.</p>\n    <ol class="log"><li><span class="when">November 2026</span><span class="what">Back online: meta.xpilot.org and meta2.xpilot.org list running games again. The source moved from CVS on SourceForge to git on GitHub, with history back to 1992.</span></li><li><span class="when">January 2010</span><span class="what">www.xpilot.org redesigned around the classic game.</span></li><li><span class="when">November 2009</span><span class="what">meta.xpilot.org moved to a new host after fifteen years.</span></li></ol>',1)


ship='<svg class="ico"><use href="#ship"/></svg>'

css+=r'''
.home .wm{height:60px}
.wm{filter:drop-shadow(0 0 14px rgba(40,190,255,.45)) drop-shadow(0 0 36px rgba(31,91,255,.4)) !important}
a.xl,.xl{color:#67d4ff;text-decoration:none;text-decoration-color:rgba(103,212,255,.6);text-underline-offset:3px;text-decoration-thickness:1px;transition:color .2s,text-decoration-color .2s}
a.xl:hover,.xl:hover{color:#bdf0ff;text-decoration-color:#bdf0ff}
.home .menu .nt{color:#8fdcff;font-weight:500;transition:color .2s}
.home .menu .nt:hover{color:#d8f5ff}
.sl,a.sl{color:#67d4ff;transition:color .2s}.sl:hover,a.sl:hover{color:#d8f5ff}
.log{list-style:none;margin-top:14px;border-top:1px solid rgba(255,255,255,.1)}
.log li{display:grid;grid-template-columns:120px minmax(0,1fr);gap:16px;padding:12px 0;border-bottom:1px solid rgba(255,255,255,.1);font-size:14.5px;line-height:1.55}
.log .when{color:#94a3b8;font-variant-numeric:tabular-nums}.log .what{color:#d4dce8}
.cta.big.play2{height:auto;padding:10px 24px 10px 20px;gap:13px;border-radius:10px}
.cta.big.play2 i{border-left-width:9px;border-top-width:6px;border-bottom-width:6px}
.play2 .p2{display:flex;flex-direction:column;align-items:flex-start;line-height:1.25}
.play2 .p2 b{font-size:15.5px;font-weight:650;color:#0d1017;letter-spacing:.01em}
.play2 .p2 small{margin-top:2px;font-size:12px;font-weight:500;color:#3b4456;letter-spacing:.01em}
.play2 .p2 small.p2-new{margin-top:3px;color:#0d1017;font-weight:600;display:flex;align-items:center;gap:5px}
.play2 .p2 .p2-badge{font-style:normal;font-size:10px;font-weight:700;letter-spacing:.04em;color:#fff;background:#0284c7;padding:1px 5px;border-radius:4px;line-height:1.3}
.play2:hover .p2 small{color:#1f2633}
.toc2{margin-top:18px;display:flex;flex-wrap:wrap;gap:6px 18px;font-size:13.5px}
.fam h3 a,a.fl{color:#8fdcff;transition:color .2s}.fam h3 a:hover,a.fl:hover{color:#d8f5ff}
.sp{flex:1}
/* transitions */
.view{transition:opacity .38s cubic-bezier(.4,0,.2,1),transform .42s cubic-bezier(.2,.8,.2,1),visibility 0s linear .42s}
.view.on{transition:opacity .38s cubic-bezier(.4,0,.2,1),transform .42s cubic-bezier(.2,.8,.2,1)}
.home .copy{transition:opacity .3s ease,transform .42s cubic-bezier(.2,.8,.2,1)}
.home.out .copy{opacity:0;transform:translateX(18px)}
.home.out .monitor{visibility:hidden}
.xpf{position:absolute;z-index:40;display:none;border-radius:20px;box-shadow:0 24px 60px #000d;
 transition:left .5s cubic-bezier(.65,0,.25,1),top .5s cubic-bezier(.65,0,.25,1),width .5s cubic-bezier(.65,0,.25,1),height .5s cubic-bezier(.65,0,.25,1),border-radius .5s cubic-bezier(.65,0,.25,1),opacity .3s ease}
.xpf .shell{position:absolute;inset:0;border-radius:inherit;background:linear-gradient(160deg,#e4dfd2 0,#cfc8b6 45%,#b3ab97 100%);box-shadow:inset 0 2px 0 #fff8,inset 0 -3px 6px #0004;transition:opacity .5s cubic-bezier(.65,0,.25,1)}
.xpf .ring{position:absolute;left:26px;top:26px;right:26px;bottom:46px;border-radius:24px/28px;background:#050607;box-shadow:inset 0 0 0 2px #8f8878,inset 0 4px 10px #000,0 0 0 3px #a49c88;transition:opacity .5s cubic-bezier(.65,0,.25,1)}
.xpf .glass{position:absolute;left:38px;top:38px;right:38px;bottom:58px;border-radius:12px/16px;overflow:hidden;background:#000;box-shadow:0 0 24px #4a7dff2e;transition:left .5s cubic-bezier(.65,0,.25,1),top .5s cubic-bezier(.65,0,.25,1),right .5s cubic-bezier(.65,0,.25,1),bottom .5s cubic-bezier(.65,0,.25,1),border-radius .5s cubic-bezier(.65,0,.25,1)}
.xpf .glass:after{content:"";position:absolute;inset:0;pointer-events:none;z-index:9;border-radius:inherit;background:linear-gradient(170deg,#ffffff0c 0,#0000 28%),radial-gradient(ellipse at 50% 45%,#0000 70%,#0005 100%)}
.xpf canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
.xpf .dim{position:absolute;inset:0;background:#05070a;opacity:0;transition:opacity .5s cubic-bezier(.65,0,.25,1)}
.xpf.big .dim{opacity:.84}
.xpf .badge{transition:opacity .4s cubic-bezier(.65,0,.25,1)}
.xpf.edge{border-radius:0;box-shadow:none}.xpf.edge .shell,.xpf.edge .ring,.xpf.edge .badge{opacity:0}.xpf.edge .glass{left:0;top:0;right:0;bottom:0;border-radius:0}
.xpf.fade{opacity:0}
/* shared bar */
.bar{position:absolute;left:0;right:0;top:0;height:56px;display:flex;align-items:center;gap:22px;padding:0 28px;background:#0a0d13;border-bottom:1px solid #1a2030;z-index:5}
.bar .sp{flex:1}
.back{display:inline-flex;align-items:center;gap:7px;font-size:13.5px;font-weight:500;color:#67d4ff;transition:color .2s}
.back:hover{color:#d8f5ff}
.back b{font-weight:400;transition:transform .2s}.back:hover b{transform:translateX(-3px)}
.brand{display:flex;align-items:center;gap:9px;font-size:13.5px;font-weight:600;letter-spacing:.04em;color:#eef2f8}
.ico{width:16px;height:16px;flex:none}
.sep{width:1px;height:18px;background:#232a38}
/* inner */
.inner{bottom:40px}
#app{background:#05070a}
.inner{overflow:auto;background:#05070a}
.inner .bar{position:sticky}
.inner .bar .cta{margin-left:0}
/* lobby */
.lobby{background:transparent;overflow:auto}
.lobby .bar .brand span{color:#8e99ad;font-weight:500;letter-spacing:.02em}
.nick{display:flex;align-items:center;gap:10px;font-size:13px;color:#8e99ad}
.nick input{width:132px;height:32px;padding:0 11px;border-radius:7px;border:1px solid #2a3242;background:#0f131b;color:#eef2f8;font:inherit;font-size:13.5px;outline:none;transition:border-color .2s}
.nick input:focus{border-color:#4c7dff}
.meta{font-size:12.5px;color:#8e99ad}.meta i{display:inline-block;width:6px;height:6px;border-radius:50%;background:#3d3;margin-right:7px;vertical-align:1px;box-shadow:0 0 5px #3f3}
.lob{max-width:1040px;margin:0 auto;padding:92px 32px 90px}
.lhead{display:flex;align-items:flex-end;justify-content:space-between;gap:24px;flex-wrap:wrap}
.lhead h1{font-size:28px;line-height:1.2;font-weight:650;color:#f1f5f9}
.lhead p{margin-top:8px;font-size:14.5px;line-height:1.55;color:#b8c2d4;max-width:520px}
.lacts{display:flex;gap:10px}
.btn{display:inline-flex;align-items:center;gap:9px;height:40px;padding:0 18px;border-radius:8px;font-size:13.5px;font-weight:600;border:1px solid rgba(238,242,248,.3);color:#eef2f8;transition:background .2s,color .2s,border-color .2s}
.btn:hover{border-color:#eef2f8}
.btn.pri{background:#eef2f8;color:#0d1017;border-color:#eef2f8}.btn.pri:hover{background:#fff}
.btn i{width:0;height:0;border-left:7px solid currentColor;border-top:4.5px solid transparent;border-bottom:4.5px solid transparent}
.tabs{margin-top:30px;display:flex;gap:24px;border-bottom:1px solid #1a2030;flex-wrap:wrap}
.tabs button{position:relative;padding:10px 0 12px;font-size:13.5px;font-weight:500;color:#9aa6bc;transition:color .2s}
.tabs button:hover{color:#eef2f8}
.tabs button.on{color:#eef2f8}
.tabs button.on:after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:2px;border-radius:1px;background:#67d4ff}
.srv{margin-top:6px;width:100%;border-collapse:collapse}
.srv th{padding:12px 16px 10px 0;font-size:12px;font-weight:500;letter-spacing:.06em;text-transform:uppercase;color:#8e99ad;border-bottom:1px solid #1a2030;text-align:left}
.srv td{padding:13px 16px 13px 0;border-bottom:1px solid #141a26;font-size:14px;color:#cbd5e1;vertical-align:middle}
.srv tr.row{cursor:pointer;outline:none;transition:background .15s}
.srv tr.row:hover,.srv tr.row:focus-visible{background:#0c1119}
.srv .host{display:block;font-weight:600;color:#f1f5f9}
.srv .map{display:block;margin-top:2px;font-size:13px;color:#a3afc2}
.srv td.c-ver{color:#cbd5e1}
.srv .dot{display:inline-block;width:7px;height:7px;border-radius:50%;background:#3d3;margin-right:9px;box-shadow:0 0 5px #3f38}
.srv .dot.off{background:transparent;border:1px solid #5b6578;box-shadow:none}
.srv .full{margin-left:8px;font-size:12px;color:#ffb21e}
.srv td.c-ping{font-variant-numeric:tabular-nums;color:#cbd5e1}.srv td.c-ping span{margin-left:6px;color:#8e99ad}
.srv td.c-join{text-align:right;padding-right:4px}
.srv th.r{text-align:right;padding-right:4px}
.join{display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;width:78px;min-width:78px;height:30px;padding:0;text-align:center;border-radius:7px;border:1px solid #67d4ff;background:#67d4ff;color:#04121a;font-size:13px;font-weight:650;letter-spacing:.01em;cursor:pointer;transition:background .15s,color .15s,border-color .15s,box-shadow .15s}
.join.watch{background:transparent;color:#8fdcff;border-color:rgba(103,212,255,.55)}
.srv tr.row:hover .join,.join:hover{background:#b5ecff;border-color:#b5ecff;color:#04121a;box-shadow:0 0 14px rgba(103,212,255,.35)}
.srv tr.row:hover .join.watch,.join.watch:hover{background:rgba(103,212,255,.14);border-color:#bdf0ff;color:#e6f8ff;box-shadow:none}
.srv tr.empty .host{color:#cbd5e1}
.lnote{margin-top:16px;font-size:13px;color:#8e99ad}
/* game */
.game{background:#030406}
.game:not(.on){transform:scale(1.015)}
.gbar{position:absolute;left:0;right:0;top:0;height:44px;display:flex;align-items:center;gap:16px;padding:0 16px 0 20px;background:#07090d;border-bottom:1px solid #151a25;z-index:6;transition:opacity .4s ease}
.gbar.idle{opacity:.28}.gbar.idle:hover{opacity:1}
.gbar .back,.gbar .home-l{font-size:13px}
.home-l{color:#9aa6bc;font-weight:500;transition:color .2s}.home-l:hover{color:#eef2f8}
.where{display:flex;align-items:baseline;gap:8px;min-width:0;white-space:nowrap;overflow:hidden;font-size:13px}
.g-host{font-weight:600;color:#eef2f8}.g-map{color:#cbd5e1}.g-ver{color:#8e99ad;font-size:12px}
.g-net{font-family:var(--mono);font-size:11.5px;color:#8e99ad;white-space:nowrap;font-variant-numeric:tabular-nums}
.tools{display:flex;align-items:center;gap:2px}
.tool{display:inline-flex;align-items:center;gap:7px;height:30px;padding:0 10px;border-radius:7px;font-size:12.5px;font-weight:500;color:#b8c2d4;transition:background .2s,color .2s}
.tool:hover,.tool.on{background:#141a25;color:#eef2f8}
.tool svg{width:15px;height:15px;flex:none;fill:none;stroke:currentColor;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.tool .x{display:none}.tool.muted .x{display:inline}.tool.muted .w{display:none}
.tool.leave{margin-left:6px;border:1px solid #2a3242;color:#eef2f8}.tool.leave:hover{border-color:#ff6b5e;color:#ffb4ad;background:transparent}
.keys{position:absolute;top:50px;right:150px;z-index:8;width:300px;padding:14px 16px 12px;border-radius:10px;background:#0d1119;border:1px solid #232a38;box-shadow:0 16px 40px #000a;opacity:0;transform:translateY(-6px);pointer-events:none;transition:opacity .2s ease,transform .25s cubic-bezier(.2,.8,.2,1)}
.keys.open{opacity:1;transform:none;pointer-events:auto}
.keys h4{font-size:12px;font-weight:500;letter-spacing:.06em;text-transform:uppercase;color:#8e99ad}
.keys dl{margin-top:8px;display:grid;grid-template-columns:1fr auto;gap:7px 16px;font-size:13px}
.keys dt{color:#cbd5e1}.keys dd{text-align:right;color:#eef2f8}
.keys kbd{display:inline-block;min-width:22px;padding:2px 6px;border-radius:5px;border:1px solid #2f3747;background:#141a25;font:500 11.5px var(--mono);color:#eef2f8;text-align:center}
.keys p{margin-top:10px;font-size:12px;color:#8e99ad}
.field{position:absolute;left:14px;right:14px;top:58px;bottom:44px;border-radius:10px;overflow:hidden;background:#000;border:1px solid #161c28;box-shadow:0 0 0 1px #000,0 0 40px #4a7dff14 inset}
.field .grid{position:absolute;inset:0;background-image:linear-gradient(#1b2b6a 1px,transparent 1px),linear-gradient(90deg,#1b2b6a 1px,transparent 1px);background-size:48px 48px;opacity:.45}
.zone{position:absolute;border:1px dashed #3a4660;border-radius:6px;font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:#7d89a0;display:flex;align-items:flex-start;padding:7px 9px;background:#03050999}
.z-radar{left:14px;top:14px;width:168px;height:126px}
.z-score{right:14px;top:14px;width:176px;height:150px}
.z-msg{left:14px;bottom:14px;width:min(420px,46%);height:62px}
.z-fuel{right:14px;bottom:14px;width:176px;height:40px}
.z-hud{left:50%;top:50%;width:230px;height:230px;margin:-115px 0 0 -115px;border-radius:50%;justify-content:center;align-items:flex-end;padding-bottom:16px}
.shipmark{position:absolute;left:50%;top:50%;width:26px;height:26px;margin:-13px 0 0 -13px;color:#eef2f8}
.label{position:absolute;left:0;right:0;top:calc(50% + 140px);text-align:center}
.label b{display:block;font-size:14px;font-weight:600;color:#eef2f8}
.label span{display:block;margin-top:5px;font-size:12.5px;color:#8e99ad}
.conn{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;background:#000;opacity:0;pointer-events:none;transition:opacity .35s ease}
.conn.show{opacity:1}.conn.gone{opacity:0}
.conn .c1{font-family:var(--mono);font-size:13px;color:#ffb21e}
.conn .c2{font-size:12.5px;color:#a3afc2}
.gfoot{position:absolute;left:20px;right:20px;bottom:0;height:44px;display:flex;align-items:center;justify-content:flex-end;font-size:12px;color:#6f7b91}
/* state jump (prototype only) */
.jump{position:absolute;left:16px;bottom:7px;z-index:50;display:flex;align-items:center;gap:2px;padding:3px;border-radius:8px;background:#0b0e14;border:1px solid #1d2330}
.jump span{padding:0 7px 0 6px;font-size:11px;color:#5b6578}
.jump button{height:22px;padding:0 8px;border-radius:5px;font-size:11.5px;font-weight:500;color:#8e99ad;transition:background .2s,color .2s}
.jump button:hover{color:#eef2f8}.jump button.on{background:#1a2030;color:#eef2f8}
.inner{overflow:hidden}
.side2{position:absolute;left:0;top:0;bottom:0;width:272px;padding:30px 30px 28px 34px;border-right:1px solid #161b26;background:#05070a;display:flex;flex-direction:column;overflow:auto;transition:transform .5s cubic-bezier(.2,.8,.2,1)}
.side2 .smark{display:block;margin-top:22px;line-height:0}.side2 .wm{height:34px}
.snav{margin-top:30px;display:flex;flex-direction:column;gap:16px;will-change:transform}
.srow .nt{font-size:15px;font-weight:600;color:#8fdcff;transition:color .2s}.srow .nt:hover{color:#d8f5ff}
.srow .subs{margin-top:4px;font-size:13px;line-height:1.55;color:#8e99ad}
.side2 .cta.big{margin-top:30px;align-self:flex-start}
.art{position:absolute;left:272px;right:0;top:0;bottom:0;overflow:auto;transition:transform .5s cubic-bezier(.2,.8,.2,1)}
.art .wrap{margin:0;padding:44px 56px 120px}
.inner:not(.on) .art{transform:translateX(28px)}
.home .monitor{transition:opacity .35s ease,transform .5s cubic-bezier(.2,.8,.2,1)}
.home .copy .top{transition:opacity .3s ease}
.home.toinner .monitor{opacity:0;transform:translateX(var(--mx,40px))}
.home.toinner .copy .top{opacity:0}
.split.swap{grid-template-columns:minmax(0,390px) auto}.split.swap .monitor{order:2}.split.swap .copy{order:1}
@media (max-width:1180px){.split.swap{grid-template-columns:minmax(0,340px) auto}}
@media (max-width:1060px){.split.swap{grid-template-columns:1fr}.split.swap .monitor{order:0}}
@media (max-width:900px){.inner .faq{grid-template-columns:1fr}.inner .fig{float:none;margin:10px 0 4px !important}.side2{position:static;width:auto;border-right:0}.art{position:static}.inner{overflow:auto}}
.jump .jsep{width:1px;height:14px;margin:0 4px;background:#232a38}
.jump .swap{color:#67d4ff}.jump .swap:hover{color:#d8f5ff}
/* chrome outside the monitor */
.obar{position:absolute;left:0;right:0;top:0;height:48px;z-index:45;padding:0 24px;opacity:0;pointer-events:none;transition:opacity .35s ease}
.obar.show{opacity:1;pointer-events:auto}
.obar .og{position:absolute;inset:0;padding:0 24px;display:flex;align-items:center;gap:16px;opacity:0;visibility:hidden;transition:opacity .3s ease,visibility 0s linear .3s}
.obar[data-s=lobby] .og-lobby,.obar[data-s=game] .og-game,.oleg[data-s=lobby] .og-lobby,.oleg[data-s=game] .og-game{opacity:1;visibility:visible;transition:opacity .3s ease}
.obar.edge{background:#07090dee;border-bottom:1px solid #151a25}
.obar.idle{opacity:.3}.obar.idle:hover{opacity:1}
.oleg{position:absolute;right:24px;left:420px;bottom:0;height:44px;z-index:45;opacity:0;pointer-events:none;transition:opacity .35s ease}
.oleg.show{opacity:1}
.oleg .og{position:absolute;inset:0;display:flex;align-items:center;justify-content:flex-end;gap:7px;white-space:nowrap;overflow:hidden;font-size:12px;color:#8e99ad;opacity:0;visibility:hidden;transition:opacity .3s ease,visibility 0s linear .3s}
.oleg span{color:#a3afc2}.oleg i{font-style:normal;color:#3d4657;margin:0 3px}
.oleg kbd{display:inline-block;min-width:18px;padding:1px 5px;border-radius:4px;border:1px solid #2a3242;background:#0f131b;font:500 11px var(--mono);color:#dbe3ee;text-align:center}
.oleg.edge{opacity:0}
.keys{top:48px;z-index:46}
.lob{padding:40px 36px 60px}
.lacts{align-items:center}.lacts .nick{margin-right:8px}
.game .field{left:0;right:0;top:0;bottom:0;border:0;border-radius:0;box-shadow:none}
@media (max-width:900px){.oleg{display:none}}
/* inner page: compact rhythm */
.art .wrap{padding:24px 48px 64px !important}
.inner h1.pg{margin:4px 0 0 !important;font-size:28px;line-height:1.2}
.inner .lede{margin:6px 0 0 !important;font-size:15.5px;line-height:1.55}
.inner .toc2{margin:10px 0 0 !important;gap:4px 16px}
.inner .fams{margin:14px 0 0 !important}
.inner .fam{padding:8px 0 9px !important}
.inner .fam h3{margin:0 !important;font-size:16px;line-height:1.3}
.inner .fam p{margin:2px 0 0 !important;font-size:14.5px;line-height:1.5}
.inner h2.pg{margin:22px 0 0 !important;font-size:18px;line-height:1.3}
.inner table{margin:6px 0 0 !important;font-size:14.5px}
.inner th,.inner td{padding:7px 16px 7px 0 !important}
.inner .body{margin:5px 0 0 !important;font-size:14.5px;line-height:1.6}
.inner .body+.body{margin-top:8px !important}
.inner .log{margin:8px 0 0 !important}
.inner .log li{padding:7px 0 !important;font-size:14px;line-height:1.5}
/* inner v23: sidebar sub-links, wider lane, tight blocks, accented headings */
.srow .subs{margin-top:4px !important;display:flex;flex-direction:column;gap:1px}
.srow .ss{display:block;padding:2px 0 2px 12px;margin-left:1px;border-left:1px solid #1d2430;font-size:13px;line-height:1.45;color:#67d4ff;transition:color .2s,border-color .2s}
.srow .ss:hover{color:#d8f5ff;border-left-color:#67d4ff}
.srow .ss.cur{color:#eef2f8;border-left-color:#67d4ff}
.snav{gap:14px}
.art .wrap{max-width:792px !important;padding:24px 56px 64px !important}
.inner .fams{margin:16px 0 0 !important}
.inner .fams{border:0 !important}
.inner .fam{padding:0 !important;border:0 !important}
.inner .fam+.fam{margin-top:12px !important}
.inner h2.pg{margin:34px 0 0 !important;padding:18px 0 0 !important;border-top:1px solid rgba(255,255,255,.14);font-size:18px !important;font-weight:600 !important;letter-spacing:0;text-transform:none;line-height:1.3;color:#f1f5f9 !important}
.inner h2.pg+.body,.inner h2.pg+p{margin-top:8px !important}
.inner h2.pg+table{margin-top:6px !important}
.inner h2.pg+.log,.inner .body+.log{margin-top:6px !important}
.inner .log li{border-bottom-color:rgba(255,255,255,.07) !important}.inner .log li:last-child{border-bottom:0 !important}
.inner td,.inner th{border-bottom-color:rgba(255,255,255,.07) !important}.inner .log{border-top:0 !important}
.inner table{margin:4px 0 0 !important;border:0 !important}
.inner th,.inner td{border-left:0 !important;border-right:0 !important;border-top:0 !important}
.inner th:first-child,.inner td:first-child{padding-left:0 !important}
/* inner pages v26: four pages, all of www.xpilot.org */
.page{display:none}.page.on{display:block;animation:pgin .35s ease}
@keyframes pgin{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.srow:not(.on) .subs{display:none}
.srow.on>.nt{color:#ffffff}
.inner .sub{margin:3px 0 0 !important;font-size:13px;line-height:1.4;color:#8e99ad}
.inner .sub+*{margin-top:8px !important}
.inner h3.sh{margin:16px 0 0 !important;font-size:15px;font-weight:600;line-height:1.35;color:#f1f5f9}
.inner h3.sh+*{margin-top:5px !important}
.inner ul,.inner ol{list-style:none !important;margin:6px 0 0 !important;padding:0 !important}
.inner li{font-size:14.5px;line-height:1.55;color:#d4dce8}
.inner .links li,.inner .plain li{padding:2px 0 !important}
.inner .plain li+li{margin-top:2px}
.inner .plain.sub2{margin:4px 0 2px !important;padding-left:16px !important}
.inner .plain b{font-weight:600;color:#f1f5f9}
.inner .note{margin-left:6px;font-size:13px;color:#8e99ad}
.inner .faq{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1px 24px;counter-reset:q}
.inner .faq li{counter-increment:q;font-size:13.5px;padding:2px 0}
.inner .faq li:before{content:counter(q) ". ";color:#6f7b91;font-variant-numeric:tabular-nums}
.inner .adv{margin:6px 0 0 !important;padding-left:16px !important}
.inner .adv li{margin-top:6px}
.inner .adv li p.body{margin:0 !important}
.inner .letter .body+.body{margin-top:8px !important}
.inner .sig{color:#a3afc2}
.inner .flow{display:flow-root}
.inner .fig{float:right;width:240px;margin:4px 0 14px 24px !important}
.inner .fig img{display:block;width:240px;height:240px;max-width:100%;object-fit:cover;border-radius:6px;border:1px solid #1a2230}
.inner .fig figcaption{margin-top:6px !important;font-size:12.5px;line-height:1.4;color:#8e99ad}
.inner td .note{display:block;margin:0}
.inner .ni0{position:relative}
.inner .ni0:before{content:"";position:absolute;left:17px;top:14px;border-left:16px solid #67d4ff;border-top:10px solid transparent;border-bottom:10px solid transparent;filter:drop-shadow(0 0 6px rgba(103,212,255,.6))}
.inner pre.code{margin:8px 0 0 !important;padding:9px 12px !important;border-radius:6px;border:1px solid #1a2230;background:#0b0f16;color:#dbe3ee;font:13px/1.5 var(--mono);overflow-x:auto;white-space:pre}
.inner code{font:12px var(--mono);color:#cbd5e1}
.inner table.lines td:first-child,.inner table.rec td:first-child,.inner table.cups td:first-child{white-space:nowrap}
.inner table.cmd td:first-child{font:13px var(--mono);white-space:nowrap}
.inner td{font-size:14px;line-height:1.5;vertical-align:top}
.inner .news{margin-top:6px !important}
.inner .news li{display:grid;grid-template-columns:48px minmax(0,1fr);gap:14px;padding:10px 0 !important;border-bottom:1px solid rgba(255,255,255,.07)}
.inner .news li:last-child{border-bottom:0}
.inner .ni{display:block;width:48px;height:48px;border-radius:6px;border:1px solid #1a2230;background:#0b0f16}
.inner .nh b{font-size:15px;font-weight:600;color:#f1f5f9}
.inner .nh .when{margin-left:8px;font-size:12.5px;color:#8e99ad}
.inner .nb p{margin:3px 0 0 !important;font-size:14.5px;line-height:1.55;color:#d4dce8}
.inner .nb p+p{margin-top:8px !important}
.home .announce{margin:16px 0 0;padding:10px 0 0;border-top:1px solid rgba(103,212,255,.28);max-width:36rem}
.home .announce p{margin:0;font-size:14px;line-height:1.5;color:#d4dce8}
.home .announce .when{display:inline-block;margin-right:8px;font-size:11.5px;font-weight:650;letter-spacing:.08em;text-transform:uppercase;color:#8fdcff}
.home .announce b{color:#f1f5f9;font-weight:600}
.inner .swatches{display:flex;flex-wrap:wrap;gap:8px 16px;margin-top:6px}
.inner .swc{display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:#a3afc2}
.inner .sw{display:inline-block;width:18px;height:18px;border-radius:4px;border:1px solid #2a3242}
.sw0{background:#000000}.sw1{background:#ffffff}.sw2{background:#4e7cff}.sw3{background:#ff3a27}.sw4{background:#33bb44}.sw5{background:#992200}.sw6{background:#bb7700}.sw7{background:#ee9900}
.inner .lede{margin:6px 0 0 !important}
.inner .lede+h2.pg{margin-top:22px !important}
.side2 .snav{gap:10px}
/* monitor hover Play: always readable */
.home .play{background:rgba(103,212,255,.95) !important;border:0 !important;box-shadow:0 0 0 1px rgba(255,255,255,.55),0 0 28px rgba(103,212,255,.55),0 6px 20px rgba(0,0,0,.6)}
.home .play:before{border-left-color:#04121a !important}
@media (max-width:900px){.c-ping,.srv th.ping{display:none}.meta{display:none}.where .g-ver,.g-net{display:none}.tool .t{display:none}.keys{right:12px}.z-score{display:none}}
'''

home='''<section class="view home on" data-v="home">
  '''+split+'''
</section>'''
# v25: game sections first, site log last; WPilot under forks
_o='and the classic clients now run in the browser.</p>'
assert _o in wrap
wrap=wrap.replace(_o,'and the classic clients now run in the browser. In 2010 Johan Dahlberg made <a class="xl" href="https://github.com/jfd/wpilot" target="_blank" rel="noopener">WPilot</a>, a remake with HTML5 canvas and WebSockets.</p>',1)
_i=wrap.index('<h2 class="pg"'); _head=wrap[:_i]; _end=wrap.rindex('</div>'); _body=wrap[_i:_end]; _tail=wrap[_end:]
_parts=['<h2 class="pg"'+x for x in _body.split('<h2 class="pg"')[1:]]
_id=lambda x:(x.split('id="')[1].split('"')[0] if x.startswith('<h2 class="pg" id="') else '')
_order=['xp-clients','xp-rules','xp-forks','xp-source','xp-community','xp-story','xp-milestones','xp-updates']
assert sorted(_id(x) for x in _parts)==sorted(_order),[_id(x) for x in _parts]
_parts.sort(key=lambda x:_order.index(_id(x)))
wrap=_head+''.join(p.rstrip()+'\n    ' for p in _parts).rstrip()+'\n  '+_tail

import sys; sys.path.insert(0,'/workspace/xpilot/design/experiments-v2'); import content
wrap=content.WRAP; SNAV=content.SNAV

inner='''<section class="view inner" data-v="inner">
  <aside class="side2">
    <a class="back" href="#" data-go="home"><b>\u2190</b>Home</a>
    <a class="smark" href="#" data-go="home" aria-label="XPilot home"><svg class="wm" viewBox="-2.8 -10 388.8 100"><use href="#wm"/></svg></a>
    <nav class="snav">'''+SNAV+'''</nav>
    <a class="cta big" href="#" data-go="lobby"><i></i>Play</a>
    <div class="stylesw" role="group" aria-label="Page style"><span class="swl">Page style</span><div class="swb"><button class="sty" data-style="la">Living archive</button><button class="sty" data-style="ed">Editorial</button></div></div>
  </aside>
  <main class="art">
  '''+wrap+'''
  </main>
</section>'''
I=lambda d: '<svg viewBox="0 0 16 16">'+d+'</svg>'
lobby='''<section class="view lobby" data-v="lobby">
  <div class="lob">
    <div class="lhead">
      <div><h1>Servers</h1><p>Live games from the meta server. Pick one to join; the right client for each server starts in your browser.</p></div>
      <div class="lacts"><label class="nick">Pilot<input type="text" value="pilot" maxlength="16" spellcheck="false" autocomplete="off"></label></div>
    </div>
    <div class="tabs"><button class="on" data-f="all">All</button><button data-f="classic">Classic 4.5.5</button><button data-f="ng">NG / TNG</button><button data-f="bloods">BloodsPilot</button><button data-f="io">xpilot.io</button></div>
    <table class="srv"><thead><tr><th>Server / map</th><th>Version</th><th>Players</th><th class="ping">Ping</th><th class="r"></th></tr></thead><tbody></tbody></table>
  </div>
</section>'''
game='''<section class="view game" data-v="game">
  <div class="field">
    <div class="grid"></div>
    <div class="zone z-radar">Radar</div>
    <div class="zone z-score">Scores</div>
    <div class="zone z-msg">Messages</div>
    <div class="zone z-fuel">Fuel</div>
    <div class="zone z-hud">HUD</div>
    <svg class="shipmark" viewBox="-13 -13 26 26"><path d="M0 -11L8 9L0 4L-8 9Z" fill="none" stroke="#eef2f8" stroke-width="1.5" stroke-linejoin="round"/></svg>
    <div class="label"><b>Live XPilot client canvas</b><span>Game viewport placeholder: chrome and layout preview</span></div>
    <div class="conn"><div class="c1">Connecting \u2026</div><div class="c2">Joining as pilot</div></div>
  </div>
</section>'''
obar='''<header class="obar">
  <div class="og og-lobby"><a class="back" href="#" data-go="home"><b>\u2190</b>xpilot.org</a><span class="sep"></span><span class="brand">'''+ship+'''play.xpilot.org</span><span class="sp"></span><span class="meta"><i></i>meta.xpilot.org \u00b7 9 servers</span></div>
  <div class="og og-game">
    <a class="back" href="#" data-go="lobby"><b>\u2190</b>Servers</a>
    <a class="home-l" href="#" data-go="home">xpilot.org</a>
    <span class="sep"></span>
    <div class="where"><span class="g-host">game1.xpilot.org</span><span class="g-map">Blood's Music</span><span class="g-ver">Classic 4.5.5</span></div>
    <span class="sp"></span>
    <span class="g-net">42 ms \u00b7 60 fps</span>
    <div class="tools">
      <button class="tool" data-keys>'''+I('<rect x="1.5" y="4" width="13" height="8.5" rx="1.5"/><path d="M4 7h1M7 7h2M11 7h1M4.5 10h7"/>')+'''<span class="t">Keys</span></button>
      <button class="tool" data-snd aria-label="Toggle sound">'''+I('<path d="M2.5 6h2.5l3.5-3v10l-3.5-3H2.5z"/><path class="w" d="M11 5.5c1.2 1.4 1.2 3.6 0 5"/><path class="x" d="M11 6l3.5 4M14.5 6L11 10"/>')+'''<span class="t snd-t">Sound</span></button>
      <button class="tool" data-fs>'''+I('<path d="M2.5 6V2.5H6M10 2.5h3.5V6M13.5 10v3.5H10M6 13.5H2.5V10"/>')+'''<span class="t fs-t">Full screen</span></button>
      <a class="tool leave" href="#" data-go="lobby">Leave</a>
    </div>
  </div>
</header>
<div class="keys"><h4>Controls</h4><dl>
    <dt>Thrust</dt><dd><kbd>Shift</kbd></dd><dt>Turn left / right</dt><dd><kbd>A</kbd> <kbd>S</kbd></dd><dt>Fire</dt><dd><kbd>Enter</kbd></dd>
    <dt>Shield</dt><dd><kbd>Space</kbd></dd><dt>Refuel</dt><dd><kbd>F</kbd></dd><dt>Chat</dt><dd><kbd>M</kbd></dd><dt>Scores</dt><dd><kbd>Tab</kbd></dd>
  </dl><p>Classic XPilot keys. You can change them in the client.</p></div>
<div class="oleg"><div class="og og-lobby">Click Join to play in your browser at play.xpilot.org.</div><div class="og og-game"><kbd>Shift</kbd> <span>Thrust</span> <i>·</i> <kbd>A</kbd> <kbd>S</kbd> <span>Turn</span> <i>·</i> <kbd>Enter</kbd> <span>Fire</span> <i>·</i> <kbd>Space</kbd> <span>Shield</span> <i>·</i> <kbd>F</kbd> <span>Refuel</span> <i>·</i> <kbd>M</kbd> <span>Chat</span> <i>·</i> <kbd>Tab</kbd> <span>Scores</span> <i>·</i> <span>Esc leaves</span></div></div>'''
xpf='<div class="xpf"><div class="shell"></div><div class="ring"></div><div class="glass"><canvas></canvas><div class="dim"></div>\n'+lobby+'\n'+game+'\n</div><div class="badge"><span>XPILOT</span><span class="led"></span></div></div>'
jump='<nav class="jump" aria-label="Prototype states"><span>Prototype</span><button data-go="home">Home</button><button data-go="lobby">Servers</button><button data-go="game">Game</button><button data-go="inner">Inner</button><i class="jsep"></i><button class="swap" data-swap>Monitor: right</button></nav>'
js=open('/tmp/tsb/out2/cave.js').read()+'\n'+open('/tmp/tsb/out2/app.js').read()
html='''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>xpilot.org and play.xpilot.org prototype</title>
<style>
'''+css+'''
</style>
</head>
<body>
<div id="app">
'''+defs+'\n'+home+'\n'+inner+'\n'+xpf+'\n'+obar+'\n'+jump+'''
</div>
<script>
(function(){
"use strict";
'''+js+'''
mount(document.getElementById("app"));
})();
</script>
</body>
</html>
'''
assert '/* monitor hover Play: always readable */' in html
assert html.count('.home .line{display:none}')==1
html=html.replace('.home .line{display:none}','')  # keep the tagline at every width
html=html.replace('/* monitor hover Play: always readable */', open('/workspace/xpilot/design/experiments-v2/styles.css').read()+'\n/* monitor hover Play: always readable */',1)
open('index.html','w').write(html)
open('/workspace/xpilot/design/experiments-v2/body.html','w').write(defs+'\n'+home+'\n'+inner+'\n'+xpf+'\n'+obar+'\n'+jump)
print(len(html))
