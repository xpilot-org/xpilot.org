/* xpilot.org: home and inner pages; Play opens https://play.xpilot.org/. */
type State = "home" | "inner";

const PLAY = "https://play.xpilot.org/";
const PAGE_PATH: Record<string, string> = {
  gameplay: "/gameplay/", development: "/development/", community: "/community/", about: "/about/", modern: "/modern/"
};
const PATH_PAGE: Record<string, string> = {
  "/gameplay": "gameplay", "/development": "development", "/community": "community", "/about": "about", "/modern": "modern"
};
const ANCHOR_PAGE: Record<string, string> = {
  "pg-gameplay": "gameplay", "xp-rules": "gameplay", "xp-families": "gameplay", "xp-clients": "gameplay",
  "xp-guides": "gameplay", "xp-ongoing": "gameplay", "xp-maps": "gameplay", "xp-ranking": "gameplay",
  "xp-recordings": "gameplay", "xp-bm": "gameplay", "classic": "gameplay", "ng": "gameplay",
  "bloodspilot": "gameplay", "xpilot-io": "gameplay", "families": "gameplay",
  "pg-development": "development", "xp-source": "development", "xp-protocols": "development", "xp-forks": "development",
  "xp-faq": "development", "xp-future": "development", "xp-history": "development",
  "pg-community": "community", "xp-live": "community", "xp-users": "community", "xp-devs": "community",
  "xp-community": "community", "xp-advice": "community", "xp-pages": "community",
  "pg-about": "about", "xp-story": "about", "xp-description": "about", "xp-authors": "about",
  "xp-milestones": "about", "xp-identity": "about", "xp-contact": "about", "xp-updates": "about",
  "pg-modern": "modern", "xp-web": "modern", "xp-transport": "modern", "xp-https-meta": "modern",
  "xp-unkernel": "modern", "xp-vision": "modern", "xp-maintainers": "modern", "xp-repos": "modern", "xp-infinity": "development"
};

