T = "dys1"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("grid", "A nursing student says, 'Each large box on ECG paper equals 0.04 second.' Which correction by the nurse is accurate?",
  ["*'A large box is 0.20 second; a small square is 0.04 second.'",
   "'A large box is 1 second; a small square is 0.20 second.' || A large box is 0.20 second, not 1 second",
   "'A large box is 0.10 second; a small square is 0.02 second.' || A small square is 0.04 second and a large box 0.20 second",
   "'You are correct; a small square is 0.01 second.' || 0.04 second is one small square, not a large box"],
  "One small square = 0.04 second and one large box = 0.20 second, so 30 large boxes make a 6-second strip.")

q("waves", "A nurse measures a client's PR interval at 0.16 second on every beat. Which interpretation is correct?",
  ["It is prolonged, since a normal PR is under 0.10 second || A normal PR is 0.12-0.20 second",
   "*It is normal and reflects the AV delay that lets the ventricles fill",
   "It is wide, showing slow ventricular conduction || Width describes the QRS, not the PR",
   "It represents the SA node firing and atrial depolarization || That is the P wave, not the PR interval"],
  "The PR runs from the start of the P to the start of the QRS; normal is 0.12-0.20 second and constant. The AV delay lets the ventricles fill.")

q("blocks", "A client's strip shows PR intervals of 0.16, 0.22 and 0.28 second, then a P wave with no QRS after it. The pattern repeats. Which rhythm does the nurse identify?",
  ["1st-degree AV block || In 1st degree the PR is long but steady and no beat drops",
   "*Mobitz I (Wenckebach)",
   "Mobitz II || Mobitz II has a fixed PR before the dropped beat",
   "Atrial fibrillation || AFib has no distinct P waves and is irregularly irregular"],
  "Mobitz I = progressive PR lengthening until a QRS is dropped. Mobitz II = fixed PR with a sudden dropped beat (more serious). 1st degree = PR >0.20 but steady.")

q("wide", "A client who was talking a moment ago now shows a very fast rhythm with QRS complexes of 0.16 second. A coworker says, 'It's probably just sinus tach.' Which response by the nurse is best?",
  ["'Agreed; let's start fluids and recheck later.' || A fast wide-QRS rhythm is not treated as sinus tachycardia",
   "'It's likely artifact; let's wait and watch.' || Waiting delays care for a possible V-tach",
   "*'We treat it as V-tach until clarified; I'll check perfusion.'",
   "'A wide QRS just means normal atrial activity.' || A wide QRS means slow or detoured ventricular conduction"],
  "A very fast, wide-QRS (>0.12 sec) rhythm is treated as ventricular tachycardia until clarified: assess perfusion, call rapid response/ACLS, get a 12-lead ECG and check electrolytes.")

q("stt", "A client's lab results show a potassium level above normal. Which T-wave change should the nurse look for on the monitor?",
  ["Flat T waves || Flat T waves point to ischemia or low potassium",
   "Inverted T waves || Inverted T waves point to ischemia or low potassium",
   "*Tall, peaked T waves",
   "Sawtooth waves between QRS complexes || Sawtooth waves are atrial flutter, not a T-wave change"],
  "Tall/peaked T waves suggest hyperkalemia; flat or inverted T waves suggest ischemia or hypokalemia. Check electrolytes and use telemetry.")

q("qt", "A 71-year-old client with pneumonia has a new order for levofloxacin. Before giving the first dose, which assessment is most important?",
  ["*Review the ECG for the QTc",
   "Check the aPTT result || aPTT monitors heparin, not QT risk",
   "Check the PT/INR result || PT/INR monitors warfarin, not QT risk",
   "Count the apical pulse only || A pulse count does not show QT length"],
  "Levofloxacin is a QT-prolonging drug. Assess the ECG/QTc before starting a QT-prolonging medication; QTc >500 ms is high risk for torsades de pointes.")

q("qt", "A woman's QTc rises from 460 ms to 510 ms after a new medication is started. Which interpretation is correct?",
  ["It is still within the female target of under 470 ms || 510 ms is above the 470 ms target",
   "*It is now above 500 ms, a high risk for torsades",
   "It mainly raises her risk for atrial flutter || A prolonged QT risks torsades/V-tach",
   "It matters only if her heart rate is fast || QTc over 500 ms is high risk regardless"],
  "Practical QTc target is <450 ms (men) and <470 ms (women). QTc >500 ms is prolonged/high risk for torsades de pointes/V-tach; avoid QT-prolonging drugs and replace low potassium and magnesium.")

q("tele", "A nurse is placing 5-lead telemetry on a 58-year-old client. Where should the RED (LL) electrode go?",
  ["Just below the left clavicle || That is the black (LA) electrode",
   "*Lower left torso below the ribs",
   "Lower right torso below the ribs || That is the green (RL) electrode",
   "4th intercostal space, right sternal border || That is the brown (V1) electrode"],
  "Smoke (black) over fire (red): black below the left clavicle, red on the lower left torso below the ribs. Limb leads go on the torso, not the limbs.")

