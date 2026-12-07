T = "e2w51"; SET = "20261207"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("svt", "A 45-year-old teacher with recurrent SVT asks which everyday habits could set off another episode. Which items should the nurse include? " + SATA, [
  "*Drinking several cups of coffee a day",
  "*Using a decongestant that contains pseudoephedrine",
  "Taking a daily walk after dinner || Walking is not a listed SVT trigger",
  "*Smoking cigarettes",
  "*Going without sleep and feeling fatigued"],
  "SVT triggers include stress, fatigue, caffeine, nicotine, alcohol, stimulants such as pseudoephedrine, ischemia, low magnesium or potassium, and hyperthyroidism.")

q("adeno", "A 52-year-old client with stable SVT is about to receive adenosine. Which statement by the nurse best prepares the client?", [
  "'You will feel sleepy for several hours afterward.' || Drowsiness is not the effect to warn about",
  "'You may notice a slow, burning feeling for an hour.' || Adenosine acts within seconds; this is not the expected warning",
  "*'You may briefly feel flushed, chest pressure or a sense of doom.'",
  "'You should feel nothing at all during this medicine.' || The client should be warned about expected brief effects"],
  "Warn the client before adenosine about flushing, chest pressure and a sense of impending doom. A brief pause on the monitor is expected because the half-life is under 10 seconds.")

q("cardiov", "A nurse is precepting a new graduate during synchronized cardioversion. Which statement by the new graduate shows understanding of the SYNC setting?", [
  "'SYNC is used so the shock can be given to a pulseless client.' || Pulseless rhythms get unsynchronized defibrillation",
  "*'SYNC times the shock so it is not delivered on the T wave.'",
  "'SYNC lets us leave the oxygen running during the shock.' || Oxygen is removed during the shock for fire risk",
  "'SYNC is only needed if the client has asystole.' || Asystole is not shocked at all"],
  "SYNC prevents shocking on the vulnerable T wave, which can cause V-fib. Defibrillation (unsynchronized) is for pulseless rhythms, and oxygen is removed during the shock.")

q("pvc", "A 59-year-old client with frequent PVCs has a potassium level that is low. Which statement by the nurse to a student best explains the link?", [
  "'High potassium is the electrolyte problem that causes PVCs.' || Low, not high, potassium is a listed cause",
  "'Electrolytes have no effect on PVCs; only stimulants do.' || Low potassium and magnesium are causes",
  "'The low potassium is from the PVCs, not a cause of them.' || Low potassium is listed as a cause of PVCs",
  "*'Low potassium and low magnesium are both causes of PVCs.'"],
  "PVC causes include low potassium or magnesium, hypoxia or ischemia, stimulants and digoxin toxicity. Frequent or multifocal PVCs, especially after MI, are reported.")

q("vt", "The cardiac monitor of a 64-year-old client alarms for ventricular tachycardia. The nurse finds the client unresponsive with no pulse. Which action is correct?", [
  "Give IV amiodarone and recheck in 5 minutes || Drug therapy is for stable VT with a pulse",
  "*Begin CPR and prepare for defibrillation",
  "Prepare for synchronized cardioversion || Synchronized cardioversion is for VT with a pulse that is unstable",
  "Obtain a 12-lead ECG first || A pulseless client needs CPR and defibrillation now"],
  "The pulse decides the path in VT. No pulse: CPR and defibrillation. Pulse and unstable: synchronized cardioversion. Pulse and stable: amiodarone or lidocaine and correct potassium and magnesium.")

q("torsades", "A nurse compares torsades de pointes with monomorphic ventricular tachycardia. Which feature points to torsades?", [
  "Every complex looks the same and is regular || That describes monomorphic, not polymorphic, VT",
  "A PR interval that lengthens until a beat drops || That is Wenckebach",
  "*Complexes twist around the baseline with a long QT",
  "An organized rhythm with no pulse || That is PEA"],
  "Torsades is polymorphic VT twisting around the baseline with a prolonged QT. IV magnesium sulfate is first line even if magnesium is normal; if pulseless, use unsynchronized defibrillation.")

