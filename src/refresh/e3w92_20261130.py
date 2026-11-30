T = "e3w92"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("course", "A nurse is teaching a community group about schizophrenia. Which statement by a participant shows correct understanding?",
  ["'It usually starts in early childhood.' || Rare before adolescence",
   "'It's caused only by how a child was raised.' || Biologic vulnerability plus environmental stressors",
   "*'The goal is recovery and a meaningful life.'",
   "'A medication can cure it in most people.' || No medication cures it"],
  "Schizophrenia usually begins in late adolescence/early adulthood, results from biologic vulnerability plus environmental stressors, and the goal is recovery, not cure.")

q("posneg", "A nurse reviews four clients with schizophrenia. Which client is showing a NEGATIVE symptom?",
  ["A client who says her neighbor is poisoning her || A delusion is a positive symptom",
   "A client who hears a voice calling his name || A hallucination is a positive symptom",
   "*A client who no longer enjoys any activity",
   "A client who acts in a bizarre, disorganized way || Disorganized behavior is a positive symptom"],
  "Negative = loss or lessening: flat affect, alogia, avolition, anhedonia, withdrawal. Positive = presence of hallucinations, delusions, disorganized thought/behavior.")

q("terms", "When asked what she ate for breakfast, a client talks about the weather, then her cousin, then a TV show, and never answers. How should the nurse document this speech?",
  ["Circumstantiality || That eventually reaches the point",
   "*Tangentiality",
   "Clang association || That links words by sound or rhyme",
   "Echolalia || That repeats another person's words"],
  "Tangentiality: drifts off and never returns to the point. Circumstantiality: excessive detail but eventually answers.")

q("ae", "A client taking an antipsychotic asks what to report right away. Which symptoms should the nurse tell the client to report promptly? " + SATA,
  ["*Fever with a sore throat",
   "*Feeling faint when standing up",
   "*Stiff neck twisting to one side",
   "Mild dry mouth relieved by sugarless gum || Expected anticholinergic effect managed with gum",
   "Sunburn after forgetting sunscreen once || Teach sunscreen; photosensitivity is expected"],
  "Agranulocytosis (infection risk), orthostatic hypotension (fall risk) and acute dystonia (torticollis) need prompt attention. Dry mouth is managed with sugarless gum; photosensitivity with sunscreen.")

q("ae", "A client has taken an antipsychotic for 8 months. Which finding should the nurse monitor for as a METABOLIC adverse effect?",
  ["Intense restlessness and pacing || Akathisia is an extrapyramidal effect",
   "Head twisted with eyes fixed upward || Acute dystonia is an extrapyramidal effect",
   "*Weight gain and a rising blood glucose",
   "Increased sunburn on the arms || Photosensitivity is not a metabolic effect"],
  "Metabolic effects of antipsychotics include weight gain and new-onset diabetes. Also monitor QT prolongation, orthostatic hypotension, hyperprolactinemia, EPS and agranulocytosis.")

q("nms", "A client started on an antipsychotic 2 weeks ago is diagnosed with NMS. Which outcome shows the treatment is working?",
  ["*Temperature falls and the muscles loosen",
   "The client tolerates the next antipsychotic dose || The antipsychotic is stopped in NMS",
   "BP swings widely with a fast heart rate || Autonomic instability is a sign of NMS",
   "The client becomes harder to wake || Decreased LOC means worsening"],
  "NMS: high fever, severe rigidity, autonomic instability, decreased LOC. Treatment: stop the antipsychotic, cooling, antipyretics, fluids, dantrolene or bromocriptine, monitor vital signs.")

q("comm", "A client with schizophrenia stares at a corner of the room and mutters, 'Leave me alone.' Which nursing response is MOST therapeutic?",
  ["'Is someone in that corner talking to you?' || Feeds into the hallucination",
   "*'You seem upset. Are you hearing something right now?'",
   "'There's no one there, so stop it.' || Arguing does not help",
   "'I'll come back when you're done talking.' || Leaving misses a safety assessment"],
  "Go to the feeling tone, stay reality-based and assess for hallucinations, including commands to harm self or others. Do not argue or feed into it.")

