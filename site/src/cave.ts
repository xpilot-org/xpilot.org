type Pt = { x: number; y: number };
type Part = { x: number; y: number; vx: number; vy: number; life: number; max: number; c: number; len: number; ang: number; spin: number };
type Shot = { x: number; y: number; vx: number; vy: number; life: number; foe: boolean; o: number };
type CaveSim = { step: () => void; draw: (cv: HTMLCanvasElement) => void; peek: () => number[] };

const PI = Math.PI;
const rnd = (a: number, b: number): number => a + Math.random() * (b - a);
const wrapA = (a: number): number => { let r = a; while (r > PI) r -= 2 * PI; while (r < -PI) r += 2 * PI; return r; };
const PCOL = ["", "255,75,62", "255,178,30", "235,240,248", "76,125,255"];

function burst(parts: Part[], x: number, y: number, n: number, vx: number, vy: number, shards: number): void {
  for (let i = 0; i < n; i++) {
    const a = Math.random() * 2 * PI, sp = rnd(0.5, 4.2), sh = i < shards;
    parts.push({ x, y, vx: Math.cos(a) * sp + vx * 0.4, vy: Math.sin(a) * sp + vy * 0.4, life: rnd(30, 70), max: 70, c: sh ? (Math.random() < 0.5 ? 3 : 4) : Math.random() < 0.5 ? 1 : 2, len: sh ? rnd(4, 10) : 0, ang: Math.random() * 6.28, spin: rnd(-0.3, 0.3) });
  }
}
function drawParts(g: CanvasRenderingContext2D, parts: Part[]): void {
  for (const p of parts) {
    const t = Math.min(1, (p.life / p.max) * 1.5);
    if (p.len > 0) {
      g.strokeStyle = "rgba(" + PCOL[p.c] + "," + t + ")"; g.lineWidth = 1.2; g.beginPath();
      const dx = Math.cos(p.ang) * p.len / 2, dy = Math.sin(p.ang) * p.len / 2;
      g.moveTo(p.x - dx, p.y - dy); g.lineTo(p.x + dx, p.y + dy); g.stroke();
    } else { g.fillStyle = "rgba(" + PCOL[p.c] + "," + t + ")"; g.fillRect(p.x - 1, p.y - 1, 2, 2); }
  }
}
function stepParts(parts: Part[], G: number, solid: (x: number, y: number) => boolean): Part[] {
  return parts.filter((p: Part) => { p.x += p.vx; p.y += p.vy; p.vy += G * 0.5; p.vx *= 0.98; p.vy *= 0.98; p.ang += p.spin; p.life--; return p.life > 0 && !solid(p.x, p.y); });
}
function drawShip(g: CanvasRenderingContext2D, x: number, y: number, a: number, col: string): void {
  g.save(); g.translate(x, y); g.rotate(a); g.strokeStyle = col; g.lineWidth = 1.5; g.lineJoin = "round";
  g.beginPath(); g.moveTo(14, 0); g.lineTo(-8, 8); g.lineTo(-4, 0); g.lineTo(-8, -8); g.closePath(); g.stroke(); g.restore();
}
function thrustSparks(parts: Part[], x: number, y: number, a: number, vx: number, vy: number): void {
  for (let k = 0; k < 3; k++) {
    const ba = a + PI + rnd(-0.35, 0.35), sp = rnd(1.5, 3.6);
    parts.push({ x: x - Math.cos(a) * 8, y: y - Math.sin(a) * 8, vx: vx + Math.cos(ba) * sp, vy: vy + Math.sin(ba) * sp, life: rnd(10, 22), max: 22, c: k ? 1 : 2, len: 0, ang: 0, spin: 0 });
  }
}
function fit(cv: HTMLCanvasElement): CanvasRenderingContext2D | null {
  // snap the canvas to whole CSS pixels so the backing store maps 1:1 and grid lines stay crisp
  const host = cv.parentElement, box = host ? host.getBoundingClientRect() : cv.getBoundingClientRect();
  const dpr = Math.min(2, window.devicePixelRatio || 1), W = Math.floor(box.width), H = Math.floor(box.height);
  if (!W || !H) return null;
  if (cv.style.width !== W + "px") cv.style.width = W + "px";
  if (cv.style.height !== H + "px") cv.style.height = H + "px";
  if (cv.width !== Math.round(W * dpr) || cv.height !== Math.round(H * dpr)) { cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); }
  const g = cv.getContext("2d");
  if (g) g.setTransform(dpr, 0, 0, dpr, 0, 0);
  return g;
}

