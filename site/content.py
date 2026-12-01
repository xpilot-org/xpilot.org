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
  '<g font-family="Inter,Arial,sans-serif">' + _node(10, 71, 'XPilot', '1991, X11') + _node(168, 7, 'Classic 4.5.x', 'last: 4.5.5, 2010') + _node(330, 7, 'BloodsPilot', 'new X11 clients') + _node(168, 71, 'NG 4.7.x', 'polygon maps') + _node(330, 71, 'TNG 5.x', 'continues NG') + _node(168, 135, 'XPilot5', 'rewritten in C++') +
  _node(522, 7, 'WPilot', 'browser, 2010', '#3a4456') + _node(522, 71, 'xpilot.io', 'Rust remake', '#3a4456') + _node(522, 135, 'iPhone app', '7b5 Labs, 2009', '#3a4456') +
  '<text x="522" y="190" font-size="10.5" fill="#8e99ad">remakes and ports</text><text x="168" y="190" font-size="10.5" fill="#8e99ad">development lines</text></g></svg><figcaption>Development lines and remakes, simplified.</figcaption></figure>')
PQ_ORIGIN = '<blockquote class="pq"><p>Really good games, like XPilot, are still around after decades.</p><cite>The xpilot.org identity guide</cite></blockquote>'
PQ_KOGI = '<blockquote class="pq"><p>It is a pity that the earlier tournaments have evolved into a two-horse race.</p><cite>Kogi (Knut Martinsen), 1998</cite></blockquote>'
def RB(h, body): return '<div class="rb"><h4>%s</h4>%s</div>' % (h, body)
def JC(an, t, s): return '<a class="jc" href="#" data-go="inner" data-anchor="%s"><b>%s</b><span>%s</span></a>' % (an, t, s)
def FACTS(items): return '<dl class="facts">' + ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % i for i in items) + '</dl>'
META = {
 'gameplay': dict(
   intro=P('XPilot is a 2D space game with real physics: thrust, gravity, momentum and fuel. Pick a server family, read a newbie guide, and fly a few hand-made maps.') + P('The tournaments were played as teams on Blood\'s Music, carrying a ball on a string home to your treasure box. The ' + LOB('server list') + ' joins live games from the browser.'),
   hero=SHOTS,
   arch=['xp-ongoing', 'xp-ranking', 'xp-recordings'],
   rail=RB('Quick facts', FACTS([('Players', 'online multiplayer'), ('Maps', 'hand-made, 200+'), ('Clients', 'Classic, NG, BloodsPilot')])) + RB('Start here', LINKS([LOB('Join a live server'), X('http://www.j-a-r-n-o.nl/newbie', 'Jarno\'s Newbieguide'), X('http://sourceforge.net/projects/xpilotgame/files/maps/all-xpilot-maps-133/xpilot-all-133-maps.tar.gz/download', 'All maps, one download')])) + RB('Jump to', JC('xp-families', 'Server families', 'which client joins which server') + JC('xp-bm', 'Blood\'s Music', 'the tournament map'))),
 'development': dict(
   intro=P('Start with the code: one git clone gets the classic line with every commit since 1992, and anyone can run a server that shows up on the public list.') + P('Then see how the lines relate, look up the 28 questions of the classic FAQ, and read where the design discussions happened.'),
   hero='',
   arch=['xp-faq', 'xp-history'],
   rail=RB('Quick facts', FACTS([('Source', 'git on GitHub'), ('License', 'open source'), ('Meta servers', 'meta, meta2')])) + RB('Key links', LINKS([X('https://github.com/xpilot-org/xpilot', 'github.com/xpilot-org/xpilot'), X('https://github.com/xpilot-org/xpilot/releases/latest', 'Latest release'), X(W + '/FAQ.html', 'The classic FAQ')])) + RB('Jump to', JC('xp-forks', 'Development lines', '10 lines and remakes') + JC('xp-faq', 'FAQ', '28 questions, 2002'))),
 'community': dict(
   intro=P('For two decades the scene ran team cups, newsgroups, IRC channels and a long tail of personal pages, and some of it still runs today.') + P('Most of what follows is history: eleven tournaments from 1994 to 2002, Kogi\'s advice for beating the Daimi team, and the pages players kept.'),
   hero='',
   arch=['xp-advice', 'xp-pages'],
   rail=RB('Quick facts', FACTS([('Live now', 'public servers'), ('Tournaments', '1994 to 2002'), ('Map of choice', 'Blood\'s Music')])) + RB('Meet', LINKS([X('http://www.facebook.com/pages/XPilot/234042381034', 'Facebook page'), X('irc://irc.freenode.net/xpilot', '#xpilot on IRC'), X('https://lists.sourceforge.net/lists/listinfo/xpilotgame-announce', 'Classic announce list')])) + RB('Jump to', JC('xp-community', 'Tournaments', '11 cups') + JC('xp-advice', 'How to beat a Daimi!', 'Kogi, 1998'))),
 'about': dict(
   intro=P('A game first written in 1991 that is still played, forked and ported more than three decades later.') + P('Read the origin story and the authors, the milestones since, the classic identity guide with its colours and names, and the full news archive.'),
   hero='',
   arch=['xp-description', 'xp-updates'],
   rail=RB('Quick facts', FACTS([('Born', '1991'), ('Platform', 'Unix, X11'), ('Last classic', '4.5.5, 2010')])) + RB('Classic colours', '<div class="swatches mini">' + ''.join('<i class="sw sw%d"></i>' % n for n in range(8)) + '</div>') + RB('Contact', LINKS(['<a class="xl" href="mailto:maintainers@xpilot.org">maintainers@xpilot.org</a>'])) + RB('Jump to', JC('xp-identity', 'Identity guide', 'colours, names, terms') + JC('xp-updates', 'Updates', 'news archive'))),
}
CHIPS = {'xp-rules': 'live', 'xp-families': 'live', 'xp-clients': 'live', 'xp-maps': 'arch', 'xp-guides': 'hist', 'xp-ongoing': 'hist', 'xp-ranking': 'arch', 'xp-recordings': 'arch', 'xp-bm': 'hist',
 'xp-source': 'live', 'xp-forks': 'live', 'xp-faq': 'arch', 'xp-future': 'live', 'xp-history': 'hist',
 'xp-live': 'live', 'xp-users': 'hist', 'xp-devs': 'hist', 'xp-community': 'hist', 'xp-advice': 'arch', 'xp-pages': 'arch',
 'xp-description': 'hist', 'xp-identity': 'hist', 'xp-contact': 'live', 'xp-updates': 'arch'}