q("comm", "A client with paranoid schizophrenia refuses to let the nurse into his room and says, 'You're working with them.' Which nurse actions build trust? " + SATA,
  ["*Keep each promised visit on time",
   "*Speak calmly from a respectful distance",
   "*Acknowledge that he seems frightened",
   "Touch his shoulder to show you care || Paranoid clients may see touch as a threat",
   "Ask who 'they' are and what they plan || Feeds into the delusion"],
  "Be consistent and genuine, use a calm voice, keep a safe distance, and go to the feeling tone. Don't argue, agree or feed the delusion.")

q("bptypes", "A client has had a full manic episode with psychosis, as well as periods of major depression. Which diagnosis does this pattern fit?",
  ["*Bipolar I disorder",
   "Bipolar II disorder || Bipolar II has hypomania, never full mania",
   "Cyclothymic disorder || Milder alternating symptoms without full mania",
   "Delusional disorder || Persistent delusions without mood episodes"],
  "Bipolar I: at least one full manic episode; severe mania may include psychosis. Bipolar II: hypomania + major depression.")

q("mania", "A client with bipolar disorder is admitted during a depressive episode. Which findings would the nurse expect? " + SATA,
  ["*Loss of pleasure in usual activities",
   "*Changes in sleep and appetite",
   "*Poor concentration",
   "Pressured speech || A manic finding",
   "Impulsive, risky spending || A manic finding"],
  "Depression: tearfulness, fatigue, anhedonia, poor concentration, low self-care, appetite/sleep change, psychomotor change, self-destructive behavior. Pressured speech and impulsivity are mania.")

q("manicare", "A client in acute mania loudly demands to see the charge nurse right now about a lost phone. Which response by the nurse is best?",
  ["'You can't have anything until you calm down.' || Creates a power struggle",
   "*'I'll help you look for your phone in 10 minutes.'",
   "'Let's discuss every rule you've broken today.' || Lengthy talk adds stimulation",
   "'Nobody has time for that right now.' || Ignores a legitimate grievance"],
  "Listen and act on legitimate grievances; use brief, calm, matter-of-fact directions with consistent limits and avoid power struggles.")

q("manicare", "A client in acute mania is wearing very revealing clothes and offering to buy expensive gifts for other clients. Which nursing action is BEST?",
  ["Let the client express herself freely || The client needs protection from poor judgment",
   "Debate the client about her choices || Avoid power struggles",
   "*Redirect calmly and help her change clothes",
   "Have each nurse decide on limits || Limits must be consistent among staff"],
  "Acute mania: supervise attire, protect from poor judgment, give brief calm directions and keep consistent limits.")

q("schizoaff", "A client has had delusions and hallucinations for 6 years and also has repeated major depressive episodes. Which statement by the nurse is accurate?",
  ["'This fits brief psychotic disorder.' || That lasts under 1 month",
   "'This fits schizophreniform disorder.' || That lasts under 6 months",
   "*'This fits schizoaffective disorder; assess suicide risk.'",
   "'This fits bipolar II; it's mainly a thought disorder.' || Bipolar is a mood disorder"],
  "Schizoaffective = psychosis + significant mood episodes; assess suicide risk. Brief psychotic: 1 day to <1 month. Schizophreniform: <6 months.")

q("pd", "A client with a personality disorder lives alone, has no close friends by choice, and shows very little emotion. To which cluster does this disorder belong?",
  ["*Cluster A — odd/eccentric",
   "Cluster B — dramatic/erratic || Includes borderline, antisocial, histrionic, narcissistic",
   "Cluster C — anxious/fearful || Includes avoidant, dependent, obsessive-compulsive",
   "Cluster D — withdrawn/flat || There is no Cluster D"],
  "Schizoid (solitude, limited emotional expression) is Cluster A, with paranoid and schizotypal.")

q("pdtx", "A client with a personality disorder holds deep negative beliefs about herself that have lasted for years. Which therapy targets these entrenched self-perceptions?",
  ["Group therapy || Builds interpersonal skills through feedback",
   "*Schema-focused therapy",
   "Electroconvulsive therapy || Not a personality disorder therapy",
   "Yoga and breathing exercises || Complementary approaches, not targeted to beliefs"],
  "Schema-focused therapy targets entrenched negative self-perceptions. Also CBT, DBT, group and family therapy; complementary yoga, meditation, breathing.")
