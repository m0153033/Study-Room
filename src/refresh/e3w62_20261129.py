T = "e3w62"; SET = "20261129"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("perf", "The nurse reviews hourly data on an 80-kg client with a known aneurysm. Which finding points to a problem with perfusion?",
  ["MAP holding steady at 70 mmHg || MAP of 65 or more supports adequate perfusion",
   "Capillary refill of 2 seconds in the fingers || Under 3 seconds is the peripheral target",
   "*Urine output of 25 mL in the last hour",
   "Alert and oriented, answering questions clearly || Normal mentation supports cerebral perfusion"],
  "Perfusion anchors: MAP 65 or higher, urine output at least 0.5 mL/kg/hr (40 mL/hr for 80 kg), cap refill under 3 seconds, and normal mentation.")

q("types", "A nurse is comparing three vascular problems for a care conference. Which pairing is accurate?",
  ["Pseudoaneurysm: all three wall layers stretched but intact || That describes a true aneurysm",
   "*Dissection: intimal tear with blood forming a false lumen",
   "True aneurysm: leak contained by surrounding soft tissue || That describes a pseudoaneurysm",
   "Fusiform: one-sided outpouching typical of the brain || That describes saccular"],
  "True aneurysm: dilation over 1.5x normal with all three layers intact. Pseudoaneurysm: wall disrupted, leak contained by tissue. Dissection: intimal tear plus false lumen. Fusiform is circumferential; saccular is one-sided.")

q("laplace", "A client with a growing aneurysm strains on the toilet and coughs forcefully. Using Laplace's law, how do these actions affect the aneurysm?",
  ["They shrink the radius and protect the wall || Radius is not reduced by straining",
   "They have no effect because radius is unchanged || Pressure is part of the equation",
   "*They raise pressure, which raises wall tension",
   "They lower wall tension by slowing the heart || Straining raises pressure and tension"],
  "Wall tension = pressure x radius. Anything that raises pressure, such as straining or Valsalva, raises wall tension and rupture risk.")

q("risk", "A nurse is screening clients at a health fair. Which client has the MOST aneurysm risk factors?",
  ["A 35-year-old woman who walks daily and eats a low-fat diet || Few risk factors",
   "*A 66-year-old man who smokes and has hyperlipidemia",
   "A 45-year-old woman who drinks moderate coffee || Caffeine is not a listed risk",
   "A 28-year-old man with a recent wrist fracture || Not a listed risk factor"],
  "Risk factors: age over 60, male sex (AAA), smoking, hypertension, hyperlipidemia, family history, stimulants, obesity and inactivity.")

q("aaa", "A client's routine CT shows a 3.8 cm infrarenal aneurysm. The client feels fine. Which statement by the nurse is accurate?",
  ["'You will need open repair within the week.' || Repair threshold is about 5.5 cm",
   "*'Many of these cause no symptoms and are found by chance.'",
   "'I will press firmly on your belly each shift to track it.' || Deep palpation can cause rupture",
   "'This size is normal for the aorta.' || Normal aorta is 2 to 3 cm"],
  "Most AAAs are asymptomatic and found incidentally. Under 5.5 cm: surveillance and risk-factor control. Never palpate deeply.")

q("taa", "A client with a thoracic aortic aneurysm reports a new hoarse voice over the past week. Which structure is the aneurysm most likely pressing on?",
  ["The esophagus || Esophageal compression causes dysphagia",
   "The trachea and airway || Airway compression causes dyspnea",
   "*The laryngeal nerve",
   "The popliteal vein || Unrelated to a thoracic aneurysm"],
  "TAA compression: hoarseness (laryngeal nerve), dysphagia (esophagus), dyspnea (airway).")

q("pop", "A client with a popliteal aneurysm asks why the nurse checks the foot so often. Which response is best?",
  ["'To see if the swelling in your knee is going down.' || The focus is downstream blood flow",
   "*'To make sure blood is still reaching your lower leg and foot.'",
   "'To check your blood pressure in both arms.' || Arm BP comparison is for thoracic dissection",
   "'Popliteal aneurysms never affect the foot.' || Thrombus can cause limb ischemia"],
  "For any peripheral aneurysm, the key question is whether the downstream limb is getting blood: pulses, color, temperature, cap refill and sensation.")

q("pop", "A client with a popliteal aneurysm is being assessed. Which findings are EXPECTED and not signs of a complication? " + SATA,
  ["*A pulsatile mass behind the knee",
   "*A similar mass behind the other knee",
   "*A palpable pedal pulse on the affected side",
   "A cool, pale foot with no pulse || Signals occlusion and limb ischemia",
   "Sudden severe lower-leg pain || Suggests thrombus and occlusion"],
  "A pulsatile popliteal mass, often bilateral, is expected, and a distal pulse should normally be present. Pain, pallor, coolness and pulselessness mean occlusion.")

q("dx", "A client with a known allergy to contrast dye needs vessel mapping before aneurysm repair. Which test does the nurse anticipate?",
  ["CT angiography || Requires contrast",
   "*Magnetic resonance angiography",
   "Non-contrast CT of the head || Used first for suspected subarachnoid hemorrhage",
   "Lumbar puncture || Not used to size an aneurysm"],
  "MRA maps vessels and flow without radiation and is the alternative when contrast allergy or renal function limits CTA.")

