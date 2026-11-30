T = "resp"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("anat", "A client with rhinitis asks why he was given a nasal spray while his sister with asthma uses an inhaler. Which response by the nurse is accurate?", [
  "*'Nose problems often get nasal treatment; asthma drugs must reach the bronchioles.'",
  "'Nasal sprays are simply stronger than inhalers, so they work for any problem.' || Location, not strength, guides the choice",
  "'Asthma is an upper-tract disease, so it needs a different delivery method.' || Asthma is a lower-tract disorder",
  "'All respiratory drugs work the same way wherever they are given in the body.' || Location affects delivery and urgency"],
  "Location affects how a drug is delivered. Upper-tract rhinitis often uses nasal/topical treatment; lower-tract drugs are inhaled or systemic to reach the bronchioles and alveoli. Asthma and COPD are lower-tract disorders.")

q("copd", "A 61-year-old client with chronic bronchitis asks which part of the lungs is damaged. Which response by the nurse is accurate?", [
  "*The airways",
  "The alveoli || Alveolar damage is emphysema",
  "The nasal lining || Inflammation of the nasal lining is rhinitis",
  "The sinuses || Sinuses are part of the upper tract"],
  "COPD is progressive and irreversible and makes exhalation difficult. Emphysema is damage to the alveoli; chronic bronchitis is damage to the airways.")

q("mast", "Which triggers cause mast cells to respond in the airway?", [
  "*Allergens (noninfectious) and antigens (infectious)",
  "Only bacteria that have entered the alveoli || Mast cells respond to allergens and antigens, not only bacteria",
  "Only acetylcholine released by the nerves || Acetylcholine is a parasympathetic messenger, not the mast-cell trigger",
  "Only insulin released after a large meal || Insulin is unrelated to mast-cell activation"],
  "Mast cells respond to allergens (noninfectious) or antigens (infectious) by releasing histamine, leukotrienes and prostaglandins, causing inflammation, edema and mucus that narrow the airway.")

q("ns", "The autonomic nervous system divides into which two branches?", [
  "*Sympathetic and parasympathetic",
  "Somatic and autonomic || These are the two divisions of the peripheral nervous system",
  "Central and peripheral || These are not branches of the autonomic system",
  "Agonist and antagonist || These describe drug actions at receptors"],
  "The peripheral nervous system divides into autonomic (involuntary: HR, BP, RR) and somatic (voluntary). The autonomic system divides into sympathetic and parasympathetic.")

q("symp", "A client is resting after a meal. His heart rate slows and airway secretions increase. Which system is dominant?", [
  "*Parasympathetic (cholinergic)",
  "Sympathetic (adrenergic) || Sympathetic causes increased HR and decreased secretions",
  "Somatic (voluntary) || Somatic controls voluntary actions like walking and talking",
  "Fight or flight || Fight or flight is sympathetic"],
  "Parasympathetic = rest and digest = cholinergic: bronchoconstriction, increased secretions, decreased HR. Sympathetic = fight or flight = adrenergic: bronchodilation, decreased secretions, increased HR.")

q("symp", "Which drug categories BLOCK an autonomic response? " + SATA, [
  "*Alpha blockers",
  "*Beta blockers",
  "*Anticholinergics",
  "Sympathomimetics || These stimulate the sympathetic (adrenergic) system",
  "Parasympathomimetics || These stimulate the parasympathetic (cholinergic) system"],
  "Adrenergic drugs are sympathomimetics and cholinergic drugs are parasympathomimetics. Blockers include alpha and beta blockers (adrenergic) and anticholinergics.")

q("predict", "The nurse auscultates bowel sounds in a client receiving an anticholinergic drug. Which change is expected?", [
  "*Decreased peristalsis",
  "Increased peristalsis || Increased peristalsis is a cholinergic effect",
  "Increased secretions || Anticholinergics decrease secretions",
  "Bladder contraction || Anticholinergics relax the bladder"],
  "Anticholinergic effects: pupil and bronchial dilation, decreased secretions, increased HR, decreased peristalsis, and the bladder relaxes while the sphincter contracts (retention).")