CHIPT = {'live': 'Active', 'hist': 'Historical', 'arch': 'Archive'}
ORDER = {}
def page(name, title, lede, body):
    m = META[name]
    for i, c in CHIPS.items():
        if c == 'live': continue
        body = re.sub(r'(<h2 class="pg" id="%s">)(.*?)(</h2>)' % i, lambda g: g.group(1) + g.group(2) + '<span class="chip %s">%s</span>' % (c, CHIPT[c]) + g.group(3), body)
    parts = re.split(r'(?=<h2 class="pg" id=")', body)
    pre, secs = parts[0], parts[1:]
    main, arch = [], []
    for s in secs:
        i = re.match(r'<h2 class="pg" id="([^"]+)"', s).group(1)
        (arch if i in m['arch'] else main).append((i, '<section class="sec">%s</section>' % s))
    ORDER[name] = [i for i, _ in main + arch]
    head = '<header class="phead"><h1 class="pg">%s</h1><p class="lede">%s</p><div class="intro">%s</div>%s</header>' % (title, lede, m['intro'], m['hero'])
    out = head + '<div class="pbody"><div class="main">' + pre + ''.join(h for _, h in main) + '</div><aside class="rail">' + m['rail'] + '</aside></div>'
    if arch: out += '<div class="archive"><div class="band"><h2 class="bandh">Historical archive</h2><p class="sub">Preserved from www.xpilot.org, mostly for historical interest</p></div>' + ''.join(h for _, h in arch) + '</div>'
    return '<article class="page" data-page="%s" id="pg-%s">%s</article>' % (name, name, out)
def DET(summary, hint, inner): return '<details class="more"><summary>%s<span class="rh">%s</span></summary><div class="mbody">%s</div></details>' % (summary, hint, inner)

