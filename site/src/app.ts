/* xpilot.org: home -> /play/ server list -> play.xpilot.org, and inner pages. */
type State = "home" | "inner" | "lobby";
type Fam = "classic" | "ng" | "bloods" | "io";
type Srv = {
  host: string; port: number; join: string; map: string; fam: Fam; ver: string;
  pl: number; max: number; ping: number | null; players: string[]; city: string;
  reachable: boolean; compatible: boolean;
};

const LIST_URL = "https://play.xpilot.org/servers.json";
const PLAY = "https://play.xpilot.org/";
const IO = "https://xpilot.io/";
const COMPAT: [RegExp, string[]][] = [
  [/^4\.5/, ["classic", "ng", "bp"]],
  [/^4\.7.*ng$/i, ["ng", "classic", "bp"]],
  [/^5\..*tng$/i, ["ng", "classic", "bp"]],
];
const PAGE_PATH: Record<string, string> = {
  gameplay: "/gameplay/", development: "/development/", community: "/community/", about: "/about/"
};
const PATH_PAGE: Record<string, string> = {
  "/gameplay": "gameplay", "/development": "development", "/community": "community", "/about": "about"
};
const ANCHOR_PAGE: Record<string, string> = {
  "pg-gameplay": "gameplay", "xp-rules": "gameplay", "xp-families": "gameplay", "xp-clients": "gameplay",
  "xp-guides": "gameplay", "xp-ongoing": "gameplay", "xp-maps": "gameplay", "xp-ranking": "gameplay",
  "xp-recordings": "gameplay", "xp-bm": "gameplay", "classic": "gameplay", "ng": "gameplay",
  "bloodspilot": "gameplay", "xpilot-io": "gameplay", "families": "gameplay",
  "pg-development": "development", "xp-source": "development", "xp-forks": "development",
  "xp-faq": "development", "xp-future": "development", "xp-history": "development",
  "pg-community": "community", "xp-live": "community", "xp-users": "community", "xp-devs": "community",
  "xp-community": "community", "xp-advice": "community", "xp-pages": "community",
  "pg-about": "about", "xp-story": "about", "xp-description": "about", "xp-authors": "about",
  "xp-milestones": "about", "xp-identity": "about", "xp-contact": "about", "xp-updates": "about"
};

function familyOf(v: string): Fam {
  if (/\b(bp|blood)/i.test(v || "")) return "bloods";
  if (/ng$/i.test(v || "") || /tng/i.test(v || "")) return "ng";
  return "classic";
}
function clientsFor(v: string): string[] {
  const hit = COMPAT.find((x) => x[0].test(v || ""));
  return hit ? hit[1] : [familyOf(v) === "bloods" ? "bp" : familyOf(v) === "ng" ? "ng" : "classic"];
}
function cleanServer(s: string): string { return (s || "").replace(/[^A-Za-z0-9.:-]/g, "").slice(0, 80); }