q("tele", "A client's monitor makes it hard to tell AFib from atrial flutter. Which electrode gives the best view of atrial activity?",
  ["White (RA) || White is a limb lead below the right clavicle",
   "Green (RL) || Green is a limb lead on the lower right torso",
   "Red (LL) || Red is a limb lead on the lower left torso",
   "*Brown (V1)"],
  "V1 (brown) sits near the heart at the 4th ICS, right sternal border. It shows atrial activity and helps with AFib/flutter and wide-complex distinction.")

q("teletech", "A nurse is precepting a new graduate who is applying telemetry electrodes. Which action requires the preceptor to intervene?",
  ["Cleaning and drying the skin first || This is correct technique",
   "Placing electrodes lateral to breast tissue || This is correct technique",
   "*Shaving the chest hair with a razor",
   "Replacing an electrode that is sweaty || This is correct technique"],
  "Electrode technique: clip hair rather than shave, clean and dry the skin, place electrodes below or lateral to breast tissue, and change them daily or when loose or sweaty.")

q("sinus", "A 41-year-old client drank several energy drinks. The monitor shows a regular rhythm at 112 with an upright P before every QRS. Which rhythm is this?",
  ["Atrial fibrillation || AFib is irregularly irregular with no distinct P waves",
   "*Sinus tachycardia",
   "Atrial flutter || Flutter shows sawtooth waves, not a P before each QRS",
   "Normal sinus rhythm || NSR has a rate of 60-100"],
  "Sinus tachycardia is a regular sinus rhythm over 100 with a P before every QRS. Causes include caffeine, fever, hypovolemia, hyperthyroidism, pain, anxiety and exertion.")

q("brady", "A nurse reviews a client's medication list. Which medications can slow the heart rate? " + SATA,
  ["*Metoprolol",
   "*Diltiazem",
   "*Digoxin",
   "*Amiodarone",
   "Acetaminophen || Not a listed rate-slowing drug"],
  "Rate-slowing drugs include beta blockers (metoprolol), calcium channel blockers (diltiazem), digoxin and amiodarone. Hold and notify the provider with symptomatic bradycardia.")

q("brady", "A client with a heart rate of 48 reports feeling lightheaded when standing. The nurse notifies the provider. Which additional action is a priority?",
  ["Encourage a walk in the hallway || Walking while dizzy raises fall risk",
   "Give the scheduled metoprolol || Rate-slowing drugs are held with symptoms",
   "*Start fall precautions",
   "Have the client bear down as if passing stool || Valsalva causes bradycardia"],
  "Dizziness makes this bradycardia symptomatic. Hold rate-slowing drugs, notify the provider and start fall precautions. Vagal stimulation or Valsalva can cause sinus bradycardia.")

q("afib", "A nurse is screening clients at a health fair. Which clients have a listed risk factor for AFib? " + SATA,
  ["*A 64-year-old with diabetes",
   "*A 70-year-old with heart failure",
   "*A 55-year-old who smokes daily",
   "*A 49-year-old with sleep apnea",
   "A 40-year-old who jogs most mornings || Regular exercise is not a risk factor"],
  "AFib risk factors: recovery from cardiac surgery, sleep apnea, hyperthyroidism, excessive alcohol, hypertension, diabetes, heart failure and smoking.")

q("afib", "A nursing student asks what makes the atria quiver in atrial fibrillation. Which explanation is correct?",
  ["One organized reentry circuit fires about 300 times a minute || That describes atrial flutter",
   "*Hundreds of disorganized impulses fire within the atria",
   "The SA node fires too slowly to trigger the atria || That describes sinus bradycardia",
   "Ventricular impulses travel backward into the atria || Not how AFib is described"],
  "In AFib, hundreds of disorganized atrial impulses make the atria quiver, giving an irregularly irregular rhythm with no distinct P waves.")

q("afibdx", "A provider wants to know the size and function of a client's atria after a new AFib diagnosis. Which test does the nurse expect?",
  ["Holter monitor || Holter records the rhythm at home for 24-72 hours",
   "*Echocardiogram",
   "Telemetry || Telemetry gives real-time inpatient rhythm monitoring",
   "12-lead ECG || The 12-lead confirms the rhythm"],
  "AFib tests: 12-lead ECG confirms the rhythm; echo shows atrial size/function; TEE looks closer for thrombus; Holter records at home for 24-72 hours.")

