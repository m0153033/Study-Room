T = "e3w82"; SET = "20261129"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("terms", "A client with kidney failure asks why vitamin D is part of his treatment. Which explanation is correct?",
  ["*'Healthy kidneys activate vitamin D.'",
   "'Healthy kidneys produce insulin.' || Not a kidney function",
   "'Vitamin D removes urea from the blood.' || Not its role",
   "'Vitamin D replaces erythropoietin.' || EPO drives RBC production"],
  "Kidney functions include filtering waste, fluid/electrolytes, acid-base, BP, RBC production (EPO), activating vitamin D and clearing drugs.")

q("aki", "A client's creatinine rose from 1.0 to 1.4 mg/dL over 36 hours. How should the nurse interpret this?",
  ["*It meets the lecture's AKI criterion",
   "It is a normal daily fluctuation || A rise of 0.3 or more in 48 hr meets AKI",
   "It confirms chronic kidney disease || CKD lasts more than 3 months",
   "It is too small a change to report || It meets the AKI criterion"],
  "AKI: serum creatinine rises ≥0.3 mg/dL within 48 hours; rapid loss of function over hours to days.")

q("aki", "A nurse reviews causes of AKI. Which cause is correctly matched to its type?",
  ["*Nephrotoxic medication: intrarenal",
   "Kidney stone: prerenal || Obstruction is postrenal",
   "Hemorrhage: postrenal || Low blood flow is prerenal",
   "Enlarged prostate: intrarenal || Obstruction is postrenal"],
  "Prerenal: low blood flow (dehydration, hemorrhage, burns, shock). Intrarenal: direct damage (nephrotoxins, contrast). Postrenal: blocked outflow (BPH, stones, malignancy).")

q("akiphase", "A client in the recovery phase of AKI is producing large volumes of urine. Which nursing focus applies?",
  ["*Monitor for fluid and electrolyte loss",
   "Restrict fluids for oliguria || Oliguria is the maintenance phase",
   "Prepare for anuria to begin soon || Recovery brings diuresis",
   "Expect full recovery within 24 hours || Recovery may take up to a year"],
  "Recovery: GFR gradually returns and diuresis can occur; recovery may take up to one year.")

q("akiassess", "A client with AKI gained 2 kg since yesterday and now has crackles and new pitting edema. What does the nurse suspect?",
  ["*Fluid overload",
   "Dehydration || Findings show excess fluid",
   "Hypoperfusion from low volume || Shows as tachycardia and hypotension",
   "Expected diuresis of recovery || Diuresis causes fluid loss"],
  "Fluid overload: crackles, dependent/generalized edema, weight gain. Monitor I&O, daily weights and lung sounds.")

q("akiassess", "A client with low hourly urine output asks why the nurse is calling the provider instead of waiting until morning. Which response is best?",
  ["*'Acting early on low output helps limit kidney damage.'",
   "'Low output after surgery is always expected.' || May signal AKI",
   "'We wait 6 hours of low output before acting.' || Waiting lets damage progress",
   "'Urine output isn't useful for kidney injury.' || It's the priority assessment"],
  "Urine output under 0.5 mL/kg/hr for more than 2 hours may signal AKI; act early. Urine output is the priority in kidney management.")

q("akitx", "A client with AKI has several new orders. Which order should the nurse question?",
  ["*Ibuprofen as needed for headache",
   "Dietitian consult for protein and calories || Appropriate",
   "Review of renally cleared drug doses || Appropriate",
   "Measures to prevent hypotension || Appropriate"],
  "Avoid nephrotoxins such as NSAIDs; prevent hypotension, review drug doses, dietitian for nutrition.")

q("ckd", "A client's GFR is 18 mL/min/1.73 m². Which CKD stage should the nurse document?",
  ["*Stage 4",
   "Stage 3b || Stage 3b is 30–44",
   "Stage 5 || Stage 5 is under 15",
   "Stage 3a || Stage 3a is 45–59"],
  "Stage 1 ≥90; 2: 60–89; 3a: 45–59; 3b: 30–44; 4: 15–29; 5: <15 (ESKD).")

q("ckdsys", "A client with CKD has several findings. Which finding reflects the skeletal effects of CKD?",
  ["*A pathological fracture after a minor fall",
   "Uremic frost on the skin || Skin effect",
   "Stomatitis and uremic breath || GI effect",
   "Easy bruising || Hematologic effect"],
  "Skeletal: fragile bones and pathological fractures from calcium, phosphorus and vitamin D changes.")

q("ckdcare", "A client who just began hemodialysis asks whether he should keep eating very little protein. Which response is best?",
  ["*'Your protein needs go up now that dialysis has started.'",
   "'Stay at the same low protein intake as before.' || Needs increase on dialysis",
   "'Avoid all protein while you are on dialysis.' || Needs increase on dialysis",
   "'Protein no longer matters at all for you.' || Needs ≈1–1.3 g/kg/day"],
  "Before dialysis about 0.8 g/kg/day; protein needs increase once dialysis begins (about 1–1.3 g/kg/day).")

