T = "digest"; SET = "20261207"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("gbpatho", "A client recovering from gallbladder surgery asks which organ actually makes bile. Which answer by the nurse is correct?",
 ["The gallbladder || The gallbladder stores and squeezes bile; it does not make it.",
  "*The liver",
  "The pancreas || The pancreas makes digestive enzymes, not bile.",
  "The duodenum || Bile is squeezed into the duodenum, not made there."],
 "The liver makes bile. The gallbladder stores it and squeezes it into the duodenum after a fatty meal to help digest fats.")

q("gbpatho", "A 66-year-old client in the ICU with sepsis develops cholecystitis. Which statement about this type of cholecystitis is accurate?",
 ["'It makes up about 90-95% of cases.' || That describes calculous cholecystitis.",
  "'It is caused by a stone blocking the cystic duct.' || That is calculous cholecystitis.",
  "'It is another name for pancreatitis.' || Pancreatitis is a separate condition.",
  "*'It occurs without stones, from bile stasis, ischemia, trauma or sepsis.'"],
 "Acalculous cholecystitis (5-10%) occurs without stones and is linked to bile stasis, ischemia, trauma or sepsis. Calculous cholecystitis, from a stone in the cystic duct, is about 90-95% of cases.")

q("gbrisk", "A nurse teaches a 38-year-old client how to lower her gallstone risk. Which client statement shows understanding?",
 ["'I'll eat more high-fat, low-fiber meals.' || A high-fat, low-fiber diet raises risk.",
  "*'I'll lose weight slowly instead of crash dieting.'",
  "'Being female is a risk I can change.' || Being female cannot be changed.",
  "'Birth control pills will lower my risk.' || Oral contraceptives raise risk."],
 "Modifiable gallstone risks include obesity, crash dieting (rapid weight loss), a high-fat low-fiber diet, oral contraceptives and pregnancy. Being female and Native American ethnicity cannot be changed.")

q("gbsx", "A 52-year-old office manager has right upper quadrant pain after a fried meal. Which additional finding is most consistent with cholecystitis?",
 ["Pain that began at the belly button and moved to the RLQ || This pattern points to appendicitis.",
  "Bluish bruising on the flanks || Grey Turner's sign is linked to pancreatitis.",
  "*Pain that spreads to the right shoulder",
  "Painless jaundice with weight loss || This points to pancreatic cancer."],
 "Acute cholecystitis causes RUQ pain lasting more than 6 hours, often after eating, that spreads to the right shoulder, with fever, nausea, vomiting and possible jaundice.")

q("gbsx", "In the CHOLY mnemonic for cholecystitis, what does the 'O' stand for?",
 ["Overactive bowel sounds || This is not part of CHOLY.",
  "Obesity || Obesity is a gallstone risk factor, not the O in CHOLY.",
  "*Obstructed bile",
  "Oliguria || Low urine output is not part of CHOLY."],
 "CHOLY: C, colicky RUQ pain; H, high fever; O, obstructed bile; L, leukocytosis; Y, yellow.")

q("gbdx", "A client arrives with suspected acute cholecystitis. Which imaging sequence does the nurse anticipate?",
 ["HIDA scan first, then ultrasound if unclear || Ultrasound is done first.",
  "*Abdominal ultrasound first, then a HIDA scan if unclear",
  "ERCP first for every client || ERCP is not the first test for cholecystitis.",
  "CT first, then ultrasound only if surgery is planned || Ultrasound is the first test."],
 "Abdominal ultrasound is the first test and shows stones, a thick gallbladder wall and fluid around it. If it is unclear, a HIDA scan evaluates gallbladder function and bile flow.")

q("gbdx", "A nurse reviews lab results for a client admitted with acute cholecystitis. Which result would be UNEXPECTED?",
 ["High CRP || High CRP is expected.",
  "Slightly high ALP || Slightly high AST, ALT and ALP are expected.",
  "*A low WBC count",
  "High WBC count || Leukocytosis is expected."],
 "Expected cholecystitis labs: high WBC and CRP, slightly high AST, ALT and ALP, and high bilirubin if the common bile duct is blocked.")

