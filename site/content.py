# All of www.xpilot.org, rewritten into the prototype's inner pages (4 pages, one per top-level section).
import re, html, base64
SRC = str(__import__('pathlib').Path(__file__).resolve().parent / 'legacy') + '/'
IMG = str(__import__('pathlib').Path(__file__).resolve().parent / 'img') + '/'
def uri(n): return 'data:image/jpeg;base64,' + base64.b64encode(open(IMG + n, 'rb').read()).decode()
def X(href, t): return '<a class="xl" href="%s" target="_blank" rel="noopener">%s</a>' % (href, t)

META_HTTPS_BOTH = (
    X('https://meta.xpilot.org', 'https://meta.xpilot.org') +
    ' and ' +
    X('https://meta2.xpilot.org', 'https://meta2.xpilot.org')
)
def IN(t, an): return '<a class="xl" href="#" data-go="inner" data-anchor="%s">%s</a>' % (an, t)
def LOB(t, f=''): return '<a class="xl" href="#" data-go="lobby"%s>%s</a>' % (' data-filter="%s"' % f if f else '', t)
def H2(i, t, sub=''): return '<h2 class="pg" id="%s">%s</h2>' % (i, t) + ('<p class="sub">%s</p>' % sub if sub else '')
def P(t): return '<p class="body">%s</p>' % t
def LINKS(items): return '<ul class="links">' + ''.join('<li>%s</li>' % i for i in items) + '</ul>'
def LIST(items): return '<ul class="plain">' + ''.join('<li>%s</li>' % i for i in items) + '</ul>'
def POINTS(items): return '<ul class="plain points">' + ''.join('<li>%s</li>' % i for i in items) + '</ul>'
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
  '<g fill="none" stroke="#2b3d6e" stroke-width="1.5"><path d="M 128 88 H 150 V 24 H 168"/><path d="M 150 88 H 168"/><path d="M 150 88 V 152 H 168"/><path d="M 286 24 H 330"/><path d="M 286 88 H 330"/><path d="M 286 88 V 152 H 330"/></g><line x1="500" y1="6" x2="500" y2="170" stroke="#1c2536" stroke-dasharray="3 4"/>'
  '<g font-family="Inter,Arial,sans-serif">' + _node(10, 71, 'XPilot', '1991, X11') + _node(168, 7, 'Classic 4.5.x', 'last: 4.5.5, 2010') + _node(330, 7, 'BloodsPilot', 'new X11 clients') + _node(168, 71, 'NG 4.7.x', 'polygon maps') + _node(330, 71, 'TNG 5.x', 'SDL3, 2026') + _node(330, 135, 'Infinity', 'native NG, 2026') + _node(168, 135, 'XPilot5', 'rewritten in C++') +
  _node(522, 7, 'WPilot', 'browser, 2010', '#3a4456') + _node(522, 71, 'xpilot.io', 'Rust remake', '#3a4456') + _node(522, 135, 'iPhone app', '7b5 Labs, 2009', '#3a4456') +
  '<text x="522" y="190" font-size="10.5" fill="#8e99ad">remakes and ports</text><text x="168" y="190" font-size="10.5" fill="#8e99ad">development lines</text></g></svg><figcaption>Development lines and remakes, simplified.</figcaption></figure>')

def _esc(t):
    return html.escape(t, quote=True)
def _abox(x, y, w, h, title, sub, stroke='#4e7cff', ts=12, ss=10.5, ty=22, sy=38):
    out = '<rect x="%s" y="%s" width="%s" height="%s" rx="5" fill="#0b0f16" stroke="%s"/>' % (x, y, w, h, stroke)
    out += '<text x="%s" y="%s" font-size="%s" font-weight="600" fill="#eef2f8">%s</text>' % (x + 12, y + ty, ts, _esc(title))
    if sub:
        out += '<text x="%s" y="%s" font-size="%s" fill="#a3afc2">%s</text>' % (x + 12, y + sy, ss, _esc(sub))
    return out
def _amark(pfx, color):
    return ('<marker id="%s" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto" markerUnits="userSpaceOnUse">'
            '<path d="M1 1.2L7 4L1 6.8Z" fill="%s"/></marker>' % (pfx, color))
def _harr(x1, x2, y, label, sub='', stroke='#2b3d6e', mid='', dashed=False):
    dash = ' stroke-dasharray="4 4"' if dashed else ''
    mx = (x1 + x2) / 2
    out = '<line x1="%s" y1="%s" x2="%s" y2="%s" fill="none" stroke="%s" stroke-width="1.5"%s marker-end="url(#%s)"/>' % (x1, y, x2, y, stroke, dash, mid)
    if label:
        out += '<text text-anchor="middle" x="%s" y="%s" font-size="11" font-weight="500" fill="#8fdcff">%s</text>' % (mx, y - 9, _esc(label))
    if sub:
        out += '<text text-anchor="middle" x="%s" y="%s" font-size="10.5" fill="#8e99ad">%s</text>' % (mx, y + 16, _esc(sub))
    return out
def _varr(x, y1, y2, label, sub='', stroke='#2b3d6e', mid='', dashed=False, side='left'):
    dash = ' stroke-dasharray="4 4"' if dashed else ''
    my = (y1 + y2) / 2
    out = '<line x1="%s" y1="%s" x2="%s" y2="%s" fill="none" stroke="%s" stroke-width="1.5"%s marker-end="url(#%s)"/>' % (x, y1, x, y2, stroke, dash, mid)
    anchor, tx = ('end', x - 10) if side == 'left' else ('start', x + 10)
    if label:
        dy = -2 if sub else 4
        out += '<text text-anchor="%s" x="%s" y="%s" font-size="11" font-weight="500" fill="#8fdcff">%s</text>' % (anchor, tx, my + dy, _esc(label))
    if sub:
        out += '<text text-anchor="%s" x="%s" y="%s" font-size="10.5" fill="#8e99ad">%s</text>' % (anchor, tx, my + 14, _esc(sub))
    return out
def _varr_gap(cx, y1, y2, label, sub='', stroke='#2b3d6e', mid='', dashed=False, fs=12, sfs=11):
    dash = ' stroke-dasharray="4 4"' if dashed else ''
    my = (y1 + y2) / 2.0
    gap = 28 if sub else 18
    out = '<line x1="%s" y1="%s" x2="%s" y2="%s" fill="none" stroke="%s" stroke-width="1.5"%s/>' % (cx, y1, cx, my - gap, stroke, dash)
    out += '<line x1="%s" y1="%s" x2="%s" y2="%s" fill="none" stroke="%s" stroke-width="1.5"%s marker-end="url(#%s)"/>' % (cx, my + gap, cx, y2, stroke, dash, mid)
    if label:
        out += '<text text-anchor="middle" x="%s" y="%s" font-size="%s" font-weight="500" fill="#8fdcff">%s</text>' % (cx, my - (6 if sub else 0), fs, _esc(label))
    if sub:
        out += '<text text-anchor="middle" x="%s" y="%s" font-size="%s" fill="#8e99ad">%s</text>' % (cx, my + 12, sfs, _esc(sub))
    return out
def _atitle(x, title, sub):
    return ('<text x="%s" y="30" font-size="15" font-weight="650" fill="#f1f5f9">%s</text>'
            '<text x="%s" y="48" font-size="11.5" fill="#8e99ad">%s</text>'
            '<line x1="%s" y1="58" x2="692" y2="58" stroke="#1c2536"/>' % (x, _esc(title), x, _esc(sub), x))
