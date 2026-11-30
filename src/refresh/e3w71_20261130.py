T = "e3w71"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("nt", "A nursing student matches neurotransmitters to their roles. Which pairing is correct?",
  ["Glutamate: the brain's calming brake pedal || Glutamate is the main excitatory transmitter",
   "GABA: fight-or-flight and alertness || That is norepinephrine/epinephrine",
   "*Serotonin: mood, sleep and appetite",
   "Dopamine: broken down by acetylcholinesterase || MAO breaks down dopamine"],
  "Serotonin regulates mood, sleep and appetite. GABA is the inhibitory brake pedal. Glutamate is the most abundant excitatory transmitter. Norepinephrine/epinephrine drive fight-or-flight. MAO breaks down serotonin, norepinephrine and dopamine.")

q("benzo", "A client takes diazepam for anxiety and also takes an opioid for back pain. Which teaching point is MOST important?",
  ["*The combination can cause severe sedation and slowed breathing",
   "Take the diazepam with grapefruit juice to boost it || Grapefruit is a buspirone teaching",
   "The combination is safe if taken at bedtime || Two CNS depressants are dangerous at any time",
   "Increase the diazepam dose if pain persists || Never increase the dose on your own"],
  "Benzodiazepines are CNS depressants that increase GABA. Combined with other CNS depressants (alcohol, opioids) they can cause severe sedation and respiratory depression; flumazenil reverses benzodiazepine overdose.")

q("busp", "A client on buspirone asks what side effects to expect. Which response by the nurse is accurate?",
  ["'It slows your breathing like other anxiety pills.' || Buspirone does not depress the CNS",
   "*'You may notice dizziness, nausea or a headache.'",
   "'It commonly causes dependence and tolerance.' || Less misuse concern than benzodiazepines",
   "'It can raise your sodium to unsafe levels.' || Not a listed buspirone effect"],
  "Buspirone adverse effects: dizziness or lightheadedness, nausea, headache, and paradoxical insomnia, anxiety or restlessness. It does not cause CNS depression and has less misuse concern than benzodiazepines.")

q("ssri", "A client taking fluoxetine asks why it makes it hard to fall asleep. Which explanation by the nurse is accurate?",
  ["'It blocks histamine, so you should take it at bedtime.' || That is amitriptyline",
   "'It raises your sodium, which keeps you awake.' || It can lower sodium",
   "*'It is activating, so taking it in the morning helps.'",
   "'It blocks acetylcholine, which causes insomnia.' || Anticholinergic effects differ"],
  "Fluoxetine causes CNS excitation (insomnia, nervousness), so it is given in the morning. Its clinical effect may take 4-6 weeks.")

q("ssri", "A client stopped an MAOI 5 days ago, and the provider writes an order to start fluoxetine today. What should the nurse do?",
  ["Give the first dose now as ordered || Too soon after an MAOI",
   "*Question the order; 14 days must pass after an MAOI",
   "Give it with a tyramine-free meal to be safe || Diet does not prevent serotonin syndrome",
   "Give half the dose for the first week || The timing, not the dose, is the problem"],
  "Starting an SSRI within 2 weeks of an MAOI increases the risk of serotonin syndrome.")

q("snri", "A client is starting venlafaxine for social anxiety disorder. Which instructions should the nurse include? " + SATA,
  ["*Take the dose with food in the morning",
   "*Have your blood pressure checked regularly",
   "*Report any thoughts of suicide",
   "Avoid aged cheese and beer || Tyramine restriction is for MAOIs",
   "Stop the drug if headaches start || Abrupt stop causes withdrawal; taper"],
  "Venlafaxine (SNRI) blocks serotonin and norepinephrine reuptake: monitor BP, give with food and in the morning, watch for weight loss and suicidal ideation, and taper over 2-4 weeks.")

