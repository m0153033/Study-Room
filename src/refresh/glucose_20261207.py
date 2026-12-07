T = "glucose"; SET = "20261207"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

# norm
q("norm", "A 32-year-old marathon runner asks which pancreatic cells make insulin. What is the nurse's best answer?",
  ["Alpha cells || Alpha cells make glucagon, which raises glucose",
   "*Beta cells",
   "Liver cells || The liver stores glucose as glycogen; it doesn't make insulin",
   "Kidney cells || The pancreas, not the kidney, makes insulin"],
  "The pancreas makes insulin in the beta cells. Glucagon from the alpha cells is the backup that raises glucose.")

# metsyn (HI)
q("metsyn", "A 47-year-old female accountant has a 34-inch waist, triglycerides of 158 mg/dL, HDL of 52 mg/dL, BP of 134/88 and fasting glucose of 108 mg/dL. Does she meet metabolic syndrome criteria?",
  ["No; her waist is under 35 inches || Only 3 of the 5 criteria are needed",
   "No; her HDL is normal for a woman || Three other criteria still count",
   "Yes; her waist and HDL both count || Waist must be 35 or more and HDL under 50 for a woman",
   "*Yes; triglycerides, BP and glucose give her 3 criteria"],
  "Three or more of five criteria = metabolic syndrome. Triglycerides 150 or higher, BP 130/85 or higher, and fasting glucose 100 or higher each count.")
q("metsyn", "A 62-year-old male farmer is screened at a clinic. Which findings count toward metabolic syndrome? " + SATA,
  ["*Waist of 42 inches",
   "HDL of 42 mg/dL || For a man, HDL counts only under 40",
   "*Triglycerides of 150 mg/dL",
   "*Fasting glucose of 100 mg/dL",
   "BP of 128/84 with no BP medication || The cutoff is 130/85 or higher, or taking BP medication"],
  "Men: waist 40 inches or more and HDL under 40 count. Triglycerides 150 or higher and fasting glucose 100 or higher also count.")

# metsx
q("metsx", "A 51-year-old client with metabolic syndrome is told she has fatty liver. Which long-term complication can this lead to if untreated?",
  ["Type 1 diabetes || Type 1 is autoimmune destruction of beta cells",
   "Pernicious anemia || That is linked to B12 loss after gastric bypass",
   "*Cirrhosis",
   "Dumping syndrome || That follows bariatric surgery"],
  "Untreated metabolic syndrome raises the risk of type 2 diabetes, MI, stroke and cirrhosis from fatty liver.")

# metmgmt (HI)
q("metmgmt", "A 44-year-old night-shift nurse with metabolic syndrome asks why her plan includes lifting weights. What is the best explanation?",
  ["It replaces the 150-minute weekly exercise goal || Both are part of the plan",
   "*Resistance training helps muscles take up glucose",
   "It is required before bariatric surgery || That is not the reason taught",
   "It mainly raises the HDL to over 60 || That is not the reason taught"],
  "The exercise goal is at least 150 minutes a week of moderate exercise. Resistance training helps muscles take up glucose.")
q("metmgmt", "A client with newly diagnosed metabolic syndrome says, 'I feel fine, so I'll wait to change my habits.' What is the nurse's best response?",
  ["That's reasonable until your labs get worse || Prevention is the focus",
   "You'll need medication first, then lifestyle changes || Lifestyle change is the primary intervention",
   "*Diet, exercise and weight loss now are the main treatment",
   "Bariatric surgery is usually the first step || Surgery follows failed conservative management"],
  "Early metabolic syndrome usually has no symptoms. Lifestyle modification is the primary intervention, with a focus on health promotion and prevention.")

# metdrugs (HI)
q("metdrugs", "A 70-year-old client who takes metformin has a new prescription for cimetidine. Which risk concerns the nurse?",
  ["Hypoglycemia from metformin alone || Metformin doesn't cause hypoglycemia by itself",
   "Pancreatitis || That is a GLP-1 and gliptin risk",
   "*Lactic acidosis",
   "Fluid retention and heart failure || That is a TZD risk"],
  "Alcohol and cimetidine increase the risk of lactic acidosis with metformin. Kidney function is monitored.")
