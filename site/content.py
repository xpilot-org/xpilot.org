# All of www.xpilot.org, rewritten into the prototype's inner pages (4 pages, one per top-level section).
import re, html, base64
SRC = '/workspace/xpilot/www/site/legacy/'
IMG = str(__import__('pathlib').Path(__file__).resolve().parent / 'img') + '/'
def uri(n): return 'data:image/jpeg;base64,' + base64.b64encode(open(IMG + n, 'rb').read()).decode()
def X(href, t): return '<a class="xl" href="%s" target="_blank" rel="noopener">%s</a>' % (href, t)
def IN(t, an): return '<a class="xl" href="#" data-go="inner" data-anchor="%s">%s</a>' % (an, t)
def LOB(t, f=''): return '<a class="xl" href="#" data-go="lobby"%s>%s</a>' % (' data-filter="%s"' % f if f else '', t)
def H2(i, t, sub=''): return '<h2 class="pg" id="%s">%s</h2>' % (i, t) + ('<p class="sub">%s</p>' % sub if sub else '')
def P(t): return '<p class="body">%s</p>' % t
def LINKS(items): return '<ul class="links">' + ''.join('<li>%s</li>' % i for i in items) + '</ul>'
def LIST(items): return '<ul class="plain">' + ''.join('<li>%s</li>' % i for i in items) + '</ul>'
def TABLE(head, rows, cls=''): return '<table%s><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (' class="%s"' % cls if cls else '', ''.join('<th>%s</th>' % h for h in head), ''.join('<tr>%s</tr>' % ''.join('<td%s>%s</td>' % ((' class="no"' if c in ('No',) else ''), c) for c in r) for r in rows))
def NOTE(t): return ' <span class="note">%s</span>' % t
DISC = 'There is no guarantee from xpilot.org whatsoever. Like with any software download, refrain from it if in doubt.'
W = 'https://www.xpilot.org'

def page(name, title, lede, body):
    return '<article class="page" data-page="%s" id="pg-%s"><h1 class="pg">%s</h1><p class="lede">%s</p>%s</article>' % (name, name, title, lede, body)


# ---------------- v27: three inner-page styles share one markup ----------------
def _node(x, y, t, s, c='#4e7cff'): return '<rect x="%d" y="%d" width="118" height="34" rx="5" fill="#0b0f16" stroke="%s"/><text x="%d" y="%d" font-size="12" font-weight="600" fill="#eef2f8">%s</text><text x="%d" y="%d" font-size="10.5" fill="#a3afc2">%s</text>' % (x, y, c, x + 9, y + 15, t, x + 9, y + 28, s)
SHOTS = ('<div class="shots">'
  '<figure class="shot"><img src="%s" width="640" height="480" alt="XPilot Classic: the Tournament map, with radar, score list and message lines"><figcaption>Tournament map on a Classic 4.5.5 server, joined through play.xpilot.org</figcaption></figure>'
  '<figure class="shot"><img src="%s" width="640" height="480" alt="XPilot TNG: Grand Prix II race map, with radar, score list and lap messages"><figcaption>Grand Prix II, a race map by Steven Singer, on an xpilot-tng 5.1.0 server</figcaption></figure>'
  '</div>') % (uri('shot-classic.jpg'), uri('shot-ng.jpg'))
HUD = '<figure class="fig hud"><img src="%s" width="240" height="208" alt="The classic XPilot HUD around the ship, with the fuel gauge on the right"><figcaption>The classic HUD around the ship, a graphic from the original xpilot.org</figcaption></figure>' % uri('hud.jpg')
CONTROLS = TABLE(['Key', 'Action'], [('<kbd>Shift</kbd>', 'Thrust'), ('<kbd>A</kbd> <kbd>S</kbd>', 'Turn left / right'), ('<kbd>Enter</kbd>', 'Fire'), ('<kbd>Space</kbd>', 'Shield'), ('<kbd>F</kbd>', 'Refuel at a fuel station'), ('<kbd>M</kbd>', 'Send a message')], 'ctl')
SVG_FORK = ('<figure class="viz"><svg viewBox="0 0 680 198" role="img" aria-label="XPilot family tree">'
  '<g fill="none" stroke="#2b3d6e" stroke-width="1.5"><path d="M 128 88 H 150 V 24 H 168"/><path d="M 150 88 H 168"/><path d="M 150 88 V 152 H 168"/><path d="M 286 24 H 330"/><path d="M 286 88 H 330"/></g><line x1="500" y1="6" x2="500" y2="170" stroke="#1c2536" stroke-dasharray="3 4"/>'
  '<g font-family="Inter,Arial,sans-serif">' + _node(10, 71, 'XPilot', '1991, X11') + _node(168, 7, 'Classic 4.5.x', 'last: 4.5.5, 2010') + _node(330, 7, 'BloodsPilot', 'new X11 clients') + _node(168, 71, 'NG 4.7.x', 'polygon maps') + _node(330, 71, 'TNG 5.x', 'SDL3, 2026') + _node(168, 135, 'XPilot5', 'rewritten in C++') +
  _node(522, 7, 'WPilot', 'browser, 2010', '#3a4456') + _node(522, 71, 'xpilot.io', 'Rust remake', '#3a4456') + _node(522, 135, 'iPhone app', '7b5 Labs, 2009', '#3a4456') +
  '<text x="522" y="190" font-size="10.5" fill="#8e99ad">remakes and ports</text><text x="168" y="190" font-size="10.5" fill="#8e99ad">development lines</text></g></svg><figcaption>Development lines and remakes, simplified.</figcaption></figure>')
