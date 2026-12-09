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
    save();
    return { k, ok, conf, note, tone, before, after: cat(x), prev };
  }
  /* "I misread / misclicked": undo the penalty, give no credit. */
  function undo(q, R){
    fresh();
    const k = R.k, p = R.prev ? Object.assign({}, R.prev) : { lv: 0, at: -99, n: 0, danger: false };
    p.last = ST.step; p.lq = q.id; p.n = (ST.c[k] || {}).n || p.n;
    ST.c[k] = p; ST.stats.ov = (ST.stats.ov || 0) + 1;
    const h = ST.qh[q.id]; if (h){ h[0] = 1; h[2] = Math.max(0, h[2] - 1); h[1]++; }
    save();
    return cat(p);
  }
  function set(patch){ fresh(); Object.assign(ST, patch); save(); }
  function replace(ns){ ST = ns; save(); }

  return { GAP, THINK, KEY, ALL, ALLQ, Q, NGNL, NGNC, ngnMode, usable, BYC, QIX, EXAM_OF, TOPICS_IN, tOf, cOf, W, cname, keyOf, isHi,
    get ST(){ return ST; }, blank, load, save, fresh, set, replace,
    val, cat, score, counts, pct, keysOfExam, keysOfTopic, inScope, doneIn, doneCount, isMast,
    nextConcept, questionFor, record, undo };
})();
