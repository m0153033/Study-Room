/* ============ CLOUD SYNC (name + PIN) ============
   SYNC_URL is the Google Apps Script web app (src/apps_script/Code.gs) that writes to Mindy's Google Sheet.
   The same address also receives the study log and room list for the admin page, and question reports.
   Sync: your progress code (RP.pack) is saved under your name + PIN a few seconds after each answer, and loaded when
   any page opens. If both this device and the cloud changed, the one with more answers wins.
   Needs progress.js loaded first. With SYNC_URL empty, everything here quietly does nothing. */
const SYNC_URL = "https://script.google.com/macros/s/AKfycbwg0UYKeIeKEab721Bi87EVlYlILb6Ipdf3F8O-PIZsi2zF0iv8iZyN-jSL88DbFOPgzQ/exec";
const SYNC = (() => {
  const K = "pn3sync", available = !!SYNC_URL;
  const rd = () => { try{ return JSON.parse(localStorage.getItem(K)) || null; }catch(e){ return null; } };
  const wr = v => { try{ v ? localStorage.setItem(K, JSON.stringify(v)) : localStorage.removeItem(K); }catch(e){} };
  let C = rd(), applying = false, timer = null, busy = false, again = false;
  const S = { status: C ? "idle" : "off", msg: "", at: C && C.at || 0 };
  const subs = [], pulled = [];
  const emit = () => subs.forEach(f => { try{ f(S); }catch(e){} });
  const set = (status, msg) => { S.status = status; S.msg = msg || ""; emit(); };
  async function get(params){ const r = await fetch(SYNC_URL + "?" + new URLSearchParams(Object.assign({ t: Date.now() }, params))); return r.json(); }
  async function post(o, keepalive){ const r = await fetch(SYNC_URL, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify(o), keepalive: !!keepalive }); return r.json(); }
  const ERR = { pin: "That PIN doesn't match the one saved with this name.", locked: "Too many wrong PINs. Wait 15 minutes and try again.", missing: "Type your name and a PIN of at least 4 numbers.", big: "Your progress is too big to save. Tell Claude.", server: "The sync server had a problem. Try again in a minute." };
  const errText = r => r && r.err === "reset" ? "Your PIN was reset. Sign out, then sign in again and type a new PIN. Your progress is safe."
    : r && r.err === "pin" && C ? "Your PIN doesn't match anymore (it may have been reset). Sign out on this device, then sign in again with your new PIN."
    : ERR[r && r.err] || "Couldn't reach the sync server. Check your internet.";

  async function push(){
    if (!available || !C) return;
    if (busy){ again = true; return; }
    busy = true; set("saving");
    try{
      const st = RP.fresh(), code = await RP.pack();
      const r = await post({ k: "save", name: C.name, pin: C.pin, code, n: st.stats.n });
      if (r && r.ok){ C.ts = r.ts; C.dirty = false; C.at = Date.now(); S.at = C.at; wr(C); set("saved"); }
      else set("error", errText(r));
    }catch(e){ set("offline", "Saved on this device. It'll sync when you're back online."); }
    busy = false; if (again){ again = false; push(); }
  }
  function soon(){ clearTimeout(timer); timer = setTimeout(push, 2500); }
  async function apply(code){
    const ns = await RP.unpack(code);
    applying = true; try{ RP.replace(ns); } finally{ applying = false; }
    pulled.forEach(f => { try{ f(); }catch(e){} });
  }
  /* on page open: take the cloud copy if it's newer, or send ours if we changed while offline */
  async function pull(){
    if (!available || !C) return;
    set("saving", "Checking for progress from your other devices…");
    try{
      const r = await get({ k: "load", name: C.name, pin: C.pin });
      if (!r || !r.ok){ set("error", errText(r)); return; }
      if (!r.found){ await push(); return; }
      if (r.ts > (C.ts || 0)){
        if (C.dirty && RP.fresh().stats.n > r.n){ await push(); return; }
        try{ await apply(r.code); }catch(e){ set("error", e && e.message === "version" ? "Your other device has a different version of the questions. Refresh that page, then open this one again." : "Couldn't read the saved progress."); return; }
        C.ts = r.ts; C.dirty = false; C.at = Date.now(); S.at = C.at; wr(C); set("saved");
      } else if (C.dirty) await push();
      else set("saved");
    }catch(e){ set("offline", "Offline. Your progress is saved on this device."); }
  }
  /* first time on a device: returns a message for the page, or throws an Error with a message to show */
  async function connect(name, pin){
    name = String(name || "").trim(); pin = String(pin || "").replace(/\D/g, "");
    if (!name || pin.length < 4) throw new Error(ERR.missing);
    let r; try{ r = await get({ k: "load", name, pin, fresh: 1 }); }catch(e){ throw new Error("Couldn't reach the sync server. Check your internet."); }
    if (!r || !r.ok) throw new Error(errText(r));
    const local = RP.fresh().stats.n;
    C = { name, pin, ts: 0, dirty: false, at: 0 }; wr(C);
    if (!r.found){ await push(); return `You're signed in as ${name}. Your progress now saves to your account. On your other devices, sign in with the same name and PIN.`; }
    if (local > r.n && !confirm(`This device has ${local} answers, and your saved progress has ${r.n}.\n\nOK = keep this device's progress (it replaces the saved copy).\nCancel = load the saved progress onto this device.`)){ /* fall through to load */ }
    else if (local > r.n){ C.dirty = true; wr(C); await push(); return `You're signed in. This device's progress (${local} answers) is now your saved copy.`; }
    try{ await apply(r.code); }catch(e){ throw new Error("Your saved progress is from a different version of the questions. Refresh the page and try again."); }
    C.ts = r.ts; C.at = Date.now(); S.at = C.at; wr(C); set("saved");
    return r.reset ? `Your new PIN is set: use the PIN you just typed from now on. Loaded your progress (${r.n} answers).` : `You're signed in. Loaded your progress (${r.n} answers).`;
  }
  function disconnect(){ C = null; wr(null); set("off"); }
  const nick = () => { try{ return JSON.parse(localStorage.getItem("pn3e4_nick")) || ""; }catch(e){ return ""; } };
  const who = () => (C && C.name) || nick() || "No name given";
  /* the right answer in words, for the report sheet */
  function ansText(q){
    if (q.o){ const k = Array.isArray(q.a) ? q.a : [q.a]; return k.map(i => q.o[i]).join(" / "); }
    if (q.type === "matrix") return q.rows.map((r, i) => r + " → " + q.cols[q.a[i]]).join("; ");
    if (q.type === "cloze") return q.opts.map((o, i) => o[q.a[i]]).join(" / ");
    if (q.type === "order") return q.items.map((x, i) => (i + 1) + ". " + x).join(" ");
    if (q.type === "highlight") return q.segs.filter(s => s[1] === 2).map(s => s[0]).join(" / ");
    if (q.type === "bowtie") return `${q.cond[q.condA]} | do: ${q.actA.map(i => q.act[i]).join(", ")} | monitor: ${q.monA.map(i => q.mon[i]).join(", ")}`;
    return "";
  }
  async function flag(q, note){
    if (!available) return false;
    try{ await post({ k: "flag", qid: q.id, stem: q.q, note: note || "", name: who(), lecture: (typeof TOPICS === "object" && TOPICS[q.t]) || q.t, ans: ansText(q) }); return true; }catch(e){ return false; }
  }
  /* study log for "Who's studying" (Study on my own and the Practice exam; group rooms log their own): name, mode, question count only */
  function track(mode){
    if (!available || typeof RP !== "object") return;
    let pid = null; try{ pid = JSON.parse(localStorage.getItem("pn3e4_pid")); }catch(e){}
    if (!pid){ pid = "p" + Math.random().toString(36).slice(2, 12); try{ localStorage.setItem("pn3e4_pid", JSON.stringify(pid)); }catch(e){} }
    const sid = pid + "~" + Date.now().toString(36); let n = 0, sent = 0, t = null;
    const send = beacon => { if (n === sent) return; sent = n; const body = JSON.stringify({ k: "study", sid, name: who(), mode, room: "", q: n });
      try{ if (beacon && navigator.sendBeacon){ navigator.sendBeacon(SYNC_URL, new Blob([body], { type: "text/plain" })); return; } }catch(e){}
      fetch(SYNC_URL, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" }, body, keepalive: true }).catch(() => {}); };
    RP.onChange(() => { if (applying) return; n++; clearTimeout(t); t = setTimeout(send, 4000); });
    document.addEventListener("visibilitychange", () => { if (document.visibilityState === "hidden"){ clearTimeout(t); send(true); } });
  }
  if (available && typeof RP === "object"){
    RP.onChange(() => { if (applying || !C) return; C.dirty = true; wr(C); soon(); });
    document.addEventListener("visibilitychange", () => { if (document.visibilityState === "hidden" && C && C.dirty){ clearTimeout(timer); push(); } });
    window.addEventListener("storage", e => { if (e.key === K) C = rd(); });
  }
  return { available, get on(){ return !!C; }, get name(){ return C ? C.name : ""; }, state: S, onStatus(f){ subs.push(f); }, onPull(f){ pulled.push(f); }, pull, push, connect, disconnect, flag, track };
})();
