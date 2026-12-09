/* Study Room · Google Apps Script backend (paste this whole file into Extensions > Apps Script of the Google Sheet).
   It does three jobs, all stored in tabs of the same Sheet (created automatically):
     Sync      – each person's progress, saved under their name + PIN (the PIN is stored only as a hash)
     Sessions  – study log for the admin page (name, mode, room, how many questions; never scores)
     Rooms     – group rooms that are open right now
     Flags     – "this question looks wrong" reports
   Change ADMIN_PASSWORD below before deploying. It unlocks the admin page (Who's studying + question reports). */

const ADMIN_PASSWORD = "CHANGE-ME";

/* ---------- helpers ---------- */
function sheet_(name, header){
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(name);
  if (!sh){ sh = ss.insertSheet(name); sh.appendRow(header); sh.setFrozenRows(1); }
  return sh;
}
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
  if (tooMany_(name)) return { ok: false, err: "locked" };
  const sh = sheet_("Sync", ["key", "name", "pinHash", "code", "answers", "savedAt"]);
  const row = findRow_(sh, 1, keyName_(name));
  if (!row) return { ok: true, found: false };
  const r = sh.getRange(row, 1, 1, 6).getValues()[0];
  if (r[2] !== hash_(keyName_(name) + "|" + pin)){ badPin_(name); return { ok: false, err: "pin" }; }
  return { ok: true, found: true, name: r[1], code: r[3], n: Number(r[4]) || 0, ts: Number(r[5]) || 0 };
}
/* ---------- sync: save (creates the account on first save) ---------- */
function save_(p){
  const name = normName_(p.name), pin = cleanPin_(p.pin);
  if (!name || pin.length < 4 || !p.code) return { ok: false, err: "missing" };
  if (String(p.code).length > 45000) return { ok: false, err: "big" };
  if (tooMany_(name)) return { ok: false, err: "locked" };
  const sh = sheet_("Sync", ["key", "name", "pinHash", "code", "answers", "savedAt"]);
  const key = keyName_(name), ph = hash_(key + "|" + pin), ts = Date.now();
  const row = findRow_(sh, 1, key);
  if (row){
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
}
function room_(p){
  const sh = sheet_("Rooms", ["rid", "room", "host", "people", "closed", "updated"]);
  const row = findRow_(sh, 1, p.rid), vals = [[String(p.rid), String(p.room || ""), normName_(p.host), (p.people || []).map(normName_).join(", "), p.closed ? "yes" : "", new Date()]];
  if (row) sh.getRange(row, 1, 1, 6).setValues(vals); else sh.appendRow(vals[0]);
}
function flag_(p){
  const sh = sheet_("Flags", ["when", "question id", "question", "note", "from", "done?"]);
  sh.appendRow([new Date(), String(p.qid || ""), String(p.stem || "").slice(0, 400), String(p.note || "").slice(0, 600), normName_(p.name), ""]);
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
  const fs = sheet_("Flags", ["when", "question id", "question", "note", "from", "done?"]).getDataRange().getValues().slice(1);
  out.flags = fs.filter(r => !r[5]).slice(-50).reverse().map(r => ({ when: new Date(r[0]).getTime(), qid: r[1], stem: r[2], note: r[3], from: r[4] }));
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
