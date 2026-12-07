T = "e2w42"; SET = "20261207"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("rls", "A 61-year-old bus driver reports an uncomfortable feeling in his calves at night. Which findings fit restless legs syndrome? " + SATA, [
  "*An urge to move the legs",
  "*Symptoms that start when lying down to rest",
  "Relief that comes from keeping the legs still || Movement relieves RLS",
  "*Symptoms that ease after getting up to walk",
  "Symptoms that peak during his work shift || RLS occurs at rest, usually bedtime"],
  "RLS (restless legs syndrome) causes unpleasant leg sensations with an urge to move, occurring at rest (usually bedtime) and relieved by movement.")

q("rlsrisk", "A 45-year-old client is diagnosed with restless legs syndrome. Which current medication should the nurse report as a possible contributor?", [
  "Melatonin at bedtime || Not a listed RLS risk",
  "*Metoclopramide for nausea",
  "Ferrous sulfate for low iron || Iron replacement treats iron deficiency",
  "Acetaminophen for headaches || Not a listed RLS risk"],
  "RLS risks include insufficient sleep, pregnancy, iron deficiency, MS, dopamine abnormalities, and the drugs antidepressants, metoclopramide and haloperidol.")

q("rlstx", "A 57-year-old client with restless legs syndrome wants to avoid medication. Which suggestion should the nurse make?", [
  "'Sit still in a recliner until the feeling passes.' || Movement relieves RLS",
  "'Have a cup of coffee to push through the evening.' || Avoid caffeine",
  "*'Try stretching and a warm bath before bed.'",
  "'A nightcap of wine can relax your legs.' || Avoid alcohol"],
  "Non-drug RLS care: avoid alcohol, nicotine and caffeine, keep a regular sleep schedule, moderate exercise, massage, warm baths, heat or ice, and stretching.")

q("insom", "A 34-year-old nurse who works days reports insomnia. Which plan best follows sleep hygiene teaching?", [
  "Exercise at 10 PM, then go straight to bed || Not right before bed",
  "Sleep in late on weekends to catch up || Keep consistent bed and wake times",
  "Watch TV in bed until falling asleep || Avoid screens before bed",
  "*Morning walk, no coffee after lunch, and a dark, cool bedroom"],
  "Sleep hygiene: consistent bed and wake times, a quiet, dark, cool room, no screens before bed, limit caffeine later in the day, and exercise during the day but not right before bed. CBT-I, relaxation and meditation also help.")

q("zolp", "A 50-year-old client taking zolpidem says she found text messages on her phone sent during the night that she does not remember sending. Which action should the nurse take?", [
  "*Alert the provider so the drug can be stopped",
  "Advise taking the dose earlier in the evening || Not the response to a boxed warning",
  "Suggest putting the phone in another room || Monitoring alone is not enough",
  "Reassure her this is a harmless side effect || It is a boxed warning"],
  "Complex sleep behaviors are a boxed warning for zolpidem. The nurse alerts the provider and the drug is discontinued; do not just monitor.")

q("melat", "A 70-year-old client asks how to start taking melatonin. Which instruction is correct?", [
  "'Take a high dose with dinner.' || Start low, 30 minutes before bed",
  "'Take 1 mg upon waking in the morning.' || Take it 30 minutes before bed",
  "*'Start with 1 mg about 30 minutes before bed.'",
  "'Use it only for a week since it is habit-forming.' || It is non-habit-forming"],
  "Melatonin is OTC, non-habit-forming and cost-effective, with lower confusion and fall risk in older adults. Take it 30 minutes before bed; start with 1 mg and titrate up.")

q("narco", "A 17-year-old high school student is evaluated for narcolepsy. Which finding would the nurse expect?", [
  "Lying awake for hours unable to fall asleep || That describes insomnia",
  "*Brief sleep attacks during the day despite good sleep at night",
  "A crawling leg feeling that eases when walking || That describes RLS",
  "Loud snoring with pauses in breathing || That suggests OSA"],
  "Narcolepsy causes extreme daytime drowsiness with involuntary sleep attacks lasting seconds to minutes regardless of prior sleep; onset is usually ages 15-30. Cataplexy (emotion-triggered loss of muscle tone) can occur.")