q("metdrugs", "The nurse reviews orders for a client on metformin who had a CT scan with IV contrast this morning. Which order needs clarification?",
  ["Monitor kidney function || This is appropriate with metformin",
   "Teach the client to avoid alcohol || This lowers lactic acidosis risk",
   "B12 supplement as needed || Long-term metformin can cause B12 malabsorption",
   "*Resume metformin with tonight's dinner"],
  "Metformin is held for at least 48 hours after IV contrast. Monitor kidney function, avoid alcohol, and watch for B12 malabsorption.")

# barind
q("barind", "A client is comparing bariatric procedures. Which statements are accurate? " + SATA,
  ["*Roux-en-Y gastric bypass is both restrictive and malabsorptive",
   "*Sleeve gastrectomy is irreversible",
   "The adjustable gastric band has the highest surgical risk || It has the lowest surgical risk",
   "*Band complications include slippage, erosion and port problems",
   "Sleeve gastrectomy bypasses part of the small intestine || That describes Roux-en-Y"],
  "Roux-en-Y is the gold standard: restrictive and malabsorptive with strong diabetes remission. Sleeve is restrictive and irreversible. The band has the lowest surgical risk.")

# barcare
q("barcare", "A client after bariatric surgery asks why the nurse insists on SCDs and walking so soon. What is the reason?",
  ["To prevent dumping syndrome || Dumping is tied to high-carb food",
   "To shrink the liver || That is the purpose of the pre-op liquid diet",
   "To test the staple line || An upper GI contrast study checks this",
   "*Obesity is a hypercoagulable state, so clot prevention matters"],
  "After bariatric surgery: walk within 4–6 hours, SCDs while in bed, semi-Fowler's and incentive spirometer. Obesity is a hypercoagulable state.")

# bardc (HI)
q("bardc", "A 45-year-old client 1 year after gastric bypass reports fatigue and pale skin and admits she stopped taking iron. Which complication does the nurse suspect?",
  ["Anastomotic leak || A leak is an early surgical emergency",
   "Osteoporosis || That is linked to calcium and vitamin D",
   "*Iron-deficiency anemia",
   "Dumping syndrome || Dumping follows high-carb food"],
  "Bypassing part of the small intestine impairs absorption of B12, folate, iron and calcium, so supplements are taken for life.")
q("bardc", "A client after gastric bypass has tolerated full liquids. Which diet stage comes next?",
  ["*Pureed foods",
   "Clear liquids || Clear liquids come before full liquids",
   "Solid foods || Solids come after pureed foods",
   "A regular diet with desserts || Sweets cause dumping"],
  "The diet goes clear liquids, then full liquids, then pureed, then solid foods.")

# dx (HI)
q("dx", "A 40-year-old client is scheduled for a fasting blood glucose. Which statement shows understanding?",
  ["I'll fast for 1 hour before the test || At least 8 hours are needed",
   "I'll have a light breakfast first || Food raises the result",
   "*I can drink water but no food for at least 8 hours",
   "I'll drink a sugary drink first || That is not part of a fasting test"],
  "Fast for at least 8 hours before a fasting glucose. Water is OK; food raises the result.")
q("dx", "A client asks why the A1C reflects about 3 months of glucose control. What is the best explanation?",
  ["It averages your fingerstick readings || It is a lab test on the blood",
   "It measures glucose in the urine || It depends on red blood cells",
   "It reflects mainly the last meal || It shows about 3 months",
   "*It matches the life of a red blood cell"],
  "The A1C shows about 3 months of glucose control, the life of a red blood cell. Anemia can make it inaccurate.")

# types
q("types", "A 22-year-old was diagnosed with diabetes at 15. It is not autoimmune, and her mother and grandmother have the same kind. Which type is most likely, and what is the drug of choice?",
  ["Type 1; insulin from day one || It is not autoimmune",
   "*MODY; glipizide",
   "Gestational; insulin || She is not pregnant",
   "Type 2; lifestyle change only || This pattern is an inherited gene"],
  "MODY is autosomal dominant, not autoimmune, often mistaken for type 1, with onset around age 10–45. Glipizide is the drug of choice.")

