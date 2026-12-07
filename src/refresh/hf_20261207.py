T = "hf"; SET = "20261207"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("co", "A nurse gives a nitrate to a 66-year-old client with heart failure. Which part of heart function does this drug mainly lower?", [
  "*How full the ventricle is at the end of diastole",
  "The resistance the ventricle pushes against || That is afterload; nitrates lower preload",
  "The strength of each ventricular squeeze || That is contractility",
  "The percent of blood pushed out each beat || That is the EF, not what nitrates lower"],
  "Preload is how full the ventricle is at the end of diastole. Diuretics and nitrates lower preload.")

q("targets", "A client with heart failure takes a drug that spills sodium and glucose into the urine. Which drug is this, and what does it target?", [
  "Hydralazine, which lowers afterload || Hydralazine opens arteries; it doesn't spill sodium and glucose",
  "Milrinone, which strengthens contractility || Milrinone is an IV inotrope",
  "*Empagliflozin, which lowers preload",
  "Dobutamine, which strengthens contractility || Dobutamine is an IV inotrope"],
  "SGLT2 inhibitors such as empagliflozin spill sodium and glucose into the urine, lowering preload. Hydralazine lowers afterload; dobutamine and milrinone target contractility.")

q("causes", "A clinic nurse screens a 50-year-old long-haul truck driver. Which items in his history are risk factors for heart failure? " + SATA, [
  "*Obesity",
  "*Smoking",
  "*Hypertension",
  "*Heavy alcohol use",
  "A low-salt diet || Salt excess, not limiting salt, adds risk"],
  "Risk factors include hypertension, obesity, smoking, alcohol, diabetes, sleep apnea, cocaine use, a previous heart attack and age 65+.")

q("comp", "A client with heart failure asks why she takes lisinopril and spironolactone when they don't remove much fluid. Which response is best?", [
  "'They make your heart squeeze harder.' || Inotropes such as digoxin do that",
  "*'They block RAAS, which slows harmful remodeling of the heart.'",
  "'They speed your heart to keep output up.' || A fast rate is the body's fix, not these drugs",
  "'They replace the need for daily weights.' || Daily weights are still needed"],
  "SNS and RAAS 'fixes' hold salt and water and tighten vessels, straining the heart. ACE inhibitors and spironolactone block RAAS and slow remodeling.")

q("sysdia", "A 76-year-old client with long-standing high BP has an S4 and an EF of 60%. Which statement describes the problem in her heart?", [
  "A big, weak ventricle can't squeeze || That describes systolic HFrEF",
  "Her EF shows a reduced ejection || An EF of 50% or more is preserved",
  "*A stiff ventricle can't relax and fill",
  "A narrow valve raises her preload || Aortic stenosis raises afterload"],
  "Diastolic HFpEF: the stiff ventricle can't relax and fill; EF 50% or more; S4. Systolic HFrEF: can't squeeze; EF 40% or less; S3.")

q("lr", "A 64-year-old retired librarian with heart failure now wakes at night short of breath and has a cough. Which other finding would the nurse expect from the same side of failure?", [
  "An enlarged liver with RUQ discomfort || That is a right-sided sign",
  "Sacral edema while on bedrest || That is a right-sided sign",
  "*Crackles that don't clear with coughing",
  "Jugular vein distension || That is a right-sided sign"],
  "Left = Lungs: crackles, cough, orthopnea, waking at night short of breath and pink frothy sputum. Right = rest of the body: JVD, dependent edema, an enlarged liver.")

q("lr", "A nurse assesses a 70-year-old client with heart failure. Which findings point to LOW cardiac output? " + SATA, [
  "*Restlessness",
  "*A fast heart rate",
  "*Low urine output",
  "Increasing urine output || Low output lowers urine output",
  "*Fatigue"],
  "Low cardiac output shows as new confusion, restlessness, cool pale skin, low urine output, fatigue and a fast heart rate.")

q("nyha", "Four clients have heart failure. Which client is in the most severe NYHA class?", [
  "A client short of breath only after climbing several flights of stairs || Symptoms only with heavy effort are less severe",
  "A client with no symptoms during usual activity || No symptoms is not the most severe class",
  "A client tired only after a long walk || Symptoms only with effort are less severe",
  "*A client short of breath while resting in bed"],
  "Symptoms at rest mean NYHA Class IV, the most severe class. Care may include transplant, LVAD, IV inotropes, or palliative or hospice care.")

