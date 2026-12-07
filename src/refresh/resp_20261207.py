T = "resp"; SET = "20261207"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("anat", "A nursing student is labeling an airway diagram for a skills lab. Which structures should be labeled as part of the UPPER respiratory tract? " + SATA, [
  "Bronchioles || Bronchioles are part of the lower tract.",
  "*Larynx",
  "*Trachea",
  "Alveoli || Alveoli are part of the lower tract.",
  "*Pharynx"],
  "Upper tract: nose, sinuses, pharynx, larynx, trachea. Lower tract: lungs, bronchi, bronchioles, alveoli.")

q("copd", "A 44-year-old woman with asthma and her 71-year-old father with COPD (chronic obstructive pulmonary disease) ask how their diseases differ. Which response by the nurse is accurate?", [
  "'Both of your conditions mainly affect the nose and sinuses.' || Asthma and COPD are lower-tract disorders.",
  "'His COPD mainly makes it hard to breathe in rather than out.' || COPD makes exhalation difficult.",
  "*'Your airway narrowing is reversible; his COPD is progressive and irreversible.'",
  "'Your asthma is irreversible, but his COPD reverses with inhalers.' || This reverses the facts."],
  "Asthma is chronic inflammation and narrowing of the bronchial tubes and is reversible. COPD is progressive and irreversible and makes exhalation difficult.")

q("mast", "A client with allergic asthma asks what histamine, leukotrienes and prostaglandins do once mast cells release them. Which response by the nurse is accurate?", [
  "'They dilate the airway and dry up the mucus.' || They narrow the airway and increase mucus.",
  "'They are made by red blood cells to carry oxygen.' || They are released by mast cells, not red blood cells.",
  "'They only act in the nose and never reach the lungs.' || They cause narrowing of the airway itself.",
  "*'They cause inflammation, edema and mucus that narrow the airway.'"],
  "Mast cells respond to allergens or antigens by releasing histamine, leukotrienes and prostaglandins, causing inflammation, edema and mucus that narrow the airway.")

q("ns", "During an admission interview, which client activity is controlled by the SOMATIC nervous system?", [
  "*The client talking with the nurse about her history",
  "The client's heart rate rising as she grows anxious || Heart rate is an involuntary, autonomic function.",
  "The client's blood pressure falling while she rests || Blood pressure is an involuntary, autonomic function.",
  "The client's respiratory rate changing while asleep || Respiratory rate is an involuntary, autonomic function."],
  "The peripheral nervous system divides into autonomic (involuntary: HR, BP, RR) and somatic (voluntary: walking, talking, reacting).")

q("symp", "Which statement correctly contrasts the sympathetic and parasympathetic nervous systems?", [
  "'Sympathetic increases secretions; parasympathetic decreases them.' || Sympathetic decreases secretions; parasympathetic increases them.",
  "*'Sympathetic dilates the bronchi; parasympathetic constricts them.'",
  "'Sympathetic slows the heart; parasympathetic speeds it up.' || Sympathetic increases HR; parasympathetic decreases it.",
  "'Sympathetic is cholinergic; parasympathetic is adrenergic.' || Sympathetic is adrenergic; parasympathetic is cholinergic."],
  "Sympathetic = fight or flight = adrenergic: bronchodilation, decreased secretions, increased HR. Parasympathetic = rest and digest = cholinergic: bronchoconstriction, increased secretions, decreased HR.")

q("symp", "A 40-year-old accountant is relaxing on the couch after dinner. Which body changes reflect parasympathetic dominance? " + SATA, [
  "*Bronchoconstriction",
  "Increased heart rate || Increased HR is a sympathetic effect.",
  "*Increased airway secretions",
  "Bronchodilation || Bronchodilation is a sympathetic effect.",
  "*Decreased heart rate"],
  "Parasympathetic = rest and digest = cholinergic: bronchoconstriction, increased secretions and decreased HR (heart rate).")

q("predict", "Which set of findings should the nurse expect in a client receiving an anticholinergic drug?", [
  "Constricted pupils, slower heart rate, more secretions || These are cholinergic effects.",
  "Dilated pupils, slower heart rate, faster peristalsis || Anticholinergics increase HR and decrease peristalsis.",
  "*Dilated pupils, faster heart rate, fewer secretions",
  "Constricted pupils, faster heart rate, frequent urination || Anticholinergics dilate pupils and cause urinary retention."],
  "Anticholinergic effects: pupil and bronchial dilation, decreased secretions, increased HR (heart rate), decreased peristalsis, and the bladder relaxes while the sphincter contracts (retention).")

q("predict", "A nurse compares an adrenergic drug with an adrenergic blocker for a study group. Which statement is accurate?", [
  "'Both drugs constrict the pupils and the bronchi.' || Only the blocker causes pupil and bronchial constriction.",
  "'The blocker raises heart rate; the adrenergic drug lowers it.' || The adrenergic drug raises HR; the blocker lowers it.",
  "'The adrenergic drug speeds peristalsis; the blocker slows it.' || Adrenergic stimulation decreases peristalsis.",
  "*'The adrenergic drug raises BP by vasoconstriction; the blocker lowers it by vasodilation.'"],
  "Adrenergic stimulation: increased HR, increased BP via vasoconstriction, decreased peristalsis. Adrenergic blocker: pupil and bronchial constriction, increased secretions, decreased HR, decreased BP via vasodilation.")