q("predict", "A client starts an adrenergic blocker. Which pupil and airway effect should the nurse anticipate?", [
  "*Pupil and bronchial constriction",
  "Pupil and bronchial dilation || Dilation is an anticholinergic effect",
  "Bronchodilation with fewer secretions || Adrenergic blockers increase secretions",
  "Faster heart rate with vasoconstriction || That is adrenergic stimulation"],
  "Adrenergic blocker effects: pupil and bronchial constriction, increased secretions, decreased HR and decreased BP through vasodilation.")

q("beta2", "Which effects are the DESIRED results of beta-2 receptor stimulation? " + SATA, [
  "*Bronchodilation",
  "*Vasodilation",
  "*Decreased secretions",
  "Bronchoconstriction || Beta-2 stimulation dilates the bronchi",
  "Increased secretions || Beta-2 stimulation decreases secretions"],
  "Beta-2 receptors are in smooth muscle such as the lungs. Desired beta-2 effects: bronchodilation, vasodilation and decreased secretions.")

q("beta2", "A 66-year-old client with COPD is prescribed salmeterol. He asks when he should use it. Which response by the nurse is correct?", [
  "*'Use it on a fixed daily schedule to keep your airways stable.'",
  "'Use it only when you suddenly feel short of breath.' || Salmeterol is never used alone for acute symptoms",
  "'Use two puffs of it during an attack for faster relief.' || A LABA is not a rescue drug",
  "'Use it only on the days you also need your albuterol.' || It is fixed daily maintenance, not as needed"],
  "Salmeterol is a LABA used as fixed daily maintenance in COPD or persistent asthma and is never used alone for acute attacks. It is evaluated by long-term stability and less rescue use.")

q("anticho", "A client with glaucoma is prescribed ipratropium. The nurse explains the need for caution because anticholinergics:", [
  "*Dilate the pupil and can block drainage, raising IOP",
  "Constrict the pupil and lower the pressure in the eye || Anticholinergics dilate the pupil",
  "Increase eye secretions, which flood the drainage angle || Anticholinergics decrease secretions",
  "Slow the heart rate, which reduces blood flow to the eye || Anticholinergics increase HR"],
  "Anticholinergics block the parasympathetic response. They dilate the pupil and can obstruct drainage, raising IOP in glaucoma, and they cause urinary retention.")

q("anticho", "A client with COPD has used ipratropium for a week. Which finding shows a therapeutic effect?", [
  "*Easier breathing with less airway mucus",
  "More mucus produced with each cough || Anticholinergics decrease secretions",
  "Difficulty starting the urine stream || Urinary retention is an adverse effect",
  "Dilated pupils on the eye assessment || Pupil dilation is an adverse effect"],
  "Inhaled anticholinergics block acetylcholine, which causes bronchoconstriction and mucus, so the therapeutic result is bronchodilation and decreased secretions. Urinary retention and pupil dilation are adverse effects.")

q("theo", "A client starting theophylline asks which foods or drinks naturally contain the same type of drug. Which should the nurse name? " + SATA, [
  "*Coffee",
  "*Chocolate",
  "Grapefruit juice || Not named as a methylxanthine source",
  "Whole milk || Not named as a methylxanthine source"],
  "Methylxanthines such as theophylline are naturally found in caffeine and chocolate, so clients limit caffeine.")

q("theo", "The nurse reviews a client's medication list and sees theophylline. Which drug class is this?", [
  "*Methylxanthine",
  "Anticholinergic || Anticholinergics such as ipratropium block acetylcholine",
  "Glucocorticoid || Glucocorticoids such as prednisone mimic cortisol",
  "Beta-2 agonist || Beta-2 agonists such as albuterol stimulate beta-2 receptors"],
  "Theophylline is a methylxanthine. It blocks phosphodiesterase so more cAMP stays to relax smooth muscle, and it is a CNS stimulant that can cause insomnia and nervousness.")

q("gluco", "Prednisone, fluticasone and beclomethasone act by mimicking which body substance?", [
  "*Cortisol",
  "Insulin || Glucocorticoids raise blood glucose; they don't mimic insulin",
  "Acetylcholine || Acetylcholine causes bronchoconstriction and mucus",
  "Histamine || Glucocorticoids prevent histamine release"],
  "Glucocorticoids mimic cortisol. They prevent release of leukotrienes, prostaglandins and histamine and decrease capillary permeability, reducing inflammation and edema.")

