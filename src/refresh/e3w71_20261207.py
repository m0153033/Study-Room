T = "e3w71"; SET = "20261207"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("nt", "A nursing student learns that a drug blocks the enzyme acetylcholinesterase. Which neurotransmitter will stay active longer as a result?", [
  "Serotonin || Serotonin is broken down by MAO (monoamine oxidase).",
  "*Acetylcholine",
  "Dopamine || Dopamine is broken down by MAO (monoamine oxidase).",
  "GABA (gamma-aminobutyric acid) || GABA is not the substrate of acetylcholinesterase."],
  "Acetylcholinesterase breaks down acetylcholine; MAO breaks down serotonin, norepinephrine and dopamine. Blocking the enzyme that breaks a transmitter down keeps more of it around.")

q("benzo", "A nurse is caring for a 76-year-old retired farmer who takes diazepam. Which nursing actions are appropriate? " + SATA, [
  "*Implement fall precautions",
  "*Teach the client to rise slowly",
  "Keep naloxone ready as the benzodiazepine reversal agent || Flumazenil, not naloxone, reverses benzodiazepines.",
  "*Monitor the respiratory rate",
  "Offer a glass of wine at bedtime to aid sleep || Alcohol with a benzodiazepine causes severe sedation and respiratory depression."],
  "Benzodiazepines are CNS (central nervous system) depressants that increase GABA; concerns include sedation, hypotension and respiratory depression. Teach fall precautions, rise slowly and avoid other depressants; flumazenil reverses overdose.")

q("busp", "A client with chronic anxiety and a past history of substance misuse asks why the provider chose buspirone over alprazolam. Which response by the nurse is accurate?", [
  "'Buspirone acts within minutes, so it is better for panic attacks.' || Buspirone has a delayed therapeutic effect.",
  "'Buspirone can be reversed with flumazenil if you take too much.' || Flumazenil reverses benzodiazepines, not buspirone.",
  "*'Buspirone does not depress the CNS (central nervous system) and has less misuse concern.'",
  "'Buspirone works best taken only when you feel anxious.' || Buspirone is scheduled, not PRN (as needed)."],
  "Buspirone is a non-benzodiazepine with no CNS depression and less misuse concern than benzodiazepines; dependence and tolerance are especially important with alprazolam. Buspirone is scheduled with a delayed effect.")

q("ssri", "A 33-year-old teacher taking fluoxetine reports sexual side effects and says she will stop the medicine tonight. Which response by the nurse is best?", [
  "'That effect means your dose is too low, so take more.' || Sexual dysfunction is an adverse effect, not a sign of underdosing.",
  "'That effect is a sign of an overdose, so stop it now.' || It is a common adverse effect, not overdose.",
  "'Go ahead and stop; the effect will be gone by tomorrow.' || Antidepressants should not be stopped abruptly.",
  "*'Please talk with your provider before stopping it suddenly.'"],
  "Sexual dysfunction is a common reason clients stop SSRIs (selective serotonin reuptake inhibitors). The nurse encourages discussing it with the provider rather than stopping abruptly.")

q("ssri", "A client asks why her provider ordered a serum sodium level after she started fluoxetine. Which response by the nurse is accurate?", [
  "*'The drug can raise ADH (antidiuretic hormone), causing fluid retention and low sodium.'",
  "'Your kidneys handle this drug like sodium, so the levels move together.' || That describes lithium.",
  "'The drug raises your blood pressure, which changes your sodium.' || Hypertension is the key concern with venlafaxine.",
  "'The drug blocks MAO (monoamine oxidase), which normally breaks down sodium.' || Fluoxetine is not an MAOI, and MAO does not break down sodium."],
  "SSRIs (selective serotonin reuptake inhibitors) such as fluoxetine increase ADH, leading to fluid retention and hyponatremia, so sodium is monitored along with weight, suicidal ideation and signs of serotonin syndrome.")