q("beta2", "A 29-year-old graphic designer with persistent asthma has used salmeterol daily for 3 months. Which finding at her follow-up visit BEST shows the drug is working?", [
  "Her heart rate is faster than at baseline || A faster HR is an adrenergic adverse effect, not a sign of effectiveness.",
  "*She has needed her rescue inhaler much less often",
  "She feels shaky for a short time after each dose || Tremor is an adverse effect, not a sign of effectiveness.",
  "She gets relief within seconds when an attack starts || Salmeterol is not used alone for acute attacks."],
  "A LABA (long-acting beta-2 agonist) such as salmeterol is evaluated by long-term stability and less rescue use. A SABA such as albuterol is evaluated by improved breath sounds and less wheezing.")

q("beta2", "A nurse gives albuterol to a 50-year-old mechanic who is wheezing. Which assessment should the nurse monitor for an adverse effect after the dose?", [
  "Blood glucose for hypoglycemia || Hypoglycemia is not a listed beta-2 agonist effect.",
  "Urine output for retention || Urinary retention is an anticholinergic effect.",
  "Pupils for constriction || Pupil constriction is a cholinergic effect.",
  "*Heart rate for tachycardia"],
  "Beta-2 agonists stimulate the sympathetic system, causing increased HR, tremors and nervousness. The nurse monitors for tachycardia and palpitations.")

q("anticho", "A 74-year-old man with COPD (chronic obstructive pulmonary disease) is about to start umeclidinium. Which item in his history should the nurse report to the provider before the first dose?", [
  "Frequent loose stools || Anticholinergics decrease peristalsis; diarrhea is not a listed caution.",
  "*Difficulty emptying his bladder",
  "A slow resting heart rate || Anticholinergics increase HR; a slow HR is not a listed caution.",
  "Thick airway mucus || Anticholinergics decrease secretions, which is a desired effect."],
  "Anticholinergics relax the bladder and contract the sphincter, causing urinary retention. They also dilate the pupil and can raise IOP (intraocular pressure) in glaucoma.")

q("anticho", "Which statement by a client starting ipratropium shows understanding of how the drug works?", [
  "*'It blocks acetylcholine, so my airways open and make less mucus.'",
  "'It stimulates my beta-2 receptors to open my airways.' || That describes beta-2 agonists such as albuterol.",
  "'It keeps more cAMP (cyclic adenosine monophosphate) in my airway muscle.' || That describes theophylline.",
  "'It stops my mast cells from releasing histamine.' || That describes cromolyn."],
  "Inhaled anticholinergics block acetylcholine, which causes bronchoconstriction and mucus, so they produce bronchodilation and decreased secretions. Ipratropium is short-acting; umeclidinium is long-acting.")

q("theo", "A 44-year-old night-shift security guard taking theophylline reports he cannot fall asleep after work. Which habit should the nurse address first?", [
  "Drinking a glass of water with each meal || Water is not a methylxanthine.",
  "Eating fresh fruit as an evening snack || Fresh fruit is not a methylxanthine source.",
  "*Drinking several cups of coffee during his shift",
  "Using a saline rinse for his nose at bedtime || Saline is not a CNS stimulant."],
  "Theophylline is a CNS (central nervous system) stimulant that can cause insomnia and nervousness. Methylxanthines are naturally found in caffeine and chocolate, so clients limit caffeine.")

q("theo", "A client has just started theophylline. Which findings should the nurse recognize as effects of its central nervous system stimulation? " + SATA, [
  "*Insomnia",
  "Drowsiness || Theophylline stimulates rather than sedates the CNS.",
  "*Nervousness",
  "Slowed, calm thinking || Theophylline enhances neuron excitability.",
  "Urinary retention || Urinary retention is an anticholinergic effect."],
  "Theophylline is a CNS (central nervous system) stimulant: enhanced neuron excitability, insomnia and nervousness. It blocks phosphodiesterase so more cAMP stays to relax smooth muscle.")

q("gluco", "A 57-year-old landscaper who has taken prednisone for 4 months now has a fever and a new productive cough. Why should the nurse report this promptly?", [
  "Prednisone causes bronchoconstriction that leads to cough || Prednisone reduces airway inflammation; it does not cause bronchoconstriction.",
  "The fever shows the prednisone dose is too low || Fever here suggests infection, not an underdose.",
  "*Prednisone suppresses the immune system, raising infection risk",
  "The cough is a sign of adrenal crisis from the drug || Adrenal crisis is a risk of stopping abruptly, not of continued use."],
  "Long-term glucocorticoids cause immunosuppression, so the nurse monitors for signs of infection. Other effects: hyperglycemia, muscle wasting, bone demineralization, fluid retention and weight gain.")