def _mtitle(x, title, sub, x2):
    return ('<text x="%s" y="28" font-size="15" font-weight="650" fill="#f1f5f9">%s</text>'
            '<text x="%s" y="46" font-size="12" fill="#8e99ad">%s</text>'
            '<line x1="%s" y1="56" x2="%s" y2="56" stroke="#1c2536"/>' % (x, _esc(title), x, _esc(sub), x, x2))
def _lane(x, y, t):
    return '<text x="%s" y="%s" font-size="10.5" font-weight="600" letter-spacing=".06em" fill="#8e99ad">%s</text>' % (x, y, _esc(t))
def _aline(x1, y1, x2, y2, stroke='#2b3d6e', mid='', dashed=False):
    dash = ' stroke-dasharray="4 4"' if dashed else ''
    mk = ' marker-end="url(#%s)"' % mid if mid else ''
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" fill="none" stroke="%s" stroke-width="1.5"%s%s/>' % (x1, y1, x2, y2, stroke, dash, mk)

_INK, _MUTE, _ACCENT, _DIMLINE = '#4e7cff', '#3a4456', '#67d4ff', '#2b3d6e'
_DASH = '#6f7b91'

def _svg_old_wide():
    L, R, BW, BH = 28, 462, 230, 56
    ax1, ax2, rcx = L + BW, R, R + BW / 2
    m = _amark('ah-old', _DIMLINE)
    g = _atitle(28, 'Old Architecture (1992–2025)', 'Classic Raw UDP & TCP')
    y_meta, y_game = 86, 222
    g += _abox(R, y_meta, BW, BH, 'meta.xpilot.org', 'single VM')
    g += _abox(R, y_game, BW, BH, 'Game servers', 'xpilots')
    g += _harr(ax1, ax2, y_meta + 28, 'TCP 4401', 'server list', _DIMLINE, 'ah-old')
    g += _harr(ax1, ax2, y_game + 28, 'Raw UDP 15345+', 'direct, desktop only', _DIMLINE, 'ah-old')
    g += _varr(rcx, y_game, y_meta + BH, 'UDP 5500', 'heartbeat', _DIMLINE, 'ah-old')
    left_h = (y_game + BH) - y_meta
    g += _abox(L, y_meta, BW, left_h, 'Desktop clients', 'Classic · NG · TNG', ts=13, ss=11.5, ty=left_h / 2 - 4, sy=left_h / 2 + 16)
    g += '<text x="28" y="%s" font-size="11.5" fill="#8e99ad">Browsers could not join a game without an extra relay.</text>' % (y_game + BH + 28)
    vb = y_game + BH + 48
    return '<svg class="arch-wide" viewBox="0 0 720 %s" width="100%%" role="img" aria-label="Old XPilot architecture, 1992 to 2025: desktop clients talk TCP 4401 to meta.xpilot.org for the server list, game servers send a UDP 5500 heartbeat to meta, and clients play over raw UDP 15345+. Browsers could not join without a relay."><defs>%s</defs><g font-family="Inter,Arial,sans-serif">%s</g></svg>' % (vb, m, g)

def _svg_old_narrow():
    X, W, H, CX, X2 = 16, 288, 58, 160, 304
    m = _amark('ah-old-m', _DIMLINE)
    g = _mtitle(16, 'Old Architecture (1992–2025)', 'Classic Raw UDP & TCP', X2)
    y = 72
    g += _abox(X, y, W, H, 'Desktop clients', 'Classic · NG · TNG', ts=13, ss=11.5, ty=24, sy=42)
    g += _varr_gap(CX, y + H, y + H + 64, 'TCP 4401', 'server list', _DIMLINE, 'ah-old-m'); y += H + 64
    g += _abox(X, y, W, H, 'meta.xpilot.org', 'single VM', ts=13, ss=11.5, ty=24, sy=42); y += H + 20
    g += _varr_gap(CX, y, y + 72, 'Raw UDP 15345+', 'from Desktop clients', _DIMLINE, 'ah-old-m'); y += 72
    g += _abox(X, y, W, H, 'Game servers', 'xpilots', ts=13, ss=11.5, ty=24, sy=42); y += H + 22
    g += '<text x="16" y="%s" font-size="12" font-weight="500" fill="#8fdcff">UDP 5500 heartbeat</text>' % y
    g += '<text x="16" y="%s" font-size="11.5" fill="#8e99ad">from game servers back to meta.xpilot.org.</text>' % (y + 16)
    y += 36
    g += '<text x="16" y="%s" font-size="12" fill="#8e99ad">Browsers could not join a game</text>' % y
    g += '<text x="16" y="%s" font-size="12" fill="#8e99ad">without an extra relay.</text>' % (y + 16)
    return '<svg class="arch-narrow" viewBox="0 0 320 %d" width="100%%" role="img" aria-label="Old XPilot architecture, 1992 to 2025: desktop clients talk TCP 4401 to meta.xpilot.org for the server list, game servers send a UDP 5500 heartbeat to meta, and clients play over raw UDP 15345+. Browsers could not join without a relay."><defs>%s</defs><g font-family="Inter,Arial,sans-serif">%s</g></svg>' % (y + 32, m, g)

def _right_bus(x_box, cy1, cy2, x_bus, label, sub, stroke, mid, dashed=False, label_y=None):
    """Route around the right edge of the right-hand column, so long links do not pass through other boxes."""
    g = _aline(x_box, cy1, x_bus, cy1, stroke, dashed=dashed)
    g += _aline(x_bus, cy1, x_bus, cy2, stroke, dashed=dashed)
    g += _aline(x_bus, cy2, x_box, cy2, stroke, mid, dashed)
    midy = (cy1 + cy2) / 2 if label_y is None else label_y
    if label:
        g += '<text x="%s" y="%s" font-size="11" font-weight="500" fill="#8fdcff">%s</text>' % (x_bus + 8, midy - (4 if sub else 0), _esc(label))
    if sub:
        g += '<text x="%s" y="%s" font-size="10.5" fill="#8e99ad">%s</text>' % (x_bus + 8, midy + 12, _esc(sub))
    return g

