T = "teams"; SET = "20261207"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("three", "A nursing student asks how the Rapid Response Team and the Code Blue team differ. Which response by the nurse is accurate?",
  ["'The RRT treats arrests on the unit; Code Blue treats them in the lobby.' || Location doesn't decide it; arrest is a Code Blue",
   "*'The RRT works to prevent the arrest; the Code Blue team treats it.'",
   "'Both teams respond only to visitors and staff.' || That is the ERT (Emergency Response Team)",
   "'A Code Blue is always called first, then the RRT.' || The RRT is called before an arrest happens"],
  "RRT (Rapid Response Team) = an inpatient getting worse; Code Blue = an inpatient in arrest; ERT (Emergency Response Team) = a visitor or staff member who needs help. The RRT prevents the arrest; the Code Blue team treats it.")
q("three", "A new nurse asks how to decide quickly which response team to call. Which guidance is best?",
  ["'Ask the provider to choose the team first.' || Any staff member can call; waiting delays help",
   "'Pick the team based on the time of day.' || The team depends on the person and their pulse and breathing",
   "*'Ask who the person is, and whether they have a pulse and are breathing.'",
   "'Ask the family which team they prefer.' || The team depends on the person and their pulse and breathing"],
  "Pick the team by WHO it is and WHETHER they have a pulse and are breathing. Inpatient getting worse: RRT (Rapid Response Team); arrest: Code Blue; visitor or staff: ERT (Emergency Response Team).")

q("rrtwhy", "A new graduate nurse hesitates to call the Rapid Response Team because she doesn't want to 'bother' them. Which response by the charge nurse is best?",
  ["'Wait until the provider agrees it is needed.' || Any staff member can call a Rapid Response",
   "*'The team supports nurses who are worried and brings critical care help fast.'",
   "'The team will take over so you can see other patients.' || The primary nurse gives SBAR (Situation, Background, Assessment, Recommendation) and stays to help",
   "'Call only once the patient has lost a pulse.' || No pulse is a Code Blue; the RRT aims to prevent arrest"],
  "Rapid Response Team goals: prevent cardiac arrest, ICU (intensive care unit) transfer or death, bring critical care help to the bedside fast, and support nurses who are worried about a patient. Any staff member can call.")

q("rrttrig", "Which client findings meet Rapid Response vital sign criteria? " + SATA,
  ["*HR (heart rate) 132",
   "*O2 (oxygen) sat 88% on 4 L of oxygen",
   "*RR (respiratory rate) 7",
   "HR 44 || The trigger is HR under 40 or over 130",
   "Systolic BP (blood pressure) 94 || The trigger is SBP under 90"],
  "Rapid Response vital sign triggers: HR under 40 or over 130, RR under 8 or over 28, SBP (systolic blood pressure) under 90, and O2 sat under 90% despite oxygen.")
q("rrttrig", "A 40-year-old landscaper is on a surgical unit after an appendectomy. Which finding should prompt the nurse to call the Rapid Response Team?",
  ["A temperature of 100.4°F with no other changes || A temperature alone is not a trigger",
   "An HR (heart rate) of 96 || The trigger is HR under 40 or over 130",
   "*Chest pain that won't go away",
   "An RR (respiratory rate) of 18 || The trigger is RR under 8 or over 28"],
  "Other Rapid Response triggers include chest pain that won't go away, signs of internal bleeding, a sudden temperature change with possible sepsis and a sudden drop in urine output. Look for sudden changes.")

q("rrtroles", "During a Rapid Response, which team member coordinates support and transfers?",
  ["The respiratory therapist || The respiratory therapist handles airway and oxygen",
   "The RRT (Rapid Response Team) nurse || The RRT nurse assesses and starts interventions",
   "The provider || The provider gives orders and evaluates",
   "*The charge nurse"],
  "In the Rapid Response Team, the charge nurse coordinates support and transfers. The RRT nurse assesses and starts interventions, the respiratory therapist handles airway and oxygen, and the provider gives orders and evaluates.")

q("cbwhen", "A nurse finds an inpatient unresponsive and not breathing but can't tell right away whether there is a pulse. What should the nurse do?",
  ["Call the Rapid Response Team until the pulse is confirmed || Not breathing means a Code Blue",
   "Give oxygen and recheck in 5 minutes || Delaying CPR (cardiopulmonary resuscitation) is unsafe",
   "*Call a Code Blue; not breathing alone is enough",
   "Call the Emergency Response Team || The ERT is for visitors and staff"],
  "Code Blue = not breathing and/or no pulse. Call a Code Blue when the patient is unresponsive, has no pulse, is not breathing or is only gasping, or suddenly collapses.")
