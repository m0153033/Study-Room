T = "e3w72"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("def", "A nursing instructor says clinical judgement is 'iterative.' Which description of the process matches this?",
  ["One decision made at admission and then followed || It is repeated as things change",
   "A memorized routine applied the same way to all clients || It applies knowledge to the real client",
   "*Observe, prioritize, act, then reassess and repeat as needed",
   "Waiting for the provider to make each decision || It is the nurse's own thinking"],
  "Clinical judgement is the observed outcome of critical thinking and decision-making: an iterative process of observing, prioritizing, generating solutions, acting and reassessing.")

q("recog", "A nurse enters the room of a client admitted with pneumonia. Which nurse thought shows the Recognize cues step?",
  ["'This could be worsening pneumonia or fluid overload.' || Linking cues is Analyze",
   "*'His SpO2 is 89% and he says his chest feels tight.'",
   "'His breathing is a bigger problem than his appetite.' || Ranking is Prioritize",
   "'I'll raise the head of the bed and recheck in 15 minutes.' || That is Take action"],
  "Recognize cues = collect and filter relevant information (VS, labs, history, observations, client perspective) without connecting it to hypotheses yet.")

q("recog", "During the Recognize cues step for a client with diabetes, which items are relevant data for the nurse to collect? " + SATA,
  ["*A fingerstick glucose result",
   "*The client's report of feeling shaky",
   "*The current prescriptions",
   "The nurse's decision on the top problem || That is Prioritize",
   "Whether the goal glucose was reached || That is Evaluate"],
  "Recognize cues sources: signs and symptoms, history, medical record, VS, labs, prescriptions, observations, environment and the client perspective. Filter relevant from irrelevant.")

q("analyze", "A client has a new cough, crackles and swollen ankles. Which nurse thought shows the Analyze cues step?",
  ["'He has crackles in both lung bases.' || Noticing data is Recognize",
   "*'These findings could fit fluid overload or pneumonia.'",
   "'I'll give the ordered diuretic now.' || Giving a drug is Take action",
   "'His lungs are clearer after the diuretic.' || Comparing to a goal is Evaluate"],
  "Analyze cues = organize and link cues to the clinical presentation, find patterns, compare expected vs unexpected, consider what conditions fit, and decide if more information is needed.")

q("analyze", "A client's heart rate is 112. The nurse thinks, 'Before I decide what this means, I need her temperature and pain score.' What does this show?",
  ["Taking action on the cue || No intervention is being done",
   "Evaluating an outcome || No action has been compared with a goal",
   "*Analyzing cues and deciding more information is needed",
   "Ranking the client's problems || Nothing is being ranked yet"],
  "Part of Analyze cues is asking whether additional information is needed before interpreting what the cues mean.")

q("prior", "A post-op client may have three problems: a possible wound bleed, mild constipation and boredom. Which nurse statement shows the Prioritize hypotheses step?",
  ["'Her dressing is soaked and her HR is 118.' || Noticing data is Recognize",
   "'These signs could mean she is bleeding.' || Linking cues is Analyze",
   "*'The possible bleed is the most serious problem now.'",
   "'I'll reinforce the dressing and call the provider.' || That is Take action"],
  "Prioritize hypotheses = rank possible problems by urgency, likelihood and risk; ask which is most likely and most serious; weigh the risk of action vs inaction.")

q("prior", "On an NGN item, which stem wording would point MOST directly to the Prioritize hypotheses step?",
  ["'Which outcome shows the plan was effective?' || That points to Evaluate",
   "'Which information should the nurse collect?' || That points to Recognize",
   "'Which action should the nurse carry out?' || That points to Take action",
   "*'Which problem is the nurse's most immediate concern?'"],
  "Clue words such as priority, first, most important, most likely and immediate point to prioritization.")

q("gen", "A nurse plans care for a client with a fever. Nothing has been done yet. Which nurse statement belongs to Generate solutions?",
  ["'Her temperature is 102.2 F.' || Noticing data is Recognize",
   "*'Goal: temperature under 100.4 F; options include fluids and a cooling blanket.'",
   "'I gave the antipyretic at 0900.' || That is Take action",
   "'Fever is her most urgent problem.' || Ranking is Prioritize"],
  "Generate solutions = GOALS + OPTIONS: identify expected outcomes, evidence-based interventions, resources and what to avoid. Additional assessment can itself be a solution.")

q("gen", "Which statements correctly describe the Generate solutions step? " + SATA,
  ["*Expected outcomes are identified",
   "*Needed resources are identified",
   "*More data collection can count as a solution",
   "The chosen intervention is carried out || Carrying it out is Take action",
   "The client's response is compared with the goal || That is Evaluate"],
  "Generate solutions: identify outcomes, consider multiple evidence-based interventions, identify resources and what to avoid. Additional assessment can itself be a possible solution. Doing it = Take action.")

q("act", "Which nurse statement is an example of the Take action step?",
  ["'A walk might help her lungs if she agrees.' || Listing options is Generate",
   "*'I'm teaching her how to splint her incision when she coughs.'",
   "'Her lungs sound clearer than this morning.' || That is Evaluate",
   "'Her breathing is the top concern.' || Ranking is Prioritize"],
  "Take action verbs: administer, perform, notify, teach, document, collaborate.")