# ---------------- Gameplay ----------------
fam = lambda name, f, ver, txt: '<div class="fam"><h3><a class="fl" href="#" data-go="lobby" data-filter="%s">%s</a><span class="ver">%s</span></h3><p>%s</p></div>' % (f, name, ver, txt)
gameplay = page('gameplay', 'Gameplay', 'How XPilot plays, which servers and clients go together, and where to find guides, maps, rankings and recordings.',
  H2('xp-rules', 'How it plays') +
  '<div class="flow">' + HUD + P('You fly a small ship with thrust, turn and fire, against gravity and your own momentum. Shields stop shots, fuel runs low and you refuel at fuel stations, and wall cannons guard the maps. Maps are hand-made, from tight caves to open team arenas, and each server sets its own rules. The <a class="xl" href="#" data-go="game">game screen</a> lists the controls; these are the classic defaults, and every client lets you change them.') + CONTROLS + '</div>' +
  H2('xp-families', 'Server families', 'Which servers, which clients') +
  P('The servers on the public list come in a few families. On ' + LOB('play.xpilot.org') + ' each family has its own group, and Join uses that family\'s client. The clients listed are the ones seen joining live servers through play.xpilot.org.') +
  '<div class="fams">' +
  fam('Classic', 'classic', '4.5.x', 'The original XPilot game server; the last release is 4.5.5. Servers report versions such as 4.5.4 and 4.5.5. The classic 4.5.5 client, the XPilot NG client and the BloodsPilot client all join these servers.') +
  fam('XPilot NG and TNG', 'ng', '4.7.x and 5.x', X('https://github.com/ksoderbl/xpilot-ng', 'XPilot NG') + ' continued development after 4.5 and added polygon maps; its servers report versions ending in "ng", such as 4.7.3ng. TNG servers (5.x, such as 5.1.0tng) continue NG. The NG client draws their polygon walls properly; the classic 4.5.5 and BloodsPilot clients also join, but the classic client draws polygon walls only approximately.') +
  fam('BloodsPilot', 'bloods', 'clients', X('https://github.com/ksoderbl/bloodspilot-clients', 'BloodsPilot') + ' is a family of clients by Peter Majorin, Kristian Söderblom and Piotr Kamisiński (project site ' + X('https://bloodspilot.sourceforge.net/', 'bloodspilot.sourceforge.net') + '). No servers on the public list identify as BloodsPilot; its X11 client joins both Classic and NG/TNG servers.') +
  fam('xpilot.io', 'io', 'separate game', X('https://xpilot.io/', 'xpilot.io') + ' is a separate remake written from scratch in Rust. It runs in the browser, also on phones with touch controls, at a smooth 60 Hz, but has no power-ups or items, and runs its own servers: it cannot join the servers above, and their clients cannot join it.') +
  '</div>' +
  H2('xp-clients', 'Which client joins which server') +
  TABLE(['Client', 'Classic 4.5.x', 'NG / TNG', 'xpilot.io'], [['Classic 4.5.5', 'Yes', 'Yes, approximate walls', 'No'], ['XPilot NG', 'Yes', 'Yes', 'No'], ['BloodsPilot', 'Yes', 'Yes', 'No'], ['xpilot.io', 'No', 'No', 'Yes']]) +
  H2('xp-guides', 'Newbie guides') +
  P('Good souls have put tireless efforts into compiling tutorials for beginners.') +
  LINKS([X('http://www.j-a-r-n-o.nl/newbie', 'Jarno\'s Newbieguide') + NOTE('updated 2005'), X('http://www.zierler.org/nm/', 'Newbie Manual') + NOTE('historical community manual by Zoff and Shade, 1995'), X('http://bloodspilot.sourceforge.net/newbie.html', 'BM Newbie Manual') + NOTE('by Angeba Mekelt, 2007')]) +
  H2('xp-ongoing', 'Ongoing games') +
  P('The XPilot client has a built-in browser for ongoing games, listed row by row: click a row to join. Today the ' + LOB('server list') + ' on play.xpilot.org does the same in the browser. These external browsers were also developed. ' + DISC) +
  LINKS([X('http://xpilotpanel.sourceforge.net/', 'Xpilot Panel') + NOTE('Java'), X('http://csincock.customer.netspace.net.au/xpc.htm', 'XPilot Control Center') + NOTE('Java'), 'XPilot NG Control Center' + NOTE('bundled with NG'), 'TkXpInterface' + NOTE('bundled with Classic')]) +
  H2('xp-maps', 'Space maps', 'Anything but stars!') +
  P('Thanks to the creativity of the XPilot community, more than ' + X('http://sourceforge.net/projects/xpilotgame/files/maps/all-xpilot-maps-133/xpilot-all-133-maps.tar.gz/download', '200 space maps') + ' are available for playing. See the ' + IN('private webpages', 'xp-pages') + ' under Community for more sources of excellent maps. You can make your own maps with these tools. ' + DISC) +
  LINKS([X('http://xpilot.sourceforge.net/jxpmap/', 'XPilotNG Map Editor') + NOTE('Java'), 'MapXpress', 'xp-mapedit' + NOTE('bundled with Classic')]) +
  H2('xp-ranking', 'Ranking lists') +
  LINKS([X('http://www.emrl.byu.edu/students/xpilot/ranks.html', 'TIMID\'s XPilot Server Ranking'), X('http://www.buckosoft.com/xpilot/geordi/', 'Geordi XPilot Player Statistics Page'), X('http://rotunda.wibro.agh.edu.pl/xpilot/', 'rotunda.wibro.agh.edu.pl Blood\'s Music')]) +
  H2('xp-recordings', 'Recordings') +
  P('It\'s a pleasure to watch experienced players demonstrate their skills. These game recordings were contributed by the community; note the size of some of them. Play them back with the xp-replay utility. Thanks to the foresight and care of the BloodsPilot developers, the extensive ' + X('http://bloodspilot.sourceforge.net/vipaballruns/ballruns.html', 'Vipa\'s Ballrun Archive') + ' has been preserved.') +
  TABLE(['Date', 'Players', 'Description', 'File'], [
    ['24 Jul 1999', 'Flower', 'A fast way to bring the ball from team 2 to team 4 in Blood\'s Music.', X(W + '/community/matches/2-left-bounce-down-left-113.xpr.gz', 'Download') + NOTE('0.2 MB')],
    ['24 Jul 1999', 'Adamel, Pullum Puma, Obi-Wan, Trooper', 'Blood\'s Music: bring the ball of the other team to your own treasure box. The well-known players used the standard triangle; a complete match.', X(W + '/community/matches/BM_obi_vs_adamel.xpr.gz', 'Download') + NOTE('17 MB')]], 'rec') +
  H2('xp-bm', 'Blood\'s Music') +
  P('The subject of Blood\'s Music (BM) is controversial. It unveils two conflicts: between recreational players and professional players, who have to be considered professionals for the amount of time they spend on the game, and over what the master skill set for XPilot is. This sheds some light on the issue without taking a side.') +
  '<details class="more"><summary>Common myths<span class="rh">3 paragraphs, about 2 min</span></summary><div class="mbody">' +
  P('Blood\'s Music is not one space map but a series of maps that evolved over the years since 1994. In the beginning it had four teams with four players each, ship items and team targets, all features regarded as heretic by the fans of BM nowadays. BM has not been around for so long because it is absolutely good, but because it was always adapted to the current taste, which could turn opposite.') +
  P('BM is not the map that defines the master skill. Otherwise teamImmunity would be off. It actually was off for some time, but it was decided that it did not match the preferred skills of the players, so it was turned on again. They could as well have allowed mines again; the decision was arbitrary.') +
  P('The driving force behind BM were the student groups from Scandinavia who could sit together in the same computer lab. Using the advantage of direct verbal communication, they perfected their playing style and ruled the BM tournaments. Their aura of being unbeatable spiced up the tournaments in the beginning. When it became obvious that verbal communication was the key advantage, interest in BM declined greatly. See also the ' + IN('tournament advice', 'xp-advice') + '.') + '</div></details>')

