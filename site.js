// Shared page helpers: syntax-highlights Python <pre> blocks (anything with class "py",
// or inside .card), and marks the current page in the top bar.
(function () {
  const KW = /\b(def|return|if|elif|else|for|while|in|not|and|or|class|import|from|None|True|False|lambda|yield|break|continue|pass|nonlocal|global|is|with|as|try|except|raise)\b/;
  const BUILTIN = /\b(len|range|enumerate|max|min|sum|sorted|set|dict|list|int|str|abs|zip|reversed|print|any|all|map|next|iter|divmod|float|tuple|ceil|deque|defaultdict|Counter|OrderedDict|heapq|bisect|self)\b/;
  const TOKEN = /(#[^\n]*)|("(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')|(\b\d+(?:\.\d+)?\b)|([A-Za-z_]\w*)|([\s\S])/g;
  const esc = s => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  function highlight(code) {
    let out = "", m, prevDef = false;
    TOKEN.lastIndex = 0;
    while ((m = TOKEN.exec(code))) {
      const [t, com, str, num, word] = m;
      if (com) out += `<span class="hl-c">${esc(t)}</span>`;
      else if (str) out += `<span class="hl-s">${esc(t)}</span>`;
      else if (num) out += `<span class="hl-n">${t}</span>`;
      else if (word) {
        if (prevDef) out += `<span class="hl-d">${t}</span>`;
        else if (KW.test(t) && t.match(KW)[0] === t) out += `<span class="hl-k">${t}</span>`;
        else if (BUILTIN.test(t) && t.match(BUILTIN)[0] === t) out += `<span class="hl-b">${t}</span>`;
        else out += t;
        prevDef = t === "def" || t === "class";
        continue;
      } else out += esc(t);
      if (t.trim()) prevDef = false;
    }
    return out;
  }
  window.highlightPython = highlight;
  document.querySelectorAll(".card pre, pre.py").forEach(pre => { pre.innerHTML = highlight(pre.textContent); });
  // came here from a flashcard? offer the way back to that exact card
  const back = new URLSearchParams(location.search).get("back");
  if (back && /^cards\.html(#[\w=&%:.\-()?!,' ]*)?$/.test(back)) {
    const wrap = document.querySelector(".wrap");
    if (wrap) {
      const bar = document.createElement("a");
      bar.className = "backcard"; bar.href = back; bar.textContent = "← Back to your flashcard";
      wrap.prepend(bar);
    }
  }
  const here = location.pathname.split("/").pop() || "index.html";
  document.querySelectorAll(".topbar nav a").forEach(a => {
    const href = a.getAttribute("href");
    if (href === here || (href === "index.html" && !["cards.html", "revise.html"].includes(here))) a.classList.add("on");
  });
  // how many cards are on the revise list (starred on the flashcards page)
  try {
    const n = JSON.parse(localStorage.getItem("lv-saved-v1") || "[]").length;
    document.querySelectorAll(".rcount").forEach(el => { el.textContent = n ? n : ""; });
  } catch (e) {}
})();