q("snri", "A nurse teaches a 41-year-old client who is starting venlafaxine. Which client statement indicates a need for MORE teaching?", [
  "'I'll have my blood pressure checked regularly.' || BP monitoring is correct for venlafaxine.",
  "'I won't stop this drug suddenly on my own.' || Venlafaxine is tapered over 2-4 weeks.",
  "*'I'll take it on an empty stomach right before bed.'",
  "'I'll take my dose with breakfast each morning.' || Taking it with food in the morning is correct."],
  "Venlafaxine is given with food to reduce GI (gastrointestinal) upset and in the morning to reduce sleep interference. Monitor BP (blood pressure) and taper over 2-4 weeks to prevent withdrawal.")

q("snri", "A client asks why his blood pressure is checked so often on venlafaxine when it was not on his old fluoxetine. Which response by the nurse is accurate?", [
  "'Venlafaxine raises ADH (antidiuretic hormone), which drives up your pressure.' || Increased ADH causes hyponatremia and is emphasized for fluoxetine.",
  "*'Venlafaxine also blocks norepinephrine reuptake, which can raise your pressure.'",
  "'Venlafaxine blocks MAO (monoamine oxidase), so tyramine raises your pressure.' || Venlafaxine is an SNRI, not an MAOI.",
  "'Venlafaxine blocks histamine and acetylcholine, which raise your pressure.' || That describes amitriptyline's receptor effects."],
  "Fluoxetine (SSRI) increases serotonin only. Venlafaxine (SNRI) blocks serotonin and norepinephrine reuptake, which can cause hypertension, so BP (blood pressure) is monitored regularly.")

q("tca", "A 65-year-old retired librarian is starting amitriptyline. Which client statement shows understanding of the teaching?", [
  "'I'll take it each morning so I stay alert at work.' || Amitriptyline is sedating and given at bedtime.",
  "*'I'll take it at bedtime and get up slowly from bed.'",
  "'I'll cut back on fluids so I don't need the bathroom.' || Fluids and fiber help the anticholinergic constipation.",
  "'I can stop it on my own as soon as my mood improves.' || Amitriptyline should not be stopped abruptly."],
  "Amitriptyline blocks histamine (sedation, so give at bedtime) and acetylcholine (dry mouth, constipation, retention, blurred vision) and causes orthostatic hypotension, so teach to rise slowly and not to stop abruptly.")

q("bupro", "A client who gained weight on a previous antidepressant asks what bupropion will do to her weight. Which response by the nurse is accurate?", [
  "'It is very sedating, so weight gain is common.' || Bupropion is activating, not sedating.",
  "'It raises GABA (gamma-aminobutyric acid), which increases your appetite.' || Bupropion inhibits dopamine uptake.",
  "*'Your appetite and weight may actually go down.'",
  "'It blocks histamine, which tends to increase appetite.' || Histamine blockade is a TCA (tricyclic antidepressant) effect."],
  "Bupropion: think UP. It is activating (insomnia, agitation), appetite and weight may go down, and seizure risk goes up. It inhibits dopamine uptake.")

q("maoi", "A nurse teaches a client starting phenelzine. Which client statement indicates a need for MORE teaching?", [
  "'I'll choose fresh fruits and vegetables when I eat out.' || Fresh whole foods are safer choices.",
  "'I'll get up slowly because the drug can make me dizzy.' || Orthostatic hypotension is a common adverse effect.",
  "'I'll report a sudden, severe headache right away.' || A severe headache can signal hypertensive crisis.",
  "*'Smoked salmon and a draft beer will be fine at the party.'"],
  "MAOIs (monoamine oxidase inhibitors) block tyramine metabolism, so tyramine foods (aged cheese, aged or smoked meat, beer) can trigger norepinephrine release, vasoconstriction and hypertensive crisis. Phenelzine also causes orthostatic hypotension.")