q("mag", "A client receiving IV magnesium sulfate has deep tendon reflexes that are now much weaker than at baseline. Which action is best?", [
  "Document it as an expected effect || Flushing is expected; decreased reflexes are not",
  "Increase the rate to finish the dose sooner || More magnesium worsens toxicity",
  "*Report it as the earliest sign of toxicity",
  "Switch the infusion to gravity flow || Magnesium is never run by gravity"],
  "Decreased deep tendon reflexes are the earliest sign of magnesium toxicity and should be reported. The antidote is calcium gluconate, and magnesium is diluted and run on a pump.")

q("arrest", "During a code, the monitor shows an organized rhythm, but the 70-year-old client has no pulse. Which treatment does the nurse anticipate?", [
  "Unsynchronized defibrillation || PEA is not shockable",
  "Synchronized cardioversion || PEA is not shockable and the client is pulseless",
  "Adenosine by rapid IV push || Adenosine is for stable SVT",
  "*CPR, epinephrine and a search for reversible causes"],
  "An organized rhythm with no pulse is PEA. It cannot be diagnosed from the monitor alone; treat with CPR and epinephrine and look for reversible causes, with no shock.")

q("avblock", "A 40-year-old runner's routine ECG shows a PR interval of 0.24 seconds that stays the same, with a QRS after every P wave. Which nursing action is most appropriate?", [
  "*Note it as usually benign and monitor for progression",
  "Apply transcutaneous pacing pads now || Pacing is for symptomatic high-grade block",
  "Prepare for synchronized cardioversion || Cardioversion is not used for AV block",
  "Give adenosine to shorten the PR interval || Adenosine is contraindicated in higher-degree block and does not treat this"],
  "First-degree AV block is a delay, not a block: the PR is over 0.20 seconds and constant, with every P followed by a QRS. It is usually benign; monitor for progression.")

q("chb", "A nurse reviews a rhythm strip on which the P waves occur at a regular rate, the QRS complexes are slower and regular, and the PR interval varies with no pattern. How should the nurse interpret this?", [
  "First-degree AV block || In first-degree block the PR is constant",
  "Second-degree AV block type I || In Wenckebach the PR lengthens until a QRS drops",
  "*Third-degree (complete) heart block",
  "Second-degree AV block type II || In Mobitz II the PR stays constant"],
  "Third-degree heart block is complete AV dissociation: P waves at one rate, QRS at a slower rate, and the PR varies. Apply pacing pads; a permanent pacemaker is definitive.")

q("atropine", "Atropine is ordered for symptomatic bradycardia. Which client history should make the nurse use the most caution?", [
  "*An acute MI earlier today",
  "A seasonal allergy to pollen || This does not affect atropine use",
  "A recent ankle sprain || This does not affect atropine use",
  "A history of migraine headaches || This does not affect atropine use"],
  "Atropine is used cautiously after an MI because increasing the heart rate increases myocardial oxygen demand. Expected anticholinergic effects include tachycardia, dry mouth, blurred vision, urinary retention and confusion in older adults.")

q("pacer", "A client has a fixed-rate pacemaker. Which statement about how it works is accurate?", [
  "It fires only when the client's own rate drops below the set rate || That describes demand mode",
  "It shocks the heart if V-fib occurs || That is not how a pacemaker is described",
  "*It fires at the set rate regardless of the client's own rhythm",
  "It fires only when the client is active || Pacing is not tied to activity in this description"],
  "Fixed-rate mode fires regardless of the heart's rhythm. Demand mode, which most clients have, senses intrinsic beats and fires only below the programmed rate.")

q("pacecare", "The nurse is caring for a 73-year-old client who returned from permanent pacemaker insertion this morning. Which order should the nurse expect for confirming lead placement?", [
  "An echocardiogram || The chest X-ray confirms lead placement",
  "A CT scan of the head || This does not check the leads",
  "A 24-hour Holter monitor || This does not confirm lead placement or pneumothorax",
  "*A chest X-ray to check lead placement and for pneumothorax"],
  "A chest X-ray confirms pacemaker lead placement and checks for pneumothorax or hemothorax. Persistent hiccups suggest the lead may be pacing the diaphragm and are reported.")
