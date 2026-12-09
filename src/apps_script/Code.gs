/* Study Room · Google Apps Script backend (paste this whole file into Extensions > Apps Script of the Google Sheet).
   Tabs in the Sheet (created automatically):
     Who's studying   – one row per person: times studied, questions answered, last studied (updates itself)
     Question reports – "Report a problem with this question" (type anything in "done?" when it's fixed)
     Sync             – each person's saved progress under their name + PIN (the PIN is stored only as a hash).
                        To reset someone's PIN: type  reset  in their "PIN reset" cell. You never see or choose a PIN:
                        the next time they sign in, the PIN they type becomes their new PIN, their progress loads, and
                        the cell clears itself. Until then, their already-signed-in devices are asked to sign in again.
     Sessions         – the raw study log behind "Who's studying" (name, mode, room, question count; never scores)
     Rooms            – group rooms that are open right now
   Change ADMIN_PASSWORD below before deploying. It unlocks the admin page (Who's studying + question reports). */

const ADMIN_PASSWORD = "CHANGE-ME";

/* ---------- helpers ---------- */
function sheet_(name, header, pos){
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(name);
  if (!sh){ sh = ss.insertSheet(name, pos == null ? ss.getSheets().length : pos); sh.getRange(1, 1, 1, header.length).setValues([header]).setFontWeight("bold"); sh.setFrozenRows(1); }
  else if (sh.getRange(1, 1, 1, header.length).getValues()[0].join("|") !== header.join("|")) sh.getRange(1, 1, 1, header.length).setValues([header]).setFontWeight("bold");   // older version of this tab
  return sh;
}
const SYNC_HDR = ["key", "name", "pinHash", "code", "answers", "savedAt", "PIN reset (type reset)"];
function syncSheet_(){ return sheet_("Sync", SYNC_HDR); }
/* the owner typed "reset" in this person's PIN reset cell */
const resetPending_ = (sh, row) => /\breset\b/i.test(sh.getRange(row, 7).getDisplayValue());
function json_(o){ return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function hash_(s){ return Utilities.base64Encode(Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, s, Utilities.Charset.UTF_8)); }
const normName_ = n => String(n || "").trim().replace(/\s+/g, " ").slice(0, 40);
const keyName_ = n => normName_(n).toLowerCase();
const cleanPin_ = p => String(p || "").replace(/\D/g, "").slice(0, 8);
/* find a row whose column `col` (1-based) equals value; returns row number or 0 */
function findRow_(sh, col, value){
  const n = sh.getLastRow(); if (n < 2) return 0;
  const vals = sh.getRange(2, col, n - 1, 1).getValues();
  for (let i = 0; i < vals.length; i++) if (String(vals[i][0]) === String(value)) return i + 2;
  return 0;
}
/* slow down PIN guessing: 8 wrong PINs for a name in 15 minutes locks that name for 15 minutes */
function tooMany_(name){ return Number(CacheService.getScriptCache().get("bad_" + keyName_(name)) || 0) >= 8; }
function badPin_(name){ const c = CacheService.getScriptCache(), k = "bad_" + keyName_(name); c.put(k, String(Number(c.get(k) || 0) + 1), 900); }

/* ---------- sync: load ---------- */
function load_(p){
  const name = normName_(p.name), pin = cleanPin_(p.pin);
  if (!name || pin.length < 4) return { ok: false, err: "missing" };
  const sh = syncSheet_();
  const row = findRow_(sh, 1, keyName_(name));
  if (!row) return { ok: true, found: false };
  const key = keyName_(name);
  if (resetPending_(sh, row)){
    /* only a real sign-in (fresh=1) sets the new PIN; a device still holding the old PIN is told to sign in again */
    if (p.fresh !== "1") return { ok: false, err: "reset" };
    const lock = LockService.getScriptLock(); lock.waitLock(20000);
    try{ if (resetPending_(sh, row)){ sh.getRange(row, 3).setValue(hash_(key + "|" + pin)); sh.getRange(row, 7).setValue(""); CacheService.getScriptCache().remove("bad_" + key); } }
    finally{ lock.releaseLock(); }
    const r = sh.getRange(row, 1, 1, 6).getValues()[0];
    return { ok: true, found: true, reset: true, name: r[1], code: r[3], n: Number(r[4]) || 0, ts: Number(r[5]) || 0 };
  }
  if (tooMany_(name)) return { ok: false, err: "locked" };
  const r = sh.getRange(row, 1, 1, 6).getValues()[0];
  if (r[2] !== hash_(key + "|" + pin)){ badPin_(name); return { ok: false, err: "pin" }; }
  return { ok: true, found: true, name: r[1], code: r[3], n: Number(r[4]) || 0, ts: Number(r[5]) || 0 };
}
/* ---------- sync: save (creates the account on first save) ---------- */
function save_(p){
  const name = normName_(p.name), pin = cleanPin_(p.pin);
  if (!name || pin.length < 4 || !p.code) return { ok: false, err: "missing" };
  if (String(p.code).length > 45000) return { ok: false, err: "big" };
  const sh = syncSheet_();
  const key = keyName_(name), ph = hash_(key + "|" + pin), ts = Date.now();
  const row = findRow_(sh, 1, key);
  if (row){
    if (resetPending_(sh, row)) return { ok: false, err: "reset" };
    if (tooMany_(name)) return { ok: false, err: "locked" };
    if (sh.getRange(row, 3).getValue() !== ph){ badPin_(name); return { ok: false, err: "pin" }; }
    sh.getRange(row, 2, 1, 5).setValues([[name, ph, String(p.code), Number(p.n) || 0, ts]]);
  } else sh.appendRow([key, name, ph, String(p.code), Number(p.n) || 0, ts]);
  return { ok: true, ts };
}

