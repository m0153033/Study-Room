T = "e3w82"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("terms", "A client's heart failure worsens his kidney function, and the failing kidneys in turn worsen his heart failure. Which term describes this?",
  ["*Cardiorenal syndrome",
   "Uremic frost || Urea crystals on the skin",
   "Azotemia || Nitrogen waste in the blood",
   "Hydronephrosis || Kidney swelling from backed-up urine"],
  "Cardiorenal syndrome: heart dysfunction impairs the kidneys and kidney dysfunction impairs the heart.")

q("aki", "A nurse reviews four hospitalized clients. Which client is at risk for INTRARENAL acute kidney injury?",
  ["*Client who just received a nephrotoxic medication",
   "Client who hemorrhaged during surgery || Prerenal",
   "Older man with BPH who cannot void || Postrenal",
   "Client with severe dehydration from vomiting || Prerenal"],
  "Intrarenal = direct damage to kidney tissue (nephrotoxic drugs, IV contrast). Prerenal = low blood flow. Postrenal = blocked outflow.")

q("aki", "A nurse explains the three types of AKI to a nursing student. Which statement by the nurse is accurate?",
  ["*'In prerenal AKI, the problem starts outside the kidney.'",
   "'Postrenal AKI is caused by direct tubular damage.' || Postrenal is blocked outflow",
   "'Intrarenal AKI is caused by blocked urine outflow.' || Intrarenal is tissue damage",
   "'Prerenal AKI is usually caused by IV contrast dye.' || Contrast is intrarenal"],
  "Prerenal: decreased blood flow (dehydration, hemorrhage, burns, shock). Intrarenal: direct kidney damage (nephrotoxins, contrast). Postrenal: blocked outflow (BPH, stones, malignancy).")

q("akiphase", "A client with AKI has been oliguric for 10 days. Which finding shows the client is moving into the recovery phase?",
  ["*Urine output rising as GFR improves",
   "Worsening oliguria and azotemia || Maintenance phase",
   "Developing metabolic acidosis || Maintenance phase",
   "Increasing fluid retention || Maintenance phase"],
  "Maintenance: GFR drops, oliguria, azotemia, fluid retention, acidosis (often 1–2 weeks). Recovery: GFR gradually returns and diuresis can occur; may take up to a year.")

q("akiassess", "A 78-year-old client with diabetes is scheduled for a CT scan with contrast. What should the nurse check before the scan?",
  ["*Kidney function results",
   "A fasting lipid panel || Not related to contrast risk",
   "Thyroid hormone levels || Not related to contrast risk",
   "A bone density result || Not related to contrast risk"],
  "Older age and diabetes raise AKI risk, and contrast is nephrotoxic; assess kidney function before contrast imaging.")

q("akiassess", "A nurse takes a history from a client admitted with possible AKI. Which question best helps identify a risk factor?",
  ["*'Have you taken ibuprofen or other NSAIDs lately?'",
   "'Do you take a daily multivitamin each morning?' || Not a listed risk",
   "'How many hours do you usually sleep at night?' || Not a listed risk",
   "'Do you prefer showers or baths at home?' || Not a listed risk"],
  "AKI risks: older age, diabetes, CKD, surgery, shock, dehydration; review NSAIDs, antibiotics and contrast.")

q("akitx", "Which finding in a client with AKI indicates a need for renal replacement therapy?",
  ["*Symptomatic uremia with confusion and nausea",
   "Potassium of 5.2 mEq/L || RRT threshold is above 6.5",
   "Arterial pH of 7.30 || Severe acidosis is pH under 7.1",
   "Mild ankle edema with clear lungs || Not overload inhibiting perfusion"],
  "RRT for symptomatic uremia, K+ >6.5, severe acidosis (pH <7.1) or fluid overload that inhibits tissue perfusion.")

q("ckd", "A client's GFR is 62 mL/min/1.73 m². Which CKD stage should the nurse document?",
  ["*Stage 2",
   "Stage 1 || Stage 1 is 90 or above",
   "Stage 3a || Stage 3a is 45–59",
   "Stage 3b || Stage 3b is 30–44"],
  "Stage 1 ≥90; 2: 60–89; 3a: 45–59; 3b: 30–44; 4: 15–29; 5: <15 (ESKD).")

q("ckdsys", "A client with CKD has had three infections in the past few months and asks why. Which explanation by the nurse is accurate?",
  ["*'CKD lowers your body's ability to fight infection.'",
   "'Your kidneys are making too much erythropoietin.' || EPO decreases in CKD",
   "'Your platelets are working better than normal.' || Platelet function is impaired",
   "'Extra activated vitamin D weakens your immunity.' || Not a listed effect"],
  "Hematologic effects of CKD: anemia (low EPO), impaired platelet function (bleeding) and reduced immunity (infection).")

q("ckdcare", "A client with CKD is on a fluid restriction. Which items count toward the daily fluid limit? " + SATA,
  ["*Soup",
   "*Ice pops",
   "*A glass of juice",
   "Plain crackers || Not a fluid-containing food",
   "Dry toast || Not a fluid-containing food"],
  "The renal diet includes a fluid restriction that counts fluid-containing foods, plus limits on sodium, potassium and phosphorus.")