q("snri", "The nurse compares fluoxetine and venlafaxine for a study group. Which statement about venlafaxine is correct?",
  ["It raises serotonin only, like fluoxetine || It also raises norepinephrine",
   "It is approved for bulimia nervosa || That is fluoxetine",
   "*It needs a taper over 2 to 4 weeks to stop",
   "It is given at bedtime to aid sleep || Morning dosing reduces insomnia"],
  "Venlafaxine = serotonin plus norepinephrine, raising BP; taper over 2-4 weeks to prevent anxiety, agitation, headache and tachycardia. Fluoxetine = serotonin only, hyponatremia, bulimia.")

q("tca", "An older client started amitriptyline last week. Which finding is the PRIORITY safety concern?",
  ["Mild dry mouth relieved by sugar-free gum || Manage with comfort measures",
   "*Dizziness when getting up from bed at night",
   "Drowsiness after the bedtime dose || Expected; bedtime dosing is used",
   "Mild constipation since starting || Manage with fluids and fiber"],
  "Amitriptyline causes orthostatic hypotension plus sedation from histamine blockade; together these raise fall risk. Teach to rise slowly. Dry mouth and constipation are anticholinergic effects managed with gum, water, fluids and fiber.")

q("bupro", "A client on bupropion says, 'I feel jittery and I've lost a few pounds.' How should the nurse interpret this?",
  ["Signs of serotonin syndrome || That includes fever, sweating and confusion",
   "Signs of an MAOI tyramine reaction || Not related to tyramine",
   "*Expected activating effects of bupropion",
   "Signs the drug is too sedating || Bupropion is activating, not sedating"],
  "Bupropion: think UP. Activating (insomnia, agitation, tremor), weight and appetite may go down, seizure risk goes up. It inhibits dopamine uptake.")

q("maoi", "A client taking phenelzine reports feeling dizzy each time they stand up. How should the nurse interpret this?",
  ["Hypertensive crisis from tyramine || Crisis causes severe headache and high BP",
   "*A common adverse effect: orthostatic hypotension",
   "Serotonin syndrome || Needs agitation, fever, tremor",
   "Lithium toxicity || Not on lithium"],
  "Phenelzine adverse effects include orthostatic hypotension, anxiety, insomnia, agitation, GI effects and suicidal ideation. Hypertensive crisis follows tyramine intake.")

q("sideeff", "A new drug is said to block norepinephrine. Which vital sign changes should the nurse expect?",
  ["Hypertension and tachycardia || Those reflect excess norepinephrine",
   "*Hypotension and bradycardia",
   "Fever and rapid breathing || Not listed for norepinephrine blockade",
   "No change in vital signs || BP and HR are affected"],
  "Blocking norepinephrine causes BP and heart rate effects; the lecture emphasizes hypotension and bradycardia.")

q("sero", "A client taking an antidepressant asks how serotonin syndrome differs from the reaction to tyramine on an MAOI. Which response is accurate?",
  ["'Both are caused by too little serotonin.' || Serotonin syndrome is excess serotonin",
   "'Both are caused by dopamine blockade.' || That is NMS",
   "*'One is excess serotonin; the other is a sudden spike in BP.'",
   "'They are the same reaction with two names.' || Different causes and findings"],
  "Serotonin syndrome = too much serotonin (agitation, confusion, tremor, sweating, fever, diarrhea). MAOI hypertensive crisis = tyramine causing norepinephrine release, vasoconstriction and severe hypertension.")

q("lith", "A client starting lithium asks how it will help the mania. Which explanation is accurate?",
  ["'It blocks the enzyme MAO.' || That is an MAOI",
   "'It raises dopamine and glutamate.' || Lithium lowers them",
   "*'It calms overactive nerve cells by shifting sodium.'",
   "'It lowers serotonin and GABA.' || Lithium raises them"],
  "Lithium increases serotonin and GABA, decreases dopamine and glutamate, and displaces intracellular sodium to reduce neuronal hyperactivity.")

q("lithtox", "Which client on lithium is MOST at risk for a rising lithium level?",
  ["A client who drinks about 2.5 L of fluid daily || Adequate intake",
   "A client who takes the dose with milk || Food or milk eases GI upset",
   "*A client who started a salt-free diet to lose weight",
   "A client who keeps sodium intake steady || Consistent sodium is the goal"],
  "The kidneys handle lithium like sodium. Low sodium or low fluid makes the kidneys retain lithium, raising levels toward toxicity. Teach 2-3 L of fluid daily and consistent sodium.")