PQ_ORIGIN = '<blockquote class="pq"><p>Really good games, like XPilot, are still around after decades.</p><cite>The XPilot Classic identity guide, 2010</cite></blockquote>'
PQ_KOGI = '<blockquote class="pq"><p>It is a pity that the earlier tournaments have evolved into a two-horse race.</p><cite>Kogi (Knut Martinsen), 1998</cite></blockquote>'
def RB(h, body): return '<div class="rb"><h4>%s</h4>%s</div>' % (h, body)
def JC(an, t, s): return '<a class="jc" href="#" data-go="inner" data-anchor="%s"><b>%s</b><span>%s</span></a>' % (an, t, s)
def FACTS(items): return '<dl class="facts">' + ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % i for i in items) + '</dl>'
META = {
 'gameplay': dict(
   intro='',
   hero=SHOTS,
   arch=['xp-ongoing', 'xp-ranking', 'xp-recordings'],
   rail=RB('Quick facts', FACTS([('First played', '1991'), ('Maps', 'hand-made, 200+'), ('Clients', 'Classic, NG, BloodsPilot')])) + RB('Start here', LINKS([LOB('Join a live server'), X('http://www.j-a-r-n-o.nl/newbie', 'Jarno\'s Newbieguide'), X('http://sourceforge.net/projects/xpilotgame/files/maps/all-xpilot-maps-133/xpilot-all-133-maps.tar.gz/download', 'All maps, one download')])) + RB('Jump to', JC('xp-families', 'Server families', 'which client joins which server') + JC('xp-bm', 'Blood\'s Music', 'the tournament map'))),
 'development': dict(
   intro='',
   hero='',
   arch=['xp-faq', 'xp-history'],
   rail=RB('Quick facts', FACTS([('Source', 'git on GitHub'), ('License', 'GPL v2'), ('Meta servers', 'meta, meta2')])) + RB('Key links', LINKS([X('https://github.com/xpilot-org/xpilot', 'github.com/xpilot-org/xpilot'), X('https://github.com/xpilot-org/xpilot/releases/latest', 'Latest release'), X('https://github.com/xpilot-org/xpilot-meta/blob/main/docs/HTTPS-API.md', 'HTTPS meta API'), X('https://github.com/xpilot-org/xpilot-edge/blob/main/docs/TRANSPORT-PROTOCOL.md', 'WebTransport / WSS spec'), X(W + '/FAQ.html', 'The classic FAQ')])) + RB('Jump to', JC('xp-protocols', 'Modern protocols', 'HTTPS meta &amp; WebTransport') + JC('xp-forks', 'Development lines', '12 lines and remakes') + JC('xp-faq', 'FAQ', '28 questions, 2002'))),
 'community': dict(
   intro='',
   hero='',
   arch=['xp-advice', 'xp-pages'],
   rail=RB('Quick facts', FACTS([('Servers', 'live on the meta servers'), ('Tournaments', '1994–2002'), ('Map of choice', 'Blood\'s Music')])) + RB('Meet', LINKS([X('http://www.facebook.com/pages/XPilot/234042381034', 'Facebook page'), X('irc://irc.freenode.net/xpilot', '#xpilot on IRC (historical)'), X('https://lists.sourceforge.net/lists/listinfo/xpilotgame-announce', 'Classic announce list')])) + RB('Jump to', JC('xp-community', 'Tournaments', '11 cups') + JC('xp-advice', 'How to beat a Daimi!', 'Kogi, 1998'))),
 'about': dict(
   intro='',
   hero='',
   arch=['xp-description', 'xp-updates'],
   rail=RB('Quick facts', FACTS([('Born', '1991'), ('Platform', 'Unix, X11'), ('Last classic', '4.5.5, 2010')])) + RB('Contact', LINKS(['<a class="xl" href="mailto:maintainers@xpilot.org">maintainers@xpilot.org</a>'])) + RB('Jump to', JC('xp-story', 'Origin story', 'how it began') + JC('xp-updates', 'Updates', 'news archive'))),
 'modern': dict(
   intro='',
   hero='',
   arch=[],
   rail=RB('Quick facts', FACTS([('Client', 'XPilot Web 0.5'), ('Transport', 'WebTransport'), ('Meta', 'meta2.xpilot.org')])) + RB('Play and source', LINKS([X('https://play.xpilot.org/', 'play.xpilot.org'), X('https://github.com/xpilot-org/xpilot-web', 'xpilot-web'), X('https://github.com/xpilot-org/xpilot-edge', 'xpilot-edge'), X('https://github.com/xpilot-org/xpilot-meta', 'xpilot-meta'), IN('Protocol specs', 'xp-protocols')])) + RB('Jump to', JC('xp-web', 'XPilot Web', 'native browser client') + JC('xp-transport', 'WebTransport', 'and UDP-Relay') + JC('xp-https-meta', 'HTTPS meta', 'meta2.xpilot.org') + JC('xp-unkernel', 'Linux clients', 'in the browser'))),
}
ORDER = {}
def page(name, title, lede, body):
    m = META[name]
    parts = re.split(r'(?=<h2 class="pg" id=")', body)
    pre, secs = parts[0], parts[1:]
    main, arch = [], []
    for s in secs:
        i = re.match(r'<h2 class="pg" id="([^"]+)"', s).group(1)
        (arch if i in m['arch'] else main).append((i, '<section class="sec">%s</section>' % s))
    ORDER[name] = [i for i, _ in main + arch]
    intro_html = ('<div class="intro">%s</div>' % m['intro']) if m['intro'] else ''
    head = '<header class="phead"><h1 class="pg">%s</h1><p class="lede">%s</p>%s%s</header>' % (title, lede, intro_html, m['hero'])
    out = head + '<div class="pbody"><div class="main">' + pre + ''.join(h for _, h in main) + '</div><aside class="rail">' + m['rail'] + '</aside></div>'
    if arch: out += '<div class="archive"><div class="band"><h2 class="bandh">Historical archive</h2><p class="sub">From the original www.xpilot.org</p></div>' + ''.join(h for _, h in arch) + '</div>'
    return '<article class="page" data-page="%s" id="pg-%s">%s</article>' % (name, name, out)
def DET(summary, inner): return '<details class="more"><summary>%s</summary><div class="mbody">%s</div></details>' % (summary, inner)