q("act", "A nurse is about to give a prescribed medication. Which considerations belong in the Take action step? " + SATA,
  ["*Whether there is a contraindication",
   "*What to do if the client refuses",
   "*How the client responds after the dose",
   "Following a routine without regard to the client || Use the specific scenario",
   "Deciding which problem is most likely || That is Prioritize"],
  "Take action prompts: what is needed, contraindications, what to do if the client refuses. Use the specific scenario rather than a memorized routine, include preferences and monitor the response.")

q("eval", "A goal was urine output of at least 30 mL/hr after a fluid bolus. One hour later output is 15 mL/hr, the same as before. How should the nurse evaluate this?",
  ["Improving; continue the plan unchanged || Output did not rise",
   "*Unchanged; reassess and revise the plan",
   "Declining; stop all fluids || Output did not fall",
   "Goal met; stop monitoring || 15 mL/hr is below the goal"],
  "Evaluate = compare observed response with the expected outcome: improving, declining or unchanged. If the outcome is not met, the cycle continues: reassess and modify the plan.")

q("eval", "Which nurse statement shows the Evaluate outcomes step?",
  ["'His pain is 8 out of 10.' || Noticing data is Recognize",
   "'I'll give the ordered analgesic now.' || That is Take action",
   "*'His pain dropped to 3 after the dose, so the goal was met.'",
   "'Ice or repositioning are other options.' || Listing options is Generate"],
  "Evaluate = did it work? Compare the observed response with the expected outcome and decide whether to continue, revise or stop.")

q("abc", "Using ABCs, which client should the nurse see FIRST?",
  ["Client with BP 86/52 after a GI bleed || Circulation follows airway",
   "Client with RR 28 and SpO2 90% || Breathing follows airway",
   "*Client with a hoarse voice, drooling and stridor",
   "Client with a blood glucose of 64 || Not an ABC threat first"],
  "When life is at stake: airway first, then breathing, then circulation. Stridor and drooling signal an airway threat.")

q("maslow", "Using Maslow's hierarchy, which client need is at the safety and security level?",
  ["A client who needs oxygen for low SpO2 || That is physiological",
   "*A sedated client who needs the bed lowered and alarm on",
   "A client who wants family to visit || That is love and belonging",
   "A client who feels ashamed of a stoma || That is self-esteem"],
  "Order: physiological, safety and security, love and belonging, self-esteem, self-actualization. Fall prevention is a safety need.")

q("safety", "A nurse has two clients in danger: one is bleeding from a dislodged line and one cannot speak and is clutching his throat. Which approach fits the course frameworks?",
  ["Treat both risks as equal and see the nearer room || Risks should be compared",
   "*Combine safety with ABCs and see the airway threat first",
   "See the bleeding client first because blood is visible || Airway comes before circulation",
   "Wait for help before seeing either client || The greatest threat needs action now"],
  "Safety and risk reduction: identify the greatest threat now and compare risks. When several are dangerous, combine it with ABCs: airway, then breathing, then circulation.")

q("np", "A client says, 'I feel dizzy.' An order exists for a PRN antiemetic. What should the nurse do FIRST?",
  ["Give the antiemetic right away || Assess before acting",
   "Document the complaint and recheck later || Data is needed now",
   "*Assess the client, including vital signs",
   "Call the family to update them || Not the first need"],
  "Nursing process: assessment comes before intervention when more information is needed to choose the right action.")

q("least", "A client with dementia keeps trying to get out of bed at night. Which action should the nurse try FIRST?",
  ["Apply a vest restraint for safety || Restraints come after other measures",
   "Request a sedative for sleep || Medication comes after other measures",
   "*Use a bed alarm, frequent checks and reorientation",
   "Leave the client alone to settle || Least restrictive still meets the need"],
  "Choose the least restrictive or invasive intervention that still meets the need before restraints or medication. Least restrictive does not mean doing nothing.")

q("acute", "Which client should the nurse assess FIRST?",
  ["Client with COPD whose SpO2 is 89%, the usual baseline || Chronic and expected",
   "Client with long-standing gout pain at baseline || Chronic and stable",
   "*Client who became newly confused in the last hour",
   "Client with a stable leg ulcer due for a dressing || Stable and nonurgent"],
  "Acute over chronic, unstable over stable, urgent over nonurgent. A new, worsening or unexpected finding needs priority attention.")

q("triage", "After a building collapse, a victim has injuries the team judges unlikely to be survived. Which care does the nurse provide?",
  ["Immediate surgery ahead of others || That is for survivable life threats",
   "Delayed fracture repair later in the day || That is Class II",
   "*Comfort measures rather than restorative care",
   "Discharge with no further care || Expectant victims receive comfort care"],
  "Mass-casualty triage focuses on survival potential and limited resources. Expectant victims, unlikely to survive, receive comfort measures. Class I: life-threatening but survivable; Class II: delayed; Class III: minimal.")