def _svg_new_wide():
    L, R, BW, BH = 28, 462, 230, 56
    ax1, ax2, rcx = L + BW, R, R + BW / 2
    fx, box_r = 400, R + BW
    m = _amark('ah-new', _DIMLINE) + _amark('ah-new-a', _ACCENT) + _amark('ah-new-d', _DASH)
    g = _atitle(28, 'New Architecture (2026)', 'Modern and classic clients — backward compatible')
    # Upper band: modern clients
    y_m2 = 86
    g += _lane(R, 74, '1  DIRECTORY')
    g += _abox(R, y_m2, BW, BH, 'meta2.xpilot.org', 'Worker + SQLite Durable Object', _ACCENT)
    g += _harr(ax1, ax2, y_m2 + 28, 'HTTPS GET', '/v1/servers.json', _ACCENT, 'ah-new-a')
    g += _lane(R, y_m2 + BH + 24, '2  DIRECT PLAY')
    y_ms = y_m2 + BH + 36
    g += _abox(R, y_ms, BW, BH, 'Modern server', 'built-in transport · also raw UDP', _ACCENT)
    y_edge = y_ms + BH + 30
    midy = y_ms + BH + 15
    g += '<text text-anchor="middle" x="%s" y="%s" font-size="10.5" font-weight="650" letter-spacing=".08em" fill="#8e99ad">OR</text>' % ((fx + ax2) / 2, midy + 4)
    g += _abox(R, y_edge, BW, BH, 'xpilot-edge', 'optional sidecar · xpilot-web', _ACCENT)
    cy_ms, cy_edge = y_ms + BH / 2, y_edge + BH / 2
    fy = (cy_ms + cy_edge) / 2
    g += _aline(ax1, fy, fx, fy, _ACCENT)
    g += '<text text-anchor="middle" x="%s" y="%s" font-size="11" font-weight="500" fill="#8fdcff">WebTransport / WSS</text>' % ((ax1 + fx) / 2, fy - 9)
    g += _aline(fx, fy, fx, cy_ms, _ACCENT)
    g += _aline(fx, cy_ms, ax2, cy_ms, _ACCENT, 'ah-new-a')
    g += _aline(fx, fy, fx, cy_edge, _ACCENT)
    g += _aline(fx, cy_edge, ax2, cy_edge, _ACCENT, 'ah-new-a')
    g += _lane(R, y_edge + BH + 24, '3  FALLBACK')
    y_relay = y_edge + BH + 36
    g += _abox(R, y_relay, BW, BH, 'UDP-Relay', 'play.xpilot.org', _MUTE)
    g += _harr(ax1, ax2, y_relay + 28, '', '', _DASH, 'ah-new-d', True)
    modern_bottom = y_relay + BH
    # Lower band: classic desktop + the servers they still reach (each box once)
    g += _lane(R, modern_bottom + 128, '4  CLASSIC DESKTOP')
    y_meta = modern_bottom + 140
    g += _abox(R, y_meta, BW, BH, 'meta.xpilot.org', 'classic meta', _MUTE)
    y_leg = y_meta + BH + 30
    g += _abox(R, y_leg, BW, BH, 'legacy xpilots', 'unchanged game server', _INK)
    y_unp = y_leg + BH + 30
    g += _abox(R, y_unp, BW, BH, 'Unpatched servers', 'community · raw UDP', _MUTE)
    cy_m2, cy_meta = y_m2 + BH / 2, y_meta + BH / 2
    cy_leg, cy_unp = y_leg + BH / 2, y_unp + BH / 2
    cy_relay = y_relay + BH / 2
    # Buses first, no labels — labels sit in a clear column to the right of every line.
    # Keep the viewBox 720 wide (same as the Old diagram) so on-page labels
    # render at the same size. Annotations sit in the inter-band gap, not in
    # a wasted right-hand margin.
    g += _right_bus(box_r, cy_m2, cy_meta, 700, '', '', _DASH, 'ah-new-d', True)
    g += _right_bus(box_r, cy_edge, cy_leg, 704, '', '', _ACCENT, 'ah-new-a')
    g += _right_bus(box_r, cy_relay, cy_unp, 708, '', '', _DASH, 'ah-new-d', True)
    lx, ly = 688, modern_bottom + 24
    g += '<text text-anchor="end" x="%s" y="%s" font-size="11" font-weight="500" fill="#8fdcff">compat bridge</text>' % (lx, ly)
    g += '<text text-anchor="end" x="%s" y="%s" font-size="10.5" fill="#8e99ad">until the end of 2027</text>' % (lx, ly + 14)
    g += '<text text-anchor="end" x="%s" y="%s" font-size="11" font-weight="500" fill="#8fdcff">loopback UDP</text>' % (lx, ly + 40)
    g += '<text text-anchor="end" x="%s" y="%s" font-size="10.5" fill="#8e99ad">127.0.0.1 · no C/C++ changes</text>' % (lx, ly + 54)
    # Classic clients: list/heartbeat to meta, raw UDP fork to game servers
    cf = 400
    g += _harr(ax1, ax2, cy_meta, 'TCP 4401 · UDP 5500', 'server list & heartbeat', _DIMLINE, 'ah-new')
    fy2 = (cy_leg + cy_unp) / 2
    g += _aline(ax1, fy2, cf, fy2, _INK)
    g += '<text text-anchor="middle" x="%s" y="%s" font-size="11" font-weight="500" fill="#8fdcff">Raw UDP 15345+</text>' % ((ax1 + cf) / 2, fy2 - 9)
    g += _aline(cf, fy2, cf, cy_leg, _INK)
    g += _aline(cf, cy_leg, ax2, cy_leg, _INK, 'ah-new')
    g += _aline(cf, fy2, cf, cy_unp, _INK)
    g += _aline(cf, cy_unp, ax2, cy_unp, _INK, 'ah-new')
    # Client boxes
    mh = modern_bottom - y_m2
    g += _abox(L, y_m2, BW, mh, 'Modern clients', '', _ACCENT, ts=13, ty=mh / 2 - 10)
    g += '<text x="%s" y="%s" font-size="10.5" fill="#a3afc2">XPilot JS · Infinity</text>' % (L + 12, y_m2 + mh / 2 + 8)
    g += '<text x="%s" y="%s" font-size="10.5" fill="#a3afc2">future native/custom</text>' % (L + 12, y_m2 + mh / 2 + 22)
    ch = (y_unp + BH) - y_meta
    g += _abox(L, y_meta, BW, ch, 'Classic & NG desktop', 'Classic · NG · TNG · BloodsPilot · Infinity UDP', _INK, ts=12.5, ss=10, ty=ch / 2 - 4, sy=ch / 2 + 16)
    # The classic sub may be long for one line; draw a two-line sub instead if needed — patch after first pass if clipped.
    g += '<text x="28" y="%s" font-size="11.5" fill="#8e99ad">Classic, NG and BloodsPilot also join from the lobby as Linux/WASM, via unkernel.</text>' % (y_unp + BH + 28)
    vb = y_unp + BH + 48
    return '<svg class="arch-wide" viewBox="0 0 720 %s" width="100%%" role="img" aria-label="New XPilot architecture in 2026: modern clients (XPilot JS, Infinity, and other native or custom clients) discover games over HTTPS meta at meta.xpilot.org and meta2.xpilot.org, and play over WebTransport or WebSocket, with a UDP-Relay fallback. Classic and NG desktop clients still use meta.xpilot.org and raw UDP to game servers. A compatibility bridge keeps classic meta running until the end of 2027."><defs>%s</defs><g font-family="Inter,Arial,sans-serif">%s</g></svg>' % (vb, m, g)

