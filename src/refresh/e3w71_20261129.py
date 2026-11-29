T = "e3w71"; SET = "20261129"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("nt", "A client with panic attacks and insomnia is thought to have low levels of a calming neurotransmitter. Which one is most likely involved?",
  ["Glutamate || Excitatory; excess is linked to seizures",
   "*GABA",
   "Norepinephrine || Excitatory; drives fight-or-flight",
   "Acetylcholine || Excitatory; received by cholinergic receptors"],
  "GABA is the inhibitory 'brake pedal.' Low GABA is linked to anxiety, panic and insomnia.")

q("benzo", "An older adult received lorazepam at bedtime and now has an RR of 10 and slurred speech. Which action is the nurse's PRIORITY?",
  ["Offer a snack and fluids to wake the client || Airway and breathing come first",
   "*Assess airway and breathing and prepare flumazenil",
   "Give the next scheduled dose early || Would deepen CNS depression",
   "Prepare naloxone for opioid reversal || Naloxone reverses opioids, not benzodiazepines"],
  "Benzodiazepines are CNS depressants that can cause respiratory depression and slurred speech; IV flumazenil reverses benzodiazepine overdose.")

q("busp", "A nurse compares buspirone with alprazolam for a client with chronic anxiety. Which statement about buspirone is accurate?",
  ["It acts within minutes for panic attacks || Effect is delayed",
   "It can be reversed with flumazenil || Flumazenil reverses benzodiazepines",
   "*It does not cause CNS depression",
   "It carries the same misuse risk as benzodiazepines || Less misuse concern"],
  "Buspirone is a non-benzodiazepine with no CNS depression or benzo-type misuse concern; it is scheduled with a delayed effect.")

q("ssri", "A 72-year-old client started fluoxetine 3 weeks ago and is now confused with a headache. Which lab result should the nurse check FIRST?",
  ["Serum potassium || Hyperkalemia is not the fluoxetine concern",
   "*Serum sodium",
   "Serum lithium level || Client is not on lithium",
   "Fasting lipid panel || Lipids are monitored with atypical antipsychotics"],
  "SSRIs increase ADH, causing fluid retention and hyponatremia; monitor sodium.")

q("ssri", "A client is starting fluoxetine for bulimia nervosa. Which teaching points should the nurse include? " + SATA,
  ["*Take the dose in the morning",
   "*Report thoughts of self-harm right away",
   "*Avoid regular ibuprofen use unless approved",
   "Restrict aged cheese and beer || Tyramine restriction is for MAOIs",
   "Expect full benefit within 2 days || Takes weeks"],
  "Fluoxetine: activating so give in the morning; monitor suicidal ideation; NSAIDs increase GI bleeding risk; effect takes weeks. Tyramine restriction is for MAOIs.")

q("snri", "A client with generalized anxiety disorder is prescribed venlafaxine. Which baseline assessment is MOST important?",
  ["Visual acuity || Not a venlafaxine concern",
   "*Blood pressure",
   "Serum lithium || Not on lithium",
   "Tyramine food history || For MAOIs"],
  "Venlafaxine blocks serotonin and norepinephrine reuptake and can cause hypertension; monitor BP regularly.")

q("snri", "Which statements by a client taking venlafaxine show correct understanding? " + SATA,
  ["*'I'll take it with breakfast.'",
   "*'If I want to stop, the dose needs to come down over a few weeks.'",
   "*'I'll have my blood pressure checked regularly.'",
   "'I'll take it at bedtime so I can sleep.' || Morning dosing limits insomnia",
   "'It raises only serotonin, like fluoxetine.' || It raises serotonin and norepinephrine"],
  "Venlafaxine: take with food in the morning, taper over 2-4 weeks, monitor BP; it increases serotonin and norepinephrine.")

q("tca", "A client prescribed amitriptyline asks when to take it. Which response is best?",
  ["'Take it first thing in the morning.' || Sedating; bedtime is preferred",
   "*'Take it at bedtime because it makes you drowsy.'",
   "'Take it only when you feel down.' || Not a PRN drug",
   "'Take it with grapefruit juice.' || Grapefruit is a buspirone concern"],
  "Amitriptyline blocks histamine, causing sedation, so it is given at bedtime.")

q("bupro", "A client on bupropion asks the nurse about common effects. Which statement by the nurse is accurate?",
  ["'You may feel very sleepy, so take it at bedtime.' || Bupropion is activating",
   "'Expect to gain weight on this medicine.' || Weight tends to go down",
   "*'You may have trouble sleeping or feel jittery.'",
   "'It works by raising GABA to calm you.' || Inhibits dopamine uptake"],
  "Bupropion: think UP. Activating (insomnia, agitation, tremor), weight down, seizure risk up; inhibits dopamine uptake.")

q("maoi", "A client taking phenelzine reports a pounding occipital headache and stiff neck after a wine-and-cheese party. Which medication does the nurse anticipate?",
  ["Flumazenil || Reverses benzodiazepines",
   "Dantrolene || Used for neuroleptic malignant syndrome",
   "*Phentolamine",
   "Naloxone || Reverses opioids"],
  "Tyramine with an MAOI causes norepinephrine release, vasoconstriction and hypertensive crisis. ATI lists IV phentolamine or sublingual nifedipine.")