q("sideeff", "A nursing student matches drug mechanisms to nursing actions. Which pairing is correct?", [
  "Increased ADH (antidiuretic hormone): monitor for high sodium || Increased ADH causes fluid retention and LOW sodium.",
  "CNS (central nervous system) excitation: give the dose at bedtime || CNS excitation is dosed in the morning.",
  "*Histamine blockade: use fall precautions",
  "Acetylcholine blockade: watch for diarrhea || Anticholinergic effects include constipation."],
  "Blocking histamine causes drowsiness, so fall precautions are needed. CNS excitation is dosed in the morning. Increased ADH leads to hyponatremia. Blocking acetylcholine causes dry mouth, constipation, urinary retention and blurred vision.")

q("sero", "Two weeks after a 17-year-old starts an antidepressant, his mother asks what to watch for at home. Which instruction by the nurse is MOST important?", [
  "'Expect the full benefit within the first few days.' || Antidepressants take weeks to reach full effect.",
  "*'Report worsening mood or any talk of suicide right away.'",
  "'Double the dose if there is no change by next week.' || Clients should not change the dose on their own.",
  "'Stop the drug if he suddenly seems to have more energy.' || Antidepressants should not be stopped abruptly; sudden energy needs suicide assessment."],
  "Antidepressants can increase suicide risk, especially early in treatment or with changes, so worsening mood is reported. They take weeks to work and should not be stopped abruptly.")

q("lith", "Which lithium level should the nurse recognize as within the lecture's therapeutic range?", [
  "0.4 mEq/L || This is below the 0.8-1.2 mEq/L range.",
  "1.7 mEq/L || Levels of 1.5 mEq/L can cause toxicity.",
  "*0.9 mEq/L",
  "2.4 mEq/L || This is well above the level where toxicity can occur."],
  "The lecture's therapeutic lithium range is 0.8-1.2 mEq/L, and 1.5 mEq/L can cause toxicity. This narrow range means levels are monitored often.")

q("lithtox", "A 36-year-old roofer taking lithium asks how to stay safe while working outdoors this summer. Which instructions should the nurse give? " + SATA, [
  "*Drink about 2 to 3 L of fluid each day",
  "Cut back on salt on the hottest days || Low sodium makes the kidneys retain lithium.",
  "*Keep your salt intake steady from day to day",
  "Take ibuprofen as needed for sore muscles || NSAIDs (except aspirin) raise lithium levels.",
  "*Report heavy sweating with vomiting or diarrhea"],
  "The body handles lithium like sodium: low fluid or low sodium from heat, sweating, vomiting or diarrhea makes the kidneys retain lithium. Teach 2-3 L of fluid daily, consistent sodium, and avoiding NSAIDs (except aspirin) unless approved.")

q("lithtox", "A nurse assesses a client who has taken lithium for a year. Which finding shows progression from an expected side effect to toxicity?", [
  "Mild thirst with frequent urination || Polyuria and thirst are common expected effects.",
  "Weight gain of a few pounds || Weight gain is a common expected effect.",
  "Stomach upset that improves with food || GI upset is common and managed with food or milk.",
  "*A fine hand tremor that has become coarse"],
  "Common lithium effects: GI distress, fine tremor, polyuria, thirst, weight gain. Toxicity starts with nausea and muscle weakness; fine tremor becomes coarse, then ataxia, confusion, seizures and coma.")

q("typical", "A nurse teaches a client starting chlorpromazine about movement side effects. Which statement about timing is accurate?", [
  "*'Restlessness called akathisia may appear in the first 2 months.'",
  "'Tardive dyskinesia usually appears within hours of the first dose.' || TD develops over months to years.",
  "'Acute dystonia usually develops only after years of use.' || Acute dystonia occurs hours to days after the first dose.",
  "'Parkinson-like findings appear only after a full year.' || Parkinson-like findings occur within the first month."],
  "Acute dystonia: hours to days after the first dose. Parkinson-like findings: first month. Akathisia: first 2 months. Tardive dyskinesia: months to years, possibly irreversible.")