q("cbwhen", "Which inpatients need a Code Blue? " + SATA,
  ["*A patient who suddenly collapses in the bathroom and doesn't respond",
   "*A patient with a pulse who has stopped breathing",
   "An awake patient with an HR (heart rate) of 38 || Awake with a pulse is a Rapid Response",
   "A patient with new slurred speech who is breathing with a pulse || This is a Rapid Response trigger",
   "*A patient who is unresponsive with no pulse"],
  "Call a Code Blue for a patient who is unresponsive, has no pulse, is not breathing or only gasping, or suddenly collapses. A patient getting worse who is breathing with a pulse needs the Rapid Response Team.")

q("cbsteps", "A nurse finds a patient unresponsive with no pulse and has just called the Code Blue. What is the nurse's next step?",
  ["Assign roles to the staff arriving || Roles are assigned after BLS (Basic Life Support) and equipment",
   "Leave to get the crash cart || Start compressions immediately",
   "*Start BLS with chest compressions",
   "Call the family to update them || This is not a Code Blue step"],
  "Code Blue steps: recognize (tap and shout, check ABCs (airway, breathing, circulation)), call, start BLS (Basic Life Support), get equipment, assign roles, then ROSC (return of spontaneous circulation) or termination.")
q("cbsteps", "A code has gone on a long time without ROSC (return of spontaneous circulation). Which statement is accurate?",
  ["'The primary nurse calls the time of death.' || The MD calls the time of death",
   "'The recorder decides when the code stops.' || The team decides based on judgment and protocol",
   "'The code continues until the family arrives.' || The team may stop after a long effort",
   "*'The team may stop, and the MD calls the time of death.'"],
  "If there's no ROSC after a long effort, the team may stop based on judgment and protocol. The MD (physician) calls the time of death.")

q("cpr", "A nurse is doing chest compressions at about 90 per minute. Which feedback from a coworker is best?",
  ["'Slow down to 60–80 per minute.' || The rate is 100–120 per minute",
   "*'Speed up to 100–120 per minute.'",
   "'Push about 1 inch deep to save energy.' || Depth is 2 inches (5 cm)",
   "'Keep going for 10 minutes before switching.' || Switch about every 2 minutes"],
  "High-quality compressions are 100–120 per minute, 2 inches (5 cm) deep, with full chest recoil. Compressors switch about every 2 minutes (5 cycles).")

q("cbroles", "During a code, which role manages IV (intravenous) access and gives ACLS (Advanced Cardiovascular Life Support) drugs such as epinephrine?",
  ["The recorder || The recorder documents times",
   "The airway role || The airway role manages the airway",
   "*The medication role",
   "Security || Security handles crowd control"],
  "The medication role gives ACLS drugs such as epinephrine and amiodarone and manages IV access. The recorder documents times of medications, shocks and rhythm changes.")

q("aha", "During a code, the compressor is tired and wants to step out of the room for water. What does the AHA (American Heart Association) guidance say?",
  ["'Step out now, since more help has arrived.' || No one leaves except for their own safety",
   "'Keep compressing without switching.' || Compressors switch about every 2 minutes",
   "*'Switch with the AED (automated external defibrillator)/monitor person, but no one leaves except for their own safety.'",
   "'Hand off to the recorder and leave.' || The recorder tracks times; no one leaves the triangle"],
  "On the AHA six-person team, no one leaves the resuscitation triangle except for their own safety. The compressor switches with the AED/monitor person about every 2 minutes.")
q("aha", "On the AHA (American Heart Association) six-person team, which role tracks how often and how long compressions are paused?",
  ["The team leader || The leader assigns roles and makes treatment decisions",
   "The airway role || The airway role is in the resuscitation triangle",
   "The AED (automated external defibrillator)/monitor role || This role runs the AED/monitor",
   "*The recorder"],
  "The recorder (position 5) tracks times of interventions and medications and how often and how long compressions are paused, and reports these to the leader.")

q("comm", "During a code, the leader says, 'Give epinephrine IV (intravenous) now.' The nurse replies, 'Okay.' Which feedback is best?",
  ["'That's fine; short replies keep the room quiet.' || Avoid vague replies like 'okay'",
   "*'Repeat the order back, then confirm when it's given.'",
   "'Just give it; no reply is needed.' || Orders must be read back and confirmed",
   "'Save the reply for the SBAR (Situation, Background, Assessment, Recommendation) report.' || Closed-loop is used for orders during the code"],
  "In closed-loop communication the team member repeats the order, confirms when it is given, and the leader says 'Thank you.' Avoid vague replies like 'okay.'")