# t1t2 (HI)
q("t1t2", "Which client has a type 2 diabetes risk factor that CANNOT be changed?",
  ["A client who sits most of the day || A sedentary lifestyle can be changed",
   "A client who smokes || Smoking can be changed",
   "*A client who had gestational diabetes",
   "A client who sleeps 5 hours a night || Poor sleep can be changed"],
  "Past gestational diabetes, PCOS, age over 45 and family history are non-modifiable. Sedentary lifestyle, obesity, smoking and poor sleep can be changed.")
q("t1t2", "Which finding is more typical of type 1 than type 2 diabetes?",
  ["Slow weight gain in an older adult || That fits type 2",
   "Insulin resistance || That is the basis of type 2",
   "Frequent urination || Seen in both types",
   "*Sudden onset in a thin child, first seen as DKA"],
  "Type 1 is autoimmune destruction of beta cells and often first shows up as DKA in children. Type 2 is insulin resistance.")

# monitor
q("monitor", "A 19-year-old college student on insulin treated a low with juice. How long should the student keep checking glucose?",
  ["Only once more the next morning || Recheck right after treatment",
   "*Until it is back to normal",
   "Once, 1 hour later || Rechecks continue until normal",
   "No more checks are needed || A low must be rechecked"],
  "Checks are done before meals and snacks, at bedtime, before driving or exercise, when shaky or sweaty, and after treating a low until it's back to normal.")

# insulin
q("insulin", "A client with diabetes is ill. Which insulin does the nurse expect to continue as steady background coverage?",
  ["Lispro || Rapid-acting mealtime insulin lasting 2–4 hours",
   "Glucagon || It raises glucose and is not an insulin",
   "Pramlintide || It is an amylin mimetic, not insulin",
   "*Glargine"],
  "Glargine gives steady background coverage for about 24 hours without a peak. Keep giving basal insulin on sick days.")

# insadmin (HI)
q("insadmin", "A client with obesity is learning to inject insulin. Which technique does the nurse teach?",
  ["*Spread the skin instead of pinching, and rotate sites",
   "Pinch the skin and inject at 45 degrees || 45 degrees is for thin clients",
   "Inject through clothing to save time || Not correct technique",
   "Use the same spot so absorption is predictable || Rotate to prevent lipodystrophy"],
  "Inject at 90 degrees (45 for thin clients). In a client with obesity, spread the skin. Rotate sites to prevent lipodystrophy.")
q("insadmin", "A nursing student asks why regular insulin is drawn up before NPH when mixing. What is the best answer?",
  ["NPH works faster, so it goes in last || That is not the reason",
   "The order doesn't matter || Clear is drawn before cloudy",
   "*It keeps cloudy NPH out of the clear vial",
   "Regular insulin must be warmed first || That is not the reason"],
  "Draw up regular (clear) first, then NPH (cloudy). Clear before cloudy keeps the cloudy insulin out of the clear vial.")

# drugint
q("drugint", "A client on insulin plans to have several drinks at a wedding. What should the nurse teach?",
  ["Alcohol raises glucose, so take extra insulin || Alcohol can cause a low",
   "A low can only happen while drinking || Lows often come hours later",
   "*A low can happen hours later, often overnight",
   "Alcohol has no effect on glucose || The liver is busy with alcohol"],
  "The liver is busy breaking down alcohol, so it doesn't release glucose. A low can come hours later, often overnight.")

# injectables (HI)
q("injectables", "A client on liraglutide asks why it makes them feel full sooner. What is the explanation?",
  ["It spills glucose into the urine || That is an SGLT2 inhibitor",
   "It blocks carb breakdown in the gut || That is acarbose",
   "*It slows stomach emptying",
   "It releases insulin no matter the glucose || It releases insulin only when glucose is high"],
  "GLP-1 agonists release insulin only when glucose is high, slow the stomach and cause fullness.")
