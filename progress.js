/* ============ READINESS ENGINE (shared by every page) ============
   One progress record per device, used by Study on my own (ready.html), group rooms (index.html) and the home screen.
   Unit of knowledge = one concept (lecture topic + concept), not one question.
     Right + "Know it"  -> up one level. Level 1 -> 2 (mastered) only if 8+ other answers came in between.
     Right + "Think so" -> 3 right "Think so" answers (on different questions) = mastered.
     Right + "Guessing" -> a lucky guess counts like a miss: down one level.
     Wrong              -> back to level 0 and the "Think so" count resets. Wrong + "Know it" = danger zone.
   Group rooms have no confidence buttons, so a right answer there counts as "Think so".
   Every answered question is also kept in a per-question history (qh) so you can see which questions you did.
   Readiness = weighted average over every concept: mastered 100%, learning 50%, else 0. Key concepts count double.
   Needs questions.js loaded first. Everything lives under RP so page scripts can't collide with it. */
const RP = (() => {
  const GAP = 8, THINK = 3, KEY = "pn3ready_v1";
  const isHi = (t, c) => !!(HI[t] && HI[t].includes(c));
  /* ALLQ = classic bank, then NGN-style items (questions.js). QIX = position in ALLQ (used by the move-progress code). */
  const NGNL = typeof NGN === "object" ? NGN : [], ALLQ = BANK.concat(NGNL);
  const BYC = {}, NGNC = {}, QIX = {};
  ALLQ.forEach((q, i) => { QIX[q.id] = i; });
  BANK.forEach(q => { if (q.type === "num") return; const k = q.t + "|" + q.c; (BYC[k] = BYC[k] || []).push(q); });
  NGNL.forEach(q => { const k = q.t + "|" + q.c; (NGNC[k] = NGNC[k] || []).push(q); });
  const Q = id => ALLQ[QIX[id]];
  const EXAM_OF = {}; EXAMS.forEach(e => e.topics.forEach(t => EXAM_OF[t] = e.id));
  const ALL = [];
  EXAMS.forEach(e => e.topics.forEach(t => Object.keys(CONCEPTS[t] || {}).forEach(c => { if (BYC[t + "|" + c]) ALL.push(t + "|" + c); })));
  const TOPICS_IN = [...new Set(ALL.map(k => k.split("|")[0]))];
  const tOf = k => k.split("|")[0], cOf = k => k.split("|")[1];
  const W = k => isHi(tOf(k), cOf(k)) ? 2 : 1;
  const cname = k => (CONCEPTS[tOf(k)] || {})[cOf(k)] || cOf(k);
  const keyOf = q => q.t + "|" + q.c;

  /* ngn: "off" | "mix" (NGN items mixed in) | "only" (NGN items only) */
  function blank(){ return { v: 1, step: 0, c: {}, seen: {}, qh: {}, recent: [], scope: EXAMS.map(e => e.id), scopeT: TOPICS_IN.slice(), len: 25, ngn: "off", stats: { n: 0 } }; }
  function load(){
    try{ const s = JSON.parse(localStorage.getItem(KEY));
      if (s && s.v === 1){ const o = Object.assign(blank(), s);
        if (!s.scopeT) o.scopeT = TOPICS_IN.filter(t => o.scope.includes(EXAM_OF[t]));   // older saves picked whole exams only
        o.qh = o.qh || {}; return o; } }catch(e){}
    return blank();
  }
  let ST = load();
  function save(){ try{ localStorage.setItem(KEY, JSON.stringify(ST)); }catch(e){} }
  /* another tab or page may have written since we loaded: always re-read before changing anything */
  function fresh(){ ST = load(); return ST; }

  /* ---------- scoring ---------- */
  const val = x => !x || x.danger ? 0 : x.lv === 2 ? 1 : x.lv === 1 ? 0.5 : 0;
  function cat(x){ if (!x) return "new"; if (x.danger) return "danger"; return x.lv === 2 ? "mast" : x.lv === 1 ? "learn" : "miss"; }
  function score(keys){ let s = 0, w = 0; keys.forEach(k => { const ww = W(k); w += ww; s += ww * val(ST.c[k]); }); return w ? s / w : 0; }
  function counts(keys){ const o = { mast: 0, learn: 0, miss: 0, danger: 0, new: 0 }; keys.forEach(k => o[cat(ST.c[k])]++); return o; }
  const pct = x => Math.round(x * 100);
  const keysOfExam = id => ALL.filter(k => EXAM_OF[tOf(k)] === id);
  const keysOfTopic = t => ALL.filter(k => tOf(k) === t);
  const ngnMode = () => NGNL.length ? (ST.ngn || "off") : "off";
  const usable = keys => ngnMode() === "only" ? keys.filter(k => NGNC[k]) : keys;    // NGN only: just concepts that have NGN items
  const inScope = () => usable(ALL.filter(k => ST.scopeT.includes(tOf(k))));
  /* questions answered in a topic, newest first: [{q, h:[lastOk, nRight, nWrong, step]}] */
  function doneIn(t){ return Object.keys(ST.qh).map(id => ({ q: Q(id), h: ST.qh[id] })).filter(d => d.q && d.q.t === t).sort((a, b) => b.h[3] - a.h[3]); }
  function doneCount(keys){ const ts = new Set(keys.map(tOf)); let n = 0, ok = 0; Object.keys(ST.qh).forEach(id => { const q = Q(id); if (q && ts.has(q.t)){ n++; if (ST.qh[id][0]) ok++; } }); return { n, ok }; }

  /* ---------- what to ask next ---------- */
  const rand = a => a[Math.floor(Math.random() * a.length)];
  const oldest = (a, f) => a.slice().sort((x, y) => f(ST.c[x]) - f(ST.c[y]))[0];
  const isMast = x => !!(x && x.lv === 2 && !x.danger);
  function nextConcept(pool){
    pool = pool || inScope();
    const step = ST.step, recent = new Set(ST.recent);
    const by = f => pool.filter(k => !recent.has(k) && f(ST.c[k]));
    const danger = by(x => x && x.danger && step - x.last >= 3);
    if (danger.length) return oldest(danger, x => x.last);                          // fix confident mistakes first
    const due = by(x => x && !x.danger && x.lv === 1 && step - x.at >= GAP);
    if (due.length) return oldest(due, x => x.at);                                  // second confirmation
    const missed = by(x => x && !x.danger && x.lv === 0 && step - x.last >= 4);
    const unseen = by(x => !x);
    if (missed.length && (!unseen.length || Math.random() < 0.5)) return oldest(missed, x => x.last);
    if (unseen.length){ const hi = unseen.filter(k => W(k) === 2); return rand(hi.length && Math.random() < 0.6 ? hi : unseen); }
    const rest = by(x => !isMast(x));
    if (rest.length) return oldest(rest, x => x.last);
    const left = pool.filter(k => !isMast(ST.c[k]));                                 // mastered concepts never come back
    return left.length ? oldest(left, x => x ? x.last : 0) : null;
  }
  /* a question for this concept: not the one asked last time, least-asked first */
  function questionFor(k){
    const m = ngnMode(), ng = NGNC[k] || [];
    /* NGN mixed in: 40% of the time, when this concept has NGN items. Case items can stand alone: the chart shows with them. */
    const src = m === "only" && ng.length ? ng : m === "mix" && ng.length && Math.random() < 0.4 ? ng : (BYC[k] || ng);
    const x = ST.c[k], qs = src.filter(q => !x || q.id !== x.lq || src.length === 1);
    const min = Math.min(...qs.map(q => ST.seen[q.id] || 0));
    return rand(qs.filter(q => (ST.seen[q.id] || 0) === min));
  }

  /* ---------- recording an answer ----------
     conf: "know" | "think" | "guess". Returns what changed so the page can explain it. */
  function record(q, ok, conf){
    fresh();
    const k = keyOf(q); if (!BYC[k] && !NGNC[k]) return null;
    const x = ST.c[k] || { lv: 0, at: -99, last: 0, n: 0, danger: false, lq: null, ts: 0 };
    const before = cat(ST.c[k]), wasDanger = x.danger, prev = ST.c[k] ? Object.assign({}, ST.c[k]) : null;
    ST.step++; x.n++; x.last = ST.step; x.lq = q.id; ST.seen[q.id] = (ST.seen[q.id] || 0) + 1; ST.stats.n++;
    const h = ST.qh[q.id] || [0, 0, 0, 0]; h[0] = ok ? 1 : 0; h[ok ? 1 : 2]++; h[3] = ST.step; ST.qh[q.id] = h;
    let note, tone;
    if (ok && conf === "know"){
      x.danger = false;
      if (x.lv === 0){ x.lv = 1; x.at = ST.step; note = wasDanger ? "Fixed! Out of the danger zone. Get it right once more, later, to master it." : "Learning (1 of 2). It'll come back later on a different question; get that right too and it's mastered."; tone = "ok"; }
      else if (x.lv === 1){ if (ST.step - x.at > GAP){ x.lv = 2; note = "Mastered. This concept won't come back in your study queue."; tone = "ok"; } else { note = "Right, but too soon after the last time to count twice. It'll come back after a few other questions."; tone = "amber"; } }
      else { note = "Right. Still mastered."; tone = "ok"; }
    } else if (ok && conf === "think"){
      x.ts = (x.ts || 0) + 1; tone = "amber";
      if (x.lv === 2) note = "Right. Still mastered.";
      else if (x.ts >= THINK){ x.lv = 2; x.danger = false; note = `Mastered: right ${THINK} times while fairly sure. This concept won't come back in your study queue.`; tone = "ok"; }
      else { if (x.lv === 0 && !x.danger){ x.lv = 1; x.at = ST.step; } note = `Right while fairly sure (${x.ts} of ${THINK}). Get it right ${THINK - x.ts} more time${THINK - x.ts === 1 ? "" : "s"} on "I think so" (or once later on "I know it") to master it.`; }
    } else if (ok){
      x.lv = Math.max(0, x.lv - 1); x.ts = 0; if (x.lv === 1) x.at = ST.step;
      note = "Lucky guess. A guess doesn't count as knowing it, so this concept stays in your queue."; tone = "amber";
    } else {
      x.lv = 0; x.ts = 0;
      if (conf === "know"){ x.danger = true; note = "Danger zone: you were sure, but it's wrong. This is the most important kind of miss to fix. It'll come back first."; tone = "bad"; }
      else { note = "Back to Not yet. A fresh question on this concept will come back in a few questions."; tone = "bad"; }
    }
    ST.c[k] = x;
    ST.recent = [k].concat(ST.recent).slice(0, 4);
    save(); changed();
    return { k, ok, conf, note, tone, before, after: cat(x), prev };
  }
  /* "I misread / misclicked": undo the penalty, give no credit. */
  function undo(q, R){
    fresh();
    const k = R.k, p = R.prev ? Object.assign({}, R.prev) : { lv: 0, at: -99, n: 0, danger: false };
    p.last = ST.step; p.lq = q.id; p.n = (ST.c[k] || {}).n || p.n;
    ST.c[k] = p; ST.stats.ov = (ST.stats.ov || 0) + 1;
    const h = ST.qh[q.id]; if (h){ h[0] = 1; h[2] = Math.max(0, h[2] - 1); h[1]++; }
    save(); changed();
    return cat(p);
  }
  /* change listeners (sync uses this to save to the cloud a few seconds after you answer) */
  const subs = []; const changed = () => subs.forEach(f => { try{ f(); }catch(e){} });
  function onChange(f){ subs.push(f); }
  function set(patch){ fresh(); Object.assign(ST, patch); save(); }
  function replace(ns){ ST = ns; save(); changed(); }

  /* ---------- progress code (QR / link / paste / cloud sync) ----------
     PN3R2.<z|t><base64url>: concepts listed by position in ALL, numbers in base 36, then deflate when the browser can.
     After a "|", the per-question history: position in ALLQ, last result, times right, times missed, how long ago.
     Times older than 32 answers ago are rounded to 16 so the code stays small. Fingerprints of ALL and ALLQ guard against
     two devices holding different question-bank versions (the question list is skipped, not refused, if only ALLQ differs). */
const sig = t => { let h = 0; for (let i = 0; i < t.length; i++) h = (h * 31 + t.charCodeAt(i)) >>> 0; return (h % 1679616).toString(36); };
const ALLSIG = sig(ALL.join("~")), BANKSIG = sig(ALLQ.map(q => q.id).join("~"));
const b64u = { enc(u8){ let s = ""; u8.forEach(b => s += String.fromCharCode(b)); return btoa(s).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); },
  dec(t){ t = t.replace(/-/g, "+").replace(/_/g, "/"); const s = atob(t + "===".slice((t.length + 3) % 4)); return Uint8Array.from(s, c => c.charCodeAt(0)); } };
async function pipe(u8, Stream){ return new Uint8Array(await new Response(new Blob([u8]).stream().pipeThrough(new Stream("deflate-raw"))).arrayBuffer()); }
async function pack(withQ){
  fresh(); const s = ST;
  const b = n => Math.max(0, Math.round(n || 0)).toString(36);
  const ago = n => { n = Math.max(0, Math.round(n || 0)); return b(n < 32 ? n : Math.round(n / 16) * 16); };  // exact when recent; older only orders the queue
  const out = [ALLSIG, b(s.step), b(s.stats.n)]; let prev = -1;
  ALL.forEach((k, i) => { const x = s.c[k]; if (!x) return;
    const last = x.last || 0;
    out.push([b(i - prev), x.lv + (x.danger ? 3 : 0), ago(s.step - last), x.lv === 1 ? ago(s.step - x.at) : "", b(x.n)].concat(x.ts && x.lv < 2 ? [b(x.ts)] : []).join("."));
    prev = i; });
  let txt = out.join(",");
  if (withQ !== false){
    const qs = Object.keys(s.qh).map(id => [QIX[id], s.qh[id]]).filter(a => a[0] != null).sort((a, c) => a[0] - c[0]);
    let p = -1;
    txt += "|" + [BANKSIG].concat(qs.map(([i, h]) => { const e = [b(i - p), h[0], b(h[1]), h[2] ? b(h[2]) : "", ago(s.step - h[3])].join("."); p = i; return e; })).join(",");
  }
  const raw = new TextEncoder().encode(txt);
  if (typeof CompressionStream === "function"){ try{ return "PN3R2.z" + b64u.enc(await pipe(raw, CompressionStream)); }catch(e){} }
  return "PN3R2.t" + b64u.enc(raw);
}
async function unpack(code){
  const m = String(code).trim().match(/PN3R2\.([zt])([A-Za-z0-9_-]+)/); if (!m) throw new Error("bad");
  let raw = b64u.dec(m[2]); if (m[1] === "z") raw = await pipe(raw, DecompressionStream);
  const [cpart, qpart] = new TextDecoder().decode(raw).split("|");
  const parts = cpart.split(","), p = n => parseInt(n || "0", 36);
  if (parts[0] !== ALLSIG) throw new Error("version");
  const ns = blank(); ns.step = p(parts[1]); ns.stats.n = p(parts[2]); ns.scope = ST.scope; ns.scopeT = ST.scopeT; ns.len = ST.len; let i = -1;
  parts.slice(3).forEach(e => { const a = e.split("."); i += p(a[0]); const k = ALL[i]; if (!k) throw new Error("bad");
    const lv = +a[1] % 3, last = ns.step - p(a[2]);
    ns.c[k] = { lv, at: lv === 1 ? Math.min(last, ns.step - p(a[3])) : -99, last, n: p(a[4]), danger: +a[1] >= 3, lq: null, ts: p(a[5]) }; });
  if (qpart){ const qp = qpart.split(","); if (qp[0] === BANKSIG){ let j = -1;
    qp.slice(1).forEach(e => { const a = e.split("."); j += p(a[0]); const q = ALLQ[j]; if (!q) return;
      const h = [+a[1], p(a[2]), p(a[3]), ns.step - p(a[4])]; ns.qh[q.id] = h; ns.seen[q.id] = Math.max(1, h[1] + h[2]); }); } }
  return ns;
}

  /* ---------- exam dates: countdown ----------
     when("2026-11-30") -> { label: "Mon, Nov 30", days, left: "in 3 days" | "tomorrow" | "today" | null (past) } */
  function when(iso){
    const m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(iso || ""); if (!m) return null;
    const d = new Date(+m[1], +m[2] - 1, +m[3]), t = new Date(); t.setHours(0, 0, 0, 0);
    const days = Math.round((d - t) / 86400000);
    return { date: d, days, label: d.toLocaleDateString(undefined, { weekday: "short", month: "short", day: "numeric" }),
      left: days < 0 ? null : days === 0 ? "today" : days === 1 ? "tomorrow" : `in ${days} days` };
  }
  const examWhen = id => when(id === "final" ? (typeof FINAL_DATE === "string" ? FINAL_DATE : "") : ((EXAMS.find(e => e.id === id) || {}).date || ""));
  /* small pill: "Mon, Nov 30 · in 3 days"; amber inside a week, red on the day; past exams show just the date */
  function countdownPill(id, short){
    const w = examWhen(id); if (!w) return "";
    const tone = w.left == null ? "" : w.days === 0 ? "bad" : w.days <= 7 ? "amber" : "accent";
    return `<span class="pill ${tone}" title="${w.label}">${short && w.left ? w.left : w.label + (w.left ? " · " + w.left : "")}</span>`;
  }
  /* the next exam (or the Final) that hasn't happened yet */
  function nextExam(){
    const ids = EXAMS.map(e => e.id).concat("final").map(id => [id, examWhen(id)]).filter(([, w]) => w && w.left);
    ids.sort((a, b) => a[1].days - b[1].days); return ids.length ? { id: ids[0][0], name: ids[0][0] === "final" ? "Final" : EXAMS.find(e => e.id === ids[0][0]).name, w: ids[0][1] } : null;
  }

  return { when, examWhen, countdownPill, nextExam, GAP, THINK, KEY, ALL, ALLQ, Q, NGNL, NGNC, ngnMode, usable, BYC, QIX, EXAM_OF, TOPICS_IN, tOf, cOf, W, cname, keyOf, isHi,
    get ST(){ return ST; }, blank, load, save, fresh, set, replace,
    val, cat, score, counts, pct, keysOfExam, keysOfTopic, inScope, doneIn, doneCount, isMast,
    nextConcept, questionFor, record, undo, onChange, pack, unpack, ALLSIG };
})();