q("bnp", "A nurse teaches a nursing student about BNP in heart failure. Which statements are accurate? " + SATA, [
  "*Stretched, overloaded ventricles release it",
  "*A higher BNP means more stretch",
  "*It should be trended rather than reacted to as one number",
  "A BNP under 100 confirms heart failure || Under 100 makes heart failure unlikely",
  "It replaces the echo for diagnosis || The echo is the gold standard"],
  "Stretched, overloaded ventricles release BNP; higher BNP means more stretch. Trend it; it supports but doesn't make the diagnosis alone.")

q("bnp", "The nurse reviews BNP results for four clients. Which result should concern the nurse most?", [
  "A BNP that fell from 1,500 to 700 during diuresis || A falling BNP shows treatment is working",
  "*A BNP that climbed from 400 to 1,100 over 2 days",
  "A BNP that has stayed under 100 || Under 100 makes heart failure unlikely",
  "A BNP that dropped steadily after IV furosemide || A falling BNP shows the ventricles are less stretched"],
  "Higher BNP means more ventricular stretch, so a rising trend suggests worsening failure. A falling BNP shows treatment is working.")

q("imaging", "A client asks why an echocardiogram was ordered when the BNP was already high. Which response is best?", [
  "'The echo uses radiation to see fluid in your lungs.' || An echo is ultrasound with no radiation",
  "'The BNP alone already made the diagnosis.' || BNP supports but doesn't make the diagnosis alone",
  "*'The echo shows your EF and is the gold standard for diagnosis.'",
  "'An ECG would show your EF better than an echo.' || The ECG finds causes and complications, not the EF"],
  "The echocardiogram is the gold standard because it shows the EF. It is a noninvasive ultrasound with no radiation.")

q("labs", "A 62-year-old client with heart failure develops new atrial fibrillation. Which lab would the nurse expect to check for a treatable cause?", [
  "Albumin || Low albumin worsens edema",
  "*TSH",
  "A1C || A1C is not used to find this cause",
  "LFTs || LFTs rise from liver congestion"],
  "Thyroid disease can cause or mimic heart failure and is treatable. Hyperthyroid can trigger A-fib; hypothyroid weakens the heart.")

q("hemo", "After aggressive diuresis, a client has a low CVP and is dizzy. Which order should the nurse question?", [
  "Report the low CVP to the provider || Reporting is appropriate",
  "Monitor the hourly urine output || Watching perfusion is appropriate",
  "Check for dizziness when standing || Assessing for over-diuresis is appropriate",
  "*Give another IV furosemide dose now"],
  "A low CVP suggests not enough volume, such as from over-diuresis, bleeding or dehydration. More diuretic would remove more volume.")

q("assess", "A heart failure client's urine output was 25 mL/hr and then 20 mL/hr over the last 2 hours. What should the nurse do?", [
  "Document it and recheck at the end of the shift || This output needs reporting now",
  "Encourage extra fluids and recheck || Fluids can worsen congestion",
  "*Report it to the provider",
  "Wait until output drops below 10 mL/hr || The report point is under 30 mL/hr"],
  "Report urine output under 30 mL/hr in a heart failure client. Low urine output is a sign of poor perfusion.")

q("assess", "A nursing student suggests a bronchodilator for a heart failure client who is wheezing. Which response by the nurse is best?", [
  "'Yes, a bronchodilator is the first fix for this wheeze.' || Heart failure wheezing comes from fluid",
  "*'This wheeze comes from fluid in the airway walls, so removing fluid fixes it.'",
  "'Extra IV fluids will thin the secretions.' || More fluid worsens congestion",
  "'Laying the client flat will ease the wheeze.' || Lying flat worsens lung congestion"],
  "In heart failure, fluid in the airway walls causes wheezing, and removing fluid with diuretics fixes it.")

q("weight", "A 58-year-old hairdresser with heart failure tells the home health nurse, 'I gained 5 pounds this week, but I'm not short of breath.' Which response is best?", [
  "'Since you can breathe fine, wait and see.' || Weight gain can come before shortness of breath",
  "'That gain is likely from eating more.' || Weight gain in heart failure means fluid",
  "'Drink more water to flush the extra weight.' || Extra fluid worsens overload",
  "*'Let's report this to your provider today.'"],
  "Report a gain of 2–3 lb in 24 hours or 5 lb in a week. Weight gain is an early sign of worsening failure and can come before the client feels short of breath.")