q("injectables", "The nurse returns calls from four clients on semaglutide. Which report needs immediate action?",
  ["Mild nausea after large meals || Expected; eat smaller portions",
   "*Severe abdominal pain that goes through to the back",
   "Constipation this week || A common side effect",
   "Eating less than usual || Fullness is an expected effect"],
  "Pancreatitis is the most important GLP-1 complication: stop the drug and get evaluated now. Nausea, vomiting, diarrhea or constipation are common.")

# orals
q("orals", "A client is starting glipizide. When should the client take it?",
  ["With the first bite of each meal || That is acarbose",
   "*30 minutes before meals",
   "At bedtime || Not the timing taught",
   "Once a week || Not the timing taught"],
  "Sulfonylureas are taken 30 minutes before meals. They cause hypoglycemia and weight gain and are contraindicated in type 1 and pregnancy.")

# sglt2
q("sglt2", "Which client history makes the nurse question an order for an SGLT2 inhibitor?",
  ["Heart failure || Not listed as a contraindication",
   "Mild CKD || Not listed as a contraindication",
   "Type 2 diabetes || This is who it is for",
   "*Active bladder cancer"],
  "SGLT2 inhibitors are not given in type 1 diabetes, dialysis or active bladder cancer. Rare risks: euglycemic DKA and Fournier's gangrene.")

# hyper
q("hyper", "A client asks what causes the dawn phenomenon. What does the nurse explain?",
  ["*Early-morning growth hormone raises glucose",
   "Too much evening insulin || That is the Somogyi effect",
   "An overnight low followed by a rebound || That is the Somogyi effect",
   "Skipping breakfast || Not the cause taught"],
  "Dawn phenomenon: early-morning growth hormone raises glucose, and insulin may be increased. A 3 a.m. glucose tells it apart from Somogyi.")

# hypo (HI)
q("hypo", "A 67-year-old retired teacher is awake with a glucose of 62 mg/dL. Which choice should the nurse give?",
  ["A hard-boiled egg || Protein is not a fast-acting carb",
   "A handful of almonds || Fat is not a fast-acting carb",
   "*1/2 cup of regular soda",
   "A spoonful of peanut butter || Not a fast-acting carb"],
  "Treat with 15 g of fast carbs: 4 oz of juice, 1/2 cup regular soda, glucose tablets or 1 cup of milk. Recheck in 15 minutes.")
q("hypo", "The nurse has four clients with diabetes. Which client should the nurse see FIRST?",
  ["A client with a glucose of 180 before lunch || High but not urgent",
   "A client asking about a glucose monitor || A teaching need",
   "*A client who is shaky and sweaty with a glucose of 52",
   "A client with a glucose of 95 at bedtime || Within normal range"],
  "A glucose below 70 is hypoglycemia. Shakiness and sweating are signs of a low; treat with the 15-15 rule.")

# dka (HI)
q("dka", "Before treatment, a client in DKA has a potassium of 5.4 mEq/L. A student says potassium won't need watching. Which correction is best?",
  ["*Potassium drops once insulin starts",
   "Potassium will keep rising || It drops with insulin",
   "Potassium only matters in HHS || It matters in DKA",
   "A high potassium means DKA is resolving || It is often high at first"],
  "In DKA, potassium is often high at first, then drops when insulin starts. Goal during treatment: 4–5 mEq/L.")
q("dka", "Which lab result is consistent with DKA?",
  ["pH of 7.42 || DKA pH is under 7.3",
   "*Anion gap of 16",
   "Bicarbonate of 24 || DKA bicarbonate is under 15",
   "Glucose of 1,100 with no ketones || That fits HHS"],
  "DKA labs: pH under 7.3, bicarbonate under 15, ketones in the blood and an anion gap over 12.")

# dkatx (HI)
q("dkatx", "During DKA treatment, a client's glucose falls 150 mg/dL in the first hour. What should the nurse do?",
  ["Continue the drip; a faster drop is better || The drop should be steady, not sudden",
   "Stop the insulin drip || Insulin is still needed to clear ketones",
   "Give IV D50 || The glucose is not low",
   "*Report it; the goal is about 50–70 mg/dL per hour"],
  "In DKA treatment, glucose should come down about 50–70 mg/dL per hour: steady, not sudden.")