function mount(root: HTMLElement): () => void {
  const q = (sel: string): HTMLElement => root.querySelector(sel) as HTMLElement;
  const qa = (sel: string): HTMLElement[] => Array.from(root.querySelectorAll(sel)) as HTMLElement[];
  const cave = createCave();
  const views: Record<State, HTMLElement> = { home: q(".home"), inner: q(".inner") };
  const monCv = q(".home .stage canvas") as HTMLCanvasElement;
  const stage = q(".home .stage"), xpf = q(".xpf"), xpCv = q(".xpf canvas") as HTMLCanvasElement;
  const obar = q(".obar"), oleg = q(".oleg");
  let state: State = "home", busy = false, alive = true, raf = 0, acc = 0, last = performance.now();
  let pushing = false;
  const timers: number[] = [];
  const later = (ms: number, f: () => void): void => { timers.push(window.setTimeout(f, ms)); };

  views.inner.classList.add("ed");
  views.inner.classList.remove("la");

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
    const game = root.querySelector(".game") as HTMLElement | null;
    if (game) game.classList.remove("on");
    root.dataset.state = s;
    chrome(s);
  }
  function chrome(s: State): void {
    if (obar) obar.dataset.s = s;
    if (oleg) oleg.dataset.s = s;
    if (obar) obar.classList.remove("show");
    if (oleg) oleg.classList.remove("show");
  }
  function setEdge(on: boolean): void {
    const fs = q("[data-fs]");
    edge = on; xpf.classList.toggle("edge", on); obar.classList.toggle("edge", on); oleg.classList.toggle("edge", on);
    if (fs) { fs.classList.toggle("on", on); const t = q(".fs-t"); if (t) t.textContent = on ? "Exit full screen" : "Full screen"; }
    if (shown()) place(bigBox());
  }
  function urlFor(to: State, anchor?: string): string {
    if (to === "home") return "/";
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
    if (state === "home" && to === "inner") toInner();
    else if (state === "inner" && to === "home") fromInner();
    else { views.home.classList.remove("out"); setOn(to); }
    if (to === "inner") scrollInner(anchor);
    if (push) syncUrl(to, anchor);
  }
  const EASE = "transform .5s cubic-bezier(.2,.8,.2,1)";
  const canVT = typeof (document as unknown as { startViewTransition?: unknown }).startViewTransition === "function";
  function withViewTransition(update: () => void): void {
    if (canVT) (document as unknown as { startViewTransition: (cb: () => void) => void }).startViewTransition(update);
    else update();
  }
  function navShift(): string {
    const sn = q(".snav"), keep = sn.style.transform; sn.style.transform = "";
    const h = rel(q(".home .menu")), r = rel(sn); sn.style.transform = keep;
    return "translate(" + Math.round(h.l - r.l) + "px," + Math.round(h.t - r.t) + "px)";
  }
  function playBtn(): HTMLElement | null {
    return root.querySelector(".side2 > a.cta.big") as HTMLElement | null;
  }
  function playShift(): string {
    const btn = playBtn(), homeBtn = q(".home .acts .cta.play2");
    if (!btn || !homeBtn) return "";
    const keep = btn.style.transform; btn.style.transform = "";
    const h = rel(homeBtn), r = rel(btn); btn.style.transform = keep;
    if (r.w < 1 || h.w < 1) return "";
    return "translate(" + Math.round(h.l - r.l) + "px," + Math.round(h.t - r.t) + "px) scale(" + (h.w / r.w) + "," + (h.h / r.h) + ")";
  }
  function monDir(): void { views.home.style.setProperty("--mx", "40px"); }
  function toInner(): void {
    busy = true; monDir();
    const sn = q(".snav"), btn = playBtn();
    const go = (): void => {
      views.home.classList.add("toinner");
      setOn("inner");
      sn.style.transition = "none"; sn.style.transform = navShift(); void sn.offsetWidth;
      sn.style.transition = EASE;
      if (!canVT && btn) {
        btn.style.transformOrigin = "0 0";
        btn.style.transition = "none"; btn.style.transform = playShift(); void btn.offsetWidth;
        btn.style.transition = EASE;
      }
      requestAnimationFrame((): void => {
        sn.style.transform = "";
        if (!canVT && btn) btn.style.transform = "";
      });
    };
    withViewTransition(go);
    later(520, (): void => {
      views.home.classList.remove("toinner"); sn.style.transition = "";
      if (btn) { btn.style.transition = ""; btn.style.transform = ""; }
      busy = false;
    });
  }
  function fromInner(): void {
    busy = true; monDir();
    const sn = q(".snav"), btn = playBtn();
    const go = (): void => {
      sn.style.transition = EASE; sn.style.transform = navShift();
      if (!canVT && btn) { btn.style.transformOrigin = "0 0"; btn.style.transition = EASE; btn.style.transform = playShift(); }
      views.home.classList.add("toinner"); views.home.classList.remove("out");
      setOn("home");
      requestAnimationFrame((): void => { requestAnimationFrame((): void => { views.home.classList.remove("toinner"); }); });
    };
    withViewTransition(go);
    later(520, (): void => {
      sn.style.transition = "none"; sn.style.transform = "";
      if (btn) { btn.style.transition = ""; btn.style.transform = ""; }
      busy = false;
    });
  }

  function parsePath(): { state: State; page?: string; anchor?: string } {
    const path = location.pathname.replace(/\/+$/, "") || "/";
    const hash = location.hash.replace(/^#/, "");
    if (path === "/play") {
      location.replace(PLAY + location.search + location.hash);
      return { state: "home" };
    }
    if (PATH_PAGE[path]) return { state: "inner", page: PATH_PAGE[path], anchor: hash || undefined };
    return { state: "home" };
  }
  function bootFromPath(): void {
    const u = parsePath();
    if (u.state === "inner") {
      if (u.page) showPage(u.page);
      setOn("inner");
      scrollInner(u.anchor);
    } else {
      setOn("home");
    }
  }

  function goFromLink(a: HTMLElement): void {
    const goTo = a.dataset.go;
    if (goTo === "inner") go("inner", a.dataset.anchor);
    else if (goTo === "home") go("home");
    else if (goTo === "game") go("inner", "xp-rules");
    else if (goTo === "lobby") location.href = PLAY;
  }

  root.addEventListener("click", (e: MouseEvent): void => {
    if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
    const t = e.target as HTMLElement;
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
      if (path === "/" || PATH_PAGE[path]) {
        e.preventDefault();
        if (path === "/") go("home");
        else { showPage(PATH_PAGE[path]); go("inner", u.hash.replace(/^#/, "") || undefined); }
      }
    } catch { /* leave the browser to handle it */ }
  });
  if (stage) {
    stage.addEventListener("keydown", (e: KeyboardEvent): void => {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); location.href = PLAY; }
    });
  }

  const onResize = (): void => { if (shown()) snap(bigBox()); };
  window.addEventListener("resize", onResize);
  window.addEventListener("popstate", (): void => { pushing = true; bootFromPath(); pushing = false; });
  const onKey = (e: KeyboardEvent): void => {
    if (e.key === "Escape") {
      if (edge) setEdge(false);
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
    window.removeEventListener("keydown", onKey);
    window.removeEventListener("resize", onResize);
  };
}