q("gluco", "A client with asthma asks how her fluticasone inhaler helps her airways. Which response by the nurse is accurate?", [
  "'It stimulates beta-2 receptors to give you quick relief.' || That describes albuterol.",
  "'It suppresses only leukotrienes, the way montelukast does.' || Glucocorticoids prevent release of leukotrienes, prostaglandins and histamine.",
  "*'It mimics cortisol and prevents release of inflammatory messengers.'",
  "'It blocks acetylcholine to dry up your secretions.' || That describes anticholinergics such as ipratropium."],
  "Glucocorticoids (prednisone, fluticasone, beclomethasone) mimic cortisol. They prevent release of leukotrienes, prostaglandins and histamine and decrease capillary permeability, reducing inflammation and edema.")

q("mastmed", "A nurse reviews a client's allergy and asthma medications. Which drug works by stabilizing mast cells?", [
  "Montelukast || Montelukast is a leukotriene modifier that suppresses leukotrienes.",
  "Cetirizine || Cetirizine is a second-generation antihistamine.",
  "*Cromolyn",
  "Guaifenesin || Guaifenesin is an expectorant."],
  "Cromolyn stabilizes mast cells, preventing release of leukotrienes and histamine. Montelukast suppresses leukotrienes. Both decrease inflammation and edema.")

q("antihist", "Which statement correctly compares diphenhydramine and cetirizine?", [
  "'Cetirizine has more anticholinergic effects than diphenhydramine.' || Diphenhydramine is the one with anticholinergic properties.",
  "'Both are second-generation drugs that do not cause drowsiness.' || Diphenhydramine is first-generation and sedating.",
  "'Diphenhydramine causes insomnia; cetirizine causes drowsiness.' || Diphenhydramine causes drowsiness; cetirizine is non-sedating.",
  "*'Diphenhydramine crosses the blood-brain barrier; cetirizine does not.'"],
  "First-generation diphenhydramine crosses the blood-brain barrier (drowsiness) and has anticholinergic properties (dry mouth, urinary retention, constipation). Second-generation cetirizine does not cross the BBB and is non-sedating.")

q("phenyl", "A client asks the nurse about using a phenylephrine nasal spray for congestion. Which client statement needs follow-up before use?", [
  "'My nose has been stuffy since I caught a cold.' || Nasal congestion is the reason for using phenylephrine.",
  "*'My blood pressure has been running high lately.'",
  "'I understand it narrows blood vessels in my nose.' || This correctly describes its vasoconstriction.",
  "'I have been sneezing a lot this week.' || Sneezing is not a caution for phenylephrine."],
  "Phenylephrine is a nasal sympathomimetic that stimulates adrenergic receptors, causing vasoconstriction in the nasal passages. Vasoconstriction can worsen hypertension or cardiac disease.")

q("cough", "A 26-year-old bartender has a wet cough with thick, sticky mucus, and the provider wants a drug that thins the mucus. Which drug fits?", [
  "*Acetylcysteine, a mucolytic",
  "Dextromethorphan, a non-opioid antitussive || Antitussives suppress a dry cough.",
  "Codeine, an opioid antitussive || Antitussives suppress a dry cough.",
  "Montelukast, a leukotriene modifier || Montelukast reduces inflammation, not mucus thickness."],
  "Productive cough needs mucus moved or thinned: expectorant (guaifenesin) moves mucus and mucolytic (acetylcysteine) thins it. Dry cough is suppressed with an antitussive (codeine, dextromethorphan).")

q("cough", "A nurse teaches a client about over-the-counter cough products. Which client statement shows correct understanding?", [
  "'Guaifenesin will quiet my dry, hacking cough.' || Guaifenesin is an expectorant for productive cough.",
  "'Codeine is a non-opioid choice for a dry cough.' || Codeine is an opioid antitussive.",
  "*'For a dry, hacking cough, dextromethorphan can suppress it.'",
  "'Acetylcysteine is the drug that stops a dry cough.' || Acetylcysteine is a mucolytic for productive cough."],
  "Dry cough is suppressed with an antitussive: codeine (opioid) or dextromethorphan (non-opioid). Productive cough uses an expectorant (guaifenesin) or mucolytic (acetylcysteine).")

q("nursing", "A nurse watches a 63-year-old client use a new inhaler and sees most of the mist land at the back of the throat. What is the nurse's main concern?", [
  "The canister may be past its expiration date || Expiration is not shown by this observation.",
  "The client used too many puffs of the drug || The concern is delivery, not the number of puffs.",
  "The drug will cause adrenal crisis right away || Adrenal crisis relates to stopping glucocorticoids abruptly.",
  "*The drug may not reach the bronchioles"],
  "The nurse checks inhaler technique to be sure the drug reaches the bronchioles, not just the back of the throat. Teaching covers purpose, timing, rescue vs maintenance, technique, expected effects and safety.")