q("dkatx", "A 10-year-old in DKA needs a fluid bolus. Which order does the nurse expect?",
  ["A rapid IV push over 5 minutes || Rapid shifts can cause cerebral edema",
   "*The bolus given over 30–60 minutes",
   "No fluids, only insulin || Fluids are a core part of DKA treatment",
   "Dextrose fluids only || Saline is the initial fluid"],
  "Children get DKA fluid boluses more slowly, over 30–60 minutes, because rapid shifts can cause cerebral edema.")

# hhs (HI)
q("hhs", "Which client is at greatest risk for HHS?",
  ["*An 83-year-old with type 2 diabetes and pneumonia",
   "A 12-year-old with type 1 diabetes || Type 1 is linked to DKA",
   "A 30-year-old with metabolic syndrome and no diabetes || HHS is a diabetes emergency",
   "A 9-year-old with new type 1 diabetes || Often first shows as DKA"],
  "HHS is more common in type 2 diabetes, and pneumonia or a UTI can trigger it.")
q("hhs", "Which assessment finding does the nurse expect in a client with HHS?",
  ["Kussmaul respirations || HHS has little or no acidosis",
   "Fruity breath || HHS has little or no ketosis",
   "*Profound dehydration with confusion",
   "Glucose of 280 mg/dL || HHS glucose is over 600"],
  "HHS: glucose over 600, osmolality over 320, profound dehydration, mental status changes, little or no ketosis.")

# hhstx (HI)
q("hhstx", "A client with HHS received 1.5 L of normal saline in the first hour. Which fluid rate does the nurse expect next?",
  ["*100–200 mL/hr based on heart status",
   "1 L every 30 minutes || Raises the risk of fluid overload",
   "Stop IV fluids || The deficit is often 8–12 L",
   "Oral fluids only || IV fluids are the first priority"],
  "HHS: normal saline 1–2 L in the first hour, then 100–200 mL/hr based on heart status.")
q("hhstx", "Besides potassium, which electrolytes does the nurse expect to be corrected during HHS treatment?",
  ["Iron and B12 || Those are bariatric supplements",
   "Calcium citrate and vitamin D || Those are bariatric supplements",
   "*Phosphate if severely low, and magnesium",
   "None; only glucose matters || Electrolytes are monitored"],
  "HHS goal potassium is 4–5 mEq/L. Also replace phosphate if severely low and correct magnesium.")

# whipple (HI)
q("whipple", "A hospitalized client's glucose is 44 mg/dL, and the client has altered consciousness. Which level and treatment fit?",
  ["Level 1; 15-15 rule by mouth || Level 1 is 54–69 and awake",
   "Level 2; orange juice || Altered consciousness makes it Level 3",
   "*Level 3; IV D50W",
   "Not hypoglycemia || Under 70 is hypoglycemia"],
  "Level 1: 54–69, awake. Level 2: under 54. Level 3: under 54 with altered consciousness, treated with IV D50W.")
q("whipple", "Which conditions can mimic hypoglycemia, so the nurse should check the glucose first? " + SATA,
  ["*Migraine",
   "*TIA",
   "*Hyperthyroidism",
   "*Alcohol",
   "Early metabolic syndrome || It usually has no symptoms"],
  "Anxiety, migraine, TIA, hyperthyroidism and alcohol can mimic a low. Whipple's triad: low glucose, symptoms, and relief with glucose.")

# statin (HI)
q("statin", "The nurse returns calls from four clients on statins. Which client needs follow-up first?",
  ["A client asking when the next liver test is due || Routine monitoring",
   "*A client with new thigh aching and weakness without exercise",
   "A client following a low-fat diet || Appropriate",
   "A client who takes it at the same time daily || Appropriate"],
  "Report new, unexplained muscle pain or weakness right away for possible rhabdomyolysis.")