q("ducts", "A nurse is comparing tests of the bile and pancreatic ducts. Which statement is accurate?",
 ["'MRCP uses a scope to remove stones.' || MRCP images the ducts without a scope.",
  "'ERCP gives images only and needs no scope.' || ERCP uses a scope and can remove stones.",
  "*'MRCP images the ducts; ERCP can also remove stones but can cause pancreatitis.'",
  "'A HIDA scan removes stones stuck in the ducts.' || HIDA evaluates gallbladder function and bile flow."],
 "Think image vs treat: MRCP gives detailed duct images without a scope, while ERCP can both see and remove stones. Post-ERCP pancreatitis is a listed complication.")

q("gbtx", "A 45-year-old client admitted with acute cholecystitis asks why he cannot eat. Which response by the nurse is best?",
 ["'A high-fat meal will help flush out the stones.' || Fatty meals make the gallbladder squeeze and worsen pain.",
  "'You may have clear liquids with cream.' || The immediate order is NPO.",
  "'Your diet is regular; the hold is a mistake.' || NPO is expected.",
  "*'Staying NPO lets your gallbladder rest.'"],
 "Acute cholecystitis is treated with NPO to rest the gallbladder, IV fluids, pain medicine and IV antibiotics such as ceftriaxone with metronidazole.")

q("gbtx", "A client asks how a laparoscopic cholecystectomy differs from an open one. Which explanation by the nurse is accurate?",
 ["*'Laparoscopic uses CO2 inflation and small punctures; open uses a right-side incision with a drain.'",
  "'Laparoscopic uses a large right-side incision with a drain.' || That describes open surgery.",
  "'Open surgery is done only through small puncture sites.' || Open surgery uses a right-side incision.",
  "'Both are drains placed into the gallbladder through the skin.' || That describes percutaneous cholecystostomy."],
 "Laparoscopic cholecystectomy uses CO2 inflation and small puncture sites; open surgery uses a right-side incision with a drain. Afterward, watch for pain, bleeding, infection and breathing problems.")

q("gbcomp", "A client with cholecystitis develops a rising temperature and rebound tenderness. What is the nurse's best action?",
 ["Reassess in 4 hours || These findings need escalation now.",
  "Offer clear liquids || Diet changes do not address these findings.",
  "*Notify the provider right away",
  "Encourage the client to walk in the hall || Walking does not address possible perforation or sepsis."],
 "Escalate a rigid abdomen, rebound tenderness, jaundice, mental status changes, fever or low BP in cholecystitis: they signal perforation, obstruction or sepsis.")

q("gbcomp", "A client with cholecystitis has a new rigid abdomen and a BP of 84/50. Which problem do these findings suggest?",
 ["A normal response to NPO status || These are not expected findings.",
  "*Perforation or sepsis",
  "Improving inflammation || Low BP and rigidity show worsening, not improvement.",
  "Expected pain after a fatty meal || Pain alone does not cause a rigid abdomen and low BP."],
 "A rigid abdomen, rebound, jaundice, mental status changes, fever and low BP in cholecystitis signal perforation, obstruction or sepsis and need escalation.")

q("panpatho", "A family member asks why a client with acute pancreatitis now has lung and kidney problems. Which explanation by the nurse is best?",
 ["'The gallbladder has filled with trapped bile.' || That describes cholecystitis.",
  "*'Pancreatitis can trigger a body-wide inflammatory response.'",
  "'Stomach acid has eroded into the lungs.' || Pancreatitis is autodigestion, not acid erosion.",
  "'Insulin is breaking down the organs.' || Enzymes such as trypsin digest the pancreas."],
 "In acute pancreatitis, enzymes activate early and the pancreas digests itself, causing inflammation, possible necrosis and infection, and possibly a body-wide inflammatory response.")

q("panpatho", "A nurse compares cholecystitis with pancreatitis. Which statement is accurate?",
 ["'In both, enzymes digest the gallbladder.' || Autodigestion happens in the pancreas.",
  "'In cholecystitis the pancreas digests itself.' || That describes pancreatitis.",
  "'In pancreatitis, pepsin erodes the pancreatic duct.' || The lecture names trypsin digesting the pancreas.",
  "*'In cholecystitis bile is trapped; in pancreatitis enzymes digest the pancreas.'"],
 "Cholecystitis: a stone traps bile and the gallbladder swells and inflames. Pancreatitis: digestive enzymes such as trypsin turn on inside the pancreas and digest it (autodigestion).")