q("lithtox", "A client on lithium has a coarse hand tremor, an unsteady gait and new confusion. Which action should the nurse take FIRST?",
  ["Give the scheduled dose with food || Giving more lithium worsens toxicity",
   "*Withhold the lithium and notify the provider",
   "Teach the client to limit fluids || Low fluid raises lithium",
   "Reassure that tremor is an expected effect || Coarse tremor signals toxicity"],
  "Fine tremor may be expected; coarse tremor, ataxia and confusion signal worsening toxicity heading toward seizures. Withhold lithium, notify the provider and get a level.")

q("typical", "A client has taken chlorpromazine for 18 months. Which finding is MOST likely to be permanent?",
  ["Twisting neck spasms after the first dose || Acute dystonia occurs early",
   "Constant pacing in the first 2 months || Akathisia occurs early",
   "*Repetitive lip smacking and tongue movements",
   "Shuffling gait in the first month || Parkinson-like findings occur early"],
  "Tardive dyskinesia develops over months to years and may be irreversible. Acute dystonia: hours to days. Parkinson-like: first month. Akathisia: first 2 months.")

q("atyp", "Which statement about risperidone compared with chlorpromazine is correct?",
  ["*Risperidone treats both positive and negative symptoms",
   "Risperidone blocks more dopamine than serotonin || It blocks more serotonin",
   "Risperidone causes EPS more often || Less often, mainly at higher doses",
   "Risperidone has no effect on weight || It increases appetite and weight"],
  "Risperidone (2nd generation) blocks more serotonin than dopamine, treats positive and negative symptoms, and causes EPS less often (mainly at higher doses). Main concerns: weight gain, diabetes, lipids.")

q("nms", "A client on chlorpromazine suddenly develops severe rigidity and a fever. Which other findings would support neuroleptic malignant syndrome rather than another reaction? " + SATA,
  ["*Unstable blood pressure",
   "*Decreased level of consciousness",
   "*A rapidly changing heart rate",
   "Pacing and restlessness only || That is akathisia",
   "Severe headache after aged cheese || That is MAOI hypertensive crisis"],
  "NMS is an emergency: high fever, severe muscle rigidity, unstable vital signs and altered consciousness. Stop the antipsychotic, cool, hydrate; anticipate dantrolene and bromocriptine.")

q("glauc", "A client with glaucoma uses pilocarpine. How does this drug lower eye pressure?",
  ["It reduces how much aqueous humor is made || That is timolol",
   "It dilates the pupil to drain fluid || It constricts the pupil",
   "*It constricts the pupil to open drainage canals",
   "It blocks acetylcholine in the eye || It is cholinergic"],
  "Pilocarpine (cholinergic) constricts the pupil and ciliary muscle, opening drainage canals to increase outflow and lower IOP. Timolol decreases aqueous production.")

q("glauc", "A client has used echothiophate drops for years. Which findings should the nurse watch for? " + SATA,
  ["*Clouding of the lens from cataracts",
   "*Poorer vision at night",
   "Darkening of the iris color || That is latanoprost",
   "Pupils that become widely dilated || Echothiophate constricts the pupil",
   "Rising eye pressure from more fluid || It increases outflow"],
  "Echothiophate is a cholinesterase inhibitor that increases outflow; it decreases night vision and can cause cataracts with long-term use. Latanoprost changes iris pigment.")

q("drops", "A client using pilocarpine drops develops a slow pulse, wheezing and urinary urgency. What is the BEST explanation?",
  ["Retinal detachment from the drops || That causes floaters, flashes or a curtain",
   "*Systemic cholinergic effects from absorbed drops",
   "Anticholinergic effects of the drops || Those cause dry mouth and retention",
   "An expected effect of contact lens use || Not related to lenses"],
  "Pilocarpine is cholinergic; systemic absorption can cause urinary urgency, bradycardia and bronchoconstriction. Pressing the inner corner of the eye for at least 60 seconds reduces absorption.")