# ---------------- Development ----------------
dev_rows = [
  (X('https://github.com/xpilot-org/xpilot', 'XPilot Classic'), 'Nowadays a conservative choice regarding gameplay', 'XPilot Core Team'),
  (X('http://www.buckosoft.com/xpilot/xpilot5/', 'XPilot5'), 'Rewritten in C++', 'Dick Balaska'),
  (X('http://xpilot.sf.net/', 'XPilot NG'), 'Polygons, better collision detection, different textures and colors, detailed recording, higher frame rates, authentication', 'Uoti Urpala'),
  (X('http://bloodspilot.sourceforge.net/', 'BloodsPilot'), 'Optimized for Blood\'s Music; the most recent classic-line development, also includes XPilot fxi', 'Peter Majorin, Kristian Söderblom and Piotr Kamisiński'),
  (X('http://www.xpilot-ai.org/', 'XPilot-AI'), 'Artificial combat intelligence; a library for robot control', 'Gary B. Parker and Matt Parker'),
  (X('http://7b5labs.com/xpilotiphone', 'XPilot iPhone App'), 'iPhone only', '7b5 Labs'),
  (X('https://github.com/jfd/wpilot', 'WPilot'), 'A proof-of-concept remake in the web browser, with HTML5 canvas and WebSockets (2010)', 'Johan Dahlberg, Linus Larsson and Emanuel Dahlberg'),
  (X('https://xpilot.io/', 'xpilot.io'), 'A separate remake from scratch in Rust, for browsers and phones', ''),
  (X('http://sourceforge.net/projects/jxpilot/', 'JXPilot'), 'Empty placeholder on SourceForge for a Java version', ''),
  (X('https://sourceforge.net/p/bloodspilot/metaserver/ci/master/tree/', 'Piotr\'s XPilot Meta Server'), 'An open source reimplementation of the meta server in Python; live at meta2.xpilot.org', 'Piotr Kamisiński (looking for people to take over)')]
