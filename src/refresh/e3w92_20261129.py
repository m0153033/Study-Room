T = "e3w92"; SET = "20261129"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("course", "A client with schizophrenia is admitted in the acute phase with prominent delusions and declining self-care. Which nursing actions are priorities now? " + SATA,
  ["*Assess suicide risk throughout care",
   "*Promote self-care with simple prompts and a routine",
   "Begin vocational job training this week || stabilization comes first in the acute phase",
   "*Keep the client safe while symptoms stabilize",
   "Plan group outings to the community || not a priority during acute psychosis"],
  "Acute phase: prominent psychosis, high suicide risk from delusional thinking and desperation, and declining self-care. Priorities are safety, stabilization and simple self-care prompts.")

q("posneg", "A client with schizophrenia spends most days in bed, shows no interest in unit activities and answers questions with one or two words. How should the nurse document these findings?",
  ["Positive symptoms of schizophrenia || positive symptoms are added or distorted experiences",
   "*Negative symptoms such as avolition and alogia",
   "A grandiose delusion || grandiose delusions involve special power or importance",
   "Signs of a manic episode || mania brings increased energy and pressured speech"],
  "Negative symptoms are a loss or lessening of function: flat affect, alogia (little speech), avolition (low motivation), anhedonia and withdrawal.")

q("terms", "A nurse is assessing a client with schizophrenia. Which client behaviors are correctly matched with their terms? " + SATA,
  ["*Repeats the nurse's last sentence word for word — echolalia",
   "*Holds a raised leg in place long after the nurse lets go — waxy flexibility",
   "Mimics the nurse folding her arms — echolalia || copying movements is echopraxia",
   "*Uses the made-up word 'blenthor' as if it were real — neologism",
   "Strings rhyming words together — word salad || linking words by sound is clang association"],
  "Echolalia = repeating words; echopraxia = repeating movements; waxy flexibility = keeping an imposed posture (catatonia); neologism = invented word; clang association = words linked by sound or rhyme.")

q("ae", "A client on a first-generation antipsychotic reports a dry mouth and hard stools. Which teaching should the nurse include? " + SATA,
  ["*Chew sugarless gum through the day",
   "*Add high-fiber foods to meals",
   "*Drink about 2 to 3 liters of fluid daily",
   "Limit fluids to ease the dry mouth || fluids of 2 to 3 L/day are encouraged",
   "Stop the drug when the mouth is dry || teach symptom management, don't stop on your own"],
  "Client education for anticholinergic effects: sugarless gum, high-fiber diet, 2 to 3 L/day of fluid and slow position changes.")

q("ae", "A client started on haloperidol 2 days ago paces the hallway and says, 'I just can't sit still.' Which adverse effect does the nurse suspect?",
  ["Tardive dyskinesia || a late effect with lip smacking and tongue movements",
   "Pseudoparkinsonism || shuffling gait, tremor and mask-like face",
   "*Akathisia",
   "Agranulocytosis || low neutrophils with sore throat and fever"],
  "Akathisia is marked by intense restlessness and inability to sit still.")

q("nms", "A client 10 days into antipsychotic therapy is newly confused, sweating and very stiff, with a temperature of 103.8°F. Which order should the nurse question?",
  ["Apply a cooling blanket || cooling is part of NMS care",
   "Monitor vital signs closely || vital signs are monitored in NMS",
   "*Give the scheduled antipsychotic dose",
   "Give dantrolene as ordered || dantrolene is used to treat NMS"],
  "These findings suggest NMS, which is life-threatening and occurs early in therapy. Stop the antipsychotic; use cooling, antipyretics, fluids, vital sign monitoring and dantrolene or bromocriptine as ordered.")

q("comm", "A client with schizophrenia says, 'The voices are telling me to hit my roommate.' Which action is the nurse's priority?",
  ["Ask the client to describe what the voices sound like || this feeds the hallucination",
   "*Ensure the safety of the client and roommate",
   "Tell the client the voices are not real || arguing is avoided",
   "Encourage the client to rest in the shared room || leaves the roommate at risk"],
  "Command hallucinations to harm others are a safety priority. Assess commands to harm self or others and keep everyone safe.")