q("panrisk", "A nurse reviews the history of a client with new acute pancreatitis. Which findings are possible triggers? " + SATA,
 ["*Takes a thiazide diuretic",
  "*Had an ERCP last week",
  "Eats low-fat, high-protein meals || This is the recommended diet, not a cause.",
  "*Triglyceride level of 1,100 mg/dL",
  "*Takes a corticosteroid daily"],
 "Besides gallstones and alcohol, pancreatitis can be triggered by triglycerides over 1,000, thiazide diuretics, corticosteroids, valproic acid, ERCP, abdominal trauma and mumps.")

q("panrisk", "A nursing student is presenting the causes of pancreatitis. Which statement by the student needs correction?",
 ["'Gallstones can block the duct.' || This is correct.",
  "*'Every case has a known cause.'",
  "'Alcohol damages the pancreatic cells.' || This is correct.",
  "'Triglycerides over 1,000 can trigger it.' || This is correct."],
 "Gallstones and alcohol are the two most common causes; others include high triglycerides, certain drugs, ERCP, trauma and mumps. 10-20% of cases have no known cause.")

q("pansx", "Which pairing of a bruising sign with its location is correct for pancreatitis?",
 ["Cullen's sign: bruising on the flanks || Cullen's is around the belly button.",
  "*Cullen's sign: around the belly button; Grey Turner's sign: on the flanks",
  "Grey Turner's sign: around the belly button || Grey Turner's is on the flanks.",
  "Murphy's sign: bruising on the flanks || Murphy's sign is a cholecystitis finding."],
 "Cullen's sign is bluish bruising around the belly button and Grey Turner's sign is on the flanks; both mean bleeding into the tissues.")

q("pansx", "A 58-year-old client with chronic pancreatitis has greasy, foul-smelling stools. What best explains this finding?",
 ["The gallbladder is releasing too much bile || Bile excess is not the cause.",
  "This shows the disease has become acute || Fatty stools are a chronic finding.",
  "*The damaged pancreas makes too few digestive enzymes",
  "The pancreas is making too much insulin || The damaged pancreas makes too little insulin."],
 "In chronic pancreatitis, the damaged pancreas makes too few enzymes and too little insulin, causing fatty stools, weight loss, new diabetes and ongoing pain.")

q("panmon", "A client with acute pancreatitis develops hypovolemic shock. What is the cause of the fluid loss?",
 ["Too much IV fluid || Extra IV fluid does not cause hypovolemia.",
  "Low blood sugar || Hypoglycemia is not the cause of this shock.",
  "*Fluid shifting into the abdomen",
  "Dumping syndrome || This is not a pancreatitis complication in the lecture."],
 "Fluid shifting into the abdomen can cause hypovolemic shock in acute pancreatitis (low BP, fast heart rate, cold clammy skin); escalate right away.")

q("panmon", "A nurse plans monitoring for a client with acute pancreatitis. Which assessments are priorities? " + SATA,
 ["*Blood pressure",
  "*Urine output",
  "*O2 saturation",
  "*Electrolytes, including calcium",
  "Tenderness at McBurney's point || This is an appendicitis finding."],
 "Complications of acute pancreatitis include shock, acute kidney injury, breathing trouble with pleural effusions and low calcium. Monitor BP, O2 sat, urine output and electrolytes often.")

q("pandx", "A nurse reviews labs for a client with severe upper abdominal pain. Which result supports acute pancreatitis?",
 ["*A high lipase level",
  "A low WBC count || WBC is high in acute pancreatitis.",
  "A high calcium level || Calcium falls in acute pancreatitis.",
  "A low glucose level || Glucose is high in acute pancreatitis."],
 "High lipase and amylase confirm acute pancreatitis, and lipase is more specific. WBC, glucose, triglycerides, AST, ALT and bilirubin also rise.")

q("pandx", "A client asks how pancreatitis is diagnosed. Which response by the nurse is accurate?",
 ["'A HIDA scan alone confirms it.' || HIDA is a gallbladder test.",
  "'A normal amylase confirms it.' || High lipase and amylase confirm it.",
  "'Only a CT scan can be used.' || Ultrasound, CT, MRI and ERCP can all be used.",
  "*'It combines your history, exam, labs and imaging.'"],
 "Pancreatitis diagnosis combines history, exam, labs and imaging. Imaging may include abdominal ultrasound, CT, MRI or ERCP.")