q("weight", "A nurse makes follow-up calls to heart failure clients. Which client reports should be reported to the provider? " + SATA, [
  "*'I gained 3 pounds since yesterday morning.'",
  "*'I gained 5 pounds over this past week.'",
  "'I lost 1 pound this week.' || Loss of 1 lb is not a report point",
  "*'I need an extra pillow to sleep now.'",
  "'I weigh at the same time each morning.' || This is correct technique"],
  "Report 2–3 lb in 24 hours or 5 lb in a week. Needing more pillows, new crackles, confusion and less urine are also early signs of worsening.")

q("edjvd", "A heart failure client had no JVD yesterday. Today, with the head of the bed at 45 degrees, the nurse sees new JVD. How should the nurse interpret this?", [
  "It shows exactly how severe the heart failure is || JVD doesn't show exact severity",
  "*It suggests fluid retention and should be reported",
  "It is a normal finding at this angle || New JVD is not normal",
  "It confirms heart failure as the only cause || Kidney failure and tamponade can also cause it"],
  "New or worse JVD suggests fluid retention and should be reported. JVD usually means too much pressure on the right side.")

q("pillars", "A 61-year-old client with HFrEF asks which of her medicines help her live longer. Which should the nurse name? " + SATA, [
  "*Sacubitril/valsartan",
  "*Metoprolol succinate",
  "*Dapagliflozin",
  "*Spironolactone",
  "Furosemide || Diuretics treat symptoms only"],
  "The four pillars (an ARNI or ACE inhibitor/ARB, a beta blocker, an aldosterone antagonist and an SGLT2 inhibitor) lower death and hospitalization. Diuretics and digoxin treat symptoms only.")

q("loop", "After several doses of IV furosemide, a 69-year-old client is dizzy on standing, has rising BUN and creatinine, and her weight dropped quickly. What should the nurse do?", [
  "Give the next dose early to finish diuresis || More diuretic would remove more volume",
  "Offer a salt substitute with meals || Salt substitutes are potassium",
  "*Report it before the next dose; too much fluid may have been removed",
  "Have her stand quickly to test her balance || Rising slowly prevents falls"],
  "Rising BUN and creatinine, less urine, dizziness when standing and fast weight loss suggest too much fluid was removed. Report before the next dose.")

q("loop", "A nurse prepares to give IV push furosemide. Which action is correct?", [
  "Push it rapidly for faster diuresis || A fast push can cause ototoxicity",
  "*Push it slowly over 1–2 minutes per 20 mg and ask about hearing",
  "Give it even though potassium is 3.2 mEq/L || Hold for potassium under 3.5",
  "Skip lung sounds since the drug treats them || Check lung sounds before the dose"],
  "Give IV push furosemide slowly, 1–2 minutes per 20 mg; a fast push can cause ringing in the ears. Check BP, potassium, weight, I&O and lung sounds first.")

q("spiro", "A nurse teaches a 55-year-old client starting spironolactone. Which client statement shows understanding?", [
  "'I'll use a salt substitute instead of salt.' || Salt substitutes are potassium",
  "'I'll take extra potassium pills each day.' || Spironolactone keeps potassium in the body",
  "*'I'll report breast tenderness or an irregular heartbeat.'",
  "'This is my strongest water pill.' || Spironolactone is a weak diuretic"],
  "Spironolactone keeps potassium in the body, so avoid salt substitutes. Report breast tenderness, weakness or tingling, an irregular heartbeat and menstrual changes.")

q("ace", "A client takes enalapril for heart failure. Which new order should the nurse question?", [
  "Hold enalapril for potassium over 5.0 || This is the correct hold parameter",
  "*Add losartan to the enalapril",
  "Watch for low BP after the first dose || This is correct monitoring",
  "Teach the client to avoid NSAIDs || This is correct teaching"],
  "Never give an ARB with an ACE inhibitor or sacubitril/valsartan. Watch for low BP after the first ACE inhibitor dose and hold for potassium over 5.0.")

q("arb", "Which client would the nurse expect the provider to switch from an ACE inhibitor to an ARB?", [
  "*A client on lisinopril with a dry, tickly cough for weeks",
  "A client with a potassium of 5.6 mEq/L || ARBs can also raise potassium",
  "A client who just learned she is pregnant || ARBs are also avoided in pregnancy",
  "A client already taking sacubitril/valsartan || An ARB is never given with it"],
  "ACE inhibitors cause a bradykinin cough; ARBs don't, giving the same benefits without the cough. ARBs can still raise potassium and are avoided in pregnancy.")

