T = "e3w81"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("hydro", "A client with a ureteral stricture asks how a blocked ureter could harm the kidney. Which explanation by the nurse is accurate?",
  ["*'Backed-up urine raises pressure, so the kidney filters less.'",
   "'The blockage makes the kidney produce extra dilute urine.' || Output falls, not rises",
   "'The blockage raises the kidney's filtration rate.' || GFR falls",
   "'Backed-up urine only affects the bladder, not the kidney.' || Hydronephrosis affects the kidney"],
  "Blockage → urine backs up → pressure rises → hydronephrosis → GFR falls → waste builds → possible renal damage; stagnant urine raises infection risk.")

q("stones", "A nursing student makes several statements about kidney stones. Which statement is accurate?",
  ["*'Calcium stones make up about 80% of kidney stones.'",
   "'Struvite stones are the most common type overall.' || About 10%; calcium is most common",
   "'Uric acid stones are linked to recurrent UTIs.' || Uric acid is linked to gout",
   "'Cystine stones make up about half of all stones.' || Only about 1%"],
  "Calcium ~80% (calcium oxalate; diet/oxalate). Struvite ~10% (UTI). Uric acid ~9% (gout). Cystine ~1% (inherited cystinuria).")

q("stoneloc", "Which pairing of kidney stone location and expected symptom is correct?",
  ["*Bladder: irritation, retention and hematuria",
   "Ureter: deep, dull costovertebral ache || That is the renal pelvis",
   "Renal pelvis: wave-like colic toward the groin || That is the ureter",
   "Bladder: wave-like flank colic with urgency || That is the ureter"],
  "Ureter: acute colicky, wave-like flank pain with urgency. Renal pelvis: deep costovertebral ache. Bladder: irritation, retention, hematuria.")

q("stonetx", "A client with an obstructing stone has a nephrostomy tube placed and asks what it does. Which response by the nurse is best?",
  ["*'It keeps urine draining around the blockage.'",
   "'It breaks the stone into small pieces.' || That is lithotripsy",
   "'It removes the stone through the urethra.' || That is ureteroscopy",
   "'It measures how well your kidney filters.' || Not its purpose"],
  "A ureteral stent or nephrostomy maintains drainage or bypasses an obstruction. ESWL breaks stones; ureteroscopy removes them through the urethra and bladder.")

q("stonetx", "A client is sent home to pass a small ureteral stone. Which client statement indicates a need for more teaching?",
  ["*'I'll stop straining my urine once the pain eases.'",
   "'I'll drink the fluids my provider recommended.' || Correct hydration teaching",
   "'Tamsulosin should help the stone pass.' || Correct; it aids passage",
   "'I'll save any stone I catch for the lab.' || Correct; it guides prevention"],
  "Conservative care: hydrate as ordered, analgesics, tamsulosin to aid passage, strain ALL urine and save the stone for analysis.")

q("stoneteach", "A client recovering from a kidney stone says, 'I feel fine now, so I can skip my follow-up labs.' Which response by the nurse is best?",
  ["*'Labs can stay abnormal even when you feel better.'",
   "'That's right; feeling well means it has resolved.' || Labs may still be abnormal",
   "'Labs only matter if you have pain again.' || Follow-up is still needed",
   "'Your symptoms always match your lab results.' || They may not match"],
  "The professor pointed out that clients can feel better while lab abnormalities persist; keep follow-up and monitor kidney function.")

q("bph", "A 70-year-old client reports a weak urine stream, dribbling at the end and having to strain to start. How should the nurse classify these symptoms?",
  ["*Obstructive symptoms of BPH",
   "Irritative symptoms of BPH || Irritative are urgency, frequency, nocturia",
   "Signs of an infected kidney stone || Not stone findings",
   "Signs of prostate cancer spread || Spread causes back or pelvic pain"],
  "Obstructive: hesitancy, weak stream, straining, dribbling, incomplete emptying. Irritative: urgency, frequency, nocturia.")

q("bph", "A nurse reviews four male clients' histories. Which client has the MOST risk factors for BPH?",
  ["*A 62-year-old with obesity, diabetes and a sedentary lifestyle",
   "A 30-year-old who exercises daily and eats a low-fat diet || Young with few risks",
   "A 42-year-old with no family history and normal weight || Few risks",
   "A 25-year-old athlete with no chronic illnesses || Young with no risks"],
  "BPH risks: age over 50, family history, hormonal changes, obesity/sedentary lifestyle, diabetes/heart disease, high-fat diet.")

q("bphmed", "A client with BPH has a head cold and asks whether he can take an over-the-counter decongestant. Which response by the nurse is best?",
  ["*'Decongestants can worsen urinary retention, so avoid them.'",
   "'Decongestants will actually help your urine flow better.' || They worsen retention",
   "'Take it with a large glass of fluid at bedtime.' || Avoid large evening fluids",
   "'Any cold medicine is safe to use with BPH.' || Antihistamines also worsen retention"],
  "Decongestants and antihistamines can worsen retention. Avoid caffeine/alcohol and large evening fluids; use timed or double voiding.")

q("turp", "A nurse observes a new graduate caring for a client receiving continuous bladder irrigation after TURP. Which action requires the nurse to intervene?",
  ["*Clamping the drainage tubing when small clots appear",
   "Hanging a new irrigation bag before the old one empties || Correct; never let it run dry",
   "Checking the tubing for kinks when drainage slows || Correct first step",
   "Recording irrigant infused and total drainage || Correct; needed for true output"],
  "CBI care: keep tubing free of kinks, never let the bag run dry, monitor color and clots, dislodge clots per order, track I&O. Small clots: increase irrigation per protocol, never clamp drainage.")

q("turp", "One day after TURP, a client asks for ibuprofen for a headache. Which response by the nurse is best?",
  ["*'I'll check with the provider; NSAIDs can increase bleeding.'",
   "'Sure, ibuprofen is the preferred choice after TURP.' || NSAIDs raise bleeding risk",
   "'Take it with the irrigation fluid running faster.' || Irrigation isn't a med strategy",
   "'You can take it as long as your urine looks clear.' || Avoid unless approved"],
  "Avoid NSAIDs after TURP unless specifically approved, because they raise bleeding risk; monitor for bleeding and infection.")

q("pca", "A client with known prostate cancer reports new low back and pelvic pain. Which test should the nurse anticipate?",
  ["*A bone scan to evaluate for spread",
   "A PSA to confirm the diagnosis || Biopsy confirms; PSA is not confirmatory",
   "A urinalysis to rule out a stone || Doesn't evaluate spread",
   "A uroflowmetry study of urine flow || A BPH test, not for spread"],
  "Back or pelvic pain can mean metastasis; MRI, CT and bone scan evaluate spread. Biopsy confirms prostate cancer.")