q("ckdcare", "A nurse reviews renal diet choices with a client with CKD on a fluid restriction. Which choices show understanding? " + SATA,
  ["*Counting soup toward the daily fluid limit",
   "*Choosing water instead of a dark cola",
   "*Limiting high-sodium foods",
   "*Taking a phosphate binder as prescribed",
   "Eating a banana every day for a snack || Bananas are high in potassium"],
  "Renal diet: limit sodium, potassium and phosphorus (binders if needed); fluid restriction counts fluid-containing foods; avoid dark sodas.")

q("ckdmed", "A client with CKD and diabetes is started on dapagliflozin. Which purpose should the nurse explain?",
  ["*To slow the progression of CKD",
   "To correct anemia || Epoetin alfa treats anemia",
   "To bind dietary phosphorus || Phosphate binders do this",
   "To reduce parathyroid hormone || A PTH modulator does this"],
  "The SGLT2 inhibitor dapagliflozin slows CKD progression; epoetin alfa treats anemia; a PTH modulator reduces PTH.")

q("hd", "A client returns from hemodialysis. Which finding requires the nurse's IMMEDIATE action?",
  ["*No thrill or bruit over the AV fistula",
   "A mild headache after the treatment || Common; not the priority",
   "Weight lower than the pre-dialysis weight || Expected fluid removal",
   "Mild nausea that is easing || Common; not the priority"],
  "Report absent thrill and bruit immediately; it suggests clotting. Headache and nausea are common after HD.")

q("hd", "Which instructions protect a client's new left-arm AV fistula? " + SATA,
  ["*No blood pressures in the left arm",
   "*No blood draws or IVs in the left arm",
   "*Report loss of the thrill right away",
   "*Report bleeding at the site that won't stop",
   "Use the left arm for routine lab draws || No needles in the access arm"],
  "Access = lifeline: no BP, needles or IVs in the access arm. Report absent thrill/bruit or uncontrolled bleeding immediately.")

q("pd", "A nurse performs a peritoneal dialysis exchange. Which action is correct?",
  ["*Use sterile technique and record inflow, dwell and outflow",
   "Use clean technique since the skin is intact || Sterile technique required",
   "Skip recording volumes if drainage is clear || Strict I&O every exchange",
   "Check the catheter for a thrill and bruit || That is AV fistula care"],
  "PD: sterile technique for catheter/exit site, record inflow, dwell and outflow, strict I&O; peritonitis is the key risk.")

q("wilms", "A nurse observes a student caring for a 3-year-old with suspected Wilms tumor. Which action requires the nurse to intervene?",
  ["*Pressing on the abdomen to feel the mass",
   "Taking the child's blood pressure || Appropriate; HTN can occur",
   "Giving a gentle sponge bath || Appropriate gentle handling",
   "Checking the urine for blood || Appropriate; hematuria can occur"],
  "Never palpate a suspected Wilms tumor; protect the abdomen during handling and bathing.")

q("wilms", "Which feature distinguishes Wilms tumor from renal cell carcinoma?",
  ["*It usually appears in children before age 5",
   "It is the most common adult kidney cancer || That is RCC",
   "It is linked to long-term dialysis || That is an RCC risk",
   "It never causes blood in the urine || Hematuria can occur"],
  "Wilms (nephroblastoma) is a pediatric kidney cancer usually diagnosed before age 5; RCC is 9 in 10 kidney cancers in adults.")

q("rcc", "A client with a 3 cm renal cell carcinoma is not a surgical candidate. Which treatment should the nurse anticipate?",
  ["*Cryoablation of the tumor",
   "Radical nephrectomy || Surgery; client is not a candidate",
   "Transurethral resection || That is a prostate surgery",
   "Shock wave lithotripsy || That treats kidney stones"],
  "Microwave or cryoablation preserves the kidney for tumors under 4 cm or non-surgical candidates.")

q("rcc", "Which client has the MOST risk factors for renal cell carcinoma?",
  ["*A smoker with obesity and hypertension on long-term dialysis",
   "A nonsmoker who follows a low-sodium diet || Few listed risks",
   "A young athlete with normal blood pressure || No listed risks",
   "A client with one kidney stone last year || Not a listed RCC risk"],
  "RCC risks: smoking, obesity, hypertension, genetic factors, CKD and long-term dialysis.")

q("bladder", "One day after cystectomy with an ileal conduit, which finding should the nurse report?",
  ["*Urine leaking under the pouch with red, broken skin",
   "Steady urine drainage into the pouch || Expected",
   "A pink, moist stoma || Expected",
   "Mucus threads in the urine || Expected with an ileal conduit"],
  "After diversion: prioritize urine drainage and stoma/skin integrity; watch for leakage, obstruction and infection.")