q("arni", "Sacubitril/valsartan is ordered to start today for a client whose last enalapril dose was 12 hours ago. What should the nurse do?", [
  "Give it now; 12 hours is enough of a gap || The gap must be 36 hours",
  "Give it now and watch the BP closely || The risk is angioedema, not just low BP",
  "*Hold it and clarify the order with the provider",
  "Give both drugs together tonight || Overlap risks angioedema"],
  "An ACE inhibitor to sacubitril/valsartan switch needs a 36-hour gap. Both drugs block bradykinin breakdown, so overlap risks angioedema.")

q("arni", "A nurse teaches a 64-year-old client starting sacubitril/valsartan. Which client statements show understanding? " + SATA, [
  "*'I'll call 911 if my lips or tongue swell.'",
  "*'I won't take it with my old lisinopril.'",
  "'I'll keep taking my valsartan pills too.' || It already contains valsartan",
  "*'I'll tell my provider if I could be pregnant.'",
  "'Tongue swelling can wait until my next visit.' || Airway swelling is an emergency"],
  "Swelling of the lips, tongue or airway is an emergency. Never combine with an ACE inhibitor or an ARB, and it is avoided in pregnancy.")

q("bb", "A client is starting metoprolol succinate for HFrEF. Which client statement needs more teaching?", [
  "'It slows my heart so it can fill better.' || This is correct",
  "'My EF may improve over time.' || This is correct",
  "'Stopping suddenly could make my heart race.' || This is correct",
  "*'I'll stop it once my blood pressure is normal.'"],
  "Beta blockers slow the heart so it fills better, and EF can improve over time. Never stop them suddenly; that can cause a rebound fast heart rate and high BP.")

q("sglt2", "A client taking dapagliflozin calls with the flu and can't keep fluids down. What should the nurse advise?", [
  "*'Call your provider; this drug may need to be held.'",
  "'Keep taking it; your glucose is normal.' || Euglycemic DKA can occur with normal glucose",
  "'Take it only when your sugar is high.' || It treats the heart and kidneys, not just sugar",
  "'Skip meals but keep taking it as usual.' || Not eating or drinking is a reason to call"],
  "Teach clients on SGLT2 inhibitors to call the provider if they're vomiting or can't eat or drink. Euglycemic DKA can occur, so the drug is held and the provider notified.")

q("dig", "An 84-year-old client on digoxin is confused and sees yellow-green halos around lights. The level is high. Which drug does the nurse anticipate?", [
  "Milrinone || Milrinone is an IV inotrope",
  "Hydralazine || Hydralazine lowers afterload",
  "Furosemide || Furosemide removes fluid",
  "*Digoxin immune Fab"],
  "Yellow-green halos and confusion are later signs of digoxin toxicity. The antidote is digoxin immune Fab.")

q("dig", "Which factors raise a client's risk of digoxin toxicity? " + SATA, [
  "*Low potassium",
  "*Low magnesium",
  "*Kidney problems",
  "*Older age",
  "Younger age || Older age raises the risk"],
  "Low potassium, low magnesium, kidney problems and older age raise the risk of digoxin toxicity. Furosemide lowers potassium, adding to the risk.")

q("vasoino", "A nurse cares for a client on an IV milrinone infusion. Which findings should the nurse watch for? " + SATA, [
  "*Low blood pressure",
  "*Dysrhythmias",
  "Ringing in the ears || This is from a fast furosemide push",
  "Breast tenderness || This is from spironolactone",
  "Genital itching || This is from SGLT2 inhibitors"],
  "IV dobutamine and milrinone need telemetry and frequent BP and urine checks. Watch for low BP and dysrhythmias.")

q("check", "A nurse reviews hold parameters. For a potassium of 5.6 mEq/L, which drugs would the nurse hold? " + SATA, [
  "*Spironolactone",
  "*Lisinopril",
  "Furosemide || Furosemide is held for potassium under 3.5",
  "*Sacubitril/valsartan",
  "Metoprolol || A beta blocker's checks are apical HR and BP"],
  "Hold spironolactone, ACE inhibitors and sacubitril/valsartan for potassium over 5.0. Hold furosemide for potassium under 3.5.")

q("check", "A client takes furosemide and digoxin. Morning potassium is 3.4 mEq/L. Why does the nurse notify the provider before giving them?", [
  "Low potassium makes digoxin less effective || Low potassium makes it more toxic",
  "*Low potassium is a furosemide hold point and makes digoxin toxicity more likely",
  "This potassium is normal, so both can be given || Hold furosemide for potassium under 3.5",
  "A salt substitute should be given first || Don't treat potassium on your own"],
  "Hold furosemide and notify for potassium under 3.5. Furosemide lowers potassium, and low potassium makes digoxin more toxic.")

