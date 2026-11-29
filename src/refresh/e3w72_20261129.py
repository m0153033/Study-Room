T = "e3w72"; SET = "20261129"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("def", "A new graduate asks a preceptor what 'clinical judgement' means. Which reply is most accurate?",
  ["'It is how well you memorize content.' || Knowledge must be applied to the client",
   "'It is doing exactly what the provider orders.' || Not the definition",
   "*'It is the outcome of critical thinking and decision-making, repeated as things change.'",
   "'It is one decision you make at admission.' || It is an iterative process"],
  "Clinical judgement is the observed outcome of critical thinking and decision-making: an iterative process of observing, prioritizing, generating solutions, acting and reassessing.")

q("recog", "A nurse is beginning care for a client admitted with vomiting. Which nurse statement shows ONLY the Recognize cues step?",
  ["'This could be dehydration or a bowel blockage.' || Linking cues is Analyze",
   "*'He vomited three times and his mouth looks dry.'",
   "'Dehydration is the most urgent concern.' || Ranking is Prioritize",
   "'I'm starting the ordered IV fluids.' || Doing is Take action"],
  "Recognize cues: collect and filter relevant data (signs, symptoms, history, VS, labs, observations, client perspective) without connecting them to hypotheses yet.")

q("recog", "During the Recognize cues step for a post-op client, which pieces of information should the nurse gather? " + SATA,
  ["*Current vital signs and new lab results",
   "*The client's report of how they feel",
   "*Prescriptions and the medical record",
   "The nurse's ranked list of problems || Ranking is Prioritize hypotheses",
   "The evaluation of whether goals were met || That is Evaluate outcomes"],
  "Recognize cues sources: signs and symptoms, history, record, VS, labs, prescriptions, observations, environment and the client perspective.")

q("analyze", "A nurse notes a client's low urine output, dry mucous membranes and rising HR, then thinks they fit fluid volume deficit. Which step is the nurse in?",
  ["Recognize cues || Recognize only collects data",
   "*Analyze cues",
   "Generate solutions || No goals or options yet",
   "Evaluate outcomes || No action has been checked"],
  "Analyze cues: organize and link cues to the clinical presentation, find patterns and consider which conditions fit.")

q("analyze", "A client's blood pressure is lower than usual. Which nurse thoughts reflect Analyze cues? " + SATA,
  ["*'Is this drop expected for her, or unexpected?'",
   "*'This could be bleeding or a medicine effect.'",
   "*'I need her latest hemoglobin before I decide.'",
   "'I'll give the ordered fluid bolus now.' || That is Take action",
   "'Her BP improved after the bolus.' || That is Evaluate outcomes"],
  "Analyze: find patterns, compare expected vs unexpected, consider conditions that fit and decide if more information is needed.")

q("prior", "A client has three possible problems: hypoglycemia, constipation and fear of surgery. The nurse decides hypoglycemia must be handled now. Which step is this?",
  ["Analyze cues || Analyze lists possibilities without ranking",
   "*Prioritize hypotheses",
   "Generate solutions || No goals or options yet",
   "Recognize cues || The nurse is ranking, not collecting"],
  "Prioritize hypotheses: rank possible problems by urgency, likelihood and risk; ask which is most likely and most serious.")

q("prior", "Which nurse actions belong in the Prioritize hypotheses step? " + SATA,
  ["*Asking which problem is most serious",
   "*Weighing the risk of acting versus not acting",
   "*Ranking problems by urgency and likelihood",
   "Comparing the response with the goal || That is Evaluate outcomes",
   "Teaching the client about the plan || That is Take action"],
  "Prioritize: cluster information, rank by urgency, likelihood and risk, consider risk of action vs inaction.")

q("gen", "A nurse writes: 'Goal: pain at or below 4 within 1 hour. Options: reposition, ice, PRN analgesic. Avoid heat.' Nothing has been done yet. Which step?",
  ["Take action || Nothing has been carried out",
   "Evaluate outcomes || No action to check",
   "*Generate solutions",
   "Prioritize hypotheses || The nurse is planning, not ranking"],
  "Generate solutions = goals + options: expected outcomes, possible interventions, resources and what to avoid.")

q("gen", "A nursing student lists activities for Generate solutions. Which items are correct? " + SATA,
  ["*Setting expected outcomes",
   "*Listing several possible interventions",
   "*Planning another assessment as an option",
   "Giving the ordered medication || That is Take action",
   "Noting a new lab value in the chart || That is Recognize cues"],
  "Generate solutions: identify outcomes, evidence-based interventions and resources, what to avoid; more data collection can itself be a solution.")

q("act", "Which nurse statement is an example of the Take action step?",
  ["'Oxygen might help if her SpO2 stays low.' || Listing options is Generate",
   "'Her SpO2 is now 95%, so the goal is met.' || Checking is Evaluate",
   "*'I'm collaborating with respiratory therapy for a treatment now.'",
   "'Her low SpO2 is the top problem.' || Ranking is Prioritize"],
  "Take action verbs: administer, perform, notify, teach, document, collaborate.")