q("comm", "A nurse prepares an SBAR (Situation, Background, Assessment, Recommendation) report for the Rapid Response Team. Which statements belong in the Assessment part? " + SATA,
  ["*'His HR (heart rate) is 128 and BP (blood pressure) is 92/60.'",
   "*'I hear new crackles in his right lung.'",
   "'He had hip surgery yesterday.' || History is Background",
   "'Please come see him now.' || What you need done is Recommendation",
   "'I'm calling about Mr. Diaz in room 410, who is short of breath.' || What's happening now is Situation"],
  "Assessment is findings and vital signs. Situation is what's happening now, Background is history and recent changes, and Recommendation is what you need done.")

q("debrief", "Which topics should be discussed at a code debrief? " + SATA,
  ["*Delays during the code",
   "*Miscommunication",
   "*Equipment problems",
   "Which staff member should be disciplined || A debrief is not about blame",
   "How the code will be billed || Billing is not a debrief goal"],
  "A debrief discusses delays, miscommunication and equipment problems, recognizes what worked, improves team learning and safety, and acknowledges the emotional toll.")

q("ert", "A visitor collapses and is unresponsive in a 3rd-floor hallway. Which is the best way to call for help?",
  ["Call the Rapid Response Team with an SBAR (Situation, Background, Assessment, Recommendation) report || The RRT is for inpatients",
   "Text security and wait for a reply || Call the emergency number",
   "*Call the emergency number: 'Medical emergency, adult visitor unresponsive, 3rd floor hallway.'",
   "Wait a few minutes to see if the visitor wakes up || Call right away"],
  "For a visitor or staff emergency, call the emergency number, state the emergency and location, and keep the area safe. The ER (emergency room) team comes and decides whether the person needs the ED (emergency department).")

q("codes", "A nursing student asks why the hospital announces a color code instead of describing the emergency in plain words. Which response is best?",
  ["'So staff in other hospitals know the same codes.' || Codes vary by hospital",
   "*'To share urgent information quickly without panicking patients and visitors.'",
   "'So patients and visitors know to leave the building.' || Codes avoid panicking patients and visitors",
   "'Because codes are only used for cardiac arrest.' || Code Red is fire and Code Black is a bomb threat"],
  "Color codes share urgent information quickly and clearly and avoid panicking patients and visitors. Codes vary by hospital, so follow your facility's protocols.")

q("which", "A 34-year-old client admitted for asthma suddenly can't finish a sentence. She is awake and has a pulse. Which action by the nurse is best?",
  ["Call a Code Blue and start CPR (cardiopulmonary resuscitation) || She is breathing with a pulse",
   "Call the Emergency Response Team || The ERT is for visitors and staff",
   "*Call the Rapid Response Team",
   "Give her water and reassess at the next round || This breathing trigger needs action now"],
  "Not being able to finish a sentence is a Rapid Response breathing trigger. If the breathing or pulse stops, it becomes a Code Blue.")
q("which", "For which inpatient should the nurse call the Rapid Response Team rather than a Code Blue?",
  ["A patient who is unresponsive with no pulse || No pulse is a Code Blue",
   "*An awake patient whose systolic BP (blood pressure) has dropped to 84",
   "A patient with no pulse taking only gasping breaths || Agonal gasps don't count as breathing; this is a Code Blue",
   "A patient who suddenly collapses and doesn't respond || Sudden collapse is a Code Blue"],
  "SBP (systolic blood pressure) under 90 in a patient who is breathing with a pulse is a Rapid Response trigger. Code Blue = no pulse and/or not breathing.")

q("which2", "A hospital volunteer working in the gift shop has a seizure. Which team should be called?",
  ["*The Emergency Response Team",
   "The Rapid Response Team || The RRT (Rapid Response Team) is for inpatients getting worse",
   "Code Blue || Code Blue is for an inpatient in arrest",
   "Code Black || Code Black is a bomb threat"],
  "The ERT (Emergency Response Team) responds to visitors, staff and others who faint, seize, fall, look ill or become short of breath.")
q("which2", "A charge nurse quizzes staff during a safety huddle. Which events are paired with the correct code or team? " + SATA,
  ["*Flames in a microwave in the staff lounge: Code Red",
   "*A patient's adult son fainting in the hallway: Emergency Response Team",
   "A phoned-in bomb threat: Code Red || A bomb threat is Code Black",
   "*An inpatient found with no pulse: Code Blue",
   "A staff member having a seizure: Rapid Response Team || Staff emergencies are ERT (Emergency Response Team) calls"],
  "Code Red = fire, Code Black = bomb threat, Code Blue = arrest. RRT (Rapid Response Team) = inpatient getting worse; ERT = visitors and staff. Follow your facility's chart.")