# ---------------- Gameplay ----------------
fam = lambda name, f, ver, txt: '<div class="fam"><h3><a class="fl" href="#" data-go="lobby" data-filter="%s">%s</a><span class="ver">%s</span></h3><p>%s</p></div>' % (f, name, ver, txt)
gameplay = page('gameplay', 'Gameplay', 'How it flies, which client joins which server, and where to find guides, maps and recordings.',
  H2('xp-rules', 'How it plays') +
  '<div class="flow">' + HUD + P('You fly a small ship with thrust, turn and fire, fighting gravity and your own momentum. Shields stop bullets; fuel runs low, and you refuel at fuel stations. Wall cannons guard the maps, which are hand-made, from tight caves to open team arenas, and each server sets its own rules. These are the classic default keys; every client lets you change them.') + CONTROLS + '</div>' +
  H2('xp-families', 'Server families', 'Which servers, which clients') +
  P('Servers on the public list come in a few families. On ' + LOB('play.xpilot.org') + ' each family has its own group, and Join uses a client that fits it.') +
  '<div class="fams">' +
  fam('Classic', 'classic', '4.5.x', 'The original server. The last release is 4.5.5, and live servers report 4.5.4 or 4.5.5. The classic, NG and BloodsPilot clients all join.') +
  fam('XPilot NG and TNG', 'ng', '4.7.x and 5.x', X('https://github.com/ksoderbl/xpilot-ng', 'XPilot NG') + ' continued after 4.5 and added polygon maps; its servers report versions like 4.7.3ng. ' + X('https://github.com/birgander2/Xpilot-TNG', 'XPilot TNG') + ' (The Next Generation, 5.x, e.g. 5.1.0tng) continues NG since 2026, with a modern SDL3 client, Smartbots and voice chat (' + X('https://xpilot.nought.de', 'xpilot.nought.de') + '). The NG client draws polygon walls properly. The classic and BloodsPilot clients also join, but the classic client draws the walls only approximately.') +
  fam('BloodsPilot', 'bloods', 'clients', X('https://github.com/ksoderbl/bloodspilot-clients', 'BloodsPilot') + ' is a family of clients by Peter Majorin, Kristian Söderblom and Piotr Kamisiński (' + X('https://bloodspilot.sourceforge.net/', 'bloodspilot.sourceforge.net') + '). It has no servers of its own; its X11 client joins Classic and NG/TNG servers.') +
  fam('xpilot.io', 'io', 'separate game', X('https://xpilot.io/', 'xpilot.io') + ' is a separate remake, written from scratch in Rust. It runs in the browser at 60 Hz, with touch controls on phones, but has no items or power-ups. It runs its own servers and cannot connect to the ones above, nor they to it.') +
  '</div>' +
  H2('xp-clients', 'Which client joins which server') +
  TABLE(['Client', 'Classic 4.5.x', 'NG / TNG', 'xpilot.io'], [['Classic 4.5.5', 'Yes', 'Yes, approximate walls', 'No'], ['XPilot NG', 'Yes', 'Yes', 'No'], ['BloodsPilot', 'Yes', 'Yes', 'No'], ['xpilot.io', 'No', 'No', 'Yes']]) +
  H2('xp-guides', 'Newbie guides') +
  P('Guides for new pilots, written by players:') +
  LINKS([X('http://www.j-a-r-n-o.nl/newbie', 'Jarno\'s Newbieguide') + NOTE('updated 2005'), X('http://www.zierler.org/nm/', 'Newbie Manual') + NOTE('historical community manual by Zoff and Shade, 1995'), X('http://bloodspilot.sourceforge.net/newbie.html', 'BM Newbie Manual') + NOTE('by Angeba Mekelt, 2007')]) +
  H2('xp-ongoing', 'Ongoing games') +
  P('The XPilot client has a built-in list of running games; pick one to join. The ' + LOB('server list') + ' on play.xpilot.org does the same in the browser. Players also wrote standalone browsers. ' + DISC) +
  LINKS([X('http://xpilotpanel.sourceforge.net/', 'Xpilot Panel') + NOTE('Java'), X('http://csincock.customer.netspace.net.au/xpc.htm', 'XPilot Control Center') + NOTE('Java'), 'XPilot NG Control Center' + NOTE('bundled with NG'), 'TkXpInterface' + NOTE('bundled with Classic')]) +
  H2('xp-maps', 'Space maps', 'Anything but stars!') +
  P('The community has made more than ' + X('http://sourceforge.net/projects/xpilotgame/files/maps/all-xpilot-maps-133/xpilot-all-133-maps.tar.gz/download', '200 space maps') + ', all in one download. ' + IN('Players\' pages', 'xp-pages') + ' under Community have more. To make your own, try one of these editors. ' + DISC) +
  LINKS([X('http://xpilot.sourceforge.net/jxpmap/', 'XPilotNG Map Editor') + NOTE('Java'), 'MapXpress', 'xp-mapedit' + NOTE('bundled with Classic')]) +
  H2('xp-ranking', 'Ranking lists') +
  LINKS([X('http://www.emrl.byu.edu/students/xpilot/ranks.html', 'TIMID\'s XPilot Server Ranking'), X('http://www.buckosoft.com/xpilot/geordi/', 'Geordi XPilot Player Statistics Page'), X('http://rotunda.wibro.agh.edu.pl/xpilot/', 'rotunda.wibro.agh.edu.pl Blood\'s Music')]) +
  H2('xp-recordings', 'Recordings') +
  P('Game recordings contributed by players; some files are large. Play them back with xp-replay. The BloodsPilot developers have preserved ' + X('http://bloodspilot.sourceforge.net/vipaballruns/ballruns.html', 'Vipa\'s Ballrun Archive') + '.') +
  TABLE(['Date', 'Players', 'Description', 'File'], [
    ['24 Jul 1999', 'Flower', 'A fast ball run from team 2 to team 4 on Blood\'s Music.', X(W + '/community/matches/2-left-bounce-down-left-113.xpr.gz', 'Download') + NOTE('0.2 MB')],
    ['24 Jul 1999', 'Adamel, Pullum Puma, Obi-Wan, Trooper', 'A complete Blood\'s Music match between well-known players, flying the standard triangle.', X(W + '/community/matches/BM_obi_vs_adamel.xpr.gz', 'Download') + NOTE('17 MB')]], 'rec') +
  H2('xp-bm', 'Blood\'s Music') +
  P('Blood\'s Music (BM) is controversial. It exposes two conflicts: between casual players and the near-professionals who spent most of their time on it, and over what the core XPilot skill really is. What follows takes no side.') +
  '<details class="more"><summary>Common myths</summary><div class="mbody">' +
  P('Blood\'s Music is not one map but a series that has evolved since 1994. It began with four teams of four, ship items and team targets, all of which today\'s BM fans would call heresy. It has lasted not because it is perfect but because it kept changing to match the taste of the day, even when that taste reversed.') +
  P('Nor is BM the test of master skill; if it were, teamImmunity would be off. It was off for a while, but players decided it didn\'t suit the skills they wanted, so it went back on. They could just as well have allowed mines again; the choice was arbitrary.') +
  P('The driving force behind BM was Scandinavian student teams who could sit together in the same computer lab. Talking aloud gave them an edge, and they perfected a style that ruled the tournaments. At first their aura of invincibility spiced things up. Once it was clear that talking was the real advantage, interest in BM fell sharply. See also the ' + IN('tournament advice', 'xp-advice') + '.') + '</div></details>')

