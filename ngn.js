/* ============ NGN-STYLE QUESTIONS (shared by ready.html and exam.html) ============
   Types: matrix, cloze (drop-down sentence), order, highlight, bowtie, plus mc/sata items that belong to a case study.
   Data: NGN and NGNCASES from questions.js. Answers:
     matrix [col per row] · cloze [option per blank] · order [item indices in the order chosen]
     highlight [segment indices] · bowtie {cond, act:[..], mon:[..]} · mc index · sata [indices]
   A "layout" holds the shuffled display order so it stays put while you answer (order items, cloze and bowtie options).
   Scoring follows NCLEX: a question is right only when every part is right; pts/max show partial credit. */
const NG = (() => {
  const CASES = typeof NGNCASES === "object" ? NGNCASES : {}, ITEMS = typeof NGN === "object" ? NGN : [];
  const NEW = new Set(["matrix", "cloze", "order", "highlight", "bowtie"]);
  const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  const L = i => String.fromCharCode(65 + i);
  const perm = n => { const a = [...Array(n).keys()]; for (let i = n - 1; i > 0; i--){ const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const isNew = q => !!q && NEW.has(q.type);
  const IDS = new Set(ITEMS.map(q => q.id)), isNgn = q => !!q && IDS.has(q.id);
  /* the correct answer, in the same shape as a user's answer (for showing a question with its answer) */
  function key(q){
    if (q.type === "order") return q.items.map((_, i) => i);
    if (q.type === "highlight") return q.segs.map((s, i) => s[1] === 2 ? i : -1).filter(i => i >= 0);
    if (q.type === "bowtie") return { cond: q.condA, act: q.actA.slice(), mon: q.monA.slice() };
    return Array.isArray(q.a) ? q.a.slice() : q.a;
  }
  const LABEL = { matrix: "Matrix", cloze: "Drop-down", order: "Ordered response", highlight: "Highlight", bowtie: "Bowtie", mc: "Multiple choice", sata: "Select all that apply" };
  const HINT = { matrix: "Choose one option for each row.", cloze: "Choose an option for each blank.", order: "Tap the steps in the order you'd do them. Tap a numbered step to take it back.",
    highlight: "Tap the words or phrases to highlight them. Tap again to un-highlight.", bowtie: "Choose 1 condition, 2 actions to take and 2 parameters to monitor." };

  function layout(q){
    if (q.type === "order") return { items: perm(q.items.length) };
    if (q.type === "cloze") return { opts: q.opts.map(o => perm(o.length)) };
    if (q.type === "bowtie") return { cond: perm(4), act: perm(5), mon: perm(5) };
    if (q.type === "mc" || q.type === "sata") return perm(q.o.length);
    return null;
  }
  function blank(q){
    if (q.type === "matrix") return q.rows.map(() => null);
    if (q.type === "cloze") return q.opts.map(() => null);
    if (q.type === "bowtie") return { cond: null, act: [], mon: [] };
    if (q.type === "mc") return null;
    return [];
  }
  function answered(q, a){
    if (a == null) return false;
    if (q.type === "matrix" || q.type === "cloze") return a.every(x => x != null);
    if (q.type === "order") return a.length === q.items.length;
    if (q.type === "bowtie") return a.cond != null && a.act.length === 2 && a.mon.length === 2;
    if (q.type === "mc") return true;
    return a.length > 0;
  }
  const sameSet = (x, y) => x.length === y.length && [...x].sort().join() === [...y].sort().join();
  function grade(q, a){
    if (q.type === "mc"){ const ok = a === q.a; return { ok, pts: ok ? 1 : 0, max: 1 }; }
    if (q.type === "sata"){ const ok = Array.isArray(a) && sameSet(a, q.a); return { ok, pts: ok ? 1 : 0, max: 1 }; }
    if (!answered(q, a) && q.type !== "highlight") a = a || blank(q);
    if (q.type === "matrix" || q.type === "cloze"){ const pts = q.a.filter((x, i) => a[i] === x).length; return { ok: pts === q.a.length, pts, max: q.a.length }; }
    if (q.type === "order"){ const ok = a.length === q.items.length && a.every((x, i) => x === i); return { ok, pts: ok ? 1 : 0, max: 1 }; }
    if (q.type === "highlight"){ a = a || []; const right = q.segs.map((s, i) => s[1] === 2 ? i : -1).filter(i => i >= 0);
      const hit = a.filter(i => right.includes(i)).length, miss = a.length - hit; return { ok: hit === right.length && !miss, pts: Math.max(0, hit - miss), max: right.length }; }
    if (q.type === "bowtie"){ const pts = (a.cond === q.condA ? 1 : 0) + a.act.filter(i => q.actA.includes(i)).length + a.mon.filter(i => q.monA.includes(i)).length; return { ok: pts === 5, pts, max: 5 }; }
    return { ok: false, pts: 0, max: 1 };
  }

  /* ---------- case exhibit (the client chart) ---------- */
  let tab = 0, lastCase = null;
  function caseHTML(q){
    const cs = q && q.case && CASES[q.case]; if (!cs) return "";
    if (lastCase !== q.case){ lastCase = q.case; tab = 0; }
    const step = ITEMS.filter(x => x.case === q.case), n = step.findIndex(x => x.id === q.id);
    return `<div class="case"><div class="row" style="justify-content:space-between"><div class="eyebrow">Case study · ${esc(cs.title)}</div>${n >= 0 ? `<span class="muted mono" style="font-size:12.5px">Item ${n + 1} of ${step.length}</span>` : ""}</div>
      <div class="tabs" role="tablist">${cs.tabs.map((t, i) => `<button class="tab" role="tab" aria-selected="${i === tab}" data-act="ngtab" data-tab="${i}">${esc(t[0])}</button>`).join("")}</div>
      <div class="tabbody" role="tabpanel">${esc(cs.tabs[Math.min(tab, cs.tabs.length - 1)][1])}</div></div>`;
  }

  /* ---------- drawing one item (new types only; mc/sata use the page's own option list) ---------- */
  function view(q, a, lay, reveal){
    a = a == null ? blank(q) : a;
    const dis = reveal ? "disabled" : "";
    if (q.type === "matrix"){
      return `<div class="mx" role="table">${q.rows.map((row, i) => `<div class="mrow" role="row"><div class="mtx">${esc(row)}</div><div class="mcells">${q.cols.map((col, j) => {
        let cls = "mcell"; if (reveal){ if (q.a[i] === j) cls += " ok"; else if (a[i] === j) cls += " bad"; }
        return `<button class="${cls}" data-act="ng" data-i="${i}" data-j="${j}" aria-pressed="${a[i] === j}" ${dis}>${esc(col)}</button>`; }).join("")}</div>${reveal ? `<div class="mwhy ${a[i] === q.a[i] ? "" : "miss"}">${a[i] === q.a[i] ? "✓" : "✗"} ${esc(q.rw[i])}</div>` : ""}</div>`).join("")}</div>`;
    }
    if (q.type === "cloze"){
      const parts = q.text.split(/\{(\d+)\}/);
      return `<div class="cloze">${parts.map((p, k) => k % 2 === 0 ? esc(p) : (() => { const i = +p, ord = lay ? lay.opts[i] : q.opts[i].map((_, x) => x), ok = a[i] === q.a[i];
        return `<select data-act="ngsel" data-i="${i}" ${dis} class="${reveal ? (ok ? "ok" : "bad") : ""}" aria-label="Blank ${i + 1}"><option value="">Select…</option>${ord.map(o => `<option value="${o}" ${a[i] === o ? "selected" : ""}>${esc(q.opts[i][o])}</option>`).join("")}</select>${reveal && !ok ? ` <span class="fix">→ ${esc(q.opts[i][q.a[i]])}</span>` : ""}`; })()).join("")}</div>`;
    }
    if (q.type === "order"){
      const ord = lay ? lay.items : q.items.map((_, i) => i);
      if (reveal) return `<div class="ordrev"><div><div class="eyebrow">Your order</div><ol>${a.map((x, n) => `<li class="${x === n ? "ok" : "bad"}">${esc(q.items[x])}</li>`).join("") || "<li class='bad'>No answer</li>"}</ol></div><div><div class="eyebrow">Correct order</div><ol>${q.items.map(t => `<li class="ok">${esc(t)}</li>`).join("")}</ol></div></div>`;
      return `<div class="opts">${ord.map(x => { const pos = a.indexOf(x);
        return `<button class="opt ord" data-act="ng" data-i="${x}" aria-pressed="${pos >= 0}"><span class="k">${pos >= 0 ? pos + 1 : ""}</span><span class="tx">${esc(q.items[x])}</span></button>`; }).join("")}</div>
        ${a.length ? `<button class="linkbtn" data-act="ngclear">Clear and start over</button>` : ""}`;
    }
    if (q.type === "highlight"){
      return `<div class="hlpass">${q.segs.map((s, i) => { if (!s[1]) return esc(s[0]); const on = a.includes(i);
        let cls = "hl" + (on ? " on" : ""); if (reveal){ if (s[1] === 2) cls += on ? " ok" : " missed"; else if (on) cls += " bad"; }
        return `<button class="${cls}" data-act="ng" data-i="${i}" aria-pressed="${on}" ${dis}>${esc(s[0])}</button>`; }).join("")}</div>
        ${reveal ? `<p class="muted" style="font-size:13px"><span class="hl ok" style="pointer-events:none">green</span> = should be highlighted · <span class="hl bad" style="pointer-events:none">red</span> = shouldn't be · <span class="hl missed" style="pointer-events:none">dashed</span> = you missed it</p>` : ""}`;
    }
    if (q.type === "bowtie"){
      const slot = (key, i) => { const v = key === "cond" ? a.cond : a[key][i]; const okA = key === "cond" ? [q.condA] : q[key + "A"];
        return `<div class="slot${v == null ? " empty" : ""}${reveal && v != null ? (okA.includes(v) ? " ok" : " bad") : ""}">${v == null ? "—" : esc(q[key][v])}</div>`; };
      const bank = (key, title, n) => { const ord = lay ? lay[key] : q[key].map((_, i) => i), okA = key === "cond" ? [q.condA] : q[key + "A"];
        return `<div class="bank"><div class="eyebrow">${title} · choose ${n}</div><div class="opts">${ord.map(o => { const on = key === "cond" ? a.cond === o : a[key].includes(o);
          let cls = "opt" + (n > 1 ? " sata" : ""); if (reveal){ if (okA.includes(o)) cls += " right"; else if (on) cls += " wrongpick"; }
          return `<button class="${cls}" data-act="ng" data-k="${key}" data-i="${o}" aria-pressed="${on}" ${dis}><span class="tx">${esc(q[key][o])}</span></button>`; }).join("")}</div></div>`; };
      return `<div class="bowtie"><div class="bt-side"><div class="eyebrow">Actions to take</div>${slot("act", 0)}${slot("act", 1)}</div><div class="bt-mid"><div class="eyebrow">Condition most likely</div>${slot("cond")}</div><div class="bt-side"><div class="eyebrow">Parameters to monitor</div>${slot("mon", 0)}${slot("mon", 1)}</div></div>
        ${bank("cond", "Condition most likely experiencing", 1)}${bank("act", "Actions to take", 2)}${bank("mon", "Parameters to monitor", 2)}`;
    }
    return "";
  }
  /* extra explanation shown after answering (beyond q.r) */
  function whyHTML(q, a){
    if (q.type === "cloze"){ const li = []; q.opts.forEach((ol, i) => ol.forEach((o, j) => { if (j !== q.a[i]){ const w = q.w[i][ol.slice(0, j).filter((_, x) => x !== q.a[i]).length]; if (w) li.push(`<li><span class="opt-t">${esc(o)}</span> — ${esc(w)}</li>`); } }));
      return li.length ? `<div class="why"><h4>Why the other choices are wrong</h4><ul>${li.join("")}</ul></div>` : ""; }
    if (q.type === "bowtie"){ const li = []; ["cond", "act", "mon"].forEach(k => { const okA = k === "cond" ? [q.condA] : q[k + "A"]; let n = 0; q[k].forEach((o, i) => { if (!okA.includes(i)){ const w = q[k + "W"][n++]; if (w) li.push(`<li><span class="opt-t">${esc(o)}</span> — ${esc(w)}</li>`); } }); });
      return li.length ? `<div class="why"><h4>Why the other choices are wrong</h4><ul>${li.join("")}</ul></div>` : ""; }
    return "";
  }
  /* a tap on [data-act=ng]: returns the new answer */
  function click(b, q, a){
    a = a == null ? blank(q) : JSON.parse(JSON.stringify(a));
    const i = +b.dataset.i;
    if (q.type === "matrix"){ const j = +b.dataset.j; a[i] = a[i] === j ? null : j; }
    else if (q.type === "order"){ const p = a.indexOf(i); if (p >= 0) a.splice(p, 1); else a.push(i); }
    else if (q.type === "highlight"){ a = a.includes(i) ? a.filter(x => x !== i) : a.concat(i); }
    else if (q.type === "bowtie"){ const k = b.dataset.k;
      if (k === "cond") a.cond = a.cond === i ? null : i;
      else { a[k] = a[k].includes(i) ? a[k].filter(x => x !== i) : a[k].concat(i); if (a[k].length > 2) a[k].shift(); } }
    return a;
  }
  function change(el, q, a){ a = a == null ? blank(q) : a.slice(); const v = el.value; a[+el.dataset.i] = v === "" ? null : +v; return a; }
  function setTab(n){ tab = n; }
  /* plain-text summary of an answer, for review lists */
  const scoreText = (q, a) => { const g = grade(q, a); return g.max > 1 ? `${g.pts} of ${g.max} parts right` : ""; };
  return { CASES, ITEMS, NEW, isNew, isNgn, key, LABEL, HINT, layout, blank, answered, grade, caseHTML, view, whyHTML, click, change, setTab, scoreText };
})();