q("narcotx", "A 26-year-old client with narcolepsy is prescribed armodafinil. The client asks how this drug works. Which answer is accurate?", [
  "'It is a dopamine agonist taken at night.' || That describes ropinirole",
  "'It is a sleep aid that deepens nighttime sleep.' || It promotes wakefulness",
  "'It is an amphetamine with high addiction risk.' || It is a non-amphetamine",
  "*'It is a non-amphetamine that promotes wakefulness.'"],
  "First-line narcolepsy drugs are modafinil or armodafinil, non-amphetamine wake-promoting agents. Methylphenidate is used rarely because of addiction risk.")

q("osa", "A 55-year-old man reports loud snoring and morning headaches. Which teaching addresses a modifiable risk factor for obstructive sleep apnea?", [
  "*'Try sleeping on your side and avoid alcohol.'",
  "'Sleep flat on your back to keep the airway open.' || Supine sleep is a risk",
  "'Take a nap after lunch to reduce sleepiness.' || Does not address a risk factor",
  "'Increase caffeine to treat the morning headaches.' || Not an OSA measure"],
  "OSA risks include obesity, older age, male sex, neck over 17 inches, smoking or alcohol, airway abnormalities and supine sleep. Side-sleeping treats mild OSA.")

q("dx", "A nurse compares the home sleep apnea test (HSAT) with polysomnography (PSG). Which statement is accurate?", [
  "HSAT is the gold standard for sleep apnea || PSG is the in-lab gold standard",
  "HSAT is more accurate but costs more || HSAT is cheaper and slightly less accurate",
  "*HSAT is portable and cheaper but slightly less accurate",
  "PSG cannot tell obstructive from central apnea || PSG can; HSAT cannot"],
  "PSG is the in-lab gold standard and distinguishes OSA from CSA. HSAT is portable, convenient and cheaper but slightly less accurate and cannot distinguish OSA from CSA.")

q("osatx", "A 47-year-old accountant is diagnosed with severe obstructive sleep apnea. Which treatment does the nurse expect first?", [
  "Modafinil for daytime sleepiness || Not first-line OSA treatment",
  "Airway surgery right away || Surgery is secondary if CPAP is not tolerated",
  "Oxygen by nasal cannula at night || Not first-line OSA treatment",
  "*Continuous positive airway pressure (CPAP)"],
  "CPAP is first-line for adult OSA regardless of severity, though adherence is poor because of mask discomfort and noise. Surgery is secondary if CPAP is not tolerated.")

q("pedosa", "A 7-year-old had an adenotonsillectomy for obstructive sleep apnea. His mother says, 'He stopped snoring, so the problem is fixed.' Which response is best?", [
  "'Yes, no further testing is needed now.' || Improvement does not mean cure",
  "*'A follow-up sleep study will confirm it has resolved.'",
  "'He should start CPAP to be safe.' || CPAP is adult first-line",
  "'Snoring will return, so plan a second surgery.' || Not supported"],
  "Pediatric OSA first-line treatment is adenotonsillectomy. Do not assume improvement means cure; reinforce a follow-up sleep study.")

q("csa", "A nurse is teaching about central sleep apnea (CSA). Which statement correctly describes its cause?", [
  "'The tongue and soft tissue block the airway.' || That describes OSA",
  "'Enlarged tonsils narrow the airway in sleep.' || That describes pediatric OSA",
  "'A thick neck presses on the airway.' || That is an OSA risk",
  "*'The airway is open, but the brain fails to signal breathing.'"],
  "In CSA the airway is open but the brain fails to signal breathing, so there are pauses in effort without snoring. Risks include opioids, heart failure and stroke.")

q("pap", "A client with central sleep apnea is switched from CPAP to BiPAP. Which statement explains the change?", [
  "*'BiPAP uses two pressures and is used for hypoventilation-type CSA.'",
  "'BiPAP is more portable and cheaper than CPAP.' || BiPAP is more expensive",
  "'BiPAP gives one continuous pressure all night.' || That describes CPAP",
  "'BiPAP is used for hyperventilation-type CSA.' || That uses CPAP"],
  "CPAP gives one continuous pressure (4-20 cm H2O), is portable and is used for hyperventilation CSA. BiPAP gives two pressures (4-30), costs more and is used for hypoventilation CSA.")