# ---------------- Development ----------------
dev_rows = [
  (X('https://github.com/xpilot-org/xpilot', 'XPilot Classic'), 'The original line; the conservative choice for gameplay', 'XPilot Core Team'),
  ('XPilot for Windows', 'Port of the classic line to Windows NT and 95, from release 3.7; later releases shipped as XPilot-NT installers with XPWho and the MapXpress editor', 'Dick Balaska'),
  (X('http://www.buckosoft.com/xpilot/xpilot5/', 'XPilot5'), 'Rewritten in C++', 'Dick Balaska'),
  (X('http://xpilot.sf.net/', 'XPilot NG'), 'Polygons, better collision detection, different textures and colors, detailed recording, higher frame rates, authentication', 'Uoti Urpala'),
  (X('https://github.com/birgander2/Xpilot-TNG', 'XPilot TNG'), 'The Next Generation (5.x), continuing NG since October 2026: CMake and C23; an SDL3 client with GPU 2D rendering and audio on Wayland and X11; a fuzz-tested, hardened server that still takes older clients; Smartbots, voice chat, a working newbie mode, a launcher, a GUI map editor and human-only highscores', 'Sri Synadasti (birgander2)'),
  (X('http://bloodspilot.sourceforge.net/', 'BloodsPilot'), 'Optimized for Blood\'s Music; the most recent classic-line development; includes XPilot fxi', 'Peter Majorin, Kristian Söderblom and Piotr Kamisiński'),
  (X('http://www.xpilot-ai.org/', 'XPilot-AI'), 'Artificial combat intelligence; a library for robot control', 'Gary B. Parker and Matt Parker'),
  (X('http://7b5labs.com/xpilotiphone', 'XPilot iPhone App'), 'Native iPhone game, 2009', '7b5 Labs'),
  (X('https://github.com/jfd/wpilot', 'WPilot'), 'A proof-of-concept remake in the web browser, with HTML5 canvas and WebSockets (2010)', 'Johan Dahlberg, Linus Larsson and Emanuel Dahlberg'),
  (X('https://xpilot.io/', 'xpilot.io'), 'A separate remake from scratch in Rust, for browsers and phones', ''),
  (X('http://sourceforge.net/projects/jxpilot/', 'JXPilot'), 'Empty placeholder on SourceForge for a Java version', ''),
  (X('https://sourceforge.net/p/bloodspilot/metaserver/ci/master/tree/', 'Piotr\'s XPilot Meta Server'), 'An open source reimplementation of the meta server in Python; live at meta2.xpilot.org', 'Piotr Kamisiński; new maintainers wanted')]
FAQ = open(SRC + 'FAQ.html', errors='ignore').read()
faq = [(n, re.sub(r'\s+', ' ', html.unescape(q)).strip()) for n, q in re.findall(r'(\d+)\. <A NAME="Q\d+" HREF="#A\d+">(.*?)</A>', FAQ, re.S)]
assert len(faq) == 28
development = page('development', 'Development', 'Source code, servers, and the development lines that grew from the original.',
  H2('xp-source', 'Source code and servers') +
  P('The source moved from CVS on SourceForge to git on GitHub, with full history back to 1992: ' + X('https://github.com/xpilot-org/xpilot', 'github.com/xpilot-org/xpilot') + '.') +
  '<pre class="code">git clone https://github.com/xpilot-org/xpilot.git</pre>' +
  P('The ' + X('https://github.com/xpilot-org/xpilot/releases/latest', 'latest release') + ' has Linux clients and servers (x86_64 and ARM64) and source for XPilot Classic 4.5.5.') +
  P('Anyone can run a server: start xpilots (see xpilots(6)). Servers register with the meta servers meta.xpilot.org and meta2.xpilot.org, which feed the ' + LOB('server list') + '.') +
  H2('xp-protocols', 'Modern protocols', 'HTTPS Meta &amp; WebTransport') +
  P('New clients and servers can talk to the directory over HTTPS, and browsers can join a game over WebTransport (with a WebSocket fallback) instead of raw UDP. A client that tries both meta.xpilot.org and meta2.xpilot.org does not need an update when raw UDP meta is retired.') +
  P('The specifications:') +
  LINKS([
    X('https://github.com/xpilot-org/xpilot-meta/blob/main/docs/HTTPS-API.md', 'HTTPS Meta API v1') + ' — live directory at meta2.xpilot.org, the meta / meta2 failover contract, and the 3–6 month UDP end-of-life plan',
    X('https://github.com/xpilot-org/xpilot-edge/blob/main/docs/TRANSPORT-PROTOCOL.md', 'WebTransport and WebSocket transport') + ' — xpilot-edge framing, serverCertificateHashes, and the fallback order (WebTransport, then direct WSS, then the legacy gateway)',
  ]) +
  H2('xp-forks', 'Development lines', 'Forks and ports') +
  P('NG carried the server on with polygon maps, and since 2026 ' + X('https://github.com/birgander2/Xpilot-TNG', 'XPilot TNG') + ' has rebuilt it for modern systems. BloodsPilot added new X11 clients, and xpilot.io remade the game for browsers and phones. Dick Balaska ported the classic line to Windows in the 1990s, 7b5 Labs brought it to the iPhone in 2009, and the classic clients now run in the browser.') +
  SVG_FORK + '<div class="cards lines">' + ''.join('<div class="card"><h3>%s</h3><p>%s</p>%s</div>' % (a, b, ('<p class="who">%s</p>' % c) if c else '') for a, b, c in dev_rows) + '</div>' +
  H2('xp-faq', 'FAQ', 'Last updated 2002, for version 4.5.4') +
  P('The classic ' + X(W + '/FAQ.html', 'XPilot FAQ') + ' was posted to rec.games.computer.xpilot and shipped with the distribution. Its 28 questions:') +
  DET('All 28 questions', '<ol class="faq">' + ''.join('<li>%s</li>' % X(W + '/FAQ.html#A' + n, html.escape(q)) for n, q in faq) + '</ol>') +
  H2('xp-future', 'Future') +
  P('Want to help? Join one of the ' + IN('development communities', 'xp-devs') + '.') +
  H2('xp-history', 'History') +
  P('In-depth discussion took place on ' + X('http://groups.google.com/group/rec.games.computer.xpilot/topics', 'rec.games.computer.xpilot') + ' and the ' + X('http://nslug.ns.ca/pipermail/xpilot-hacks/', 'XPilot-Hacks') + ' mailing list. For how it all began, see the ' + IN('origin story', 'xp-story') + '.'))