q("laa", "The nurse teaches a client newly diagnosed with AFib about stroke risk. Which client statement shows understanding?",
  ["'My fast pulse can burst blood vessels in my brain.' || AFib strokes are ischemic, from clots",
   "'Clots form in my leg veins and travel to my brain.' || The clot source is the left atrial appendage",
   "*'When my atria quiver, blood pools and can form a clot.'",
   "'My stroke risk is high only when I feel palpitations.' || Clots can form regardless of symptoms"],
  "Atrial quiver causes blood to pool in the LAA (left atrial appendage), a clot forms and travels to the brain, causing ischemic stroke. This happens regardless of symptoms.")

q("laa", "A client with AFib suddenly develops facial droop and slurred speech. Which is the most likely source of the problem?",
  ["Bleeding caused by the irregular rhythm || AFib strokes are ischemic, not bleeding",
   "*A clot from the left atrial appendage",
   "A clot formed in the right ventricle || Not the listed clot source",
   "Low potassium caused by the AFib || Not a cause of stroke symptoms"],
  "90-95% of AFib-related strokes originate from clots in the left atrial appendage: blood pools, clots and travels to the brain, causing ischemic stroke.")

q("valv", "A nurse reviews valvular versus nonvalvular AFib. Which statement is correct?",
  ["Any valve replacement makes AFib valvular || Bioprosthetic valves are nonvalvular",
   "Mild mitral regurgitation makes AFib valvular || Mild/moderate regurgitation is nonvalvular",
   "*Moderate-to-severe mitral stenosis makes AFib valvular",
   "Valvular AFib is treated with a DOAC || Valvular AFib requires warfarin only"],
  "Valvular AFib = moderate-to-severe mitral stenosis or a mechanical valve (warfarin only). Nonvalvular includes bioprosthetic valves and mild/moderate regurgitation (DOAC preferred).")

q("valv", "A client with AFib and a mechanical heart valve asks why they can't take apixaban like a friend does. Which response is correct?",
  ["'Apixaban needs weekly INR checks you can't do.' || DOACs need no routine INR checks",
   "'Warfarin starts working faster than apixaban.' || Warfarin onset takes 3-5 days",
   "*'With a mechanical valve, warfarin is the only option.'",
   "'You can switch once your heart rate is controlled.' || Rate control doesn't change valve status"],
  "Valvular AFib (moderate-to-severe mitral stenosis or a mechanical valve) requires warfarin only; DOACs such as apixaban are for nonvalvular AFib.")

q("goals", "A client with AFib is scheduled for catheter ablation. Which AFib management goal does this procedure address?",
  ["Prevent clots and stroke || Heparin, warfarin, DOACs and Watchman address this",
   "Control the ventricular rate || Metoprolol and diltiazem address this",
   "*Control or restore the rhythm",
   "Raise the heart rate above 100 || Not an AFib goal"],
  "Three AFib goals: prevent clots/stroke (heparin, warfarin, DOACs, Watchman), control the rate (metoprolol, diltiazem), and control or restore the rhythm (amiodarone, ablation).")

q("proc", "One hour after a catheter ablation through the femoral vein, a client asks to walk to the bathroom. Which response is best?",
  ["'Walking now will help prevent clots.' || Prescribed bedrest is kept after femoral access",
   "'You may walk if your pulse feels regular.' || Bedrest is kept regardless of the pulse",
   "*'You need to stay on bedrest as prescribed for now.'",
   "'Bedrest is needed only after a Watchman.' || Bedrest applies after femoral ablation too"],
  "After femoral-access ablation or Watchman: keep prescribed bedrest, monitor the groin for bleeding or hematoma, check distal neurovascular status, monitor telemetry and assess for chest pain.")

q("amio", "A client taking amiodarone reports seeing halos around lights at night. Which adverse effect does the nurse suspect?",
  ["Pulmonary toxicity || This causes cough and shortness of breath",
   "Thyroid dysfunction || This is linked to the drug's iodine, not halos",
   "*Corneal deposits",
   "Photosensitivity || This causes sun sensitivity and blue-gray skin"],
  "Amiodarone adverse effects include corneal deposits and halos, pulmonary toxicity, thyroid dysfunction, elevated liver enzymes, photosensitivity/blue-gray skin, bradycardia and QT prolongation.")

q("amio", "A client on amiodarone for 6 months calls with a new fever, dry cough and shortness of breath. What should the nurse do?",
  ["Reassure that these are expected and harmless || These may signal pulmonary toxicity",
   "*Report the findings to the provider immediately",
   "Tell the client to stop amiodarone on their own || Amiodarone should not be stopped abruptly",
   "Advise more sunscreen and rest || Sunscreen addresses photosensitivity, not lung toxicity"],
  "Amiodarone can cause pulmonary toxicity (pneumonitis or fibrosis). Report shortness of breath, cough or fever immediately.")