q("ape", "A client is in acute pulmonary edema and the nurse has called for help. Which actions are appropriate? " + SATA, [
  "*Sit the client upright with legs dangling",
  "*Give high-flow oxygen",
  "*Use a calm voice and explain what is happening",
  "Raise the legs on pillows || This sends fluid back to the lungs",
  "Start an IV fluid bolus || Extra fluid worsens pulmonary edema"],
  "In acute pulmonary edema: sit up with legs dangling, give high-flow oxygen and prepare for BiPAP, give IV furosemide and nitroglycerin if BP allows, and stay calm.")

q("ape", "During treatment for acute pulmonary edema, which finding shows the client is getting worse?", [
  "Anxiety || This is an early sign",
  "*An O2 sat that keeps dropping despite high-flow oxygen",
  "Fast breathing || This is an early sign",
  "A new cough || This is an early sign"],
  "Early signs are anxiety, fast breathing, cough and crackles. Late signs include pink frothy sputum, blue cool clammy skin, O2 sat dropping despite oxygen, confusion and low BP.")

q("dc", "Which activity plan fits a 74-year-old client hospitalized with heart failure?", [
  "Strict bedrest until discharge || Activity is slowly increased",
  "Pushing through fatigue to build strength || Space activities with rest",
  "*Spacing activities with rest and slowly increasing activity",
  "Doing all care at once to rest afterward || Space activities with rest"],
  "Hospital care: space out activities with rest, slowly increase activity, give stool softeners, offer small frequent meals, and keep the head of the bed up.")

q("adv", "A client is going home with an LVAD. Which teaching should the nurse include?", [
  "'You'll have a strong pulse at your wrist.' || An LVAD often leaves no palpable pulse",
  "'Your bleeding risk is low with this device.' || LVAD clients are on anticoagulants",
  "*'Watch the driveline site for signs of infection.'",
  "'You can stop your anticoagulant once home.' || LVAD clients stay on anticoagulants"],
  "LVAD clients are on anticoagulants and at risk for driveline infection. An LVAD often leaves no palpable pulse.")

q("life", "A parent of a 2-month-old with a congenital heart defect describes the baby. Which report suggests heart failure?", [
  "'He has more wet diapers than usual.' || Fewer wet diapers is the sign",
  "*'He sweats and breathes fast while feeding.'",
  "'He feeds eagerly and gains weight steadily.' || Poor weight gain is the sign",
  "'He sleeps quietly through the night.' || This is not a listed sign"],
  "Signs of heart failure in a baby include sweating during feeds, poor weight gain, fast breathing and fewer wet diapers, usually from congenital heart defects.")

q("cm", "Which client's cardiomyopathy would the nurse expect to be managed like HFrEF, possibly with an LVAD or transplant?", [
  "A teen athlete with a thick septum || That is hypertrophic",
  "A client with stiff walls from amyloidosis || That is restrictive",
  "*A client with large, thin, weak chambers and a low EF",
  "A client with a normal EF and right-sided signs || That is restrictive"],
  "Dilated cardiomyopathy has large, thin, weak chambers and a low EF. It is managed like HFrEF with heart failure medications, anticoagulants, an ICD, and an LVAD or transplant.")

q("hcm", "A 19-year-old soccer player with hypertrophic cardiomyopathy asks about using the hot tub on vacation. Which response is best?", [
  "'A short soak is fine if you rest afterward.' || Hot tubs are avoided in HCM",
  "*'Avoid hot tubs and saunas; your ventricle needs to stay filled.'",
  "'Hot tubs help by lowering your preload.' || HCM needs filling",
  "'It's safe if you have a drink to relax first.' || Alcohol is also avoided"],
  "HCM clients avoid hot tubs, saunas, alcohol, competitive sports, sudden standing, straining, nitroglycerin, digoxin and heavy diuresis. The ventricle needs filling.")

q("hcm", "A client with hypertrophic cardiomyopathy asks why verapamil was prescribed. Which explanation is accurate?", [
  "'It removes fluid to lower your preload.' || HCM needs filling; heavy diuresis is avoided",
  "'It makes the septum squeeze harder.' || It slows the heart",
  "'It raises your EF right away.' || It works by letting the ventricle fill",
  "*'Slowing the heart lets the ventricle fill.'"],
  "Beta blockers, verapamil and diltiazem help HCM because slowing the heart lets the ventricle fill. A less-full ventricle lets the thick septum block outflow more.")