q("statin", "A client has taken atorvastatin for 3 months. Which result shows the drug is working?",
  ["A lower A1C || Statins act on lipids, not glucose",
   "A higher LDL || Statins lower LDL",
   "A lower potassium || Not a statin effect",
   "*Lower LDL and triglycerides"],
  "Statins lower LDL and triglycerides and stabilize plaque. Monitor baseline and periodic LFTs.")

# leak (HI)
q("leak", "Which finding is the EARLIEST sign of an anastomotic leak after bariatric surgery?",
  ["A rigid, board-like abdomen || A later sign of peritonitis",
   "Diarrhea after sweets || That is dumping",
   "*Unexplained heart rate over 120",
   "Weight loss of 1–2 lb a week || Expected after surgery"],
  "Unexplained tachycardia over 120 is the earliest leak sign. Other signs: fever, tachypnea, abdominal or left shoulder pain.")
q("leak", "Eighteen hours after gastric bypass, a client has a heart rate of 128, fever and fast breathing. What is the nurse's priority action?",
  ["Give a protein shake || Not cleared for intake",
   "Reposition the NG tube || This can damage the staple line",
   "Recheck vital signs in 4 hours || Delays emergency care",
   "*Notify the surgeon immediately"],
  "Leak signs: unexplained tachycardia, fever, tachypnea, abdominal or left shoulder pain. Report to the surgeon immediately.")

# dumping (HI)
q("dumping", "A client asks when dumping symptoms usually start after eating. What does the nurse say?",
  ["About 6 hours later || Symptoms start much sooner",
   "*About 30 minutes, especially after high-carb food",
   "Only when fasting || Dumping is tied to eating",
   "Several days later || Symptoms start much sooner"],
  "Dumping symptoms start about 30 minutes after eating, especially high-carb food: nausea, cramping, diarrhea, sweating, dizziness and a fast heart rate.")
q("dumping", "A client with dumping symptoms asks why lying down helps. What is the explanation?",
  ["It raises the glucose || Not the reason taught",
   "It protects the staple line || Not the reason taught",
   "It helps absorb vitamin B12 || Not the reason taught",
   "*It slows gastric emptying"],
  "During dumping, lie down for 30 minutes because it slows gastric emptying.")

# chronic
q("chronic", "A client with diabetes asks which organ diabetes affects first. What is the nurse's answer?",
  ["The eyes || Retinopathy is microvascular, but not first",
   "The heart || A heart attack is not a microvascular complication",
   "*The kidney",
   "The liver || Not the organ taught"],
  "The kidney is the first organ affected by diabetes. Retinopathy, nephropathy and neuropathy are microvascular.")

# sick (HI)
q("sick", "A client with diabetes has a cold and asks about cough syrup. What should the nurse teach?",
  ["Any cough syrup is fine || Regular syrup raises glucose",
   "Avoid all fluids while coughing || Drink sugar-free fluids hourly",
   "*Use a sugar-free cough medicine",
   "Stop insulin while taking cough syrup || Keep taking insulin"],
  "Sick day rules: keep taking insulin, drink sugar-free fluids, use sugar-free cough medicine, and check glucose about every 4 hours.")
q("sick", "Which statement shows a client understands sick day rules?",
  ["*I'll drink 8–12 oz of sugar-free fluid every hour while awake",
   "I'll check my glucose every 12 hours || Check about every 4 hours",
   "I'll stop my insulin until I feel better || Illness raises glucose",
   "I'll go to the ED for a mild sore throat || Not an ED reason"],
  "Sick day rules: keep taking insulin, drink 8–12 oz of sugar-free fluid every hour while awake, and check glucose about every 4 hours.")

# dc
q("dc", "A 72-year-old newly on insulin lives with her daughter. Which discharge plan is best?",
  ["Teach only the client || Involve family",
   "*Teach the daughter to use a glucagon pen",
   "No need to carry a snack || Carry a fast-acting sugar snack",
   "No follow-up visits needed || Provider visits every 3–6 months"],
  "Discharge teaching: medical alert bracelet, fast-acting sugar snack, insulin storage and disposal, and how to use a glucagon pen. Involve family.")