def _svg_new_narrow():
    X, W, H, CX, X2 = 16, 288, 58, 160, 304
    m = _amark('ah-new-m', _DIMLINE) + _amark('ah-new-m-a', _ACCENT) + _amark('ah-new-m-d', _DASH) + _amark('ah-new-m-ink', _INK)
    g = _mtitle(16, 'New Architecture (2026)', 'Modern and classic clients', X2)
    y = 72
    g += _abox(X, y, W, H, 'Modern clients', 'XPilot JS · Infinity · native/custom', _ACCENT, ts=12.5, ss=10.5, ty=24, sy=42)
    y += H + 20
    g += _lane(16, y, '1  DIRECTORY'); y += 12
    g += _varr_gap(CX, y, y + 64, 'HTTPS GET', '/v1/servers.json', _ACCENT, 'ah-new-m-a'); y += 64
    g += _abox(X, y, W, H, 'meta2.xpilot.org', 'Worker + SQLite Durable Object', _ACCENT, ts=13, ss=11.5, ty=24, sy=42)
    g += _varr_gap(CX, y + H, y + H + 72, 'compat bridge', 'until the end of 2027', _DASH, 'ah-new-m-d', True); y += H + 72
    g += _abox(X, y, W, H, 'meta.xpilot.org', 'TCP 4401 · UDP 5500', _MUTE, ts=13, ss=11.5, ty=24, sy=42); y += H + 28
    g += _lane(16, y, '2  DIRECT PLAY  ·  WebTransport / WSS'); y += 12
    g += _varr_gap(CX, y, y + 72, 'from Modern clients', '', _ACCENT, 'ah-new-m-a'); y += 72
    g += _abox(X, y, W, H, 'Modern server', 'built-in transport · also raw UDP', _ACCENT, ts=12.5, ss=10.5, ty=24, sy=42); y += H + 22
    g += '<text text-anchor="middle" x="%s" y="%s" font-size="11" font-weight="650" letter-spacing=".08em" fill="#8e99ad">OR</text>' % (CX, y + 12)
    y += 22
    g += _varr_gap(CX, y, y + 44, '', '', _ACCENT, 'ah-new-m-a'); y += 44
    g += _abox(X, y, W, H, 'xpilot-edge', 'optional sidecar · xpilot-web', _ACCENT, ts=13, ss=11.5, ty=24, sy=42)
    g += _varr_gap(CX, y + H, y + H + 64, '127.0.0.1 UDP', 'zero C/C++ changes', _ACCENT, 'ah-new-m-a'); y += H + 64
    g += _abox(X, y, W, H, 'legacy xpilots', 'unchanged game server', _INK, ts=13, ss=11.5, ty=24, sy=42); y += H + 28
    g += _lane(16, y, '3  FALLBACK'); y += 12
    g += _varr_gap(CX, y, y + 64, 'from Modern clients', '', _DASH, 'ah-new-m-d', True); y += 64
    g += _abox(X, y, W, H, 'UDP-Relay', 'play.xpilot.org', _MUTE, ts=13, ss=11.5, ty=24, sy=42)
    g += _varr_gap(CX, y + H, y + H + 48, '', '', _DASH, 'ah-new-m-d', True); y += H + 48
    g += _abox(X, y, W, H, 'Unpatched servers', 'community · raw UDP', _MUTE, ts=13, ss=11.5, ty=24, sy=42); y += H + 28
    g += _lane(16, y, '4  CLASSIC DESKTOP  —  still works unchanged'); y += 14
    g += _abox(X, y, W, 70, 'Classic & NG desktop', 'Classic · NG · TNG · BloodsPilot · Infinity UDP', _INK, ts=12.5, ss=10, ty=28, sy=46)
    y += 70 + 28
    g += '<text text-anchor="middle" x="%s" y="%s" font-size="12" font-weight="500" fill="#8fdcff">TCP 4401 · UDP 5500 to meta.xpilot.org</text>' % (CX, y)
    y += 18
    g += '<text text-anchor="middle" x="%s" y="%s" font-size="12" font-weight="500" fill="#8fdcff">Raw UDP 15345+ to game servers that still speak UDP</text>' % (CX, y)
    y += 28
    g += '<text x="16" y="%s" font-size="12" fill="#8e99ad">Classic, NG and BloodsPilot also join</text>' % y
    g += '<text x="16" y="%s" font-size="12" fill="#8e99ad">from the lobby as Linux/WASM, via unkernel.</text>' % (y + 16)
    return '<svg class="arch-narrow" viewBox="0 0 320 %d" width="100%%" role="img" aria-label="New XPilot architecture in 2026: modern clients (XPilot JS, Infinity, and other native or custom clients) discover games over HTTPS meta at meta.xpilot.org and meta2.xpilot.org, and play over WebTransport or WebSocket, with a UDP-Relay fallback. Classic and NG desktop clients still use meta.xpilot.org and raw UDP to game servers. A compatibility bridge keeps classic meta running until the end of 2027."><defs>%s</defs><g font-family="Inter,Arial,sans-serif">%s</g></svg>' % (y + 32, m, g)


SVG_ARCH = (
    '<div class="archs">'
    '<figure class="viz">' + _svg_old_wide() + _svg_old_narrow() +
    '<figcaption>How desktop clients found servers and talked raw UDP, 1992–2025.</figcaption></figure>'
    '<div class="arch-notes">'
    '<h3 class="arch-h">Where it falls short today</h3>' +
    POINTS([
        '<b>Browsers cannot join.</b> They cannot speak raw UDP, so you needed an extra relay or a desktop install.',
        '<b>Unencrypted directory.</b> A single-VM meta.xpilot.org over unencrypted TCP 4401 and UDP 5500: no TLS, no transport discovery, and cached or stale DNS.',
        '<b>NAT and firewalls.</b> Ephemeral UDP ports need port forwarding, which is painful at home and on campus.',
        '<b>Desktop only.</b> Clients were native installs; there was no instant in-browser play.',
    ]) +
    '</div>'
    '<figure class="viz">' + _svg_new_wide() + _svg_new_narrow() +
    '<figcaption>Modern clients use HTTPS meta, WebTransport or WebSocket, and the UDP-Relay. Classic and NG desktop clients still talk to classic meta.xpilot.org and game servers over raw UDP.</figcaption></figure>'
    '<div class="arch-notes">'
    '<h3 class="arch-h">How 2026 builds on it</h3>' +
    POINTS([
        '<b>Instant browser and modern play.</b> WebTransport over QUIC datagrams, plus WebSocket, so browsers and other modern clients can join without raw UDP.',
        '<b>HTTPS directory.</b> A Cloudflare Worker with a SQLite Durable Object, currently at meta2.xpilot.org: TLS, transport metadata, notices, and daily DNS re-lookup. Clients and servers should query both https://meta.xpilot.org and https://meta2.xpilot.org, just as classic XPilot always queried both meta servers.',
        '<b>Existing servers keep working.</b> The optional xpilot-edge sidecar (from xpilot-web) and the UDP-Relay fallback leave Classic, NG, TNG and Infinity servers unchanged.',
        '<b>Classic desktop is untouched.</b> Classic and NG desktop clients still talk to meta.xpilot.org and raw UDP, with the compat bridge through the end of 2027.',
    ]) +
    '</div>'
    '</div>'
)



PATCHES = (
    X('https://github.com/xpilot-org/xpilot-web/tree/main/patches', 'xpilot-web/patches')
)
PATCH_CLASSIC = X('https://github.com/xpilot-org/xpilot-web/blob/main/patches/classic-4.5.5-https-meta.patch', 'Classic 4.5.5')
PATCH_NG = X('https://github.com/xpilot-org/xpilot-web/blob/main/patches/ng-https-meta.patch', 'NG')
PATCH_TNG = X('https://github.com/xpilot-org/xpilot-web/blob/main/patches/tng-https-meta.patch', 'TNG')
PATCH_INF = X('https://github.com/xpilot-org/xpilot-web/blob/main/patches/infinity-https-meta-and-multiorigin.patch', 'Infinity')