FAQ = open(SRC + 'FAQ.html', errors='ignore').read()
faq = [(n, re.sub(r'\s+', ' ', html.unescape(q)).strip()) for n, q in re.findall(r'(\d+)\. <A NAME="Q\d+" HREF="#A\d+">(.*?)</A>', FAQ, re.S)]
assert len(faq) == 28
development = page('development', 'Development', 'XPilot is a true open source project that has forked into several development lines, each with its own community.',
  H2('xp-source', 'Source code and servers') +
  P('The XPilot source code has moved from CVS on SourceForge to git on GitHub, with the full history back to 1992: ' + X('https://github.com/xpilot-org/xpilot', 'github.com/xpilot-org/xpilot') + '.') +
  '<pre class="code">git clone https://github.com/xpilot-org/xpilot.git</pre>' +
  P('Downloads: ' + X('https://github.com/xpilot-org/xpilot/releases/latest', 'latest release') + ', the Linux client and server (x86_64 and ARM64) and source for XPilot Classic 4.5.5.') +
  P('Anyone can run a server: start xpilots (see the xpilots(6) man page). Servers report to the meta servers meta.xpilot.org and meta2.xpilot.org, which is how they show up in the ' + LOB('server list') + '.') +
  H2('xp-forks', 'Development lines', 'Forks and ports') +
  P('XPilot NG and TNG carried the server on with polygon maps, BloodsPilot added new X11 clients, and xpilot.io remade the game for the browser and phones. There were also ports to Windows and the iPhone, and the classic clients now run in the browser.') +
  SVG_FORK + '<div class="cards lines">' + ''.join('<div class="card"><h3>%s</h3><p>%s</p>%s</div>' % (a, b, ('<p class="who">%s</p>' % c) if c else '') for a, b, c in dev_rows) + '</div>' +
  H2('xp-faq', 'FAQ', 'Last updated 2002, for version 4.5.4') +
  P('The classic ' + X(W + '/FAQ.html', 'XPilot FAQ') + ' was posted to rec.games.computer.xpilot and shipped with the distribution. Its 28 questions:') +
  DET('All 28 questions', 'each opens its answer on www.xpilot.org', '<ol class="faq">' + ''.join('<li>%s</li>' % X(W + '/FAQ.html#A' + n, html.escape(q)) for n, q in faq) + '</ol>') +
  H2('xp-future', 'Future') +
  P('Engage in the ' + IN('development communities', 'xp-devs') + ' if you want to take part in XPilot.') +
  H2('xp-history', 'History') +
  P(X('https://doi.org/10.1145/332132.332134', '“The Story of XPilot”') + ' by Bjørn Stabell and Ken Ronny Schouten, in ACM Crossroads 3.2 (November 1996), describes the initial development of XPilot. In-depth discussion mostly happened in ' + X('http://groups.google.com/group/rec.games.computer.xpilot/topics', 'rec.games.computer.xpilot') + ' and on the ' + X('http://nslug.ns.ca/pipermail/xpilot-hacks/', 'XPilot-Hacks') + ' mailing list.'))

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
CLUB = '<figure class="fig"><img src="' + uri('clubhouse.jpg') + '" alt="Players at a summer camp in the middle of a game" width="240" height="240"><figcaption>Players at a summer camp in the middle of a game.</figcaption></figure>'
community = page('community', 'Community', 'Where XPilot players and developers meet, and the tournaments and pages they left behind.',
  H2('xp-live', 'Live servers') +
  P('Players still meet on public servers listed by the meta servers meta.xpilot.org and meta2.xpilot.org. The ' + LOB('server list') + ' on play.xpilot.org shows them and joins them from the browser.') +
  H2('xp-users', 'Users') +
  P('The ' + X('http://www.facebook.com/pages/XPilot/234042381034', 'XPilot Facebook page') + ' is a place for users and developers to show their love for the game and share stories. The IRC channel ' + X('irc://irc.freenode.net/xpilot', '#xpilot on irc.freenode.net') + ' is another place to hang out.') +
  H2('xp-devs', 'Developers') +
  P('Each ' + IN('development line', 'xp-forks') + ' has its own community that you must engage in if you want to take part in XPilot. All XPilot developers are also encouraged to join the previously inactive ' + X('http://groups.google.com/group/rec.games.computer.xpilot', 'rec.games.computer.xpilot') + ' and make it a low-volume, cross-development-line community to foster cooperation. Developers tracking the classic line can subscribe to the extremely low-volume ' + X('https://lists.sourceforge.net/lists/listinfo/xpilotgame-announce', 'XPilot Classic announce list') + '.') +
  H2('xp-community', 'Tournaments', 'Mostly for historical interest') +
  P('Players showed their skills in XPilot tournaments, traditionally team cups on ' + IN('Blood\'s Music', 'xp-bm') + '. It takes some level of addiction before your skills could lead a team to victory; ' + IN('some advice', 'xp-advice') + ' may help. On the serious side, organizing a team cup is a lot of work and needs careful planning. Recordings of matches are under ' + IN('Gameplay › Recordings', 'xp-recordings') + '.') +
  '<div class="cards cups">' + ''.join('<div class="card"><span class="when">%s</span><h3>%s</h3>%s</div>' % (a, b, ('<p class="who">Winner: %s</p>' % c) if c else '') for a, b, c in cups) + '</div>' +
  H2('xp-advice', 'How to beat a Daimi!', 'Tournament advice: the Usenet as a combat ground') +
  '<div class="letter flow">' + CLUB + seg[:seg.index('<p', 3)] + PQ_KOGI + DET('Read Kogi\'s full letter', 'about 5 min', seg[seg.index('<p', 3):] + '<p class="body sig">Kogi (Knut Martinsen)</p>') + '</div>' +
  H2('xp-pages', 'Private XPilot webpages', 'Mostly for historical interest') +
  '<ul class="links dir">' + ''.join('<li>%s</li>' % X(h, t) for h, t in pages) + '</ul>')