q("pancare", "A client with acute pancreatitis rates pain at 9/10. Which pain management does the nurse expect?",
 ["Oral pain pills with meals || The client is NPO.",
  "*IV opioids",
  "No pain medicine to avoid masking symptoms || IV pain control is part of initial care.",
  "Pancrelipase for pain relief || Pancrelipase replaces enzymes in chronic pancreatitis."],
 "Initial acute pancreatitis care: NPO, IV fluids and electrolytes, IV opioids for pain, glucose control, and frequent labs and vital signs.")

q("pancare", "A client with severe acute pancreatitis may need surgery. What is the purpose of surgery in this situation?",
 ["*To remove dead, infected tissue",
  "To perform a Whipple procedure on every client || The Whipple is for pancreatic cancer.",
  "To treat pain that is improving with IV opioids || Improving pain does not need surgery.",
  "To correct a high blood glucose || Glucose is managed with glucose control."],
 "Surgery may be needed in pancreatitis to remove dead, infected tissue. An NG tube is used for vomiting or severe abdominal swelling (ileus).")

q("creon", "A client with chronic pancreatitis takes pancrelipase with meals and asks about an afternoon snack. Which teaching is correct?",
 ["'Take it only with dinner.' || It is taken with every meal and snack.",
  "'Take it only when your stools are greasy.' || It is taken with every meal and snack.",
  "'Skip snacks so you need fewer doses.' || Pancrelipase replaces missing enzymes for all food.",
  "*'Take a dose with the snack too.'"],
 "Clients with chronic pancreatitis lack enzymes, so pancrelipase is taken with every meal and snack, swallowed whole when possible.")

q("creon", "After several weeks of pancrelipase, a client still has fatty stools and bloating. Which plan does the nurse anticipate?",
 ["Stopping the pancrelipase || The client still needs enzyme replacement.",
  "*Adjusting the pancrelipase dose",
  "Chewing the capsules for faster action || Capsules are not chewed.",
  "Taking it on an empty stomach || It is taken with meals and snacks."],
 "Fewer fatty stools, weight gain and less bloating show pancrelipase is working. The dose may be adjusted if symptoms continue.")

q("pcsx", "A nurse is screening clients at a health fair. Which client has the most risk factors for pancreatic cancer?",
 ["A 25-year-old woman who eats a high-fiber diet || Young age and high fiber are not risk factors.",
  "A 30-year-old runner with no medical history || No listed risk factors apply.",
  "*A 72-year-old man who smokes and has chronic pancreatitis",
  "A 40-year-old woman who recently had appendicitis || Appendicitis is not a listed risk factor."],
 "Pancreatic cancer risks include smoking, chronic pancreatitis, diabetes, a diet high in red meat, older age, male sex, chemical exposure and family history.")

q("pcdx", "A client is being evaluated for pancreatic cancer. Which lab results does the nurse expect? " + SATA,
 ["*An elevated CA 19-9",
  "*An elevated alkaline phosphatase",
  "Non-filling of the gallbladder on a HIDA scan || This indicates acute cholecystitis.",
  "*An elevated lipase",
  "An elevated BNP || BNP is not a pancreatic cancer marker."],
 "In pancreatic cancer, CA 19-9 and CEA are high, along with amylase, lipase and alkaline phosphatase. CT or MRI with contrast best shows the tumor.")

q("whipple", "A client scheduled for a Whipple procedure asks which organs will be removed. Which organ is NOT part of the procedure?",
 ["The head of the pancreas || This is removed.",
  "The duodenum || This is removed.",
  "*The appendix",
  "The gallbladder || This is removed."],
 "The Whipple procedure removes the head of the pancreas, the duodenum, the gallbladder and the bile duct, and the remaining organs are reconnected.")

q("whipple", "Which nursing action helps prevent blood clots in a client after a Whipple procedure?",
 ["Strict bedrest || Early walking prevents clots.",
  "Pillows under the knees all day || This is not a clot-prevention measure.",
  "*Early walking",
  "Removing SCDs while in bed || SCDs are used to prevent clots."],
 "After a Whipple, prevent clots with early walking, SCDs and anticoagulants if ordered, and watch for bleeding, infection, fistula and bile leak.")