q("atyp", "A 22-year-old college student with schizophrenia starts risperidone. Which client statement shows understanding of the teaching?", [
  "'This drug blocks more dopamine than serotonin.' || Risperidone blocks more serotonin than dopamine.",
  "'I'll need my lithium level checked every month.' || Lithium levels are for lithium, not risperidone.",
  "*'I'll watch my weight, since this drug can increase my appetite.'",
  "'Movement side effects are more common than with older drugs.' || EPS occurs less often than with conventional drugs."],
  "Risperidone (second generation) blocks more serotonin than dopamine and causes EPS (extrapyramidal symptoms) less often. It increases appetite, causing weight gain, new or worsening diabetes and increased lipids.")

q("nms", "A nurse on a psychiatric unit reviews four clients taking antipsychotics. Which client's findings indicate neuroleptic malignant syndrome?", [
  "A client on chlorpromazine for 2 years with lip smacking || Chronic involuntary movements describe tardive dyskinesia.",
  "A client in the first month of therapy who paces and cannot sit still || Restlessness describes akathisia.",
  "*A client on haloperidol who suddenly has a high fever, rigid muscles and confusion",
  "A client with a severe headache after eating aged cheese || This describes an MAOI (monoamine oxidase inhibitor) tyramine reaction."],
  "NMS (neuroleptic malignant syndrome) is an acute emergency: high fever, severe rigidity, unstable vital signs and altered consciousness. Stop the antipsychotic, cool, hydrate; anticipate dantrolene and bromocriptine.")

q("glauc", "A 58-year-old client is prescribed latanoprost for glaucoma. Which client statement shows understanding of the teaching?", [
  "'I'll use it in the morning, and it may cause cataracts.' || Latanoprost is given in the evening; cataracts are linked to echothiophate.",
  "*'I'll use it in the evening, and my eyelashes may darken.'",
  "'I'll use it at night because it reduces fluid made in the eye.' || Latanoprost increases outflow; timolol decreases production.",
  "'I'll use it in the morning, and my iris may get lighter.' || Latanoprost is given in the evening and may darken pigment."],
  "Latanoprost (prostaglandin analog) increases aqueous outflow. It is given in the evening and can change iris, eyelid and eyelash pigment and cause eye irritation.")

q("glauc", "A nurse compares pilocarpine and echothiophate for a client with glaucoma. Which statement is accurate?", [
  "'Both drugs lower pressure by decreasing aqueous humor production.' || Both increase outflow; timolol decreases production.",
  "'Both drugs dilate the pupil to open the drainage canals.' || Both cause pupil and ciliary constriction.",
  "*'Both increase outflow; echothiophate does it by inhibiting cholinesterase.'",
  "'Pilocarpine causes cataracts, while echothiophate darkens the iris.' || Echothiophate causes cataracts long-term; latanoprost darkens the iris."],
  "Pilocarpine (cholinergic) and echothiophate (cholinesterase inhibitor, more acetylcholine) constrict the ciliary muscle and pupil, opening drainage canals to increase outflow. Echothiophate can cause cataracts with long-term use.")

q("drops", "A nurse observes a client who wears contact lenses instilling two different glaucoma drops. Which client action should the nurse correct?", [
  "Pressing the inner corner of the eye for 60 seconds || Punctal pressure correctly reduces systemic absorption.",
  "Waiting 5 minutes before the second drop || Separating drops by at least 5 minutes is correct.",
  "Keeping the dropper tip from touching the eye || Not touching the tip is correct.",
  "*Leaving the contact lenses in while instilling the drops"],
  "Eye-drop teaching: remove contact lenses first, don't touch the dropper tip to the eye, press the inner corner for at least 60 seconds, and separate different drops by at least 5 minutes.")