q("act", "A client refuses the planned dressing change. Which nurse actions fit the Take action prompts? " + SATA,
  ["*Explore the client's reasons and preferences",
   "*Document the refusal",
   "*Notify the provider if the need is not met",
   "Do the dressing anyway as ordered || Ignores preferences",
   "Skip the dressing and say nothing || Must document and follow up"],
  "Take action: consider what is needed, contraindications, what to do if the client refuses; include client preferences; notify and document.")

q("eval", "After a nebulizer treatment, a client's wheezing is louder and SpO2 dropped from 91% to 88%. How should the nurse evaluate this?",
  ["*Declining; reassess and revise the plan",
   "Improving; continue the plan || Findings worsened",
   "Unchanged; no new action needed || Findings worsened",
   "Goal met; stop monitoring || SpO2 is falling"],
  "Evaluate: compare observed response to expected outcome (improving, declining, unchanged). If not met, reassess and revise.")

q("eval", "Which nurse statements reflect the Evaluate outcomes step? " + SATA,
  ["*'Her temp is 99.0 after the antipyretic, so the goal is met.'",
   "*'Pain is still 7 after repositioning; I'll revise the plan.'",
   "*'Urine output is up to 40 mL/hr after the bolus.'",
   "'I'll hang the ordered fluid bolus now.' || That is Take action",
   "'Low urine output could mean dehydration.' || That is Analyze cues"],
  "Evaluate: compare observed response with expected outcome; if not met, the cycle continues with reassessment and a revised plan.")

q("abc", "A nurse on a medical unit gets four call lights at once. Using ABCs, whose room should the nurse enter FIRST?",
  ["Client with HR 116 and BP 96/60 || Circulation follows airway",
   "*Client with throat tightness and stridor after a new drug",
   "Client with RR 24 and SpO2 92% || Breathing follows airway",
   "Client with pain rated 7/10 || Not an ABC threat"],
  "When life is at stake, airway comes first, then breathing, then circulation.")

q("maslow", "Using Maslow's hierarchy, which client need should the nurse meet FIRST?",
  ["Client who wants to talk about feeling lonely || Love and belonging",
   "Client upset about how a scar looks || Self-esteem",
   "*Client who is thirsty and has not had fluids today",
   "Client at risk for falling who is asleep || Safety comes after physiological"],
  "Physiological needs generally come first, then safety and security, love and belonging, self-esteem and self-actualization.")

q("safety", "A nurse has four clients and all seem at some risk. Which approach fits the safety and risk-reduction framework?",
  ["Give each risk equal attention || Risks should be compared",
   "*Find which situation is the greatest threat now",
   "Start with the oldest chronic problem || Chronic is lower priority",
   "Handle clients in room order || Ignores level of threat"],
  "Safety and risk reduction: identify the greatest threat now, compare risks, and combine with ABCs if several are dangerous.")

q("np", "A client says, 'My stomach hurts.' A PRN analgesic is ordered. What should the nurse do FIRST?",
  ["Give the PRN analgesic right away || Assess before intervening",
   "*Assess the pain and the client",
   "Document the complaint only || Assessment is needed",
   "Call the family to update them || Not the first step"],
  "Nursing process: assessment comes before intervention when more information is needed to choose the right action.")

q("least", "A client with mild shortness of breath is slumped in bed with SpO2 92%. Which action is the LEAST invasive that still meets the need?",
  ["Apply a non-rebreather mask || More invasive than needed first",
   "*Raise the head of the bed",
   "Insert an IV for medication || More invasive than needed",
   "Call for intubation || Far beyond the need"],
  "Choose the least restrictive or invasive intervention that still meets the need before IV insertion, oxygen or medication when appropriate.")

q("acute", "At the start of a shift on a step-down unit, which client is the nurse's FIRST assessment?",
  ["Client with chronic heart failure and stable ankle edema || Chronic, stable",
   "*Client with new weakness on one side of the body",
   "Client with long-standing arthritis pain at baseline || Chronic",
   "Client with a stable wound awaiting a dressing change || Stable, nonurgent"],
  "Acute over chronic, unstable over stable, urgent over nonurgent. A new, worsening or unexpected finding needs priority attention.")

q("triage", "During a mass-casualty event, a victim has severe bleeding that can be controlled and is expected to survive once stabilized. Which class is assigned?",
  ["*Class I, Emergent/Immediate",
   "Class II, Urgent/Delayed || Major but not immediately life-threatening",
   "Class III, Nonurgent/Minimal || Minor injuries",
   "Expectant, comfort care only || For those unlikely to survive"],
  "Class I: life-threatening but survivable with stabilization; highest priority. Triage focuses on survival potential and limited resources.")