# ---------------- Community ----------------
ta = open(SRC + 'community/tournament_advice.html', errors='ignore').read()
seg = ta[ta.index('(The Usenet as a combat ground)'):]
seg = seg[seg.index('</i>') + 4: seg.index('<p>Kogi')]
seg = re.sub(r'\s+', ' ', seg).strip()
seg = re.sub(r'<(p|ul|li)[^>]*>', r'<\1>', seg)
import lxml.html as _lh
_f = _lh.fragment_fromstring(seg, create_parent='div')
seg = ''.join(_lh.tostring(c, encoding='unicode') for c in _f) if not (_f.text or '').strip() else _lh.tostring(_f, encoding='unicode')[5:-6]
seg = seg.replace('<p>', '<p class="body">').replace('<ul>', '<ul class="adv">')
cups = [('2002', 'Teamcup', ''), ('March 2002', 'Filthcup', ''), ('April 2001', 'Spring Teamcup', ''),
  ('2 April 2000', X('http://www.e.kth.se/~e94_anw/deathcup2000/', 'Death Cup') + NOTE('Blood\'s Music'), 'Mad Raging Priests of Chaos'),
  ('25 September 1999', X('http://www.stacken.kth.se/~mackan/tc99/', 'Teamcup') + NOTE('Blood\'s Music'), ''),
  ('17–18 April 1999', 'VAKK Cup' + NOTE('Blood\'s Music'), ''), ('1998', 'XPilot Team Cup' + NOTE('Blood\'s Music'), ''), ('1998', 'FilthCup' + NOTE('Blood\'s Music'), ''),
  ('October 1997', 'The Wusses in Lagland (Team Cup)' + NOTE('Blood\'s Music'), 'Local Wusses (Norway)'), ('May 1997', 'Clash of the Morons (Tournament)' + NOTE('Blood\'s Music'), ''),
  ('1994', 'European XPilot Team Cup' + NOTE('Blood\'s Music'), '')]
pages = [('http://www.xmission.com/~edco/xpmaps/', 'Vincent\'s Hand-Made Maps'), ('http://ktd.krakow.pl/~rotunda/xpilot.html', 'Rotunda\'s XPilot Page'), ('http://www.nought.de/xpilot.php', 'Sri Synadasti\'s XPilot Page'), ('http://www.j-a-r-n-o.nl/xpilot.html', 'Jarno\'s Homepage: XPilot'), ('http://users.eastlink.ca/~synrg/', 'Fishy\'s XPilot Page'), ('http://budwin.net/insectoid/xpilot/xpcmaps.htm', 'Common XPilot Maps'), ('http://www.student.nada.kth.se/~d93-jsv/xpilot/', 'HeadAce HomeBase'), ('http://www.modeemi.fi/~jussa/xpilot/xpilot_eng.html', 'XPilot Information'), ('http://ben.com/XPilot/old.html', 'Ben\'s XPilot Page'), ('http://dan.hersam.com/xpilot/index.html', 'Jaden\'s XPilot Page: Amidst a tangled web'), ('http://www.student.nada.kth.se/~d93-adl/xpilot/', 'The Boff XPilot Sanctuary'), ('http://www.doc.ic.ac.uk/~np2/fun/bse.html', 'Nat Pryce: Mad Cow Disease'), ('http://xpilot.netarbeiter.com/', 'XPilot at Netarbeiter'), ('http://www.stacken.kth.se/~mackan/xpilot/', 'Adamel\'s XPilot Homepage')]
CLUB = '<figure class="fig"><img src="' + uri('clubhouse.jpg') + '" alt="Players at a summer camp in the middle of a game" width="240" height="240"><figcaption>Mid-game at a summer camp.</figcaption></figure>'
community = page('community', 'Community', 'Where XPilot players and developers meet, and the tournaments and pages they left behind.',
  H2('xp-live', 'Live servers') +
  P('Players still meet on the public servers. The ' + LOB('server list') + ' on play.xpilot.org shows them and joins them from the browser.') +
  H2('xp-users', 'Users') +
  P('Players and developers swap stories on the ' + X('http://www.facebook.com/pages/XPilot/234042381034', 'XPilot Facebook page') + '. For years the IRC channel ' + X('irc://irc.freenode.net/xpilot', '#xpilot on irc.freenode.net') + ' was the place to hang out; it is historical now.') +
  H2('xp-devs', 'Developers') +
  P('Each ' + IN('development line', 'xp-forks') + ' has its own community; that is where to get involved. Developers of every line are welcome on ' + X('http://groups.google.com/group/rec.games.computer.xpilot', 'rec.games.computer.xpilot') + ', long quiet, as a low-volume meeting place across lines. The ' + X('https://lists.sourceforge.net/lists/listinfo/xpilotgame-announce', 'XPilot Classic announce list') + ' carries the rare classic releases.') +
  H2('xp-community', 'Tournaments') +
  P('Players proved themselves in tournaments, usually team cups on ' + IN('Blood\'s Music', 'xp-bm') + '. Leading a team to victory takes a certain level of addiction; ' + IN('Kogi\'s advice', 'xp-advice') + ' may help. Running a cup takes real work and planning. Match recordings are under ' + IN('Gameplay › Recordings', 'xp-recordings') + '.') +
  '<div class="cards cups">' + ''.join('<div class="card"><span class="when">%s</span><h3>%s</h3>%s</div>' % (a, b, ('<p class="who">Winner: %s</p>' % c) if c else '') for a, b, c in cups) + '</div>' +
  H2('xp-advice', 'How to beat a Daimi!', 'Tournament advice: the Usenet as a combat ground') +
  '<div class="letter flow">' + CLUB + seg[:seg.index('<p', 3)] + PQ_KOGI + DET('More…', seg[seg.index('<p', 3):] + '<p class="body sig">Kogi (Knut Martinsen)</p>') + '</div>' +
  H2('xp-pages', 'Players\' pages') +
  '<ul class="links dir">' + ''.join('<li>%s</li>' % X(h, t) for h, t in pages) + '</ul>')

