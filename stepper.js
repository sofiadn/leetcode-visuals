// Shared step-by-step player. Each page precomputes `steps` (snapshots with msg, tone,
// result) and a draw(step) function; SV.run wires up the controls.
(function () {
  const $ = id => document.getElementById(id);
  const C = t => ({blue: "var(--blue)", red: "var(--red)", green: "var(--green)", grey: "var(--grey)"})[t] || "var(--ink)";

  const chips = (vals, n) => {
    let h = "";
    for (let i = 0; i < n; i++) {
      const f = i < vals.length && vals[i] != null;
      h += `<span class="chip${f ? " found" : ""}">${f ? vals[i] : "?"}</span>`;
    }
    return `<div class="chips">${h}</div>`;
  };
  const tok = (text, tone) => `<span class="tok ${tone || ""}">${text}</span>`;

  // Binary tree in heap layout (children of p are 2p+1, 2p+2).
  // node(p) -> {label, sub, fill, stroke, text, dash, hide}
  function tree({count, depth, W = 480, gap = 80, r = 21, top = 30, font = 18, node, edge}) {
    const pos = p => { const L = Math.floor(Math.log2(p + 1)), t = p - (2 ** L - 1); return [W * (t + 0.5) / 2 ** L, top + L * gap]; };
    const H = top + (depth - 1) * gap + r + 26;
    let out = "";
    for (let p = 1; p < count; p++) {
      const a = node(p); if (!a || a.hide) continue;
      const [x1, y1] = pos((p - 1) >> 1), [x2, y2] = pos(p);
      out += `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${a.edgeColor || "var(--line)"}" stroke-width="2.5"/>`;
      const e = edge && edge(p);
      if (e) out += `<text x="${(x1 + x2) / 2 + (p % 2 ? -8 : 8)}" y="${(y1 + y2) / 2}" text-anchor="${p % 2 ? "end" : "start"}" font-size="12" fill="var(--muted)">${e}</text>`;
    }
    for (let p = 0; p < count; p++) {
      const a = node(p); if (!a || a.hide) continue;
      const [x, y] = pos(p);
      out += `<circle cx="${x}" cy="${y}" r="${r}" fill="${a.fill || "var(--bg)"}" stroke="${a.stroke || "var(--ink)"}" stroke-width="2.5"${a.dash ? ' stroke-dasharray="5 4"' : ""}/>` +
        `<text x="${x}" y="${y + font / 3}" text-anchor="middle" font-size="${font}" font-weight="700" fill="${a.text || "var(--ink)"}">${a.label}</text>`;
      if (a.sub) out += `<text x="${x}" y="${y + r + 16}" text-anchor="middle" font-size="13" fill="var(--muted)">${a.sub}</text>`;
    }
    return `<svg viewBox="0 0 ${W} ${H}">${out}</svg>`;
  }

  function run({steps, draw, expected, actual}) {
    if (JSON.stringify(actual) !== JSON.stringify(expected))
      throw new Error(`answer ${JSON.stringify(actual)} != expected ${JSON.stringify(expected)}`);
    window.__result = actual;
    $("controls").innerHTML = `<button id="back">◀ Back</button><button id="play">▶ Play</button>` +
      `<button id="next">Next ▶</button><button id="restart">↺ Restart</button><span class="counter" id="counter"></span>` +
      `<div class="progress"><i id="prog"></i></div>`;
    let cur = 0, timer = null;
    function render() {
      const s = steps[cur];
      draw(s);
      const m = $("msg"); m.textContent = s.msg; m.className = "msg " + (s.tone || "");
      $("result").innerHTML = s.result || "";
      $("counter").textContent = `Step ${cur + 1} of ${steps.length}`;
      $("prog").style.width = `${(cur / Math.max(1, steps.length - 1)) * 100}%`;
      $("back").disabled = cur === 0;
      $("next").disabled = cur === steps.length - 1;
    }
    const go = n => { cur = Math.max(0, Math.min(steps.length - 1, n)); render(); if (cur === steps.length - 1) stop(); };
    function stop() { clearInterval(timer); timer = null; $("play").textContent = "▶ Play"; }
    function play() {
      if (timer) return stop();
      if (cur === steps.length - 1) go(0);
      $("play").textContent = "❚❚ Pause";
      timer = setInterval(() => go(cur + 1), 1300);
    }
    $("back").onclick = () => { stop(); go(cur - 1); };
    $("next").onclick = () => { stop(); go(cur + 1); };
    $("restart").onclick = () => { stop(); go(0); };
    $("play").onclick = play;
    document.addEventListener("keydown", e => {
      if (e.key === "ArrowRight") { stop(); go(cur + 1); }
      if (e.key === "ArrowLeft") { stop(); go(cur - 1); }
    });
    render();
  }

  window.SV = {C, chips, tok, tree, run};
})();