/* ---------- study log + rooms (sent by the site, no reply needed) ---------- */
function study_(p){
  const sh = sheet_("Sessions", ["sid", "name", "mode", "room", "questions", "updated"]);
  const row = findRow_(sh, 1, p.sid), vals = [[String(p.sid), normName_(p.name) || "?", String(p.mode || ""), String(p.room || ""), Number(p.q) || 0, new Date()]];
  if (row) sh.getRange(row, 1, 1, 6).setValues(vals); else sh.appendRow(vals[0]);
  summary_();
}
/* "Who's studying": rebuilt from Sessions after each update */
function summary_(){
  const by = {}, now = Date.now();
  sheet_("Sessions", ["sid", "name", "mode", "room", "questions", "updated"]).getDataRange().getValues().slice(1).forEach(r => {
    const k = keyName_(r[1]); if (!k) return;
    const t = new Date(r[5]).getTime() || 0, x = by[k] = by[k] || { name: normName_(r[1]), times: 0, q: 0, last: 0, modes: {} };
    x.times++; x.q += Number(r[4]) || 0; if (t > x.last){ x.last = t; x.name = normName_(r[1]); } if (r[2]) x.modes[r[2]] = 1; });
  const rows = Object.keys(by).map(k => by[k]).sort((a, b) => b.last - a.last)
    .map(x => [x.name, x.times, x.q, new Date(x.last), now - x.last < 10 * 60 * 1000 ? "yes" : "", Object.keys(x.modes).join(", ")]);
  const sh = sheet_("Who's studying", ["Name", "Times studied", "Questions answered", "Last studied", "Studying now", "How they study"], 0);
  if (sh.getLastRow() > 1) sh.getRange(2, 1, sh.getLastRow() - 1, 6).clearContent();
  if (rows.length){ sh.getRange(2, 1, rows.length, 6).setValues(rows); sh.getRange(2, 4, rows.length, 1).setNumberFormat("ddd mmm d, h:mm am/pm"); }
}
function room_(p){
  const sh = sheet_("Rooms", ["rid", "room", "host", "people", "closed", "updated"]);
  const row = findRow_(sh, 1, p.rid), vals = [[String(p.rid), String(p.room || ""), normName_(p.host), (p.people || []).map(normName_).join(", "), p.closed ? "yes" : "", new Date()]];
  if (row) sh.getRange(row, 1, 1, 6).setValues(vals); else sh.appendRow(vals[0]);
}
const FLAG_HDR = ["When", "Lecture", "Question", "Correct answer", "What looks wrong", "From", "Question id", "done?"];
function flag_(p){
  const sh = sheet_("Question reports", FLAG_HDR, 1);
  sh.appendRow([new Date(), String(p.lecture || ""), String(p.stem || "").slice(0, 500), String(p.ans || "").slice(0, 400), String(p.note || "").slice(0, 600), normName_(p.name), String(p.qid || ""), ""]);
}

/* ---------- admin page data ---------- */
function admin_(){
  const out = { ok: true, rooms: [], people: [], flags: [] }, now = Date.now();
  const rs = sheet_("Rooms", ["rid", "room", "host", "people", "closed", "updated"]).getDataRange().getValues().slice(1);
  rs.forEach(r => { if (!r[4] && now - new Date(r[5]).getTime() < 10 * 60 * 1000) out.rooms.push({ room: r[1], host: r[2], people: r[3] ? String(r[3]).split(", ") : [] }); });
  const by = {};
  sheet_("Sessions", ["sid", "name", "mode", "room", "questions", "updated"]).getDataRange().getValues().slice(1).forEach(r => {
    const k = keyName_(r[1]); by[k] = by[k] || { name: normName_(r[1]), times: 0, questions: 0 }; by[k].times++; by[k].questions += Number(r[4]) || 0; });
  out.people = Object.keys(by).map(k => by[k]);
  const fs = sheet_("Question reports", FLAG_HDR, 1).getDataRange().getValues().slice(1);
  out.flags = fs.filter(r => !r[7]).slice(-50).reverse().map(r => ({ when: new Date(r[0]).getTime(), lecture: r[1], stem: r[2], ans: r[3], note: r[4], from: r[5], qid: r[6] }));
  return out;
}

/* ---------- entry points ---------- */
function doGet(e){
  const p = (e && e.parameter) || {};
  try{
    if (p.k === "load") return json_(load_(p));
    if (p.pw != null) return json_(String(p.pw) === ADMIN_PASSWORD && ADMIN_PASSWORD !== "CHANGE-ME" ? admin_() : { ok: false });
    return json_({ ok: true, hello: "Study Room" });
  }catch(err){ return json_({ ok: false, err: "server" }); }
}
function doPost(e){
  let p = {}; try{ p = JSON.parse(e.postData.contents); }catch(err){ return json_({ ok: false, err: "bad" }); }
  const lock = LockService.getScriptLock(); lock.waitLock(20000);
  try{
    if (p.k === "save") return json_(save_(p));
    if (p.k === "study") study_(p); else if (p.k === "room") room_(p); else if (p.k === "flag") flag_(p);
    return json_({ ok: true });
  }catch(err){ return json_({ ok: false, err: "server" }); }
  finally{ lock.releaseLock(); }
}
