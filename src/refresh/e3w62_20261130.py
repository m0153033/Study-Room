T = "e3w62"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("perf", "A client with an aortic aneurysm is being monitored on a step-down unit. Which pairing of assessment and the perfusion it reflects is correct?",
  ["Capillary refill: renal perfusion || Cap refill reflects peripheral perfusion",
   "Urine output: cerebral perfusion || Urine output reflects renal perfusion",
   "*Mentation: cerebral perfusion",
   "MAP: bowel perfusion only || MAP is a global anchor, target 65 or more"],
  "Perfusion anchors: MAP 65 or higher, urine output at least 0.5 mL/kg/hr (renal), cap refill under 3 seconds (peripheral) and normal mentation (cerebral). A change in mentation can be the earliest sign of falling cerebral perfusion.")

q("types", "A client asks the nurse what makes a true aneurysm different from a pseudoaneurysm. Which response is accurate?",
  ["'A true aneurysm has a torn inner layer with a false lumen.' || That describes a dissection",
   "'A pseudoaneurysm keeps all three wall layers intact.' || In a pseudoaneurysm the wall is disrupted",
   "'A true aneurysm usually follows a catheter procedure.' || Pseudoaneurysms are typically post-procedural",
   "*'A true aneurysm stretches all three wall layers without breaking them.'"],
  "True aneurysm: permanent dilation over 50% or 1.5x normal, with intima, media and adventitia stretched but intact. Pseudoaneurysm: wall disrupted, leak contained by surrounding tissue, typically post-procedural or traumatic. Dissection: intimal tear plus false lumen.")

q("laplace", "Two clients have 5.0 cm aneurysms. One has a BP of 170/98 and the other 116/72. Which statement about the client with higher BP is correct?",
  ["*The wall is under more tension, so rupture risk is higher",
   "The wall tension is equal because the sizes match || Tension = pressure x radius; pressure differs",
   "The higher pressure makes the aneurysm wall thicker || Pressure stresses, not strengthens, the wall",
   "The radius matters, so pressure can be ignored || Both pressure and radius raise tension"],
  "Laplace: wall tension = pressure x radius. At the same size, higher pressure means higher wall tension and greater rupture risk, which is why BP control is central.")

q("risk", "A 67-year-old man asks which of his health history items he can change to lower his aneurysm risk. Which item should the nurse identify as the MOST important?",
  ["His father's history of aneurysm || Family history is non-modifiable",
   "His age over 60 || Age is non-modifiable",
   "*His current cigarette smoking",
   "His male sex || Sex is non-modifiable"],
  "Smoking is the strongest modifiable risk factor. Smoking cessation plus BP control are the two interventions that most change the trajectory.")

q("aaa", "A client has a newly found AAA. Which assessment findings fit an AAA rather than another aneurysm site? " + SATA,
  ["*Pulsatile mass at or above the umbilicus",
   "*Bruit heard over the abdomen",
   "*Steady, deep back or flank pain",
   "Hoarse voice and trouble swallowing || These fit a thoracic aneurysm",
   "Pulsatile mass behind the knee || That is a popliteal aneurysm"],
  "AAA is often silent; when present: pulsatile mass at or above the umbilicus, abdominal bruit and steady deep back or flank pain. Do not palpate deeply. Hoarseness and dysphagia = TAA; mass behind the knee = popliteal.")

q("taa", "A client with a thoracic aortic aneurysm has a right-arm BP of 172/94 and a left-arm BP of 128/76. Which complication should the nurse report this as possibly signaling?",
  ["Popliteal arterial occlusion || A leg problem, not an arm BP difference",
   "*Aortic dissection",
   "Laryngeal nerve compression || That causes hoarseness",
   "Esophageal compression || That causes dysphagia"],
  "Assess BP in both arms; unequal pressures can signal dissection. TAA complications: rupture, dissection, aortic regurgitation, thromboembolism.")

q("pop", "A client with a known popliteal aneurysm has lower-leg swelling, a warm pink foot and a strong pedal pulse. How should the nurse interpret the swelling?",
  ["Mural thrombus blocking the artery || Pulse and color are normal",
   "*The aneurysm compressing the nearby vein",
   "Rupture with limb loss imminent || No signs of ischemia or bleeding",
   "Laryngeal nerve compression || That fits a thoracic aneurysm"],
  "Popliteal aneurysm: vein compression causes edema; nerve compression causes numbness or weakness; mural thrombus causes pain, pallor, absent pulse and ischemia. A strong pulse argues against occlusion.")

q("pop", "The nurse teaches a client with a popliteal aneurysm which changes to report right away. Which changes should be included? " + SATA,
  ["*Sudden pain in the lower leg",
   "*Foot turning pale and cool",
   "*Loss of the pulse in the foot",
   "Feeling the pulsing mass behind the knee || This is the expected finding",
   "Warm, pink toes with quick refill || These are normal perfusion signs"],
  "Mural thrombus can occlude the artery: pain, pallor, coolness and absent distal pulse mean limb ischemia, an emergency with risk of limb loss. A pulsatile mass behind the knee is expected.")

q("dx", "A client needs an echocardiogram to look at the aortic root, and the provider orders the transesophageal route. Which nursing actions fit this test?",
  ["Check BUN and creatinine for contrast || That is CT angiography prep",
   "Give a full breakfast before the test || The client must be NPO",
   "*Keep NPO beforehand and watch the airway after sedation",
   "Mark the abdominal mass with a pen || Never palpate a known aneurysm"],
  "TEE: NPO beforehand; monitor airway after sedation. CT angiography uses contrast, so check renal labs and allergy and hydrate.")