# ---------------- About ----------------
mil = [('1991', 'The first XPilot, by Bjørn Stabell and Ken Ronny Schouten, for Unix workstations running X11.'),
  ('1990s', 'Regular releases; a meta server lists games worldwide, and rating servers rank pilots.'),
  ('2000s', 'XPilot NG carries the server on with polygon maps; BloodsPilot adds new X11 clients.'),
  ('July 2009', 'XPilot for the iPhone, by 7b5 Labs, with touch steering and thrust.'),
  ('January 2010', 'XPilot Classic 4.5.5, the last classic release.'),
  ('2010', 'WPilot, a browser remake with HTML5 canvas and WebSockets.'),
  ('October 2026', 'XPilot TNG, a modernized NG with an SDL3 client, Smartbots and voice chat.'),
  ('November 2026', 'XPilot returns: meta servers back online, source on GitHub, and play in the browser at play.xpilot.org.'),
  ('December 2026', 'XPilot Web 0.5 at play.xpilot.org, direct WebTransport via xpilot-edge, and a new HTTPS meta server at meta2.xpilot.org.')]
log = lambda items: '<ol class="log">' + ''.join('<li><span class="when">%s</span><span class="what">%s</span></li>' % u for u in items) + '</ol>'
news = [
  ('1 December 2026', 'XPilot Web 0.5, direct WebTransport, and a new HTTPS meta server', '',
   '<p>' + LOB('play.xpilot.org') + ' now runs <b>XPilot Web 0.5</b> (' + X('https://github.com/xpilot-org/xpilot-web', 'xpilot-web') + '): a native TypeScript and Canvas client that speaks both the Classic 4.5.5 and XPilot NG/TNG wire protocols at 50–60&nbsp;Hz, with neon glow, procedural textures and HiDPI cached-tile rendering. The Join dropdown also offers in-browser WASM builds of the classic Linux clients — XPilot NG 4.7.3, Classic 4.5.5 and BloodsPilot 1.4.0 — running on ' + X('https://github.com/pithings/unkernel', 'unkernel') + ' (Linux in WebAssembly).</p>'
   '<p><b>Direct WebTransport</b> comes from ' + X('https://github.com/xpilot-org/xpilot-edge', 'xpilot-edge') + ', an open-source Rust sidecar co-located with xpilots. It terminates WebTransport (unreliable QUIC datagrams) and WebSocket, uses auto-rotating 13-day pinned ECDSA certificates (no domain or CA required), and bridges loopback UDP — with no changes to the C/C++ server. Servers that have not deployed xpilot-edge stay playable through the UDP-Relay at play.xpilot.org.</p>'
   '<p>The new <b>HTTPS meta server</b>, ' + X('https://github.com/xpilot-org/xpilot-meta', 'xpilot-meta') + ', is an open-source Rust rewrite running as a stateful Cloudflare Worker with a SQLite Durable Object. The directory is at ' + X('https://meta2.xpilot.org/v1/servers.json', 'meta2.xpilot.org/v1/servers.json') + '. A compatibility bridge keeps the classic meta.xpilot.org service (UDP 5500 / TCP 4401) running during a 3–6 month transition.</p>'
   '<p>Formal ' + IN('HTTPS Meta API v1 and WebTransport specifications', 'xp-protocols') + ' are published, Classic 4.5.5 source is at ' + X('https://github.com/xpilot-org/xpilot', 'github.com/xpilot-org/xpilot') + ', and reproducible Classic 4.5.5 and TNG Docker images from ' + X('https://github.com/xpilot-org/xpilot-servers', 'xpilot-servers') + ' are live on game1.xpilot.org. A longer account is in ' + IN('How is this possible?', 'pg-modern') + '.</p>'),
  ('November 2026', 'XPilot is back online', '', 'XPilot is back online: meta.xpilot.org and meta2.xpilot.org list running games again, and you can ' + LOB('play from the browser') + '. ' + X('https://github.com/xpilot-org/xpilot/releases/latest', 'XPilot Classic 4.5.5') + ' is on ' + X('https://github.com/xpilot-org/xpilot', 'GitHub') + ', with Linux builds (x86_64 and ARM64) and source.'),
  ('January 2010', 'XPilot Classic 4.5.5 released', 'release_4.5.5.jpg', 'This release reflects the changed IP of the meta servers. ' + X('https://github.com/xpilot-org/xpilot/releases/latest', 'Download') + '.'),
  ('January 2010', 'www.xpilot.org revamped', 'all_browsers.jpg', 'The XPilot website now follows the classic game theme. We consider it a beta, far from complete; its appearance, structure and content are experimental. Feedback from ' + IN('the community', 'pg-community') + ' is welcome.'),
  ('January 2010', 'Robots Cup', 'cup_award.jpg', 'May we draw your attention to the potential Robots Cup on the occasion of the WCCI. Although you have to reveal your technology to the organizers, which has its pros and cons, the event documents an interesting development.'),
  ('November 2009', 'meta.xpilot.org has changed', 'meta_listing.jpg', '(Since resolved.) We would like to thank the server administrator of meta.xpilot.org for their excellent support over the past fifteen years. They were not in a position to continue the service to the XPilot community. Unfortunately the IP address of meta.xpilot.org is hard coded into the sources of XPilot, and it appears that all development lines are affected. When the meta server feature was added, there was no easy asynchronous DNS. Now such libraries exist, and volunteers to fix the problem are most welcome.'),
  ('July 2009', 'XPilot iPhone App released', '7b5labs_xpilotapp.jpg', 'With the touch screen input and always-on data connection, the iPhone is a perfect platform for XPilot in the opinion of 7b5labs. Their XPilot for the iPhone uses touch control to steer and control thrust. The main blaster is activated by a button in the corner of the screen. ' + X('http://7b5labs.com/xpilotiphone', 'A must see!') + ' Unlike the fake announcement for XPilot on WAP capable mobile phones, this announcement is serious. Once again it shows the visionary nature of the community.'),
  ('Anytime', 'XPilot for DSi, Wii, Xbox, PS4', 'missing_platforms.jpg', 'It can be just a matter of time until the success of the XPilot App and the incredible popularity of XPilot will lead to a wave of releases of XPilot for common game consoles. Volunteers? Hey, it can\'t be that difficult, just stop playing for a week and get your hands on one of these honorable projects.')]