q("ckdcare", "A nurse reviews daily assessment data for a client with CKD. Which finding should the nurse report?",
  ["*New crackles with a weight gain since yesterday",
   "Weight unchanged from the day before || Stable",
   "Clear lung sounds in all fields || Normal",
   "Alert and oriented, same as baseline || Stable mental status"],
  "CKD nursing care: daily weights, strict I&O, assess crackles and edema, mental status, BP; crackles with weight gain suggest fluid overload.")

q("ckdmed", "A client with CKD no longer makes urine and asks why his furosemide was stopped. Which explanation by the nurse is accurate?",
  ["*'Diuretics only work while the kidneys still make urine.'",
   "'Furosemide is now used to raise your blood count.' || Epoetin alfa treats anemia",
   "'Diuretics are stopped to raise your potassium.' || Not the reason",
   "'Furosemide is only needed after dialysis starts.' || Needs urine production"],
  "Loop or thiazide diuretics increase urine output to manage overload only while elimination is still present.")

q("hd", "After hemodialysis, a client's AV fistula needle site keeps bleeding despite pressure. Which action should the nurse take?",
  ["*Report the uncontrolled bleeding immediately",
   "Document it as an expected finding || Uncontrolled bleeding is reported",
   "Take a BP in the fistula arm to check flow || No BP in the access arm",
   "Remove the dressing and leave the site open || Doesn't control bleeding"],
  "Report absent thrill/bruit or uncontrolled bleeding immediately. Heparin is often used during HD, so watch for bleeding.")

q("hd", "A nurse teaches a client with a new right-arm AV fistula. Which client statement shows understanding?",
  ["*'No one should take my blood pressure in my right arm.'",
   "'My lab work can be drawn from my right arm.' || No needles in the access arm",
   "'A whooshing sound means my fistula is clotted.' || A bruit means it's patent",
   "'I should take my BP pill right before dialysis.' || BP meds are held before HD"],
  "The access is a lifeline: no BP, needles or IVs in the access arm. A thrill and bruit mean patency. Antihypertensives are held before hemodialysis as ordered.")

q("pd", "A client is starting continuous ambulatory peritoneal dialysis at home. Which teaching point is correct?",
  ["*'Use sterile technique when caring for the catheter.'",
   "'Check your catheter each day for a thrill and bruit.' || That is AV fistula care",
   "'PD has more diet limits than hemodialysis does.' || PD has fewer restrictions",
   "'An AV fistula must be placed before you start.' || PD uses an abdominal catheter"],
  "PD: peritoneum is the membrane, abdominal catheter, sterile technique, record inflow/dwell/outflow, fewer diet and fluid restrictions, strict schedule; peritonitis is the key risk.")

q("wilms", "The parents of a 3-year-old with an abdominal mass ask which test will confirm whether it is a Wilms tumor. Which response by the nurse is accurate?",
  ["*'A biopsy confirms the diagnosis.'",
   "'Feeling the mass by hand confirms it.' || Never palpate the abdomen",
   "'A urinalysis alone confirms it.' || Labs support but don't confirm",
   "'A contrast pyelogram confirms it.' || Not a listed test"],
  "Wilms workup: abdominal ultrasound, CT/MRI, labs (CBC, renal, LFTs, UA, coags); biopsy confirms.")

q("wilms", "A 4-year-old is admitted with a suspected Wilms tumor. Which order should the nurse question?",
  ["*Palpate the abdomen daily to track mass size",
   "Monitor blood pressure every 4 hours || Hypertension can occur",
   "Abdominal ultrasound in the morning || A listed test",
   "Check urine for blood || Hematuria can occur"],
  "Suspected Wilms tumor: NEVER palpate the abdomen. Findings include abdominal mass, hematuria and hypertension; ultrasound, CT and biopsy are used.")

q("rcc", "A client has a large renal cell carcinoma and is a good surgical candidate. Which treatment should the nurse anticipate?",
  ["*Nephrectomy",
   "Cryoablation || For tumors under 4 cm or non-surgical candidates",
   "Transurethral resection || A prostate procedure",
   "Shock wave lithotripsy || A kidney stone treatment"],
  "Nephrectomy (partial, total, radical) is emphasized for RCC; arterial embolization may precede surgery. Ablation preserves the kidney for tumors <4 cm or non-surgical candidates.")

q("rcc", "A nurse assesses a client with suspected renal cell carcinoma. Which manifestations should the nurse expect? " + SATA,
  ["*Hematuria",
   "*Flank pain",
   "*Fatigue",
   "*Weight loss",
   "Lanugo || An anorexia finding",
   "Painless jaundice || Not an RCC finding"],
  "RCC: hematuria, flank pain and abdominal mass; also fatigue, fever, anemia and weight loss.")

q("bladder", "A nurse reviews the occupational history of four clients. Which client has a work-related risk factor for bladder cancer?",
  ["*A mechanic exposed to diesel exhaust every day",
   "An office worker who sits at a desk all day || Not a listed risk",
   "A teacher who drinks plenty of water || Not a listed risk",
   "A librarian who walks to work daily || Not a listed risk"],
  "Bladder cancer risks: smoking (greatest), toxic gas/diesel, chemicals, certain drugs, schistosomiasis, recurrent UTI, radiation.")