# ---------------- About ----------------
mil = [('1991', 'The first XPilot, by Bjørn Stabell and Ken Ronny Schouten, for Unix workstations running X11.'),
  ('1990s', 'Releases through the decade, with a meta server listing games around the world and world-wide rating servers.'),
  ('2000s', 'XPilot NG and TNG carry the server on with polygon maps; BloodsPilot adds new X11 clients.'),
  ('July 2009', 'XPilot for the iPhone, by 7b5labs, with touch steering and thrust.'),
  ('2010', 'WPilot, a browser remake with HTML5 canvas and WebSockets.'),
  ('January 2010', 'XPilot Classic 4.5.5, the last classic release.'),
  ('November 2026', 'Play in the browser at play.xpilot.org, with the classic clients.')]
log = lambda items: '<ol class="log">' + ''.join('<li><span class="when">%s</span><span class="what">%s</span></li>' % u for u in items) + '</ol>'
news = [
  ('November 2026', 'Current status', '', 'XPilot is back online: the meta servers meta.xpilot.org and meta2.xpilot.org list the running games again, and you can ' + LOB('play from the browser') + '. The source repository has moved from CVS on SourceForge to git on GitHub, with the full history back to 1992: ' + X('https://github.com/xpilot-org/xpilot', 'github.com/xpilot-org/xpilot') + '. Download ' + X('https://github.com/xpilot-org/xpilot/releases/latest', 'XPilot Classic 4.5.5 on GitHub') + ': Linux client and server (x86_64 and ARM64) and source.'),
  ('January 2010', 'XPilot Classic 4.5.5 released', 'release_4.5.5.jpg', 'This release reflects the changed IP of the meta servers. ' + X('https://github.com/xpilot-org/xpilot/releases/latest', 'Download') + '.'),
  ('January 2010', 'www.xpilot.org re-vamped', 'all_browsers.jpg', 'The XPilot web site has been designed to feature the classical game theme. We consider it to be in Beta state right now, although it is far from being complete. The appearance, structure, and content is of experimental nature. Feedback from ' + IN('the community', 'pg-community') + ' is welcome.'),
  ('January 2010', 'Robots Cup', 'cup_award.jpg', 'May we draw your attention to the potential Robots Cup on the occasion of the WCCI. Although you have to reveal your technology to the organizers, which has its pros and cons, the event documents an interesting development.'),
  ('November 2009', 'meta.xpilot.org has changed', 'meta_listing.jpg', 'We would like to thank the server administrator of meta.xpilot.org for their excellent support over the past fifteen years. They were not in a position to continue the service to the XPilot community. Unfortunately the IP address of meta.xpilot.org is hard coded into the sources of XPilot, and it appears that all development lines are affected. When the meta server feature was added, there was no easy asynchronous DNS. Now such libraries exist, and volunteers to fix the problem are most welcome.'),
  ('July 2009', 'XPilot iPhone App released', '7b5labs_xpilotapp.jpg', 'With the touch screen input and always-on data connection, the iPhone is a perfect platform for XPilot in the opinion of 7b5labs. Their XPilot for the iPhone uses touch control to steer and control thrust. The main blaster is activated by a button in the corner of the screen. ' + X('http://7b5labs.com/xpilotiphone', 'A must see!') + ' Unlike the fake announcement for XPilot on WAP capable mobile phones, this announcement is serious. Once again it shows the visionary nature of the community.'),
  ('Anytime', 'XPilot for DSi, Wii, Xbox, PS4', 'missing_platforms.jpg', 'It can be just a matter of time until the success of the XPilot App and the incredible popularity of XPilot will lead to a wave of releases of XPilot for common game consoles. Volunteers? Hey, it can\'t be that difficult, just stop playing for a week and get your hands on one of these honorable projects.')]