/* ---------- endless cave flight: inertial XPilot dogfight ---------- */
function createCave(): CaveSim {
  const T = 32, ROWS = 15, WH = ROWS * T, G = 0.03;
  let b0 = 0, trend = 0, lastFeat = 0, tick = 0, open = 0, nextId = 1, kills = 0, fired = 0, breather = 200;
  let top: number[] = [2, 2, 2, 2, 2, 2, 2, 2, 2, 2];
  let bot: number[] = [12, 12, 12, 12, 12, 12, 12, 12, 12, 12];
  const blocks = new Set<number>();
  type Can = { x: number; y: number; up: boolean; cd: number; dead: boolean };
  type Fuel = { x: number; y: number };
  type Ship = { id: number; me: boolean; role: number; x: number; y: number; vx: number; vy: number; a: number; thr: boolean; boost: boolean;
    cd: number; burst: number; hp: number; flash: number; dead: number; dir: number; cruise: number; lane: number; laneT: number;
    tgt: Ship | null; tgtT: number; dodge: number; dodgeA: number; flipT: number; burnT: number; burnA: number; coastT: number; mode: number };
  let cans: Can[] = [], fuels: Fuel[] = [], ships: Ship[] = [], shots: Shot[] = [], parts: Part[] = [];
  let vw = 900, cam = 0, maxCam = 0;
  const mk = (me: boolean, role: number, x: number, y: number, dir: number, cruise: number): Ship => ({ id: nextId++, me, role, x, y, vx: dir * cruise, vy: 0, a: dir > 0 ? 0 : PI, thr: false, boost: false,
    cd: rnd(20, 60), burst: 0, hp: me ? 5 : 3, flash: 0, dead: 0, dir, cruise, lane: y, laneT: 0, tgt: null, tgtT: 0, dodge: 0, dodgeA: 0, flipT: 0, burnT: 0, burnA: 0, coastT: rnd(0, 30), mode: 0 });
  const me = mk(true, -1, 4 * T, 7 * T, 1, 4.2);
  ships.push(me);
  const gen = (): void => {
    const j = b0 + top.length, lt = top[top.length - 1], lb = bot[bot.length - 1];
    if (Math.random() < 0.09) trend = [-1, 0, 1][Math.floor(Math.random() * 3)];
    if (open <= 0 && Math.random() < 0.035) open = 8 + Math.floor(Math.random() * 8);
    let t = lt, b = lb;
    if (open > 0) { open--; if (t > 2) t--; if (b < 12) b++; if (Math.random() < 0.3) t += Math.random() < 0.5 ? -1 : 1; }
    else {
      if (Math.random() < 0.55) { t += trend; b += trend; }
      if (Math.random() < 0.25) t += Math.random() < 0.5 ? -1 : 1;
      if (Math.random() < 0.25) b += Math.random() < 0.5 ? -1 : 1;
    }
    t = Math.max(1, Math.min(6, t)); b = Math.max(8, Math.min(13, b));
    if (b - t < 6) { t = lt; b = lb; if (b - t < 6) b = t + 6; }
    if (t <= 1 || t >= 6) trend = t <= 1 ? 1 : -1;
    top.push(t); bot.push(b);
    const k = j - 1, kt = top[top.length - 2], kb = bot[bot.length - 2];
    if (k > 16 && k - lastFeat > 4) {
      const r = Math.random(), gap = Math.min(b, kb) - Math.max(t, kt);
      if (gap >= 9 && r < 0.4) {
        const row = Math.max(t, kt) + 3 + Math.floor(Math.random() * (gap - 5)), tall = Math.random() < 0.5;
        blocks.add(k * ROWS + row); blocks.add((k - 1) * ROWS + row);
        if (tall) { blocks.add(k * ROWS + row + 1); blocks.add((k - 1) * ROWS + row + 1); }
        lastFeat = k;
      } else if (r < 0.5 && kb === b) { cans.push({ x: k * T + T / 2, y: b * T, up: true, cd: rnd(40, 120), dead: false }); lastFeat = k; }
      else if (r < 0.58 && kt === t) { cans.push({ x: k * T + T / 2, y: t * T, up: false, cd: rnd(40, 120), dead: false }); lastFeat = k; }
      else if (r < 0.64 && kb === b) { fuels.push({ x: k * T + T / 2, y: b * T }); lastFeat = k; }
    }
  };
  const at = (arr: number[], x: number): number => {
    const f = x / T - b0, i = Math.max(0, Math.min(arr.length - 2, Math.floor(f))), u = Math.max(0, Math.min(1, f - i));
    return (arr[i] + (arr[i + 1] - arr[i]) * u) * T;
  };
  const ceilY = (x: number): number => at(top, x);
  const floorY = (x: number): number => at(bot, x);
  const inWall = (x: number, y: number): boolean => y < ceilY(x) || y > floorY(x) || blocks.has(Math.floor(x / T) * ROWS + Math.floor(y / T));
  const free = (x: number, y: number, a: number, max: number): number => {
    const c = Math.cos(a), n = Math.sin(a);
    for (let d = 8; d < max; d += 8) if (inWall(x + c * d, y + n * d)) return d;
    return max;
  };
  const clear = (x0: number, y0: number, x1: number, y1: number): boolean => {
    const n = Math.max(4, Math.ceil(Math.hypot(x1 - x0, y1 - y0) / 12));
    for (let k = 1; k < n; k++) { const u = k / n; if (inWall(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u)) return false; }
    return true;
  };
  const midY = (x: number): number => (ceilY(x) + floorY(x)) / 2;
  const roofGap = (p: { x: number; y: number; vx: number; vy: number; dir: number }, k: number): number => {
    const hx = p.x + p.vx * k, hy = p.y + Math.min(0, p.vy) * k;
    return Math.min(p.y - Math.max(ceilY(p.x - 8), ceilY(p.x + 8)), hy - ceilY(hx), free(p.x, p.y, -PI / 2, 80), p.vy < -0.3 ? free(p.x, p.y, -PI / 2 + p.dir * 0.6, 80) : 80);
  };
  const fire = (p: Ship): void => {
    const c = Math.cos(p.a), n = Math.sin(p.a);
    shots.push({ x: p.x + c * 15, y: p.y + n * 15, vx: p.vx + c * 9, vy: p.vy + n * 9, life: 55, foe: false, o: p.id });
    fired++;
  };
  const kill = (p: Ship): void => {
    burst(parts, p.x, p.y, 34, p.vx, p.vy, 12);
    p.dead = p.me ? 70 : -1; p.hp = 0; if (!p.me) { kills++; breather = rnd(260, 460); }
  };
  const damage = (p: Ship, bx: number, by: number, vx: number, vy: number): void => {
    p.flash = 12; p.hp--; burst(parts, bx, by, 5, vx * 0.3, vy * 0.3, 1);
    if (p.hp <= 0) kill(p);
  };
  const spawnFoe = (): void => {
    const role = Math.random() < 0.6 ? 0 : 1;
    const x = cam + vw + 60 + rnd(0, 120);
    const c = ceilY(x), f = floorY(x);
    for (let k = 0; k < 6; k++) {
      const y = c + (f - c) * rnd(0.2, 0.8);
      if (!inWall(x, y) && free(x, y, 0, 30) >= 30 && free(x, y, PI, 30) >= 30) {
        ships.push(role === 0 ? mk(false, 0, x, y, -1, rnd(2.8, 3.6)) : mk(false, 1, x, y, 1, rnd(1.4, 2.0)));
        return;
      }
    }
  };
  const fly = (p: Ship): void => {
    const sp = Math.hypot(p.vx, p.vy), va = Math.atan2(p.vy, p.vx);
    p.cd--; if (p.flash > 0) p.flash--; if (p.dodge > 0) p.dodge--;
    // incoming fire: snap sideways out of the line of the shot
    if (p.dodge <= 0) for (const b of shots) {
      if (b.o === p.id) continue;
      const dx = p.x - b.x, dy = p.y - b.y, rvx = b.vx - p.vx, rvy = b.vy - p.vy, rv2 = rvx * rvx + rvy * rvy;
      if (dx * dx + dy * dy > 110 * 110 || rv2 < 1) continue;
      const tt = (dx * rvx + dy * rvy) / rv2;
      if (tt <= 0 || tt > 16) continue;
      const cx = dx - rvx * tt, cy = dy - rvy * tt;
      if (cx * cx + cy * cy < 18 * 18 && Math.random() < (p.me ? 0.45 : 0.35)) {
        const base = Math.atan2(rvy, rvx), a1 = base + PI / 2, a2 = base - PI / 2;
        p.dodgeA = free(p.x, p.y, a1, 90) >= free(p.x, p.y, a2, 90) ? a1 : a2; p.dodge = 16;
        break;
      }
    }
    // pick a target
    p.tgtT--;
    if (!p.tgt || p.tgt.hp <= 0 || p.tgt.dead !== 0 || p.tgtT <= 0) {
      p.tgt = null; p.tgtT = rnd(60, 140);
      let bd = 1e9;
      for (const o of ships) {
        if (o === p || o.dead !== 0) continue;
        if (!p.me && !o.me && Math.random() < 0.7) continue; // foes mostly hunt you, sometimes duel each other
        const d = Math.hypot(o.x - p.x, o.y - p.y) * (o.me ? 0.8 : 1);
        if (d < bd) { bd = d; p.tgt = o; }
      }
    }
    // roles evolve: interceptors that overshoot turn round and give chase
    if (p.role === 0 && p.dir < 0 && p.x < me.x - 160) { p.dir = 1; p.cruise = rnd(4.4, 5); p.role = 2; }
    if (p.role === 1 && me.x > p.x + 60) { p.dir = 1; p.cruise = rnd(4, 4.6); }
    // weave between altitudes
    p.laneT--;
    if (p.laneT <= 0) {
      const lx = p.x + p.dir * 180, c = ceilY(lx), f = floorY(lx);
      // mostly mid-cave, sometimes a bold swoop low over the floor or up under the ceiling
      const r = Math.random();
      p.lane = c + (f - c) * (r < 0.15 ? rnd(0.2, 0.26) : r < 0.36 ? rnd(0.8, 0.88) : rnd(0.32, 0.7));
      p.laneT = rnd(90, 220);
      // now and then dive to skim a fuel cell ahead
      if (p.me && Math.random() < 0.35) for (const fu of fuels) if (fu.x > p.x + 120 && fu.x < p.x + 420) { p.lane = fu.y - rnd(34, 52); p.laneT = (fu.x - p.x) / 3.5 + 30; break; }
    }
    let vdx = p.dir * p.cruise, vdy = Math.max(-3, Math.min(3, (p.lane - p.y) * 0.05));
    let boost = p.role === 2 && p.tgt !== null && Math.abs(p.tgt.x - p.x) > 300;
    // look ahead along the flight path and steer round walls and pillars
    const look = 40 + sp * 20;
    let danger = sp > 0.5 && free(p.x, p.y, va, look) < look;
    const want0 = Math.atan2(vdy, vdx);
    if (!danger) danger = free(p.x, p.y, want0, 70) < 60;
    for (let q = 0; q < 8 && !danger; q++) if (free(p.x, p.y, q * PI / 4, 24) < 20) danger = true;
    if (danger) {
      let ba = want0, bf = -1e9;
      for (let k = 0; k < 20; k++) {
        const a = (k / 20) * 2 * PI, f = free(p.x, p.y, a, 260);
        const sc = f - 70 * Math.abs(wrapA(a - want0)) / PI - 60 * Math.abs(wrapA(a - va)) / PI;
        if (sc > bf) { bf = sc; ba = a; }
      }
      const v = Math.max(3, Math.min(5, p.cruise));
      vdx = Math.cos(ba) * v; vdy = Math.sin(ba) * v;
    }
    if (p.dodge > 0) { vdx = p.vx + Math.cos(p.dodgeA) * 4; vdy = p.vy + Math.sin(p.dodgeA) * 4; boost = true; danger = true; }
    // combat: point the nose with lead and fire short bursts while drifting on inertia
    let aimA: number | null = null;
    const tg = p.tgt;
    if (tg && !danger) {
      const dx = tg.x - p.x, dy = tg.y - p.y, d = Math.hypot(dx, dy);
      const ahead = dx * p.dir > -40;
      const pursuer = p.me && dx * p.dir < 0 && d < 240 && (tg.role === 2);
      if (d < 320 && d > 40 && (ahead || pursuer || p.burst > 0) && clear(p.x, p.y, tg.x, tg.y)) {
        const lead = d / 9;
        aimA = Math.atan2(dy + (tg.vy - p.vy) * lead, dx + (tg.vx - p.vx) * lead);
        if (pursuer) p.flipT = 30;
      }
    }
    if (p.flipT > 0) p.flipT--;
    let want: number, thrust: boolean;
    p.mode = danger ? 1 : 3;
    if (p.dodge > 0) p.mode = 5;
    if (aimA !== null && (p.cd <= 0 || p.burst > 0)) {
      p.mode = 4;
      want = aimA; thrust = Math.abs(wrapA(aimA - want0)) < 0.7 && p.vx * p.dir < p.cruise; // keep driving if the target is on the flight line
      if (Math.abs(wrapA(aimA - p.a)) < 0.1 && p.cd <= 0) {
        fire(p); p.burst++;
        if (p.burst >= (p.me ? 3 : 2)) { p.burst = 0; p.cd = p.me ? rnd(70, 120) : rnd(100, 170); } else p.cd = 6;
      }
    } else {
      if (p.burst > 0 && p.cd > 4) p.burst = 0;
      if (danger) {
        p.burnT = 0; p.coastT = 0;
        const dvx = vdx - p.vx, dvy = vdy - p.vy - G * 18;
        want = Math.atan2(dvy, dvx); thrust = Math.hypot(dvx, dvy) > 0.3;
      } else if (p.burnT > 0) {
        // a committed burn: hold the heading picked at the start, no fine corrections
        p.burnT--; want = p.burnA; thrust = true;
        if (Math.sin(p.burnA) < -0.1 && roofGap(p, 20) < 60) p.burnT = 0; // never hold a climbing burn into the roof
        if (p.burnT === 0) p.coastT = rnd(12, 55);
      } else {
        // coasting: engines off, let gravity bend the arc, nose drifts towards the next burn
        const dvx = vdx - p.vx, dvy = vdy - p.vy - G * 24, need = Math.hypot(dvx, dvy);
        want = Math.atan2(dvy, dvx); thrust = false;
        if (p.coastT > 0) p.coastT--;
        const sink = p.vy > 2.2 || floorY(p.x + p.vx * 30) - (p.y + p.vy * 30 + G * 450) < 30;
        if ((p.coastT <= 0 && need > 0.55) || sink) {
          p.burnA = want + rnd(-0.18, 0.18);
          p.burnT = Math.round(Math.max(5, Math.min(28, (need / 0.17) * rnd(0.6, 1.5))));
        } else if (p.coastT <= 0) p.coastT = rnd(10, 30);
      }
    }
    // roof guard: near the ceiling, cut any upward thrust and pitch the nose down and forward
    const gap = roofGap(p, 18);
    if (gap < 64 && (p.vy < 0.3 || Math.sin(want) < 0)) {
      if (Math.sin(want) < 0.2) want = Math.atan2(0.9, p.dir * 0.8);
      if (p.vy < -0.25 && p.vy * p.vy / 0.06 > gap - 30) { p.burnT = 0; thrust = Math.abs(wrapA(want - p.a)) < 0.7; } // brake before the roof
      else if (Math.sin(p.a) < 0) thrust = false;
    }
    const diff = wrapA(want - p.a);
    p.a += Math.max(-0.14, Math.min(0.14, diff));
    p.thr = thrust && Math.abs(diff) < 0.55; p.boost = p.thr && boost;
    if (p.thr) {
      const pw = p.boost ? 0.3 : 0.17;
      p.vx += Math.cos(p.a) * pw; p.vy += Math.sin(p.a) * pw;
      if (tick % 2 === 0 || p.boost) thrustSparks(parts, p.x, p.y, p.a, p.vx, p.vy);
    }
  };
  const move = (p: Ship): void => {
    p.vy += G; p.vx *= 0.996; p.vy *= 0.996;
    const sp = Math.hypot(p.vx, p.vy); if (sp > 7.5) { p.vx *= 7.5 / sp; p.vy *= 7.5 / sp; }
    const nx = p.x + p.vx, ny = p.y + p.vy;
    const hitC = inWall(nx, ny), hitN = inWall(nx + Math.cos(p.a) * 11, ny + Math.sin(p.a) * 11);
    if (hitC || hitN) {
      if (sp > 5.2 && !p.me) { kill(p); return; }
      // work out which surface was hit and bounce off it cleanly; a roof always sends the ship down
      const roof = inWall(nx, ny - 12) || (hitN && Math.sin(p.a) < -0.3);
      const floor = inWall(nx, ny + 12) || (hitN && Math.sin(p.a) > 0.3);
      if (roof && !floor) { p.vy = Math.max(Math.abs(p.vy) * 0.5, 0.9); p.burnT = 0; p.a += wrapA(Math.atan2(1, p.dir) - p.a) * 0.3; }
      else if (floor && !roof) p.vy = -Math.max(Math.abs(p.vy) * 0.5, 0.6);
      if (inWall(nx, p.y) && !inWall(p.x, p.y)) p.vx = -p.vx * 0.45;
      burst(parts, nx, ny, 3, 0, 0, 0); p.flash = 8;
      if (!hitC) { p.x = nx; p.y = ny; }
    } else { p.x = nx; p.y = ny; }
    if (inWall(p.x, p.y)) { p.y = midY(p.x); p.vy = 0; }
  };
  const step = (): void => {
    tick++;
    // camera eases after your ship but never runs backwards much
    const want = me.x - vw * 0.34;
    cam += (want - cam) * 0.08; cam = Math.max(cam, maxCam - 4 * T); maxCam = Math.max(maxCam, cam);
    while ((b0 + top.length) * T < cam + vw + 10 * T) gen();
    const drop = Math.floor(cam / T) - 10 - b0;
    if (drop > 0) { top = top.slice(drop); bot = bot.slice(drop); b0 += drop; }
    if (tick % 30 === 0) {
      const lim = Math.floor(cam / T) - 12;
      for (const k of Array.from(blocks)) if (Math.floor(k / ROWS) < lim) blocks.delete(k);
    }
    // one or two pilots at a time, with a breather of open cave after each kill
    const alive = ships.filter((s: Ship) => !s.me && s.dead === 0).length;
    if (breather > 0) breather--;
    else if (tick % 60 === 0 && (alive === 0 || alive === 1 && Math.random() < 0.25)) { spawnFoe(); breather = rnd(120, 240); }
    for (const p of ships) {
      if (p.dead > 0) {
        p.dead--; p.x += 3.5; p.y += (midY(p.x) - p.y) * 0.1;
        if (p.dead === 0) { p.hp = 5; p.vx = 3.5; p.vy = 0; p.a = 0; p.flash = 30; }
        continue;
      }
      if (p.dead < 0) continue;
      fly(p); move(p);
      if (p.me && tick % 240 === 0 && p.hp < 5) p.hp++;
    }
    for (let i = 0; i < ships.length; i++) for (let j = i + 1; j < ships.length; j++) {
      const a = ships[i], b = ships[j];
      if (a.dead === 0 && b.dead === 0 && Math.hypot(a.x - b.x, a.y - b.y) < 16) { damage(a, a.x, a.y, 0, 0); damage(b, b.x, b.y, 0, 0); a.vx = -a.vx * 0.5; b.vx = -b.vx * 0.5; }
    }
    // cannons lead the nearest ship
    for (const c of cans) {
      if (c.dead || c.x < cam || c.x > cam + vw + 20) continue;
      c.cd--;
      if (c.cd > 0) continue;
      c.cd = rnd(120, 220);
      let best: Ship | null = null, bd = 420;
      const oy = c.up ? -8 : 8;
      for (const p of ships) { if (p.dead !== 0) continue; const d = Math.hypot(p.x - c.x, p.y - c.y - oy); if (d < bd && clear(c.x, c.y + oy * 2, p.x, p.y)) { bd = d; best = p; } }
      if (!best) continue;
      const t = bd / 4.6, a = Math.atan2(best.y + best.vy * t - c.y - oy, best.x + best.vx * t - c.x) + rnd(-0.08, 0.08);
      shots.push({ x: c.x, y: c.y + oy, vx: Math.cos(a) * 4.6, vy: Math.sin(a) * 4.6, life: 110, foe: true, o: 0 });
    }
    const keep: Shot[] = [];
    for (const b of shots) {
      b.x += b.vx; b.y += b.vy; b.life--;
      let hit = b.life <= 0;
      if (!hit && inWall(b.x, b.y)) { hit = true; burst(parts, b.x, b.y, 3, -b.vx * 0.3, -b.vy * 0.3, 0); }
      if (!hit) for (const p of ships) if (p.dead === 0 && p.id !== b.o && Math.hypot(b.x - p.x, b.y - p.y) < 11) { hit = true; damage(p, b.x, b.y, b.vx, b.vy); break; }
      if (!hit && b.o > 0) for (const c of cans) if (!c.dead && Math.hypot(b.x - c.x, b.y - (c.y + (c.up ? -6 : 6))) < 13) { c.dead = true; hit = true; burst(parts, c.x, c.y + (c.up ? -6 : 6), 44, 0, 0, 16); break; }
      if (!hit) keep.push(b);
    }
    shots = keep;
    parts = stepParts(parts, G, inWall);
    if (parts.length > 600) parts = parts.slice(parts.length - 600);
    ships = ships.filter((p: Ship) => p.me || (p.dead === 0 && p.x > cam - 260 && p.x < cam + vw + 520));
    cans = cans.filter((c: Can) => c.x > cam - 200);
    fuels = fuels.filter((f: Fuel) => f.x > cam - 200);
  };
  const draw = (cv: HTMLCanvasElement): void => {
    const g = fit(cv); if (!g) return;
    const W = cv.clientWidth, H = cv.clientHeight, sc = H / WH;
    vw = W / sc;
    const camX = cam;
    g.fillStyle = "#000"; g.fillRect(0, 0, W, H);
    const i0 = Math.max(0, Math.floor(camX / T) - 1 - b0), i1 = Math.min(top.length - 1, Math.ceil((camX + vw) / T) + 1 - b0);
    // classic block walls in screen space, every edge snapped to the same pixel grid
    const o = Math.round(camX * sc);
    const X = (x: number): number => Math.round(x * sc) - o + 0.5, Y = (y: number): number => Math.round(y * sc) + 0.5;
    for (const f of fuels) { const x0 = f.x - T / 2; g.fillStyle = "#e8352a"; g.fillRect(X(x0) + 1, Y(f.y) + 1, X(x0 + T) - X(x0) - 2, Y(f.y + T) - Y(f.y) - 2); }
    g.strokeStyle = "#4466f0"; g.lineWidth = 1; g.beginPath();
    const box = (x0: number, y0: number, x1: number, y1: number): void => { g.moveTo(X(x0), Y(y0)); g.lineTo(X(x1), Y(y0)); g.lineTo(X(x1), Y(y1)); g.lineTo(X(x0), Y(y1)); g.closePath(); };
    const tri = (ax: number, ay: number, bx: number, by: number, cx: number, cy: number): void => { g.moveTo(X(ax), Y(ay)); g.lineTo(X(bx), Y(by)); g.lineTo(X(cx), Y(cy)); g.closePath(); };
    for (let i = i0; i < i1; i++) {
      const x0 = (i + b0) * T, x1 = x0 + T;
      const tA = top[i], tB = top[i + 1], m = Math.min(tA, tB);
      for (let r = 0; r < m; r++) box(x0, r * T, x1, (r + 1) * T);
      if (tA !== tB) tri(x0, m * T, x1, m * T, tA > tB ? x0 : x1, (m + 1) * T);
      const bA = bot[i], bB = bot[i + 1], mx = Math.max(bA, bB), mn = Math.min(bA, bB);
      for (let r = mx; r < ROWS; r++) box(x0, r * T, x1, (r + 1) * T);
      if (bA !== bB) tri(x0, (mn + 1) * T, x1, (mn + 1) * T, bA < bB ? x0 : x1, mn * T);
      for (let r = 0; r < ROWS; r++) if (blocks.has((i + b0) * ROWS + r)) box(x0, r * T, x1, (r + 1) * T);
    }
    g.stroke();
    g.fillStyle = "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.font = "italic bold " + Math.round(17 * sc) + "px serif";
    for (const f of fuels) g.fillText("F", X(f.x), Y(f.y + T / 2) + 1);
    g.save(); g.scale(sc, sc); g.translate(-camX, 0);
    // refuel beam: a thin blue line from a passing ship to the fuel cell
    for (const f of fuels) for (const p of ships) {
      if (p.dead !== 0) continue;
      const d = Math.hypot(p.x - f.x, p.y - (f.y + T / 2));
      if (d < 120) { g.strokeStyle = "rgba(76,125,255," + (0.85 - d / 160) + ")"; g.lineWidth = 1 / sc; g.setLineDash([4 / sc, 3 / sc]); g.beginPath(); g.moveTo(p.x, p.y); g.lineTo(f.x, f.y + T / 2); g.stroke(); g.setLineDash([]); break; }
    }
    g.strokeStyle = "#fff"; g.lineWidth = 1.5 / sc;
    for (const c of cans) { if (c.dead) continue; const d = c.up ? -1 : 1; g.beginPath(); g.moveTo(c.x - 9, c.y); g.lineTo(c.x, c.y + d * 11); g.lineTo(c.x + 9, c.y); g.stroke(); }
    drawParts(g, parts);
    for (const b of shots) { g.fillStyle = b.foe ? "#ffb21e" : "#fff"; g.fillRect(b.x - 1.4, b.y - 1.4, 2.8, 2.8); }
    for (const p of ships) {
      if (p.dead !== 0) continue;
      if (p.thr) {
        const c = Math.cos(p.a), n = Math.sin(p.a), L = (p.boost ? 16 : 9) + Math.random() * 5;
        g.strokeStyle = p.boost ? "rgba(255,178,30,.95)" : "rgba(255,110,50,.85)"; g.lineWidth = 1.4 / sc; g.beginPath();
        g.moveTo(p.x - c * 5 - n * 3, p.y - n * 5 + c * 3); g.lineTo(p.x - c * (5 + L), p.y - n * (5 + L)); g.lineTo(p.x - c * 5 + n * 3, p.y - n * 5 - c * 3); g.stroke();
      }
      drawShip(g, p.x, p.y, p.a, p.me ? "#fff" : "#d6dce6");
      if (p.flash > 0) { g.strokeStyle = "rgba(76,125,255," + Math.min(1, p.flash / 10) + ")"; g.lineWidth = 1.5 / sc; g.beginPath(); g.arc(p.x, p.y, 19, 0, 2 * PI); g.stroke(); }
    }
    g.restore();
  };
  const peek = (): number[] => {
    const live = ships.filter((p: Ship) => p.dead === 0);
    const sp = live.map((p: Ship) => Math.hypot(p.vx, p.vy));
    const roof = live.map((p: Ship) => Math.min(p.y - ceilY(p.x), free(p.x, p.y, -PI / 2, 80)));
    return [live.length - (me.dead === 0 ? 1 : 0), Math.hypot(me.vx, me.vy), sp.reduce((a: number, b: number) => a + b, 0) / Math.max(1, sp.length), fired, kills, me.y, me.a, roof.filter((r: number) => r < 14).length, roof.length, me.dead !== 0 ? 99 : Math.min(me.y - ceilY(me.x), free(me.x, me.y, -PI / 2, 80)), me.mode, me.vy, Math.sin(me.a), me.thr ? 1 : 0, me.burnT];
  };
  for (let w = 0; w < 300; w++) step();
  return { step, draw, peek };
}