q("comm", "A client with paranoid thinking tells the nurse, 'The staff are reading my thoughts.' Which nurse responses are appropriate? " + SATA,
  ["*'That must feel frightening for you.'",
   "*'I can't read your thoughts. Let's talk about your morning.'",
   "'Which staff members are reading them?' || this reinforces the delusion",
   "'That's ridiculous; nobody can read minds.' || ridiculing and arguing are avoided",
   "*'I'll be here with you at 2:00, as I promised.'"],
  "Go to the feeling tone, present reality gently, focus on reality-based topics and be consistent and genuine to build trust. Don't argue, ridicule or agree.")

q("bptypes", "A client describes 3 years of mild ups and downs that never reached full mania or major depression. Which diagnosis does this pattern match?",
  ["Bipolar I disorder || requires at least one full manic episode",
   "Bipolar II disorder || requires hypomania with major depression",
   "*Cyclothymic disorder",
   "Schizoaffective disorder || involves psychosis plus mood episodes"],
  "Cyclothymic disorder: numerous milder alternating hypomanic and depressive symptoms lasting at least 2 years.")

q("mania", "A nurse is teaching a client with bipolar disorder how to prevent relapse. Which client statement shows understanding?",
  ["'Staying up all night on weekends won't matter.' || sleep disruption triggers relapse",
   "'A few drinks will help me handle stress.' || substance use triggers relapse",
   "*'I'll keep a regular sleep schedule each night.'",
   "'I can skip my meds when I feel good.' || consistent medication use prevents relapse"],
  "Relapse contributors in bipolar disorder include substance use, sleep disruption and psychological stress.")

q("manicare", "A client in acute mania is talking rapidly, pacing and interrupting other clients in the busy dayroom. Which action should the nurse take first?",
  ["Invite the client to join a group card game || group activity adds stimulation",
   "*Guide the client to a quiet, low-stimulation area",
   "Give a detailed talk on unit rules || keep directions brief",
   "Tell the client firmly to sit and be quiet || avoid power struggles"],
  "Acute mania care: decrease stimulation, use brief, calm, matter-of-fact directions and avoid power struggles.")

q("manicare", "A client in acute mania has barely eaten or slept since admission. Which interventions should the nurse include? " + SATA,
  ["*Offer portable finger foods and fluids",
   "*Schedule frequent rest periods",
   "Keep the TV on to help the client relax || this adds stimulation",
   "*Keep the room quiet with low stimulation",
   "Hold meals until the client sits still || basic needs must be met"],
  "Meet basic needs in acute mania: portable finger foods and fluids, frequent rest periods and a low-stimulation environment.")

q("schizoaff", "A client had delusions and hallucinations for 10 days after a house fire, and the symptoms then fully resolved. Which disorder fits best?",
  ["Schizophreniform disorder || schizophrenia-like symptoms lasting under 6 months",
   "*Brief psychotic disorder",
   "Delusional disorder || involves persistent delusions",
   "Schizoaffective disorder || psychosis plus significant mood episodes"],
  "Brief psychotic disorder: psychotic symptoms lasting at least 1 day but less than 1 month.")

q("pd", "A nurse is reviewing personality disorders. Which disorders are in Cluster C (anxious/fearful)? " + SATA,
  ["*Avoidant",
   "Schizotypal || Cluster A (odd/eccentric)",
   "*Dependent",
   "Histrionic || Cluster B (dramatic/erratic)",
   "*Obsessive-compulsive"],
  "Cluster A: paranoid, schizoid, schizotypal. Cluster B: borderline, antisocial, histrionic, narcissistic. Cluster C: avoidant, dependent, obsessive-compulsive.")

q("pdtx", "A client with a personality disorder asks why group therapy was added to the plan. Which response is best?",
  ["'It takes the place of your medications.' || group therapy doesn't replace meds",
   "*'Group feedback helps you build skills with other people.'",
   "'It keeps you away from others for a while.' || group therapy builds connection",
   "'It's a way to avoid hearing others' opinions.' || group gives feedback"],
  "Group therapy gives feedback about perceptions, builds empathy and strengthens interpersonal skills.")