q("rupture", "The nurse is caring for four clients with abdominal aortic aneurysms. Which client should the nurse see FIRST?",
  ["Client with a bruit heard near the umbilicus || Expected AAA finding",
   "Client whose aneurysm is 4.1 cm on surveillance || Stable; watchful waiting",
   "*Client with new back pain, cool skin and HR rising to 112",
   "Client asking when the next ultrasound is due || Teaching need, not urgent"],
  "New back pain in a known AAA is rupture until proven otherwise. Rising heart rate and cool skin are early compensated shock, even before hypotension.")

q("rupture", "A client with a ruptured AAA is awaiting emergency repair. Which findings indicate the shock is PROGRESSING? " + SATA,
  ["*Systolic BP falling into the 80s",
   "*Pulse pressure narrowing",
   "*Urine output dropping to a trickle",
   "*New confusion",
   "Warm, dry skin with full pulses || Fits an intact aneurysm, not shock"],
  "Progressive shock: hypotension, narrow pulse pressure, oliguria and confusion. Intact aneurysm: warm, dry skin and alert mentation.")

q("medmgmt", "A client with a stable 4.8 cm AAA is starting drug therapy for blood pressure. Which order does the nurse expect FIRST-line?",
  ["*Labetalol",
   "Amlodipine || A second-line calcium channel blocker",
   "Lisinopril || A second-line ACE inhibitor",
   "Losartan || A second-line angiotensin receptor blocker"],
  "Beta blockers such as labetalol or esmolol are first line (HR goal 60-70). ACE inhibitors, ARBs and calcium channel blockers are second line.")

q("repair", "A client asks how EVAR differs from open repair. Which statement by the nurse is accurate?",
  ["'With EVAR the aorta is clamped and a graft is sewn in.' || That describes open repair",
   "*'EVAR places a stent graft through an artery in the groin.'",
   "'EVAR usually means more blood loss and a longer stay.' || Open repair has more blood loss",
   "'After EVAR, follow-up imaging is not needed.' || Lifelong surveillance for endoleak"],
  "EVAR: stent graft through the femoral artery, shorter stay, less blood loss, lifelong endoleak surveillance. Open: cross-clamp and sewn graft.")

q("repair", "Which nursing priorities fit a client returning from OPEN aneurysm repair rather than EVAR? " + SATA,
  ["*Watch for kidney and bowel ischemia from cross-clamping",
   "*Watch closely for significant blood loss",
   "*Check leg movement and sensation for spinal cord ischemia",
   "Endoleak is the main specific complication || Endoleak is specific to EVAR",
   "Plan same-day discharge home || Both repairs go to the ICU"],
  "Open repair: aorta cross-clamped, more blood loss, longer ICU stay; risk of ischemia to kidney, bowel and spinal cord. Endoleak is the EVAR complication.")

q("preop", "A client with a symptomatic AAA is waiting for surgery. Which nursing action is MOST appropriate?",
  ["Encourage the client to walk the hall to ease pain || Bed rest during acute pain",
   "Palpate the abdomen to mark the aneurysm edges || Deep palpation can cause rupture",
   "*Palpate and mark the peripheral pulses",
   "Hold pain medicine until after surgery || Pain raises BP and wall tension"],
  "Pre-op: bed rest during acute pain, treat pain and anxiety, mark pulses as a baseline, avoid deep palpation and Valsalva, two large-bore IVs, current crossmatch.")

q("postop", "Six hours after open AAA repair, which finding should the nurse report FIRST?",
  ["Incisional pain rated 4 that improves with medicine || Expected post-op",
   "*A pedal pulse that was marked earlier and is now absent",
   "Using the incentive spirometer 10 times an hour || Expected pulmonary care",
   "Hypoactive bowel sounds with no blood in stool || Common early; monitor bowel return"],
  "A newly absent pulse is graft occlusion or ischemia until proven otherwise; report immediately.")

q("postop", "A 60-kg client is one day after open aneurysm repair. Which findings require prompt follow-up? " + SATA,
  ["*Urine output of 20 mL/hr for two hours",
   "*Hemoglobin trending from 11 to 9",
   "*BP of 86/50, below the ordered window",
   "Clear lungs while walking with assistance || Expected recovery",
   "Bowel sounds returning with passing gas || Expected return of bowel function"],
  "Urine output under 0.5 mL/kg/hr (30 mL/hr for 60 kg) suggests kidney injury; falling hemoglobin suggests bleeding; hypotension risks graft thrombosis.")

q("teach", "A client is being discharged after EVAR. Which instructions should the nurse include? " + SATA,
  ["*Take the beta blocker every day and do not stop it suddenly",
   "*Call 911 for sudden severe tearing back or belly pain",
   "*Avoid lifting more than 10 to 15 pounds until cleared",
   "Stop imaging once the groin site heals || Surveillance is lifelong",
   "Strain hard at stool to avoid constipation || Avoid straining and Valsalva"],
  "Discharge: take antihypertensives consistently, BP log, stop smoking, no heavy lifting or straining for about 6-8 weeks, lifelong imaging, call 911 for sudden severe pain, fainting or a new pulsating sensation.")