PILLARS = (
    '<span id="xp-vision" hidden></span>'
    '<ol class="pillars">'
    '<li><b>' + IN('Web protocols', 'modern-protocols') + '</b>' +
    '<span class="pdesc"><b>Align protocols with modern standards.</b> Makes it easier to host and connect to meta and game servers — and opens the door to browsers — while keeping the game wire protocols unchanged. Two parts:</span>' +
    POINTS([
        '<b>' + X('https://github.com/xpilot-org/xpilot-web', 'xpilot-web') + '</b> — the umbrella: protocol specs, the xpilot-edge drop-in sidecar for any existing server, reference server patches, and the roadmap',
        '<b>' + X('https://github.com/xpilot-org/xpilot-meta', 'xpilot-meta') + '</b> — the HTTPS server directory',
    ]) +
    '</li>'
    '<li><b>' + IN('Web apps', 'browser-play') + '</b>' +
    '<span class="pdesc"><b>Leverage modern browsers for fast, easy play.</b> Jump straight into live servers from a browser tab on ' + LOB('play.xpilot.org') + ', with no install required. Two parts:</span>' +
    POINTS([
        '<b>' + X('https://github.com/xpilot-org/xpilot-play', 'xpilot-play') + '</b> — the web portal: live lobby, Direct Connect, and home for pilot accounts, ship editor, and map editor',
        '<b>' + X('https://github.com/xpilot-org/xpilot-js', 'xpilot-js') + '</b> — XPilot JS, the native browser game client',
    ]) +
    '</li>'
    '</ol>'
)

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
   rail=RB('Quick facts', FACTS([('First played', '1991'), ('Maps', 'hand-made, 200+'), ('Clients', 'XPilot JS, Infinity, Classic, NG')])) + RB('Start here', LINKS([LOB('Join a live server'), X('http://www.j-a-r-n-o.nl/newbie', 'Jarno\'s Newbieguide'), X('http://sourceforge.net/projects/xpilotgame/files/maps/all-xpilot-maps-133/xpilot-all-133-maps.tar.gz/download', 'All maps, one download')])) + RB('Jump to', JC('xp-families', 'Server families', 'which client joins which server') + JC('xp-bm', 'Blood\'s Music', 'the tournament map'))),
 'development': dict(
   intro='',
   hero='',
   arch=['xp-faq', 'xp-history'],
   rail=RB('Quick facts', FACTS([('Source', 'git on GitHub'), ('License', 'GPL v2'), ('Meta servers', 'meta, meta2')])) + RB('Key links', LINKS([X('https://github.com/xpilot-org/xpilot-classic', 'github.com/xpilot-org/xpilot-classic'), X('https://github.com/xpilot-org/xpilot-classic/releases/latest', 'Latest release'), X('https://github.com/xpilot-org/xpilot-web/blob/main/protocols/HTTPS-API.md', 'HTTPS meta API'), X('https://github.com/xpilot-org/xpilot-web/blob/main/protocols/TRANSPORT-PROTOCOL.md', 'WebTransport / WSS spec'), X('https://github.com/xpilot-org/xpilot-web', 'xpilot-web'), X(W + '/FAQ.html', 'The classic FAQ')])) + RB('Jump to', JC('xp-protocols', 'Modern protocols', 'HTTPS meta &amp; WebTransport') + JC('xp-forks', 'Development lines', '12 lines and remakes') + JC('xp-faq', 'FAQ', '28 questions, 2002'))),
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
   hero=PILLARS,
   lead_ids=[],
   arch=[],
   rail=RB('Quick facts', FACTS([('Client', 'XPilot JS'), ('Transport', 'WebTransport'), ('Meta', 'meta and meta2')])) + RB('Play and source', LINKS([X('https://play.xpilot.org/', 'play.xpilot.org'), X('https://github.com/xpilot-org/xpilot-web', 'xpilot-web'), X('https://github.com/xpilot-org/xpilot-play', 'xpilot-play'), X('https://github.com/xpilot-org/xpilot-js', 'xpilot-js'), X('https://github.com/xpilot-org/xpilot-meta', 'xpilot-meta'), IN('Protocol specs', 'xp-protocols')])) + RB('Jump to', JC('modern-protocols', 'Web protocols', 'hosting and connecting') + JC('browser-play', 'Web apps', 'play.xpilot.org') + JC('xp-maintainers', 'For maintainers', 'how to upgrade') + JC('xp-repos', 'Source and specs', 'the four repos'))),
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
    ORDER[name] = list(m.get('lead_ids') or []) + [i for i, _ in main + arch]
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
  fam('XPilot NG and TNG', 'ng', '4.7.x and 5.x', X('https://github.com/ksoderbl/xpilot-ng', 'XPilot NG') + ' continued after 4.5 and added polygon maps; its servers report versions like 4.7.3ng. ' + X('https://github.com/birgander2/Xpilot-TNG', 'XPilot TNG') + ' (The Next Generation, 5.x, e.g. 5.1.0tng) continues NG since 2026, with a modern SDL3 client, Smartbots and voice chat (' + X('https://xpilot.nought.de', 'xpilot.nought.de') + '). The NG client draws polygon walls properly. The classic and BloodsPilot clients also join, but the classic client draws the walls only approximately. For a native desktop client on Windows or Linux, we recommend ' + X('https://github.com/kekyo/xpilot-infinity', 'XPilot Infinity') + ' (SDL3, OpenGL 3.3 and OpenAL), with Windows installers, Debian and Ubuntu packages, and npx xpilot-infinity or Docker. macOS is not packaged; play in the browser.') +
  fam('BloodsPilot', 'bloods', 'clients', X('https://github.com/ksoderbl/bloodspilot-clients', 'BloodsPilot') + ' is a family of clients by Peter Majorin, Kristian Söderblom and Piotr Kamisiński (' + X('https://bloodspilot.sourceforge.net/', 'bloodspilot.sourceforge.net') + '). It has no servers of its own; its X11 client joins Classic and NG/TNG servers.') +
  fam('xpilot.io', 'io', 'separate game', X('https://xpilot.io/', 'xpilot.io') + ' is a separate remake, written from scratch in Rust. It runs in the browser at 60 Hz, with touch controls on phones, but has no items or power-ups. It runs its own servers and cannot connect to the ones above, nor they to it.') +
  '</div>' +
  H2('xp-clients', 'Which client joins which server') +
  P('The easiest way to play is in the browser at ' + LOB('play.xpilot.org') + ', which runs XPilot JS (the native browser client) and can also launch the original Linux clients. For a native desktop client on Windows or Linux, we recommend ' + X('https://github.com/kekyo/xpilot-infinity', 'XPilot Infinity') + ': a modern NG client (SDL3, OpenGL 3.3 and OpenAL) with Windows installers, Debian and Ubuntu packages, and npx xpilot-infinity or Docker. macOS is not packaged; play in the browser.') +
  TABLE(['Client', 'Classic 4.5.x', 'NG / TNG', 'xpilot.io'], [['XPilot JS (browser)', 'Yes', 'Yes', 'No'], ['XPilot Infinity', 'Yes', 'Yes', 'No'], ['Classic 4.5.5', 'Yes', 'Yes, approximate walls', 'No'], ['XPilot NG', 'Yes', 'Yes', 'No'], ['BloodsPilot', 'Yes', 'Yes', 'No'], ['xpilot.io', 'No', 'No', 'Yes']]) +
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
  (X('https://github.com/xpilot-org/xpilot-classic', 'XPilot Classic'), 'The original line; the conservative choice for gameplay', 'XPilot Core Team'),
  ('XPilot for Windows', 'Port of the classic line to Windows NT and 95, from release 3.7; later releases shipped as XPilot-NT installers with XPWho and the MapXpress editor', 'Dick Balaska'),
  (X('http://www.buckosoft.com/xpilot/xpilot5/', 'XPilot5'), 'Rewritten in C++', 'Dick Balaska'),
  (X('http://xpilot.sf.net/', 'XPilot NG'), 'Polygons, better collision detection, different textures and colors, detailed recording, higher frame rates, authentication', 'Uoti Urpala'),
  (X('https://github.com/birgander2/Xpilot-TNG', 'XPilot TNG'), 'The Next Generation (5.x), continuing NG since October 2026: CMake and C23; an SDL3 client with GPU 2D rendering and audio on Wayland and X11; a fuzz-tested, hardened server that still takes older clients; Smartbots, voice chat, a working newbie mode, a launcher, a GUI map editor and human-only highscores', 'Sri Synadasti (birgander2)'),
  (X('https://github.com/kekyo/xpilot-infinity', 'XPilot Infinity'), 'A modern native NG client and server (SDL3, OpenGL 3.3, OpenAL) with Windows installers and Debian and Ubuntu packages. The recommended desktop client for Windows and Linux NG players; macOS is not packaged; play in the browser at play.xpilot.org. The C server, of the NG 4.7.3 line, speaks UDP (15345), TCP (15346) and WebSocket (15347, at /xpilot, subprotocol xpilot-infinity-v1, with 30-second session resumption) in-process, rather than through a sidecar. npx xpilot-infinity or Docker compiles the server and the SDL client to Emscripten WASM for self-hosted, same-origin browser play. It keeps the standard NG UDP protocol (0x4F15), so play.xpilot.org and XPilot JS join its servers.', 'Kouji Matsui (kekyo)'),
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
  P('The source moved from CVS on SourceForge to git on GitHub, with full history back to 1992: ' + X('https://github.com/xpilot-org/xpilot-classic', 'github.com/xpilot-org/xpilot-classic') + '.') +
  '<pre class="code">git clone https://github.com/xpilot-org/xpilot-classic.git</pre>' +
  P('The ' + X('https://github.com/xpilot-org/xpilot-classic/releases/latest', 'latest release') + ' has Linux clients and servers (x86_64 and ARM64) and source for XPilot Classic 4.5.5.') +
  P('For a modern native NG client on Windows or Linux, see ' + X('https://github.com/kekyo/xpilot-infinity', 'XPilot Infinity') + ' — Windows installers, Debian and Ubuntu packages, and npx or Docker. macOS is not packaged; play in the browser at ' + LOB('play.xpilot.org') + '.') +
  P('Anyone can run a server: start xpilots (see xpilots(6)). Servers register with the meta servers meta.xpilot.org and meta2.xpilot.org, which feed the ' + LOB('server list') + '.') +
  H2('xp-protocols', 'Modern protocols', 'HTTPS Meta &amp; WebTransport') +
  P('New clients and servers can talk to the directory over HTTPS, and browsers can join a game over WebTransport (with a WebSocket fallback) instead of raw UDP. A client that tries both meta.xpilot.org and meta2.xpilot.org does not need an update when raw UDP meta is retired.') +
  P('The specifications live in ' + X('https://github.com/xpilot-org/xpilot-web', 'xpilot-web') + ', next to the xpilot-edge sidecar and the reference server patches:') +
  LINKS([
    X('https://github.com/xpilot-org/xpilot-web/blob/main/protocols/HTTPS-API.md', 'HTTPS Meta API v1') + ' — live directory at meta2.xpilot.org, the meta / meta2 failover contract, and the plan to retire raw UDP meta by the end of 2027',
    X('https://github.com/xpilot-org/xpilot-web/blob/main/protocols/TRANSPORT-PROTOCOL.md', 'WebTransport and WebSocket transport') + ' — the framing the xpilot-edge sidecar speaks, serverCertificateHashes, and the fallback order (WebTransport, then direct WSS, then the legacy gateway)',
  ]) +
  H2('xp-forks', 'Development lines', 'Forks and ports') +
  P('NG carried the server on with polygon maps, and since 2026 ' + X('https://github.com/birgander2/Xpilot-TNG', 'XPilot TNG') + ' has rebuilt it for modern systems. ' + X('https://github.com/kekyo/xpilot-infinity', 'XPilot Infinity') + ' continues the NG line as a modern native desktop client for Windows and Linux. BloodsPilot added new X11 clients, and xpilot.io remade the game for browsers and phones. Dick Balaska ported the classic line to Windows in the 1990s, 7b5 Labs brought it to the iPhone in 2009, and the classic clients now run in the browser.') +
  SVG_FORK + '<div class="cards lines">' + ''.join('<div class="card"%s><h3>%s</h3><p>%s</p>%s</div>' % ((' id="%s"' % r[3]) if len(r) > 3 else '', r[0], r[1], ('<p class="who">%s</p>' % r[2]) if r[2] else '') for r in dev_rows) + '</div>' +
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
  ('October 2026', 'XPilot Infinity 5.4.0, a modern native NG client with Windows and Linux packages.'),
  ('November 2026', 'XPilot returns: meta servers back online, source on GitHub, and play in the browser at play.xpilot.org.'),
  ('December 2026', 'XPilot JS 0.5 at play.xpilot.org, direct WebTransport via the xpilot-edge sidecar, and a new HTTPS meta server at meta2.xpilot.org.')]