q("rupture", "A client with a known AAA becomes restless. HR rose from 78 to 110 and skin is cool and clammy, but BP is 126/84. Which stage of shock do these findings suggest?",
  ["*Early compensated shock",
   "Progressive shock || Progressive shows hypotension, oliguria, confusion",
   "Irreversible shock || Irreversible shows anuria and multi-organ failure",
   "No shock, because BP is normal || Compensated shock hides behind a normal BP"],
  "Early: restlessness, tachycardia, cool clammy skin with a normal BP. Progressive: hypotension, narrow pulse pressure, oliguria, confusion. Irreversible: profound hypotension, anuria, MODS. Do not wait for hypotension.")

q("rupture", "A client with a ruptured AAA is being prepared for emergency repair. Which order should the nurse question?",
  ["Insert two large-bore IVs || A rupture priority",
   "Send a type and crossmatch || Prepares for transfusion",
   "Keep SBP in the 80 to 90 range || Permissive hypotension is ordered before repair",
   "*Palpate the abdomen deeply to confirm the mass"],
  "Rupture = hemorrhage, shock and immediate repair: large-bore IVs, crossmatch, permissive hypotension (SBP 80-90) while awaiting surgery. Never palpate a known AAA deeply.")

q("medmgmt", "A client with a stable 4.6 cm AAA is on labetalol. The vital signs are SBP 138 and HR 88. How does the nurse interpret these values against the course targets?",
  ["Both are on target for a stable aneurysm || Targets are SBP 100-120 and HR 60-70",
   "*Both are above target and need follow-up",
   "SBP should be lowered to 80 to 90 || That range is for rupture awaiting repair",
   "HR is too low and labetalol should stop || HR 88 is above the 60-70 goal"],
  "Stable aneurysm: SBP about 100-120 and HR 60-70, with beta blockers such as labetalol or esmolol first line. Permissive hypotension (SBP 80-90) is only for rupture before repair.")

q("repair", "A client is scheduled for EVAR. Which statements should the nurse include when teaching about the procedure? " + SATA,
  ["*A stent graft is passed through the groin artery",
   "*Recovery is usually faster than with open repair",
   "*Imaging will be needed for life afterward",
   "The aorta is clamped and a graft is sewn in || That is open repair",
   "Blood loss is usually greater than open repair || EVAR has less blood loss"],
  "EVAR: stent graft through the femoral artery, shorter stay, less blood loss, faster recovery, and lifelong surveillance for endoleak. Cross-clamping and a sewn graft are open repair.")

q("repair", "Two clients returned to the ICU today: one after EVAR and one after open repair. Which assessment is MORE specific to the client with open repair?",
  ["Checking the groin access site for hematoma || That is the EVAR focus",
   "Planning lifelong imaging for endoleak || Endoleak is the EVAR complication",
   "*Watching for kidney, bowel and spinal cord ischemia",
   "Checking pulses only on the client with EVAR || Both clients need pulse checks"],
  "Open repair: aorta cross-clamped, more blood loss, longer ICU stay, ischemia risk to kidney, bowel and spinal cord. EVAR: groin site, distal pulses, endoleak. Both go to the ICU and need pulse checks.")

q("preop", "A client with a symptomatic AAA is awaiting surgery and is anxious and grimacing. BP is climbing. What is the nurse's BEST action?",
  ["Encourage a walk in the hall to calm down || Bed rest during acute pain",
   "*Treat pain and anxiety and keep the client calm",
   "Have the client bear down to relieve pressure || Avoid Valsalva",
   "Hold pain medicine until after repair || Pain raises BP and wall tension"],
  "Pre-op: keep the client calm, bed rest during acute pain, treat pain and anxiety (both raise BP), avoid Valsalva, two large-bore IVs, current crossmatch, mark pulses.")

q("postop", "After open AAA repair, which finding requires the nurse to act FIRST?",
  ["Incentive spirometer used 10 times an hour || Expected pulmonary care",
   "Hypoactive bowel sounds and mild nausea || Monitor for ileus; less urgent",
   "*Leg that cannot move or feel touch",
   "Incisional pain that eases with medicine || Expected post-op pain"],
  "Cross-clamping can cause spinal cord ischemia (as well as kidney and bowel ischemia). Loss of leg movement and sensation is a perfusion emergency; report immediately.")

q("postop", "A 50-kg client is one day after aneurysm repair. Which findings should the nurse report promptly? " + SATA,
  ["*Urine output of 18 mL/hr for two hours",
   "*BP of 178/98, above the ordered window",
   "*Severe abdominal pain with bloody stool",
   "Passing gas with bowel sounds returning || Return of bowel function is expected",
   "Strong pedal pulses matching pre-op marks || Normal distal perfusion"],
  "Urine output under 0.5 mL/kg/hr (25 mL/hr for 50 kg) suggests kidney injury. Hypertension stresses the graft. Bloody stool with severe pain = bowel ischemia until proven otherwise.")

q("teach", "A client going home after aneurysm repair asks which symptoms mean calling 911 rather than the clinic. Which symptoms should the nurse list? " + SATA,
  ["*Fainting",
   "*A new pulsating feeling in the belly",
   "*Sudden severe tearing pain in the back",
   "Mild itching around the incision || Not an emergency",
   "A fading bruise at the groin site || Expected healing"],
  "Call 911 for sudden severe tearing abdominal, back, chest or head pain, fainting, or a new pulsating sensation. Report signs of infection or a cold, painful, pale leg.")