newshtml = '<ol class="news">' + ''.join('<li>%s<div class="nb"><div class="nh"><b>%s</b><span class="when">%s</span></div><p>%s</p></div></li>' % (('<img class="ni" src="%s" alt="" width="48" height="48">' % uri(ic)) if ic else '<i class="ni ni0"></i>', t, d, b) for d, t, ic, b in news) + '</ol>'
_li = re.findall(r'<li>.*?</li>(?=<li>|</ol>)', newshtml)
assert len(_li) == 7
newshtml = '<ol class="news">' + _li[0] + '</ol>' + DET('6 older news items', 'July 2009 to January 2010, and one for anytime', '<ol class="news">' + ''.join(_li[1:]) + '</ol>')
colors = [('0', '#000000'), ('1', '#ffffff'), ('2', '#4e7cff'), ('3', '#ff3a27'), ('4', '#33bb44'), ('5', '#992200'), ('6', '#bb7700'), ('7', '#ee9900')]
about = page('about', 'About', 'Where XPilot came from, who made it, and the log of what has happened since.',
  H2('xp-story', 'Origin story') + '<div class="flow">' +
  '<figure class="fig"><img src="' + uri('authors.jpg') + '" alt="The first three authors of XPilot" width="240" height="240"><figcaption>The first three authors of XPilot.</figcaption></figure>' +
  P('Bjørn Stabell and Ken Ronny Schouten wrote the first XPilot in 1991, for Unix workstations running X11. It was one of the first action games people played with each other over the Internet. Releases continued through the 1990s, up to Classic 4.5.5.') +
  P('It borrowed from Asteroids and Gravitar in the arcades and Thrust and Gravity Force at home, and added a client and server, a meta server listing games around the world, and maps anyone could make.') +
  P('The origin is told in ' + X('https://doi.org/10.1145/332132.332134', '“The Story of XPilot”') + ' by Bjørn Stabell and Ken Ronny Schouten, in ACM Crossroads 3.2 (November 1996), and on the ' + X('https://en.wikipedia.org/wiki/XPilot', 'XPilot Wikipedia page') + '.') + PQ_ORIGIN + '</div>' +
  H2('xp-description', 'General description', 'For historical interest, more or less the original description of XPilot') +
  P('XPilot is a multi-player 2D space game. Some features are borrowed from classics like the Atari coin-ops Asteroids and Gravitar, and the home-computer games Thrust (Commodore 64) and Gravity Force (Commodore Amiga), but XPilot has many new aspects too. Highlights include:') +
  DET('Highlights and game modes', '11 highlights, 4 modes', LIST(['True client/server based game; optimal speed for every player.', 'Meta server with up to date information about servers hosting games around the world.', 'A web of world-wide rating servers; compare your skills with pilots from all around the world, and climb the ladder of the world-wide rating list.', '\'Real physics\': particles of explosions and sparks from your engines all affect you if you\'re hit by them. This makes it possible to kill someone by blowing them into a wall with engine thrust or shock waves from explosions.', 'Specialized editors for editing ship shapes and maps.', 'Game objective and gameplay adjustable through a number of options, on the command line, in option files, or in the map files. Examples of game modes:' + '<ul class="plain sub2"><li><b>Classical dogfight:</b> equipped with only your gun, you rely on your maneuvering and tactical skills.</li><li><b>Team:</b> fight together, steal other teams\' treasures (flying around with a ball on a string, much like in Thrust) and blow up their targets, which are, no doubt, heavily guarded.</li><li><b>All-out nuclear war:</b> choose carefully between more than twenty weapon and defense systems to stay alive and annihilate your enemies.</li><li><b>Race:</b> make it through the deadly course before your opponents.</li></ul>', 'Adjustable gravity, by putting special attractors or deflectors in the world, or by adjusting the global gravity in various ways.', 'Cannons and personalized, vengeful robot fighters give you a hard time.', 'Watch your energy, and remember to dock with a fuel station to refuel before it\'s too late.', 'Defend your home base, or terrorize and steal someone else\'s.', 'Equip your ship with the 15+ defense and weapon systems: afterburners, cloaking devices, sensors, transporters, extra cannons, mines and bombs, rockets (smart, torpedoes and nuclear), ECM, laser, extra tanks, autopilot and more.'])) +
  P('To start playing, you connect to a server with the client program called xpilot. There are always servers running if you check with the meta server, but if for some reason you do not want to join them, you can start a server of your own (see the xpilots(6) man page).') +
  H2('xp-authors', 'Authors') +
  P('XPilot is a true open source project that has forked into ' + IN('several development lines', 'xp-forks') + '. The first development line (the "classic" line) had ' + X(W + '/development/classic/credits.html', 'many contributors') + ' and a core set of developers that included ' + X('http://stabell.org/', 'Bjørn Stabell') + ', ' + X('http://facebook.com/kenronny/', 'Ken Ronny Schouten') + ', Bert and ' + X('http://www.buckosoft.com/~dick/', 'Dick Balaska') + '.') +
  H2('xp-milestones', 'Milestones') + log(mil) +
  H2('xp-identity', 'Identity guide', 'XPilot Classic identity guide (draft, not official)') +
  P('XPilot is one identity with several brands. The original brand is documented here; for other brands, see the ' + IN('development lines', 'xp-forks') + '. The game is developed on a voluntary basis. There is no studio with a multi-billion budget behind it, and trying to compete with current titles on the market has no foundation in XPilot. That XPilot has passed its peak popularity should not worry: modern games have a lifetime of one or two years at maximum popularity before they vanish forever. Really good games, like XPilot, are still around after decades.') +
  '<h3 class="sh">Classic colors</h3>' + P('Taken from the XPilot client:') +
  '<div class="swatches">' + ''.join('<span class="swc"><i class="sw sw%s"></i><span>%s</span><code>%s</code></span>' % (n, n, c) for n, c in colors) + '</div>' +
  '<h3 class="sh">Names</h3>' + TABLE(['Word', 'Description', 'Form'], [['XPilot', 'Name of the game', 'Capital XP, lower case ilot. No dash.'], ['xpilot', 'File name prefix for any implementation', 'All lowercase letters.']]) +
  '<h3 class="sh">Terminology</h3>' + P('Parts of the XPilot terminology have grown historical and make a modern presentation difficult, so this usage is recommended.') +
  TABLE(['Recommended term', 'Usage', 'Potential conflict'], [['Bullets', 'Shots emitted by the ship\'s cannons.', 'Other shots: be specific.'], ['Space map', 'The definition of a region in space. The relation to space might not be obvious for non-native speakers, therefore the explicit term space map.', 'Key maps: be specific.'], ['Ship items', 'Weapons and other devices for installation in your ship.', '']]) +
  '<h3 class="sh">Command line</h3>' + P('A subjective impression after encountering the styles of the different development lines: executable names should avoid naming conflicts and be obvious for the user. The file name should always start with the name of the game and be all lower case.') +
  TABLE(['Command', 'Description'], [['xpilot', 'The favorite control center, graphical or text-based, possibly via /etc/alternatives.'], ['xpilot-client', 'The favorite XPilot client.'], ['xpilot-&lt;line&gt;-client-&lt;ui&gt;', 'An installed client of a development line with a specific user interface.'], ['xpilot-&lt;line&gt;-server, xpilot-&lt;line&gt;-replay, …', 'Any other installed component of a certain development line.']], 'cmd') +
  '<h3 class="sh">www.xpilot.org</h3>' + P('The website serves three goals: to provide a forum where the different development lines meet; to present the game professionally, so that potential players can recognize its value; and to protect the intellectual property by documenting the development. You may use the xpilot.org design for a private page on XPilot, but with a heading very distinct from the one of xpilot.org.') +
  P('The site was made mostly of hand-crafted static HTML pages. That might seem outdated, but it becomes reasonable when you look at the age of XPilot: it has been around since before HTML was invented, and ways to manage HTML content came and went in the meantime. Various XPilot websites have vanished when their technology vanished, but www.xpilot.org is still around. We\'ve started to think in decades. Picture ' + X(W + '/about/identity/templates/', 'templates') + ' are available for submissions.') +
  H2('xp-contact', 'Contact') +
  P('You can <a class="xl" href="mailto:maintainers@xpilot.org">email</a> the maintainers of this website and the XPilot classic development line.') +
  H2('xp-updates', 'Updates', 'Site and service log, from the xpilot.org news archive') + newshtml)