log = lambda items: '<ol class="log">' + ''.join('<li><span class="when">%s</span><span class="what">%s</span></li>' % u for u in items) + '</ol>'
news = [
  ('1 December 2026', 'XPilot JS 0.5, direct WebTransport, and a new HTTPS meta server', '',
   '<p>' + LOB('play.xpilot.org') + ' now runs <b>XPilot JS 0.5</b> (' + X('https://github.com/xpilot-org/xpilot-js', 'xpilot-js') + '): a native TypeScript and Canvas client that speaks both the Classic 4.5.5 and XPilot NG/TNG wire protocols at 50–60&nbsp;Hz, with neon glow, procedural textures and HiDPI cached-tile rendering. The Join dropdown also offers in-browser WASM builds of the classic Linux clients — XPilot NG 4.7.3, Classic 4.5.5 and BloodsPilot 1.4.0 — running on ' + X('https://github.com/pithings/unkernel', 'unkernel') + ' (Linux in WebAssembly).</p>'
   '<p><b>Direct WebTransport</b> comes from ' + X('https://github.com/xpilot-org/xpilot-web/tree/main/sidecar', 'xpilot-edge') + ', an open-source Rust sidecar co-located with xpilots, part of ' + X('https://github.com/xpilot-org/xpilot-web', 'xpilot-web') + '. It terminates WebTransport (unreliable QUIC datagrams) and WebSocket, uses auto-rotating 13-day pinned ECDSA certificates (no domain or CA required), and bridges loopback UDP — with no changes to the C/C++ server. Servers that have not deployed xpilot-edge stay playable through the UDP-Relay at play.xpilot.org.</p>'
   '<p>The new <b>HTTPS meta server</b>, ' + X('https://github.com/xpilot-org/xpilot-meta', 'xpilot-meta') + ', is an open-source Rust rewrite running as a stateful Cloudflare Worker with a SQLite Durable Object. The directory is at ' + X('https://meta2.xpilot.org/v1/servers.json', 'meta2.xpilot.org/v1/servers.json') + '. A compatibility bridge keeps the classic meta.xpilot.org service (UDP 5500 / TCP 4401) running until the end of 2027.</p>'
   '<p>Formal ' + IN('HTTPS Meta API v1 and WebTransport specifications', 'xp-protocols') + ' are published, Classic 4.5.5 source is at ' + X('https://github.com/xpilot-org/xpilot-classic', 'github.com/xpilot-org/xpilot-classic') + ', and reproducible Classic 4.5.5 and TNG server builds are live on game1.xpilot.org. A longer account is in ' + IN('How is this possible?', 'pg-modern') + '.</p>'    '<p>For a native desktop client on Windows or Linux, we recommend <b>XPilot Infinity</b> (' + X('https://github.com/kekyo/xpilot-infinity', 'xpilot-infinity') + '): an actively maintained NG build with an SDL3, OpenGL 3.3 and OpenAL client, Windows installers, Debian and Ubuntu packages, and npx xpilot-infinity or Docker. macOS is not packaged; play in the browser.</p>'),
  ('November 2026', 'XPilot is back online', '', 'XPilot is back online: meta.xpilot.org and meta2.xpilot.org list running games again, and you can ' + LOB('play from the browser') + '. ' + X('https://github.com/xpilot-org/xpilot-classic/releases/latest', 'XPilot Classic 4.5.5') + ' is on ' + X('https://github.com/xpilot-org/xpilot-classic', 'GitHub') + ', with Linux builds (x86_64 and ARM64) and source.'),
  ('January 2010', 'XPilot Classic 4.5.5 released', 'release_4.5.5.jpg', 'This release reflects the changed IP of the meta servers. ' + X('https://github.com/xpilot-org/xpilot-classic/releases/latest', 'Download') + '.'),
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


EDGE_BENEFITS = '<ul class="plain points sub2">' + ''.join('<li>%s</li>' % i for i in [
    '<b>Single port (<code>4433</code>).</b> Replaces ephemeral UDP port-forwarding ranges (<code>-clientPortStart</code> / <code>-clientPortEnd</code>) with one port.',
    '<b>Zero-config TLS on raw IPs.</b> Auto-generates a short-lived self-signed cert (auto-rotating 13-day pinned ECDSA) and serves <code>/info</code> with its hash, so browsers connect directly with no domain or CA.',
    '<b>Listed with its transports.</b> The sidecar publishes its WebTransport and WebSocket URLs and certificate hash at <code>/info</code>, for the server\'s HTTPS meta heartbeat to advertise (the reference patches read them from the environment), so modern clients find the direct path. Heartbeats should go to both ' + META_HTTPS_BOTH + '.',
    '<b>Dual transport and localhost isolation.</b> Terminates both WebTransport/QUIC and WebSocket in one binary, and keeps the legacy C server bound to <code>127.0.0.1</code>.',
  ]) + '</ul>'

# ---------------- Modern (2026) ----------------
modern = page('modern', 'Bringing XPilot to the web era', 'XPilot is an old game — built in 1992, before the World Wide Web even existed. Bringing it to the web era means making XPilot easier to experience today: easier to play, and easier to host, without breaking Classic, NG, TNG, or Infinity.',
  H2('modern-protocols', 'Web protocols', 'Modern protocols for hosting and connecting') +
  '<span id="xpilot-web-protocols" hidden></span>' +
  P('Aligning discovery and transport with today\'s internet standards makes it far easier to host and connect to meta and game servers — through modern NATs, firewalls, and DNS — and it is what lets browsers join. The Classic, NG, TNG, and Infinity game wire protocols themselves stay unchanged. The specs, the sidecar, and the server patches live together in ' + X('https://github.com/xpilot-org/xpilot-web', 'xpilot-web') + ', the umbrella for this work; the directory itself runs from xpilot-meta. Two drop-in pieces:') +
  POINTS([
    '<b id="xp-https-meta">' + X('https://github.com/xpilot-org/xpilot-meta', 'xpilot-meta') + ' — HTTPS server directory.</b> ' +
    META_HTTPS_BOTH + ' serve <code>GET /v1/servers.json</code> and <code>POST /v1/heartbeat</code>, replacing unencrypted TCP 4401 / UDP 5500. Clients and servers should query both hosts, just as classic XPilot always queried both meta servers. A reference C drop-in helper and patches in ' + PATCHES + ' let existing servers can advertise themselves over HTTPS.' +
    POINTS([
        '<b>How it runs.</b> A Cloudflare Worker with a SQLite Durable Object, currently at meta2.xpilot.org: TLS, transport metadata, notices, and daily DNS re-lookup. Live directory: ' + X('https://meta2.xpilot.org/v1/servers.json', 'meta2.xpilot.org/v1/servers.json') + '. Spec: ' + X('https://github.com/xpilot-org/xpilot-web/blob/main/protocols/HTTPS-API.md', 'HTTPS Meta API v1') + '; patches: ' + PATCHES + '.',
        '<b>Classic bridge.</b> The unencrypted meta.xpilot.org service (UDP 5500 / TCP 4401) stays up until the end of 2027.',
        '<b>Query both hosts.</b> Heartbeats and directory lookups should go to both ' + META_HTTPS_BOTH + '.',
    ]),
    '<b id="xp-transport">' + X('https://github.com/xpilot-org/xpilot-web/tree/main/sidecar', 'xpilot-edge') + ' — drop-in sidecar.</b> A standalone single-binary sidecar, in ' + X('https://github.com/xpilot-org/xpilot-web/tree/main/sidecar', 'xpilot-web/sidecar') + ', that adds WebTransport, WebSocket, and raw-IP TLS on port <code>4433</code> to any existing xpilots server, with <code>127.0.0.1</code> loopback isolation and zero C code changes. Any modern client (native desktop, mobile, or custom) can use this path, not only browsers. A modern server can also speak that itself, as a single-binary server with built-in transport and no sidecar; unchanged xpilots keep the optional sidecar.' +
    EDGE_BENEFITS +
    POINTS([
        '<b>Why WebTransport over WebSocket?</b>' +
        POINTS([
            '<b>True UDP-like datagrams.</b> WebSocket runs over TCP, so a single dropped packet stalls every newer frame behind it (head-of-line blocking). WebTransport over QUIC delivers unreliable datagrams, just like classic XPilot UDP.',
            '<b>Self-hosted without a domain or CA.</b> A <code>wss://</code> connection from ' + LOB('play.xpilot.org') + ' needs a publicly trusted domain and CA certificate. WebTransport <code>serverCertificateHashes</code> lets a home server on a raw IP connect directly with a short-lived self-signed cert.',
            '<b>Zero-change server compatibility.</b> The same datagram framing works in front of unmodified Classic 4.5.5, NG, TNG and Infinity servers. XPilot JS speaks xpilot-infinity-v1 WebSocket, alongside WebTransport and classic UDP.',
        ]),
        '<b>UDP-Relay fallback.</b> Unpatched community servers stay playable through the UDP-Relay at ' + LOB('play.xpilot.org') + '. The client status line spells out the path you are on: WebTransport, WebSocket, or UDP-Relay.',
    ]),
  ]) +
  '<h3 class="arch-h">Architecture</h3>' +
  P('The 1992 stack still works. 2026 adds a modern path around it, for hosting, connecting, and browser play.') +
  SVG_ARCH +
  H2('browser-play', 'Web apps', 'Fast and easy play in the browser at play.xpilot.org') +
  P('The other half is a pair of web apps on ' + LOB('play.xpilot.org') + ': a portal to find a game, and a native client to play it — no install required.') +
  POINTS([
    '<b>' + X('https://github.com/xpilot-org/xpilot-play', 'xpilot-play') + ' — the web portal.</b> Live lobby, one-click Join, and Direct Connect, and the home for pilot accounts, a ship editor, and a map editor.' +
    POINTS([
        '<b id="xp-unkernel">In-browser Linux/WASM fallback.</b> The Join menu also offers the original X11 clients — unmodified Classic 4.5.5, XPilot NG 4.7.3 and BloodsPilot 1.4.0 — running on ' + X('https://github.com/pithings/unkernel', 'unkernel') + ' (Linux in WebAssembly), for the original feel or a server the web client does not yet cover.',
    ]),
    '<b id="xp-web">' + X('https://github.com/xpilot-org/xpilot-js', 'xpilot-js') + ' — the native browser game client.</b> XPilot JS is a TypeScript and Canvas client that speaks Classic 4.5.5, NG/TNG, and Infinity (<code>xpilot-infinity-v1</code>) at 50–60&nbsp;Hz, with neon glow, procedural textures, and HiDPI cached-tile rendering. Join a server and you are in the game, with no Linux virtual machine to boot. See ' + IN('XPilot Infinity', 'xp-forks') + ' under Development lines.',
  ]) +
  H2('xp-maintainers', 'For maintainers: how to upgrade') +
  P('A few paths, from a five-minute sidecar to a built-in transport, get an existing server or client onto the 2026 stack.') +
  POINTS([
    '<b>Zero code changes (5 minutes).</b> Run the ' + X('https://github.com/xpilot-org/xpilot-web/tree/main/sidecar', 'xpilot-edge sidecar') + ' beside an unchanged xpilots server to get direct WebTransport/WSS browser play and a ' + LOB('play.xpilot.org') + ' listing:' + EDGE_BENEFITS,
    '<b>Switch to HTTPS meta (before the end of 2027).</b> Add <code>POST /v1/heartbeat</code> (and <code>GET /v1/servers.json</code> for clients) to both ' + META_HTTPS_BOTH + ', just as classic XPilot always queried both meta servers, with optional <code>transports</code> URLs (<code>wt://</code>, <code>wss://</code>) and periodic DNS re-resolution. The reference C drop-in helper and patches live in ' + PATCHES + ':' +
    POINTS([
        PATCH_CLASSIC + ' HTTPS meta heartbeat',
        PATCH_NG + ' HTTPS meta heartbeat',
        PATCH_TNG + ' HTTPS meta heartbeat',
        PATCH_INF + ' HTTPS meta heartbeat, plus multi-origin <code>-webOrigin</code> (up to 8 origins) and <code>-metaWebsocketUrl</code>',
    ]),
    '<b>Already have WebSocket (like Infinity)?</b> Allow ' + LOB('play.xpilot.org') + ' in <code>-webOrigin</code> and advertise your <code>wss://</code> endpoint in HTTPS meta heartbeats; XPilot JS speaks xpilot-infinity-v1.',
    '<b>Native WebTransport (optional).</b> Add WebTransport/QUIC directly to a modern server or client so no sidecar is needed.',
    '<b>Happy to help.</b> The XPilot team is happy to review or submit PRs for any fork, server, or client that wants to add HTTPS meta or WebTransport support.',
  ]) +
  H2('xp-repos', 'Source, specs and servers') +
  P('The work is open source in four repos, with xpilot-web as the umbrella:') +
  POINTS([
    '<b>' + X('https://github.com/xpilot-org/xpilot-web', 'xpilot-web') + '</b> — the umbrella for bringing XPilot to the web era: protocol specs (HTTPS meta, WebTransport / WebSocket), the ' + X('https://github.com/xpilot-org/xpilot-web/tree/main/sidecar', 'xpilot-edge sidecar') + ', ' + PATCHES + ' for Classic, NG, TNG and Infinity, and the roadmap',
    '<b>Web protocols</b> — hosting and connecting' +
    POINTS([
        X('https://github.com/xpilot-org/xpilot-meta', 'xpilot-meta') + ' — the HTTPS meta server (Cloudflare Worker + Durable Object) at meta2.xpilot.org',
    ]),
    '<b>Web apps</b> — fast and easy play at ' + LOB('play.xpilot.org') +
    POINTS([
        X('https://github.com/xpilot-org/xpilot-play', 'xpilot-play') + ' — the play.xpilot.org portal: lobby, Direct Connect, and home for pilot accounts, ship editor, and map editor',
        X('https://github.com/xpilot-org/xpilot-js', 'xpilot-js') + ' — XPilot JS, the native TypeScript/Canvas game client',
    ]),
    X('https://github.com/xpilot-org/xpilot-classic', 'xpilot-classic') + ' — Classic 4.5.5 source and releases',
    IN('HTTPS Meta API v1 and WebTransport specifications', 'xp-protocols') + ' on the Development page',
  ]) +
  P('To play, open ' + LOB('play.xpilot.org') + '.'))



WRAP = '<div class="wrap">' + gameplay + development + community + about + modern + '</div>'
SIDE = [('gameplay', 'Gameplay', [('xp-rules', 'How it plays'), ('xp-families', 'Server families'), ('xp-clients', 'Which client joins'), ('xp-guides', 'Newbie guides'), ('xp-ongoing', 'Ongoing games'), ('xp-maps', 'Space maps'), ('xp-ranking', 'Ranking lists'), ('xp-recordings', 'Recordings'), ('xp-bm', 'Blood\'s Music')]),
  ('development', 'Development', [('xp-source', 'Source code and servers'), ('xp-protocols', 'Modern protocols'), ('xp-forks', 'Development lines'), ('xp-faq', 'FAQ'), ('xp-future', 'Future'), ('xp-history', 'History')]),
  ('community', 'Community', [('@lobby', 'Live servers'), ('xp-users', 'Users'), ('xp-devs', 'Developers'), ('xp-community', 'Tournaments'), ('xp-advice', 'How to beat a Daimi!'), ('xp-pages', 'Players\' pages')]),
  ('about', 'About', [('xp-story', 'Origin story'), ('xp-description', 'General description'), ('xp-authors', 'Authors'), ('xp-milestones', 'Milestones'), ('xp-contact', 'Contact'), ('xp-updates', 'Updates')]),
  ('modern', 'Modern', [('modern-protocols', 'Web protocols'), ('browser-play', 'Web apps'), ('xp-maintainers', 'For maintainers'), ('xp-repos', 'Source and specs')])]
def _ord(p, subs):
    pos = {a: n for n, a in enumerate(ORDER[p])}
    return sorted(subs, key=lambda x: pos.get('xp-live' if x[0] == '@lobby' else x[0], 99))
SIDE = [(p, t, _ord(p, subs)) for p, t, subs in SIDE]
def ss(an, t): return ('<a class="ss" href="#" data-go="lobby">%s</a>' % t) if an == '@lobby' else '<a class="ss" href="#" data-go="inner" data-anchor="%s">%s</a>' % (an, t)
SNAV = ''.join('<div class="srow" data-page="%s"><a class="nt" href="#" data-go="inner" data-anchor="pg-%s">%s</a><div class="subs">%s</div></div>' % (p, p, t, ''.join(ss(a, x) for a, x in subs)) for p, t, subs in SIDE)
ids = set(re.findall(r'id="([^"]+)"', WRAP))
for p, t, subs in SIDE:
    for a, x in subs: assert a == '@lobby' or a in ids, a
