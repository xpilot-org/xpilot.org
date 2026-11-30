// node shot.mjs URL out.png [desktop|mobile] [waitMs] [full 1/0]   env EVAL=js (run after wait, then shot)
import { spawn } from "node:child_process"; import { writeFileSync } from "node:fs";
const [url, out, mode = "desktop", wait = "3000", full = "1"] = process.argv.slice(2);
const port = 9400 + Math.floor(Math.random() * 500);
const ch = spawn("google-chrome", ["--headless=new", "--no-sandbox", "--disable-gpu", "--no-first-run", `--remote-debugging-port=${port}`, `--user-data-dir=/tmp/ux-${port}`, "about:blank"], { stdio: "ignore" });
const sleep = ms => new Promise(r => setTimeout(r, ms));
const kill = () => { try { ch.kill("SIGKILL"); } catch {} };
setTimeout(() => { console.log("timeout"); kill(); process.exit(2); }, +wait + 30000);
let list; for (let i = 0; i < 80; i++) { try { list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json(); if (list.find(t => t.type === "page")) break; } catch {} await sleep(150); }
const ws = new WebSocket(list.find(t => t.type === "page").webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let id = 0; const pend = new Map(); const logs = [];
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id) { pend.get(m.id)?.(m); pend.delete(m.id); }
  if (m.method === "Runtime.consoleAPICalled") logs.push(m.params.args.map(a => a.value ?? a.description).join(" "));
  if (m.method === "Runtime.exceptionThrown") logs.push("EXC " + (m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text));
  if (m.method === "Log.entryAdded") logs.push("LOG " + m.params.entry.level + " " + m.params.entry.text + " " + (m.params.entry.url || "")); };
const send = (method, params = {}) => new Promise(r => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
await send("Runtime.enable"); await send("Log.enable"); await send("Page.enable"); await send("Network.enable");
const mobile = mode === "mobile";
await send("Emulation.setDeviceMetricsOverride", mobile ? { width: 390, height: 844, deviceScaleFactor: 2, mobile: true } : { width: +(process.env.W||1440), height: +(process.env.H||900), deviceScaleFactor: 1, mobile: false });
if (mobile) { await send("Emulation.setTouchEmulationEnabled", { enabled: true }); await send("Network.setUserAgentOverride", { userAgent: "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1" }); }
if (process.env.PRE) await send("Page.addScriptToEvaluateOnNewDocument", { source: process.env.PRE });
await send("Page.navigate", { url }); await sleep(+wait);
if (process.env.EVAL) { const r = await send("Runtime.evaluate", { expression: process.env.EVAL, awaitPromise: true, returnByValue: true }); console.log("eval:", JSON.stringify(r.result?.result?.value ?? r.result?.exceptionDetails?.text)); await sleep(+(process.env.AFTER || 800)); }
const r = await send("Page.captureScreenshot", { format: "png", captureBeyondViewport: full === "1" });
writeFileSync(out, Buffer.from(r.result.data, "base64")); console.log("shot", out); for (const l of logs) console.log("  " + l.slice(0, 250));
kill(); process.exit(0);