WRAP = '<div class="wrap">' + gameplay + development + community + about + '</div>'
SIDE = [('gameplay', 'Gameplay', [('xp-rules', 'How it plays'), ('xp-families', 'Server families'), ('xp-clients', 'Which client joins'), ('xp-guides', 'Newbie guides'), ('xp-ongoing', 'Ongoing games'), ('xp-maps', 'Space maps'), ('xp-ranking', 'Ranking lists'), ('xp-recordings', 'Recordings'), ('xp-bm', 'Blood\'s Music')]),
  ('development', 'Development', [('xp-source', 'Source code and servers'), ('xp-forks', 'Development lines'), ('xp-faq', 'FAQ'), ('xp-future', 'Future'), ('xp-history', 'History')]),
  ('community', 'Community', [('@lobby', 'Live servers'), ('xp-users', 'Users'), ('xp-devs', 'Developers'), ('xp-community', 'Tournaments'), ('xp-advice', 'How to beat a Daimi!'), ('xp-pages', 'Private webpages')]),
  ('about', 'About', [('xp-story', 'Origin story'), ('xp-description', 'General description'), ('xp-authors', 'Authors'), ('xp-milestones', 'Milestones'), ('xp-identity', 'Identity guide'), ('xp-contact', 'Contact'), ('xp-updates', 'Updates')])]
def _ord(p, subs):
    pos = {a: n for n, a in enumerate(ORDER[p])}
    return sorted(subs, key=lambda x: pos.get('xp-live' if x[0] == '@lobby' else x[0], 99))
SIDE = [(p, t, _ord(p, subs)) for p, t, subs in SIDE]
def ss(an, t): return ('<a class="ss" href="#" data-go="lobby">%s</a>' % t) if an == '@lobby' else '<a class="ss" href="#" data-go="inner" data-anchor="%s">%s</a>' % (an, t)
SNAV = ''.join('<div class="srow" data-page="%s"><a class="nt" href="#" data-go="inner" data-anchor="pg-%s">%s</a><div class="subs">%s</div></div>' % (p, p, t, ''.join(ss(a, x) for a, x in subs)) for p, t, subs in SIDE)
ids = set(re.findall(r'id="([^"]+)"', WRAP))
for p, t, subs in SIDE:
    for a, x in subs: assert a == '@lobby' or a in ids, a