newshtml = '<ol class="news">' + ''.join('<li>%s<div class="nb"><div class="nh"><b>%s</b><span class="when">%s</span></div>%s</div></li>' % (('<img class="ni" src="%s" alt="" width="48" height="48">' % uri(ic)) if ic else '<i class="ni ni0"></i>', t, d, b if b.lstrip().startswith('<') else '<p>%s</p>' % b) for d, t, ic, b in news) + '</ol>'
_li = re.findall(r'<li>.*?</li>(?=<li>|</ol>)', newshtml)
assert len(_li) == 8
newshtml = '<ol class="news">' + _li[0] + '</ol>' + DET('More…', '<ol class="news">' + ''.join(_li[1:]) + '</ol>')
about = page('about', 'About', 'How XPilot began, who wrote it, and what happened next.',
  H2('xp-story', 'Origin story') + '<div class="flow">' +
  '<figure class="fig"><img src="' + uri('authors.jpg') + '" alt="Bjørn Stabell, Ken Ronny Schouten and Bert Gijsbers, the first three authors of XPilot" width="240" height="240"><figcaption>The first three authors of XPilot: Bjørn Stabell, Ken Ronny Schouten and Bert Gijsbers.</figcaption></figure>' +
  P('Bjørn Stabell and Ken Ronny Schouten wrote the first XPilot in 1991, for Unix workstations running X11. It was one of the first action games people played with each other over the Internet. Releases continued through the 1990s and 2000s, ending with Classic 4.5.5 in 2010.') +
  P('It drew on the arcade games ' + X('https://en.wikipedia.org/wiki/Asteroids_(video_game)', 'Asteroids') + ' and ' + X('https://en.wikipedia.org/wiki/Gravitar', 'Gravitar') + ' and the home-computer games ' + X('https://en.wikipedia.org/wiki/Thrust_(video_game)', 'Thrust') + ' and ' + X('https://en.wikipedia.org/wiki/Gravity_Force', 'Gravity Force') + ', and added what they lacked: client and server, a meta server listing games worldwide, and maps anyone could make.') +
  P('The full story is in ' + X('https://doi.org/10.1145/332132.332134', '“The Story of XPilot”') + ' by Bjørn Stabell and Ken Ronny Schouten (ACM Crossroads 3.2, November 1996); see also ' + X('https://en.wikipedia.org/wiki/XPilot', 'Wikipedia') + '.') + PQ_ORIGIN + '</div>' +
  H2('xp-description', 'General description', 'The original description, more or less as written') +
  P('XPilot is a multiplayer 2D space game. It borrows from the Atari coin-ops Asteroids and Gravitar and the home-computer games Thrust (Commodore 64) and Gravity Force (Amiga), and adds much of its own:') +
  DET('Highlights and game modes', LIST(['True client/server game, so every player gets optimal speed.', 'Meta server with up-to-date information about servers hosting games around the world.', 'A web of world-wide rating servers; compare your skills with pilots from all around the world, and climb the ladder of the world-wide rating list.', '\'Real physics\': particles of explosions and sparks from your engines all affect you if you\'re hit by them. This makes it possible to kill someone by blowing them into a wall with engine thrust or shock waves from explosions.', 'Specialized editors for editing ship shapes and maps.', 'Game objective and gameplay adjustable through a number of options, on the command line, in option files, or in the map files. Examples of game modes:' + '<ul class="plain sub2"><li><b>Classical dogfight:</b> equipped with only your gun, you rely on your maneuvering and tactical skills.</li><li><b>Team:</b> fight together, steal other teams\' treasures (flying around with a ball on a string, much like in Thrust) and blow up their targets, which are, no doubt, heavily guarded.</li><li><b>All-out nuclear war:</b> choose carefully among more than fifteen weapon and defense systems to stay alive and annihilate your enemies.</li><li><b>Race:</b> make it through the deadly course before your opponents.</li></ul>', 'Adjustable gravity, by putting special attractors or deflectors in the world, or by adjusting the global gravity in various ways.', 'Cannons and personalized, vengeful robot fighters give you a hard time.', 'Watch your energy, and remember to dock with a fuel station to refuel before it\'s too late.', 'Defend your home base, or terrorize and steal someone else\'s.', 'Equip your ship with more than fifteen weapon and defense systems: afterburners, cloaking devices, sensors, transporters, extra cannons, mines and bombs, rockets (smart, torpedoes and nuclear), ECM, laser, extra tanks, autopilot and more.'])) +
  P('To play, connect to a server with the client, xpilot. The meta server always lists running games, or you can start your own server (see xpilots(6)).') +
  H2('xp-authors', 'Authors') +
  P('The original “classic” line had ' + X(W + '/development/classic/credits.html', 'many contributors') + ' and a core team of ' + X('http://stabell.org/', 'Bjørn Stabell') + ', ' + X('http://facebook.com/kenronny/', 'Ken Ronny Schouten') + ', Bert Gijsbers and ' + X('http://www.buckosoft.com/~dick/', 'Dick Balaska') + '. It later split into ' + IN('several development lines', 'xp-forks') + '.') +
  H2('xp-milestones', 'Milestones') + log(mil) +
  H2('xp-contact', 'Contact') +
  P('<a class="xl" href="mailto:maintainers@xpilot.org">Email the maintainers</a> of this site and of XPilot Classic.') +
  H2('xp-updates', 'Updates', 'News, from the current status back to 2009') + newshtml)