q("amioteach", "A client is about to start amiodarone. Which baseline tests check for its effects on the lungs?",
  ["*Pulmonary function tests and a chest x-ray",
   "Holter monitor and echocardiogram || These evaluate rhythm and atrial size",
   "aPTT and platelet count || These monitor heparin therapy",
   "Troponin and BNP levels || Not the listed amiodarone baseline tests"],
  "Amiodarone baseline and periodic tests: ECG for QT and heart block, liver and thyroid function, pulmonary function tests and chest x-ray, and eye exams.")

q("heparin", "A client on a heparin infusion asks why blood is drawn so often. Which response by the nurse is correct?",
  ["'The INR tells us how to adjust your heparin.' || INR monitors warfarin",
   "*'The aPTT shows whether your dose is in the target range.'",
   "'It checks whether the clot has dissolved yet.' || Heparin doesn't dissolve existing clots",
   "'It checks your potassium for your heart rhythm.' || Not the purpose of heparin labs"],
  "Heparin is high-alert: aPTT is checked at baseline and 6 hours after starting or any rate change; target is usually 1.5-2 times control. Heparin prevents new clots and clot extension.")

q("heparin", "Which assessments should the nurse include for a client receiving IV heparin? " + SATA,
  ["*Inspect the gums for bleeding",
   "*Check IV sites for bleeding",
   "*Perform neuro checks",
   "*Check urine and stool for blood",
   "Check the INR every 6 hours || The aPTT, not the INR, guides heparin"],
  "For heparin: check gums, IV sites and neuro status; teach to report dark or bloody urine or stool and a new headache; use bleeding and fall precautions.")

q("oral", "A client who takes warfarin is prescribed an antibiotic for a sinus infection. What should the nurse anticipate?",
  ["No change; antibiotics don't affect warfarin || Antibiotics are a listed interaction",
   "*Closer PT/INR monitoring for an interaction",
   "Switching to aPTT monitoring || aPTT monitors heparin",
   "Stopping warfarin until antibiotics finish || Stopping abruptly risks a rebound clot"],
  "Warfarin interactions include NSAIDs, antibiotics and amiodarone. Warfarin has a narrow index and is monitored with PT/INR (usual target 2-3).")

q("oral", "A nurse is reviewing reversal agents. Which pairing of anticoagulant and reversal agent is correct?",
  ["Warfarin: protamine sulfate || Protamine reverses heparin",
   "*Rivaroxaban: andexanet alfa",
   "Heparin: vitamin K || Vitamin K reverses warfarin",
   "Apixaban: vitamin K || Andexanet alfa reverses apixaban"],
  "Vitamin K reverses warfarin (PCC or FFP for serious bleeding); andexanet alfa reverses factor Xa inhibitors (apixaban, rivaroxaban); protamine reverses heparin.")

q("rate", "Diltiazem is being considered for AFib rate control. Which client history calls for caution with diltiazem?",
  ["Asthma || Bronchospasm is a caution with metoprolol",
   "Diabetes || Masking hypoglycemia is a metoprolol concern",
   "*Heart failure with reduced ejection fraction",
   "Recent strep throat || Not a listed diltiazem caution"],
  "Diltiazem causes hypotension, bradycardia and AV block; caution in HFrEF. Metoprolol masks hypoglycemia signs and needs caution in asthma/COPD.")

q("rate", "A client stopped taking metoprolol abruptly 2 days ago. Which findings does the nurse expect?",
  ["Bradycardia and heart block || Stopping removes rate slowing",
   "Low blood glucose with no warning signs || Masking happens while taking it",
   "*Rebound tachycardia and high blood pressure",
   "Conversion of AFib to sinus rhythm || Metoprolol doesn't convert the rhythm"],
  "Both metoprolol and diltiazem: an abrupt stop causes rebound tachycardia and hypertension. Both control the rate but don't convert AFib.")

q("flutter", "A nursing student compares atrial flutter with atrial fibrillation. Which statement is correct?",
  ["*Flutter is an organized reentry circuit; AFib is disorganized",
   "Flutter carries no clot risk, unlike AFib || Flutter atria still don't contract well",
   "AFib shows sawtooth waves; flutter is irregularly irregular || These are reversed",
   "In flutter the atria fire about 60-100 times a minute || Flutter is about 250-350/min"],
  "Atrial flutter is an organized reentry circuit at about 250-350/min with sawtooth waves. AFib is hundreds of disorganized impulses, irregularly irregular with no distinct P waves. Prevent clots in both.")

q("team", "A client with AFib says they can't afford their medications and have no ride to cardiac rehab. Which referral is best?",
  ["Pharmacist || Focuses on doses, interactions and adverse effects",
   "*Case manager or social worker",
   "Electrophysiologist || Performs ablation, cardioversion and devices",
   "Interventional cardiologist || Not the role for access or transport"],
  "The case manager or social worker helps with medication access, INR lab logistics and cardiac rehab transportation.")
