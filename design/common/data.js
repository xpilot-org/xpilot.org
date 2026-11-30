// Live snapshot of https://play.xpilot.org/servers.json (reachable servers), 30 Nov 2026
window.XP = {
  pilot: "CosmicWolf",
  groups: [
    { id: "classic", name: "Classic", sub: "4.5.x · classic 4.5.5 client", servers: [
      { map: "Tournament", host: "157.230.15.236", port: 15345, ver: "4.5.5", users: 0, bases: 9, ping: 2 },
      { map: "Hemet Petroglyph from Maze Sto", host: "xpilot.terminus-games.org", port: 15345, ver: "4.5.4", users: 0, bases: 25, ping: 15 },
      { map: "New Dark Hell", host: "xpilot.netarbeiter.com", port: 15345, ver: "4.5.5", users: 0, bases: 16, ping: 76 },
      { map: "XPilot-Tournament Map (Bloods", host: "xpilot.sschwss.cloud", port: 15345, ver: "4.5.5", users: 0, bases: 8, ping: 97 } ] },
    { id: "ng", name: "XPilot NG / TNG", sub: "4.7.x ng · 5.x tng · NG client", servers: [
      { map: "The Killing Field", host: "maximegalon.chickenkiller.com", port: 15345, ver: "5.1.0tng", users: 0, bases: 22, ping: 114 },
      { map: "New Dark Hell-Next Generation", host: "pguhl2.nine.ch", port: 15345, ver: "4.7.3ng", users: 0, bases: 16, ping: 107 },
      { map: "Grand Prix II", host: "maximegalon.chickenkiller.com", port: 15346, ver: "5.1.0tng", users: 0, bases: 14, ping: 114 },
      { map: "Blood's vs Smartbots", host: "maximegalon.chickenkiller.com", port: 15347, ver: "5.1.0tng", users: 0, bases: 10, ping: 112 } ] },
    { id: "bp", name: "BloodsPilot", sub: "BloodsPilot client", servers: [] },
    { id: "io", name: "xpilot.io", sub: "separate game · its own servers", servers: [], link: "https://xpilot.io" }
  ],
  online: 8, hidden: 11,
  keys: [["A","turn left"],["S","turn right"],["Shift","thrust"],["Enter","fire"],["Space","shield"],["F","refuel"],["M","message"],["Q","quit"]],
  ship: "M0,-16 L11,12 L0,6 L-11,12 Z"
};