# ---------------- Modern (2026) ----------------
modern = page('modern', 'How is this possible?', 'XPilot in 2026: a native browser client, direct WebTransport, a new HTTPS meta server, and the original Linux clients running in the page.',
  H2('xp-web', 'XPilot Web 0.5') +
  P(LOB('play.xpilot.org') + ' now runs <b>XPilot Web 0.5</b> (' + X('https://github.com/xpilot-org/xpilot-web', 'xpilot-web') + '): a native TypeScript and Canvas client written for the browser. It speaks both the Classic 4.5.5 and XPilot NG/TNG wire protocols at 50–60&nbsp;Hz, with neon glow, procedural textures and HiDPI cached-tile rendering. Join a server and you are in the game in this tab, with no Linux virtual machine to boot.') +
  H2('xp-transport', 'Direct WebTransport and UDP-Relay') +
  P('Browsers cannot send raw UDP, which is how XPilot has always talked to a server. Direct <b>WebTransport</b> comes from ' + X('https://github.com/xpilot-org/xpilot-edge', 'xpilot-edge') + ', a small open-source Rust sidecar that sits next to xpilots. It terminates WebTransport (unreliable QUIC datagrams) and WebSocket, uses auto-rotating 13-day pinned ECDSA certificates (no domain or CA required), and bridges the game to xpilots over loopback UDP — with no changes to the C/C++ server.') +
  P('Servers that have not deployed xpilot-edge stay playable automatically through the <b>UDP-Relay</b> at play.xpilot.org. In the client, the status line spells out the path you are on: WebTransport, WebSocket, or UDP-Relay.') +
  H2('xp-https-meta', 'The HTTPS meta server') +
  P('The new <b>HTTPS meta server</b>, ' + X('https://github.com/xpilot-org/xpilot-meta', 'xpilot-meta') + ', is an open-source Rust rewrite running as a stateful Cloudflare Worker with a SQLite Durable Object. The live directory is at ' + X('https://meta2.xpilot.org/v1/servers.json', 'meta2.xpilot.org/v1/servers.json') + '. A compatibility bridge keeps the classic meta.xpilot.org service (UDP 5500 / TCP 4401) running, untouched, during a 3–6 month sunset, so existing desktop clients and community servers keep working.') +
  H2('xp-unkernel', 'Original Linux clients in the browser') +
  P('The Join menu also offers the unmodified Classic 4.5.5, XPilot NG 4.7.3 and BloodsPilot 1.4.0 Linux binaries, running in WebAssembly via ' + X('https://github.com/pithings/unkernel', 'unkernel') + ' (Linux in the page). They are the real X11 clients, for the days you want the original feel, or a server the web client does not yet cover.') +
  H2('xp-repos', 'Source, specs and servers') +
  P('The 2026 work is open source, and the wire protocols are written down:') +
  LIST([
    X('https://github.com/xpilot-org/xpilot-web', 'xpilot-web') + ' — the native TypeScript/Canvas client',
    X('https://github.com/xpilot-org/xpilot-edge', 'xpilot-edge') + ' — WebTransport / WebSocket sidecar for xpilots',
    X('https://github.com/xpilot-org/xpilot-meta', 'xpilot-meta') + ' — HTTPS meta server (Cloudflare Worker)',
    X('https://github.com/xpilot-org/xpilot-play', 'xpilot-play') + ' — the play.xpilot.org lobby and WASM Linux runner',
    X('https://github.com/xpilot-org/xpilot-servers', 'xpilot-servers') + ' — reproducible Classic 4.5.5 and TNG Docker images',
    X('https://github.com/xpilot-org/xpilot-infra', 'xpilot-infra') + ' — DNS, droplets and how the public hosts are wired',
    X('https://github.com/xpilot-org/xpilot', 'xpilot') + ' — Classic 4.5.5 source and releases',
    IN('HTTPS Meta API v1 and WebTransport specifications', 'xp-protocols') + ' on the Development page',
  ]) +
  P('To play, open ' + LOB('play.xpilot.org') + '.'))

WRAP = '<div class="wrap">' + gameplay + development + community + about + modern + '</div>'
SIDE = [('gameplay', 'Gameplay', [('xp-rules', 'How it plays'), ('xp-families', 'Server families'), ('xp-clients', 'Which client joins'), ('xp-guides', 'Newbie guides'), ('xp-ongoing', 'Ongoing games'), ('xp-maps', 'Space maps'), ('xp-ranking', 'Ranking lists'), ('xp-recordings', 'Recordings'), ('xp-bm', 'Blood\'s Music')]),
  ('development', 'Development', [('xp-source', 'Source code and servers'), ('xp-protocols', 'Modern protocols'), ('xp-forks', 'Development lines'), ('xp-faq', 'FAQ'), ('xp-future', 'Future'), ('xp-history', 'History')]),
  ('community', 'Community', [('@lobby', 'Live servers'), ('xp-users', 'Users'), ('xp-devs', 'Developers'), ('xp-community', 'Tournaments'), ('xp-advice', 'How to beat a Daimi!'), ('xp-pages', 'Players\' pages')]),
  ('about', 'About', [('xp-story', 'Origin story'), ('xp-description', 'General description'), ('xp-authors', 'Authors'), ('xp-milestones', 'Milestones'), ('xp-contact', 'Contact'), ('xp-updates', 'Updates')]),
  ('modern', 'Modern', [('xp-web', 'XPilot Web'), ('xp-transport', 'WebTransport'), ('xp-https-meta', 'HTTPS meta'), ('xp-unkernel', 'Linux clients'), ('xp-repos', 'Source and specs')])]
def _ord(p, subs):
    pos = {a: n for n, a in enumerate(ORDER[p])}
    return sorted(subs, key=lambda x: pos.get('xp-live' if x[0] == '@lobby' else x[0], 99))
SIDE = [(p, t, _ord(p, subs)) for p, t, subs in SIDE]
def ss(an, t): return ('<a class="ss" href="#" data-go="lobby">%s</a>' % t) if an == '@lobby' else '<a class="ss" href="#" data-go="inner" data-anchor="%s">%s</a>' % (an, t)
SNAV = ''.join('<div class="srow" data-page="%s"><a class="nt" href="#" data-go="inner" data-anchor="pg-%s">%s</a><div class="subs">%s</div></div>' % (p, p, t, ''.join(ss(a, x) for a, x in subs)) for p, t, subs in SIDE)
ids = set(re.findall(r'id="([^"]+)"', WRAP))
for p, t, subs in SIDE:
    for a, x in subs: assert a == '@lobby' or a in ids, a