q("gluco", "A client who has taken prednisone for months has thin arms and recently broke a wrist in a minor fall. Which adverse effects explain these findings? " + SATA, [
  "*Muscle wasting",
  "*Bone demineralization",
  "Weight loss from fluid shifts || Long-term use causes fluid retention and weight gain",
  "Low blood glucose || Long-term use causes hyperglycemia"],
  "Long-term glucocorticoid effects: hyperglycemia, immunosuppression, muscle wasting, bone demineralization, and fluid retention with weight gain.")

q("mastmed", "A client asks whether montelukast prevents histamine release like cromolyn. Which response by the nurse is accurate?", [
  "*'No; montelukast suppresses leukotrienes, while cromolyn blocks both.'",
  "'Yes; both drugs stabilize mast cells in exactly the same way.' || Only cromolyn stabilizes mast cells",
  "'No; montelukast is a rescue drug that opens the airways fast.' || Montelukast reduces inflammation and edema; it isn't rescue",
  "'Yes; montelukast blocks histamine but leaves leukotrienes alone.' || Montelukast suppresses leukotrienes"],
  "Cromolyn stabilizes mast cells, preventing release of leukotrienes and histamine. Montelukast is a leukotriene modifier that suppresses leukotrienes. Both decrease inflammation and edema by different routes.")

q("antihist", "A client taking diphenhydramine reports a very dry mouth. Which explanation is accurate?", [
  "*The drug has anticholinergic properties",
  "The drug does not cross the blood-brain barrier || Diphenhydramine does cross it; that causes drowsiness",
  "The drug acts as a CNS stimulant || Diphenhydramine is sedating, not stimulating",
  "The drug is a second-generation antihistamine || Diphenhydramine is first generation"],
  "First-generation diphenhydramine crosses the blood-brain barrier (drowsiness) and has anticholinergic properties: dry mouth, urinary retention and constipation. Second-generation cetirizine is non-sedating.")

q("phenyl", "A client with a cold uses a phenylephrine nasal spray. How should the nurse classify this drug?", [
  "*Nasal sympathomimetic",
  "First-generation antihistamine || Phenylephrine stimulates adrenergic receptors; it doesn't block histamine",
  "Inhaled anticholinergic || Phenylephrine does not block acetylcholine",
  "Expectorant || Expectorants such as guaifenesin move mucus"],
  "Phenylephrine is a nasal sympathomimetic that stimulates adrenergic receptors, causing vasoconstriction in the nasal passages. Use caution with hypertension or cardiac disease.")

q("cough", "Which cough medicine is a NON-opioid antitussive?", [
  "*Dextromethorphan",
  "Codeine || Codeine is an opioid antitussive",
  "Guaifenesin || Guaifenesin is an expectorant",
  "Acetylcysteine || Acetylcysteine is a mucolytic"],
  "Dry cough is suppressed with an antitussive: codeine (opioid) or dextromethorphan (non-opioid). Productive cough uses an expectorant (guaifenesin) or mucolytic (acetylcysteine).")

q("cough", "A 70-year-old has a wet cough bringing up thick mucus and was given codeine. Which concern should the nurse raise with the provider?", [
  "*Codeine suppresses cough; this cough needs mucus moved or thinned",
  "Codeine is a mucolytic and may thin the mucus far too much || Codeine is an opioid antitussive, not a mucolytic",
  "Codeine is a non-opioid, so it will be too weak for this cough || Codeine is an opioid antitussive",
  "Codeine works only for upper-tract hay fever, not coughs || Codeine is an antitussive for dry cough"],
  "Antitussives (codeine, dextromethorphan) suppress a dry cough. A productive cough needs mucus moved or thinned with an expectorant (guaifenesin) or mucolytic (acetylcysteine).")

q("nursing", "The nurse reviews the lecture's two key safety rules with a client who uses salmeterol and prednisone. Which client statement shows understanding?", [
  "*'I won't stop my prednisone suddenly on my own.'",
  "'I'll use my salmeterol alone when I have an attack.' || A LABA is never used alone for acute rescue",
  "'I'll stop my prednisone once I can breathe easier.' || Glucocorticoids must not be stopped abruptly",
  "'I'll double my salmeterol on days I feel tight.' || Salmeterol is fixed daily maintenance"],
  "The two major safety rules: don't use a LABA alone for acute rescue, and don't stop glucocorticoids abruptly (taper to prevent adrenal crisis).")
