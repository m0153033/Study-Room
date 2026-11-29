T = "e3w81"; SET = "20261129"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("hydro", "A nurse cares for several clients with hydronephrosis. Which finding should the nurse report FIRST?",
  ["*New fever and chills with flank pain",
   "Mild nausea relieved by an antiemetic || Controlled; not the priority",
   "Pain rated 3/10 after an analgesic || Controlled; not the priority",
   "A renal ultrasound still pending || Not an urgent finding"],
  "Stagnant urine raises infection risk; fever with an obstruction suggests infected obstruction needing urgent evaluation.")

q("stones", "Which pairing of kidney stone type and its associated cause is correct?",
  ["*Cystine stone and inherited cystinuria",
   "Struvite stone and gout || Struvite is linked to UTIs",
   "Uric acid stone and recurrent UTIs || Uric acid is linked to gout",
   "Calcium stone and cystinuria || Calcium is linked to diet/oxalate"],
  "Calcium ~80% (oxalate/diet), struvite ~10% (UTI), uric acid ~9% (gout), cystine ~1% (inherited cystinuria).")

q("stoneloc", "Which client report best fits a stone located in the renal pelvis?",
  ["*A deep, dull ache at the costovertebral angle",
   "Wave-like pain moving from flank to groin || Ureter stone",
   "Bladder irritation with urinary retention || Bladder stone",
   "Painless yellowing of the skin || Not a stone finding"],
  "Renal pelvis: deep costovertebral ache. Ureter: wave-like colic with urgency. Bladder: irritation, retention, hematuria.")

q("stonetx", "A client is undergoing extracorporeal shock wave lithotripsy. Which nursing action during the procedure is essential?",
  ["*Maintain continuous cardiac monitoring",
   "Set up continuous bladder irrigation || CBI is used after TURP",
   "Prepare for a small back incision || That describes PCNL",
   "Hold all fluids until the next day || Hydration aids passage"],
  "Shock waves can trigger dysrhythmias such as atrial fibrillation; the professor emphasized cardiac monitoring during ESWL.")

q("stonetx", "After lithotripsy, which findings should the nurse report to the provider? " + SATA,
  ["*No urine output",
   "*Fever",
   "*Pain that keeps getting worse",
   "*BP 86/50 with HR 120",
   "Mild bruising over the flank || Expected after lithotripsy",
   "Small fragments in the strainer || Expected after lithotripsy"],
  "Report fever, absent urine output, worsening pain; hypotension with tachycardia may mean bleeding. Bruising, slight hematuria and fragments are expected.")

q("stoneteach", "A client with calcium oxalate stones asks about diet at discharge. Which teaching is appropriate?",
  ["*'Limit oxalate-rich foods and excess salt as directed.'",
   "'Stop drinking fluids after dinner each night.' || Hydration prevents stones",
   "'The diet is the same for every type of stone.' || Diet depends on stone type",
   "'Throw away any stone you pass at home.' || Save it for analysis"],
  "Prevention: hydration, diet by stone type, avoid excess salt, oxalate guidance for calcium oxalate stones, follow-up.")

q("bph", "A 72-year-old with BPH must strain to start urinating and says his bladder never feels empty. Which assessment is most useful?",
  ["*Bladder ultrasound for post-void residual",
   "Chest x-ray to check the lungs || Not a BPH assessment",
   "Glucometer check of blood sugar || Not a BPH assessment",
   "Twelve-lead ECG for rhythm || Not a BPH assessment"],
  "Post-void residual measures retained urine; a large volume means incomplete emptying from obstruction.")

q("bph", "A client asks which tests may be used to evaluate his BPH symptoms. Which tests should the nurse mention? " + SATA,
  ["*Urinalysis",
   "*Uroflowmetry",
   "*PSA blood test",
   "*Bladder ultrasound with post-void residual",
   "Contrast pyelogram || Not a listed BPH test"],
  "BPH workup: PSA, urinalysis, bladder ultrasound/PVR, uroflowmetry, cystoscopy/biopsy; DRE shows a smooth, enlarged prostate.")

q("bphmed", "A client with BPH takes finasteride and tamsulosin together. Which explanation of this combination is accurate?",
  ["*'One shrinks the prostate over time; one relaxes smooth muscle.'",
   "'Both drugs shrink the prostate within hours.' || Finasteride works over time",
   "'Both drugs treat a urinary tract infection.' || Neither is an antibiotic",
   "'Tamsulosin shrinks it; finasteride relaxes it.' || The actions are reversed"],
  "Alpha blockers (tamsulosin, terazosin) relax; 5-alpha reductase inhibitors (finasteride, dutasteride) shrink the prostate. Combination for moderate–severe symptoms.")

q("turp", "Post-TURP drainage darkened with small clots. After the nurse raised the irrigation rate per protocol, bright red drainage with large clots persists. What next?",
  ["*Assess the client and notify the provider promptly",
   "Stop the irrigation until the bleeding settles || Flow prevents clotting",
   "Clamp the drainage tubing to slow bleeding || Causes obstruction",
   "Keep raising the rate and recheck in 4 hours || Needs provider notification"],
  "Darker drainage or small clots: increase irrigation per protocol. Persistent bright red drainage or large clots: assess and notify the provider.")

q("turp", "Which finding in a client receiving continuous bladder irrigation suggests the catheter is obstructed?",
  ["*Bladder spasms, distention and decreased drainage",
   "Light pink drainage with no clots || This is the goal",
   "Drainage volume greater than irrigant infused || Difference is urine output",
   "A new irrigation bag hung before empty || Correct practice"],
  "Distention, pain or little drainage: check tubing for kinks or clots first. Goal drainage is light pink to clear.")

q("pca", "A client with prostate cancer asks how his Gleason score differs from his stage. Which response is accurate?",
  ["*'Gleason rates aggressiveness; stage describes spread.'",
   "'Both describe exactly how far the cancer spread.' || Gleason rates aggressiveness",
   "'A lower Gleason score means a more aggressive tumor.' || Higher is more aggressive",
   "'The Gleason score is what confirms the diagnosis.' || Biopsy confirms"],
  "Gleason 2–10: higher = more aggressive. Stage describes extent of spread. Biopsy confirms.")