q("sideeff", "A new drug is described as causing CNS excitation. Which nursing teaching fits this effect?",
  ["*Take the dose in the morning",
   "Use fall precautions for drowsiness || Drowsiness is from histamine blockade",
   "Limit fluids to prevent retention || Fluid retention is from increased ADH",
   "Chew gum for dry mouth || Dry mouth is anticholinergic"],
  "CNS excitation causes insomnia, nervousness, headache and elevated BP; give in the morning.")

q("sero", "Five days after a second serotonergic drug is added to fluoxetine, a client is sweating, tremulous, febrile and having diarrhea. Which action is best?",
  ["Give an antidiarrheal and recheck later || Misses an emergency",
   "*Report it right away as possible serotonin syndrome",
   "Restrict tyramine foods at the next meal || Tyramine crisis is MAOI hypertension",
   "Reassure that these effects fade with time || Serotonin syndrome is an emergency"],
  "Serotonin syndrome: agitation, confusion, tremor, sweating, fever, diarrhea. It is an emergency.")

q("lith", "A client on lithium has a level of 0.5 mEq/L and is still showing manic behavior. How does the nurse interpret this?",
  ["*Below the lecture's therapeutic range",
   "Within the therapeutic range || Range is 0.8-1.2 mEq/L",
   "In the toxic range || Toxicity is possible at 1.5 mEq/L",
   "Expected; levels do not affect symptoms || Narrow range guides therapy"],
  "Lecture therapeutic range is 0.8-1.2 mEq/L; 1.5 mEq/L can cause toxicity.")

q("lithtox", "A client on lithium reports nausea and feeling weak in the arms and legs. How should the nurse interpret this?",
  ["Expected effects that need no follow-up || These are early toxicity signs",
   "*Early signs of lithium toxicity",
   "Late signs of toxicity near seizures || Late signs are ataxia, confusion, seizures",
   "Signs of serotonin syndrome || That involves fever, tremor and sweating"],
  "Early lithium toxicity: nausea and muscle weakness; fine tremor becomes coarse; then ataxia, confusion, seizures, coma.")

q("lithtox", "A client stabilized on lithium visits the clinic. Which situations raise the risk of toxicity? " + SATA,
  ["*A new prescription for an ACE inhibitor",
   "*A 3-day stomach virus with vomiting",
   "*A tetracycline started for acne",
   "Taking the dose with food or milk || Helps GI upset",
   "Drinking about 2.5 L of fluid daily || Recommended intake"],
  "Fluid or sodium loss and drugs such as NSAIDs (except aspirin), diuretics, ACE inhibitors and tetracyclines raise lithium levels.")

q("typical", "A client given chlorpromazine for the first time a few hours ago has a twisted neck and eyes rolled upward. Which EPS is this?",
  ["Tardive dyskinesia || Develops over months to years",
   "Akathisia || Restlessness in the first 2 months",
   "*Acute dystonia",
   "Parkinson-like findings || Within the first month"],
  "Acute dystonia occurs hours to days after the first dose. Parkinson-like: first month. Akathisia: first 2 months. TD: months to years.")

q("atyp", "A client is switched from chlorpromazine to risperidone. Which concern becomes the MAIN monitoring focus?",
  ["Tyramine reactions || MAOI concern",
   "*Weight gain and rising blood glucose",
   "Hyponatremia from ADH || SSRI concern",
   "Frequent EPS at low doses || EPS less often, mainly at higher doses"],
  "Atypicals increase appetite, causing weight gain, new or worsening diabetes and increased lipids. EPS is less common than with conventional drugs.")

q("nms", "A client on haloperidol has a temperature of 103.8 F and rigid muscles. Which other findings support neuroleptic malignant syndrome? " + SATA,
  ["*Swinging blood pressure",
   "*Confusion or decreased consciousness",
   "*Unstable heart rate",
   "Lip smacking for several years || Tardive dyskinesia",
   "Flaccid muscles and low temperature || Opposite of NMS"],
  "NMS: high fever, severe rigidity, unstable vital signs and altered consciousness; an emergency.")

q("glauc", "A client with glaucoma is prescribed latanoprost. Which teaching is correct?",
  ["'Use it in the morning before work.' || Evening dosing",
   "*'Your iris or eyelashes may darken over time.'",
   "'It works by reducing fluid made in the eye.' || That is timolol",
   "'Long-term use commonly causes cataracts.' || That is echothiophate"],
  "Latanoprost (prostaglandin analog) increases outflow; evening dosing; can change iris, eyelid and eyelash pigment; eye irritation.")

q("glauc", "A nurse is teaching about glaucoma drugs. Which drug-and-teaching pairings are correct? " + SATA,
  ["*Timolol: a beta blocker that lowers aqueous production",
   "*Echothiophate: cataracts may develop with long-term use",
   "*Pilocarpine: constricts the pupil to open drainage canals",
   "Latanoprost: a cholinesterase inhibitor || It is a prostaglandin analog",
   "Pilocarpine: dilates the pupil for better night vision || It constricts the pupil"],
  "Timolol decreases production. Latanoprost, pilocarpine and echothiophate increase outflow. Echothiophate can cause cataracts long-term.")

q("drops", "A client using timolol drops has asthma and a slow pulse. Which technique should the nurse reinforce to limit systemic effects?",
  ["Instill two drops to ensure the dose || Increases absorption",
   "Blink hard several times after each drop || Does not limit absorption",
   "*Press the inner corner of the eye for 60 seconds",
   "Touch the tip to the lid for accuracy || Contaminates the dropper"],
  "Punctal pressure for at least 60 seconds reduces systemic absorption of eye drops.")