function mount(root: HTMLElement): () => void {
  const q = (sel: string): HTMLElement => root.querySelector(sel) as HTMLElement;
  const qa = (sel: string): HTMLElement[] => Array.from(root.querySelectorAll(sel)) as HTMLElement[];
  const cave = createCave();
  const views: Record<State, HTMLElement> = { home: q(".home"), inner: q(".inner"), lobby: q(".lobby") };
  const monCv = q(".home .stage canvas") as HTMLCanvasElement;
  const stage = q(".home .stage"), xpf = q(".xpf"), xpCv = q(".xpf canvas") as HTMLCanvasElement;
  const tbody = q(".srv tbody"), obar = q(".obar"), oleg = q(".oleg");
  const listnote = q(".listnote");
  const listalt = q(".listalt");
  const nick = q(".nick input") as HTMLInputElement;
  let state: State = "home", busy = false, alive = true, raf = 0, acc = 0, last = performance.now();
  let filter = "all", servers: Srv[] = [], listTimer = 0, pushing = false;
  const timers: number[] = [];
  const later = (ms: number, f: () => void): void => { timers.push(window.setTimeout(f, ms)); };

  views.inner.classList.add("ed");
  views.inner.classList.remove("la");

  function el(tag: string, cls: string, text?: string): HTMLElement {
    const e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e;
  }
  function playHref(s: Srv, client?: string): string {
    if (s.fam === "io") return IO;
    const host = s.join || s.host;
    const target = cleanServer(s.port ? host + ":" + s.port : host);
    const u = new URL(PLAY);
    u.searchParams.set("server", target);
    const cl = client || clientsFor(s.ver)[0] || "classic";
    u.searchParams.set("client", cl);
    const name = nick && nick.value.trim();
    if (name) u.searchParams.set("name", name);
    return u.toString();
  }
  function setNote(text: string, err?: boolean): void {
    if (!listnote) return;
    listnote.hidden = !text;
    listnote.textContent = text;
    listnote.classList.toggle("err", !!err);
  }
  const CLIENT_NAME: Record<string, string> = { classic: "classic 4.5.5", ng: "XPilot NG", bp: "BloodsPilot" };
  const GROUPS: { id: Fam; name: string; ver: string; hash: string }[] = [
    { id: "classic", name: "Classic", ver: "4.5.x", hash: "classic" },
    { id: "ng", name: "NG / TNG", ver: "4.7.x · 5.x", hash: "ng" },
    { id: "bloods", name: "BloodsPilot", ver: "", hash: "bloodspilot" },
    { id: "io", name: "xpilot.io", ver: "separate game", hash: "xpilot-io" }
  ];
  function closeMenus(except?: HTMLElement | null): void {
    for (const m of qa(".srv .menu")) {
      if (m === except) continue;
      m.setAttribute("hidden", "");
      const tog = m.previousElementSibling as HTMLElement | null;
      if (tog) tog.setAttribute("aria-expanded", "false");
    }
  }
  function addHead(name: string, ver: string, cnt: string, hash: string): void {
    const tr = el("tr", "ghead");
    const th = document.createElement("th"); th.colSpan = 5; th.scope = "colgroup";
    const a = document.createElement("a");
    a.href = "/gameplay/#" + hash; a.setAttribute("data-go", "inner"); a.setAttribute("data-anchor", hash);
    const gn = el("span", "gn", name), gv = ver ? el("span", "gv", ver) : null, gc = el("span", "cnt", cnt);
    a.appendChild(gn); if (gv) a.appendChild(gv); a.appendChild(gc);
    th.appendChild(a); tr.appendChild(th); tbody.appendChild(tr);
  }
  function addJoin(c5: HTMLElement, s: Srv): void {
    const cls = clientsFor(s.ver), cl = cls[0] || "classic";
    const a = document.createElement("a");
    a.className = "join"; a.href = playHref(s, cl); a.textContent = "Join"; a.rel = "noopener";
    a.onclick = (e: MouseEvent): void => { e.stopPropagation(); };
    if (cls.length < 2) { c5.appendChild(a); return; }
    const wrap = el("span", "jb");
    const tog = document.createElement("button");
    tog.className = "join tog"; tog.type = "button";
    tog.setAttribute("aria-haspopup", "menu"); tog.setAttribute("aria-expanded", "false");
    tog.setAttribute("aria-label", "Other clients for " + s.map); tog.textContent = "▾";
    const menu = el("div", "menu"); menu.setAttribute("role", "menu"); menu.hidden = true;
    for (const c of cls) {
      const mi = document.createElement("a");
      mi.className = "mi"; mi.href = playHref(s, c); mi.rel = "noopener"; mi.setAttribute("role", "menuitem");
      mi.appendChild(document.createTextNode(CLIENT_NAME[c] || c));
      if (c === cl) { const sm = document.createElement("small"); sm.textContent = "default"; mi.appendChild(document.createTextNode(" ")); mi.appendChild(sm); }
      mi.onclick = (e: MouseEvent): void => { e.stopPropagation(); };
      menu.appendChild(mi);
    }
    tog.onclick = (e: MouseEvent): void => {
      e.preventDefault(); e.stopPropagation();
      const open = menu.hidden; closeMenus(menu); menu.hidden = !open; tog.setAttribute("aria-expanded", String(open));
    };
    wrap.appendChild(a); wrap.appendChild(tog); wrap.appendChild(menu); c5.appendChild(wrap);
  }
  function addServerRow(s: Srv): void {
    const full = s.max > 0 && s.pl >= s.max, empty = s.pl === 0;
    const tr = el("tr", "row" + (empty ? " empty" : "")); tr.tabIndex = 0;
    const c1 = el("td", "c-srv"); c1.appendChild(el("span", "host", s.host + (s.port ? ":" + s.port : ""))); c1.appendChild(el("span", "map", s.map));
    const c3 = el("td", "c-pl"); c3.appendChild(el("span", "dot" + (empty ? " off" : ""))); c3.appendChild(document.createTextNode(s.pl + " / " + (s.max || "–")));
    if (full) c3.appendChild(el("span", "full", "full"));
    const c4 = el("td", "c-ping");
    c4.appendChild(el("span", "ms", s.ping != null ? s.ping + " ms" : "–"));
    if (s.city) c4.appendChild(el("span", "city", s.city));
    const c5 = el("td", "c-join"); addJoin(c5, s);
    [c1, el("td", "c-ver", s.ver), c3, c4, c5].forEach((c: HTMLElement): void => { tr.appendChild(c); });
    tr.onclick = (e: MouseEvent): void => {
      const t = e.target as HTMLElement;
      if (t.closest("a, button, .menu")) return;
      window.location.href = playHref(s);
    };
    tr.onkeydown = (e: KeyboardEvent): void => { if (e.key === "Enter") window.location.href = playHref(s); };
    tbody.appendChild(tr);
  }
  function rows(): void {
    closeMenus();
    while (tbody.firstChild) tbody.removeChild(tbody.firstChild);
    let n = 0;
    for (const g of GROUPS) {
      if (filter !== "all" && filter !== g.id) continue;
      if (g.id === "io") {
        addHead(g.name, g.ver, "", g.hash);
        const tr = el("tr", "row io");
        const c1 = el("td", "c-srv"); c1.appendChild(el("span", "host", "xpilot.io")); c1.appendChild(el("span", "map", "Standalone Rust remake — its own servers, 60 Hz, no power-ups"));
        const c5 = el("td", "c-join");
        const a = document.createElement("a"); a.className = "join"; a.href = IO; a.target = "_blank"; a.rel = "noopener"; a.textContent = "Open";
        c5.appendChild(a);
        [c1, el("td", "c-ver", "xpilot.io"), el("td", "c-pl", ""), el("td", "c-ping", ""), c5].forEach((c: HTMLElement): void => { tr.appendChild(c); });
        tbody.appendChild(tr);
        continue;
      }
      const list = servers.filter((s) => s.fam === g.id);
      n += list.length;
      addHead(g.name, g.ver, list.length + " online", g.hash);
      if (!list.length) {
        const tr = el("tr", "erow");
        const td = document.createElement("td"); td.colSpan = 5;
        td.textContent = g.id === "bloods" ? "No BloodsPilot servers online." : "None answering right now.";
        tr.appendChild(td); tbody.appendChild(tr);
      } else {
        for (const s of list) addServerRow(s);
      }
    }
    const meta = q(".obar .og-lobby .meta");
    if (meta) meta.textContent = "meta.xpilot.org · " + servers.length + " server" + (servers.length === 1 ? "" : "s");
    if (!servers.length && filter !== "io") {
      /* note already set by loader */
    } else if (n === 0 && filter !== "all" && filter !== "io") {
      setNote("No " + filter + " servers answering right now.");
    } else if (servers.length) setNote("");
  }
  function setFilter(f: string): void {
    filter = f || "all";
    for (const b of qa(".tabs button")) b.classList.toggle("on", (b.dataset.f || "all") === filter);
    rows();
  }
  async function loadServers(): Promise<void> {
    window.clearTimeout(listTimer);
    listTimer = window.setTimeout((): void => { void loadServers(); }, 30000);
    try {
      const r = await fetch(LIST_URL, { cache: "no-cache" });
      if (!r.ok) throw new Error(String(r.status));
      const data = await r.json() as { servers?: Array<Record<string, unknown>> };
      const all = data.servers || [];
      const live = all.filter((s) => s.reachable !== false);
      servers = live.map((s) => {
        const ver = String(s.version || "");
        const bases = Number(s.bases || 0);
        const users = Number(s.users || 0);
        return {
          host: String(s.host || ""),
          port: Number(s.port || 0),
          join: String(s.join || s.host || ""),
          map: String(s.map || ""),
          fam: familyOf(ver),
          ver,
          pl: users,
          max: bases,
          ping: typeof s.rtt === "number" ? s.rtt : null,
          city: String(s.city || ""),
          players: Array.isArray(s.players) ? (s.players as string[]) : [],
          reachable: s.reachable !== false,
          compatible: s.compatible !== false
        };
      });
      if (listalt) listalt.hidden = true;
      if (!servers.length) setNote("No reachable servers right now. Try again in a minute.");
      else setNote("");
      rows();
    } catch {
      setNote("The server list is unavailable right now.", true);
      if (listalt) listalt.hidden = false;
      rows();
    }
  }
  for (const t of qa(".tabs button")) t.onclick = (): void => setFilter(t.dataset.f || "all");
  void loadServers();

  /* ---- geometry ---- */
  type Box = { l: number; t: number; w: number; h: number };
  function rel(el: HTMLElement): Box {
    const r = el.getBoundingClientRect(), b = root.getBoundingClientRect();
    return { l: r.left - b.left, t: r.top - b.top, w: r.width, h: r.height };
  }
  function place(r: Box): void {
    xpf.style.left = r.l + "px"; xpf.style.top = r.t + "px"; xpf.style.width = r.w + "px"; xpf.style.height = r.h + "px";
  }
  let edge = false;
  const W = (): number => root.clientWidth, H = (): number => root.clientHeight;
  const bigBox = (): Box => (edge ? { l: 0, t: 0, w: W(), h: H() } : { l: 16, t: 48, w: W() - 32, h: H() - 60 });
  const bezel = (): Box => rel(q(".home .bezel"));
  const shown = (): boolean => xpf.style.display === "block";
  function snap(r: Box): void { xpf.style.transition = "none"; place(r); void xpf.offsetWidth; xpf.style.transition = ""; }

  let page = "gameplay";
  function showPage(p: string): void {
    page = p;
    for (const a of qa(".art .page")) a.classList.toggle("on", a.dataset.page === p);
    for (const r of qa(".srow")) r.classList.toggle("on", r.dataset.page === p);
  }
  function scrollInner(anchor?: string): void {
    for (const l of qa(".srow .ss")) l.classList.toggle("cur", !!anchor && (l.getAttribute("href") || "").indexOf("#" + anchor) !== -1);
    const v = q(".art"), t = root.querySelector("#" + CSS.escape(anchor || "pg-" + page)) as HTMLElement | null;
    if (!t) return;
    const pg = t.closest(".page") as HTMLElement | null, changed = !!pg && pg.dataset.page !== page;
    if (pg) showPage(pg.dataset.page || "gameplay");
    if (t === pg || !anchor) { v.scrollTop = 0; return; }
    if (changed) v.scrollTop = 0;
    later(changed ? 40 : 10, (): void => {
      const top = t.getBoundingClientRect().top - v.getBoundingClientRect().top + v.scrollTop - 20;
      v.scrollTo({ top: Math.max(0, top), behavior: changed ? "auto" : "smooth" });
    });
  }

  function setOn(s: State): void {
    state = s;
    views.home.classList.toggle("on", s !== "inner");
    views.inner.classList.toggle("on", s === "inner");
    views.lobby.classList.toggle("on", s === "lobby");
    const game = root.querySelector(".game") as HTMLElement | null;
    if (game) game.classList.remove("on");
    root.dataset.state = s;
    chrome(s);
  }
  function chrome(s: State): void {
    const on = s === "lobby";
    obar.dataset.s = s; oleg.dataset.s = s;
    obar.classList.toggle("show", on); oleg.classList.remove("show");
  }
  function setEdge(on: boolean): void {
    const fs = q("[data-fs]");
    edge = on; xpf.classList.toggle("edge", on); obar.classList.toggle("edge", on); oleg.classList.toggle("edge", on);
    if (fs) { fs.classList.toggle("on", on); const t = q(".fs-t"); if (t) t.textContent = on ? "Exit full screen" : "Full screen"; }
    if (shown()) place(bigBox());
  }
  function expand(): void {
    busy = true;
    views.home.classList.add("out");
    xpf.classList.remove("fade", "big"); snap(bezel()); xpf.style.display = "block";
    requestAnimationFrame((): void => { xpf.classList.add("big"); place(bigBox()); });
    later(220, (): void => { setOn("lobby"); });
    later(520, (): void => { busy = false; });
  }
  function contract(): void {
    busy = true;
    if (edge) setEdge(false);
    views.lobby.classList.remove("on"); chrome("home");
    xpf.classList.remove("big");
    place(bezel());
    later(500, (): void => { xpf.style.display = "none"; views.home.classList.remove("out"); setOn("home"); busy = false; });
    state = "home"; root.dataset.state = "home";
  }
  function urlFor(to: State, anchor?: string): string {
    if (to === "home") return "/";
    if (to === "lobby") return "/play/";
    const p = (anchor && ANCHOR_PAGE[anchor]) || page;
    const path = PAGE_PATH[p] || "/gameplay/";
    if (anchor && !anchor.startsWith("pg-")) return path + "#" + anchor;
    return path;
  }
  function syncUrl(to: State, anchor?: string): void {
    if (pushing) return;
    const next = urlFor(to, anchor);
    const now = location.pathname.replace(/\/+$/, "") || "/";
    const cur = (now === "/" ? "/" : now + "/") + location.hash;
    const norm = next;
    if (cur === norm || cur === next.replace(/\/#/, "#")) return;
    history.pushState({ state: to, anchor: anchor || "" }, "", next);
  }
  function go(to: State, anchor?: string, push = true): void {
    if (busy) return;
    if (to === state) { if (to === "inner") scrollInner(anchor); if (push) syncUrl(to, anchor); return; }
    const inMon = (s: State): boolean => s === "lobby";
    if (state === "home" && inMon(to)) expand();
    else if (inMon(state) && to === "home") contract();
    else if (inMon(state) && to === "inner") {
      xpf.classList.add("fade"); setOn("inner");
      later(320, (): void => { xpf.style.display = "none"; xpf.classList.remove("fade"); });
    } else if (state === "inner" && inMon(to)) {
      views.home.classList.add("out"); xpf.classList.add("big", "fade"); snap(bigBox()); xpf.style.display = "block";
      void xpf.offsetWidth; xpf.classList.remove("fade"); setOn(to);
    } else if (state === "home" && to === "inner") toInner();
    else if (state === "inner" && to === "home") fromInner();
    else { views.home.classList.remove("out"); setOn(to); }
    if (to === "inner") scrollInner(anchor);
    if (push) syncUrl(to, anchor);
  }
  const EASE = "transform .5s cubic-bezier(.2,.8,.2,1)";
  function navShift(): string {
    const sn = q(".snav"), keep = sn.style.transform; sn.style.transform = "";
    const h = rel(q(".home .menu")), r = rel(sn); sn.style.transform = keep;
    return "translate(" + Math.round(h.l - r.l) + "px," + Math.round(h.t - r.t) + "px)";
  }
  function monDir(): void { views.home.style.setProperty("--mx", "40px"); }
  function toInner(): void {
    busy = true; monDir();
    const sn = q(".snav");
    views.home.classList.add("toinner");
    setOn("inner");
    sn.style.transition = "none"; sn.style.transform = navShift(); void sn.offsetWidth;
    sn.style.transition = EASE;
    requestAnimationFrame((): void => { sn.style.transform = ""; });
    later(520, (): void => { views.home.classList.remove("toinner"); sn.style.transition = ""; busy = false; });
  }
  function fromInner(): void {
    busy = true; monDir();
    const sn = q(".snav");
    sn.style.transition = EASE; sn.style.transform = navShift();
    views.home.classList.add("toinner"); views.home.classList.remove("out");
    setOn("home");
    requestAnimationFrame((): void => { requestAnimationFrame((): void => { views.home.classList.remove("toinner"); }); });
    later(520, (): void => { sn.style.transition = "none"; sn.style.transform = ""; busy = false; });
  }

  function parsePath(): { state: State; page?: string; anchor?: string; filter?: string } {
    const path = location.pathname.replace(/\/+$/, "") || "/";
    const hash = location.hash.replace(/^#/, "");
    const params = new URLSearchParams(location.search);
    if (path === "/play") return { state: "lobby", filter: params.get("f") || undefined };
    if (PATH_PAGE[path]) return { state: "inner", page: PATH_PAGE[path], anchor: hash || undefined };
    return { state: "home" };
  }
  function bootFromPath(): void {
    const u = parsePath();
    if (u.filter) setFilter(u.filter);
    if (u.state === "lobby") {
      views.home.classList.add("out");
      xpf.classList.add("big"); snap(bigBox()); xpf.style.display = "block";
      setOn("lobby");
    } else if (u.state === "inner") {
      if (u.page) showPage(u.page);
      setOn("inner");
      scrollInner(u.anchor);
    } else {
      setOn("home");
    }
  }

  function goFromLink(a: HTMLElement): void {
    const goTo = a.dataset.go;
    if (goTo === "lobby") setFilter(a.dataset.filter || filter || "all");
    if (goTo === "inner") go("inner", a.dataset.anchor);
    else if (goTo === "lobby") go("lobby");
    else if (goTo === "home") go("home");
    else if (goTo === "game") go("inner", "xp-rules");
  }

  root.addEventListener("click", (e: MouseEvent): void => {
    if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
    const t = e.target as HTMLElement;
    if (!t.closest(".jb")) closeMenus();
    const goEl = t.closest("[data-go]") as HTMLElement | null;
    if (goEl && root.contains(goEl)) { e.preventDefault(); goFromLink(goEl); return; }
    const a = t.closest("a") as HTMLAnchorElement | null;
    if (!a) return;
    const href = a.getAttribute("href");
    if (!href || href.startsWith("http") || href.startsWith("mailto:") || href.startsWith("irc:")) return;
    try {
      const u = new URL(href, location.origin);
      if (u.origin !== location.origin) return;
      const path = u.pathname.replace(/\/+$/, "") || "/";
      if (path === "/" || path === "/play" || PATH_PAGE[path]) {
        e.preventDefault();
        if (path === "/") go("home");
        else if (path === "/play") { if (u.searchParams.get("f")) setFilter(u.searchParams.get("f") || "all"); go("lobby"); }
        else { showPage(PATH_PAGE[path]); go("inner", u.hash.replace(/^#/, "") || undefined); }
      }
    } catch { /* leave the browser to handle it */ }
  });
  if (stage) {
    stage.addEventListener("keydown", (e: KeyboardEvent): void => {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go("lobby"); }
    });
  }

  const onResize = (): void => { if (shown()) snap(bigBox()); };
  window.addEventListener("resize", onResize);
  window.addEventListener("popstate", (): void => { pushing = true; bootFromPath(); pushing = false; });
  const onKey = (e: KeyboardEvent): void => {
    if (e.key === "Escape") {
      if (edge) setEdge(false);
      else if (state === "lobby") go("home");
      else if (state !== "home") go("home");
    }
  };
  window.addEventListener("keydown", onKey);

  const fs = root.querySelector("[data-fs]") as HTMLElement | null;
  if (fs) fs.onclick = (): void => { setEdge(!edge); };

  function frame(now: number): void {
    if (!alive) return;
    acc += Math.min(100, now - last); last = now;
    const vis = state !== "inner" || shown();
    while (acc >= 16.67) { if (vis) cave.step(); acc -= 16.67; }
    if (shown()) cave.draw(xpCv); else if (state === "home") cave.draw(monCv);
    raf = requestAnimationFrame(frame);
  }
  showPage("gameplay");
  bootFromPath();
  raf = requestAnimationFrame(frame);
  return (): void => {
    alive = false; cancelAnimationFrame(raf); timers.forEach((t: number): void => window.clearTimeout(t));
    window.clearTimeout(listTimer);
    window.removeEventListener("keydown", onKey);
    window.removeEventListener("resize", onResize);
  };
}
