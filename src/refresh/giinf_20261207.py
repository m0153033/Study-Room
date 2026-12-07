T = "giinf"; SET = "20261207"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("hh", "A nurse explains the two types of hiatal hernia to a 41-year-old mail carrier. Which statement is accurate?",
  ["In a rolling hernia, the GE junction slides up with the stomach || In a rolling hernia the fundus rolls up beside the esophagus",
   "Rolling hernias make up about 95% of all hiatal hernias || About 95% are sliding hernias",
   "*In a sliding hernia, the stomach and GE junction move up into the chest",
   "Sliding hernias are the type more likely to strangulate || The paraesophageal (rolling) type is more likely to strangulate"],
  "Sliding hernias (about 95%) move the stomach and GE junction up into the chest. In a paraesophageal (rolling) hernia the fundus rolls up beside the esophagus, and it is more likely to strangulate.")

q("hh", "The nurse reviews four clients at an occupational health clinic. Which client has the most risk factors for a hiatal hernia?",
  ["A 24-year-old student who eats a high-fiber diet || A high-fiber diet is not a listed risk factor",
   "A 29-year-old office worker who sits upright after meals || Sitting upright is not a risk factor",
   "A 33-year-old bank teller of normal weight who lifts nothing heavy || No listed risk factors are present",
   "*A 71-year-old furniture mover with obesity"],
  "Anything that raises abdominal pressure or weakens the diaphragm raises the risk: pregnancy, obesity, heavy lifting and older age.")

q("hh2", "A 55-year-old had a fundoplication for a severe hiatal hernia. Which statement shows understanding of the diet teaching?",
  ["'Drinking soda will help with the bloating.' || Soda is avoided; avoid swallowing air",
   "*'I'll start with liquids and work up to soft foods.'",
   "'I'll take big bites so I swallow less air.' || Take small bites and chew well",
   "'I can go right back to my regular diet tonight.' || Start with liquids and advance to soft foods"],
  "After a fundoplication, start with liquids and advance to soft foods, take small bites and chew well, and avoid swallowing air.")

q("hh2", "A 49-year-old landscaper has a hiatal hernia. Which instructions should the nurse include? " + SATA,
  ["*Avoid straining and heavy lifting",
   "*Stay upright for 1 to 2 hours after eating",
   "Wear a snug belt to support the abdomen || Avoid tight waistbands",
   "*Lose weight",
   "Eat one large meal at the end of the day || Small, frequent meals are recommended"],
  "Hiatal hernia care: small, frequent meals, raise the head of the bed, lose weight, avoid tight waistbands, avoid straining and heavy lifting, and stay upright 1 to 2 hours after eating.")

q("gerd", "A 42-year-old chef reports frequent heartburn. Which item in his history is a risk factor for GERD?",
  ["He eats a high-fiber diet || This is not a listed GERD risk factor",
   "He had his appendix removed years ago || This is not a GERD risk factor",
   "*He smokes a pack of cigarettes a day",
   "He sleeps with the head of the bed raised || Raising the head of the bed is GERD treatment"],
  "GERD risk factors include hiatal hernia, obesity, smoking, alcohol, pregnancy, delayed gastric emptying, and chocolate, caffeine and fatty or spicy foods.")

q("gerd", "A 57-year-old has hoarseness and a chronic cough without a cold. Which question best helps the nurse assess for GERD?",
  ["'Does your pain start near the navel and move lower right?' || This pattern fits appendicitis",
   "'Do you have tingling in your hands and feet?' || Tingling fits pernicious anemia",
   "'Do you have lower left belly pain with a fever?' || This fits diverticulitis",
   "*'Is there burning behind your breastbone when you lie down?'"],
  "GERD signs are heartburn (burning behind the breastbone), sour regurgitation, hoarseness, chronic cough and trouble swallowing, worse after meals and lying flat.")

q("gerd2", "A 60-year-old has had poorly treated GERD for years. Which conditions are complications of untreated GERD? " + SATA,
  ["*Esophagitis",
   "Dumping syndrome || Dumping follows gastric surgery",
   "*Laryngitis",
   "*Narrowing of the esophagus (stricture)",
   "Appendicitis || Appendicitis comes from a blocked appendix"],
  "Untreated GERD can cause esophagitis, strictures, Barrett's esophagus, aspiration pneumonia, laryngitis and tooth enamel erosion.")

q("gerd2", "A 39-year-old firefighter with GERD smokes and is overweight. Which plan best fits GERD teaching?",
  ["Have a coffee after dinner to help digestion || Caffeine is a GERD trigger",
   "*Quit smoking, lose weight and eat small low-fat meals",
   "Eat large, high-fat meals but fewer of them || Small, low-fat meals are taught",
   "Lie down right after meals to rest the stomach || Don't lie down for 2 to 3 hours after eating"],
  "GERD teaching: don't lie down for 2 to 3 hours after eating, raise the head of the bed about 30 degrees, eat small low-fat meals, quit smoking and lose weight.")

q("meds", "The nurse reviews pantoprazole teaching with a 47-year-old client. Which client statement needs correction?",
  ["'This drug stops my stomach from secreting acid.' || Correct: PPIs stop acid secretion",
   "'Using it for years can weaken my bones.' || Correct: long-term PPI use is linked to osteoporosis",
   "*'I'll take it at bedtime with a small snack.'",
   "'I'll take it 30 to 60 minutes before breakfast.' || Correct timing for a PPI"],
  "PPIs such as pantoprazole stop acid secretion and are taken 30 to 60 minutes before the first meal of the day. Long-term use is linked to osteoporosis and low magnesium.")

q("meds", "A 63-year-old who takes phenytoin is newly prescribed cimetidine. What should the nurse anticipate?",
  ["Watch for tardive dyskinesia from the new drug || Tardive dyskinesia is linked to metoclopramide",
   "*Monitor for a higher phenytoin level",
   "Expect low magnesium within the first week || Low magnesium is a long-term PPI effect",
   "Give cimetidine only 1 to 3 hours after meals || That is antacid timing; H2 blockers can be taken with or without food"],
  "Cimetidine, an H2 blocker, raises phenytoin and warfarin levels. H2 blockers block histamine receptors so less acid is made and can be taken with or without food.")

q("meds2", "A nurse compares how stomach drugs work. Which pairing of drug and action is correct?",
  ["Aluminum hydroxide stops the proton pump || Antacids neutralize acid already there",
   "Famotidine neutralizes acid already present || Famotidine blocks histamine receptors",
   "Pantoprazole forms a gel coating over the ulcer || PPIs stop acid secretion",
   "*Sucralfate forms a gel coating over the ulcer"],
  "Antacids neutralize acid; H2 blockers and PPIs reduce secretion; sucralfate forms a gel coating over the ulcer and isn't absorbed.")

q("meds2", "A 66-year-old is starting aluminum/magnesium hydroxide. Which teaching points are correct? " + SATA,
  ["*Take it 1 to 3 hours after eating",
   "Take it together with all your morning pills || Antacids are taken apart from other medications",
   "*Take it apart from your other medications",
   "It works by blocking histamine receptors || Antacids neutralize stomach acid",
   "*It can cause diarrhea or constipation"],
  "Antacids neutralize stomach acid, are taken 1 to 3 hours after eating and apart from other medications, and can cause diarrhea or constipation.")

q("barrett", "A 58-year-old man with Barrett's esophagus comes for a routine visit. Which report should the nurse pass on to the provider?",
  ["Heartburn that is well controlled on his medication || This is not a red flag",
   "*Losing weight over the past two months without trying",
   "Sleeping with the head of his bed raised || This is appropriate self-care",
   "Eating small, low-fat meals || This is appropriate self-care"],
  "With Barrett's esophagus, report new trouble swallowing, weight loss and bleeding. Barrett's raises the risk of esophageal adenocarcinoma.")

q("gastritis", "Which client is most at risk for gastritis?",
  ["A 25-year-old runner who eats a high-fiber diet || A high-fiber diet is not a cause",
   "*A 40-year-old in the ICU with severe burns",
   "A 33-year-old who stopped drinking alcohol 5 years ago || The irritant has been removed",
   "A 60-year-old with a healed appendectomy || This is not a cause of gastritis"],
  "Causes of gastritis include NSAIDs and aspirin, alcohol, H. pylori, severe stress such as severe burns or sepsis, and bile reflux.")

q("gastritis", "A 62-year-old asks why the provider wants follow-up for chronic gastritis. Which response is accurate?",
  ["'It always clears within days, so follow-up is routine.' || That describes acute gastritis once the irritant is removed",
   "'It is caused by a weak lower esophageal sphincter.' || A weak sphincter causes GERD",
   "*'Chronic gastritis can lead to atrophy and a higher cancer risk.'",
   "'Chronic gastritis often turns into appendicitis.' || Appendicitis comes from a blocked appendix"],
  "Acute gastritis is sudden, caused by an irritant, and usually resolves once it is removed. Chronic gastritis can lead to atrophy and higher cancer risk.")

q("gastritis2", "A 36-year-old has gastritis with H. pylori. Which order should the nurse question?",
  ["A PPI once daily || PPIs are part of gastritis treatment",
   "Treatment for H. pylori || Treat H. pylori if present",
   "*Ibuprofen as needed for stomach pain",
   "Small, bland meals || This is part of the plan"],
  "Gastritis treatment: stop the cause such as NSAIDs or alcohol, give PPIs, H2 blockers or antacids, treat H. pylori if present, and eat small, bland meals.")

q("gastritis2", "The nurse is caring for a 53-year-old with gastritis. Which finding should be reported right away?",
  ["Loss of appetite since yesterday || This is an expected gastritis finding",
   "*Vomit that looks like coffee grounds",
   "Feeling full after a few bites || This is an expected gastritis finding",
   "Burning pain in the upper abdomen || This is an expected gastritis finding"],
  "Coffee-ground emesis and black, tarry stools mean GI bleeding: check vital signs and notify the provider right away.")

q("pud", "A 45-year-old night-shift security guard says ulcer pain wakes him at 0200 and a snack makes it better. Which ulcer type fits?",
  ["Gastric, since eating makes ulcer pain worse || Gastric pain worsens after eating",
   "*Duodenal, since food relieves the pain",
   "Gastric, since night pain is typical of it || Night pain is common with duodenal ulcers",
   "Duodenal, since the client is losing weight || Weight loss fits gastric ulcers"],
  "Duodenal ulcer pain is relieved by food, returns 2 to 3 hours later and often occurs at night. Gastric ulcer pain worsens 30 to 60 minutes after eating, so clients lose weight.")

q("pud", "A 50-year-old is being assessed for peptic ulcer disease. Which client statements reveal a risk factor? " + SATA,
  ["*'I take naproxen most days for my knees.'",
   "*'My doctor told me I have H. pylori.'",
   "'I make sure to eat plenty of fiber.' || Fiber is not a listed ulcer cause",
   "*'I smoke about a pack a day.'",
   "*'I drink several beers every night.'"],
  "Most peptic ulcers are caused by H. pylori. Other causes include NSAIDs, smoking, alcohol and severe stress.")

q("pud2", "A 44-year-old with an H. pylori ulcer reviews home care. Which statement needs correction?",
  ["'I'll take the PPI along with my other ulcer pills.' || Correct: triple or quadruple therapy plus a PPI",
   "'I'll report black stools right away.' || Correct: black stools signal bleeding",
   "*'A few drinks and cigarettes won't affect my ulcer.'",
   "'I'll ask my provider before taking any pain reliever.' || Correct: NSAIDs are avoided"],
  "An H. pylori ulcer is treated with triple or quadruple therapy plus a PPI. Avoid NSAIDs, alcohol and smoking, and watch for bleeding, perforation and obstruction.")

q("pud2", "The nurse is monitoring a 68-year-old with peptic ulcer disease. Which finding suggests the complication of bleeding?",
  ["Burning, gnawing pain in the upper abdomen || This is a typical ulcer symptom",
   "Pain that spreads to the back || Ulcer pain may spread to the back",
   "*Black, tarry stools",
   "Pain at McBurney's point || This points to appendicitis"],
  "PUD complications are bleeding (bloody vomit or black stools), perforation and obstruction. Ulcer pain is burning and gnawing in the epigastrium and may spread to the back.")

q("gcancer", "After a total gastrectomy for gastric cancer, a 68-year-old asks why she needs vitamin B12 for life. Which response is best?",
  ["'Surgery leaves too much B12 in the blood.' || The problem is a lack of B12 absorption",
   "'B12 prevents dumping syndrome after meals.' || B12 does not prevent dumping",
   "*'The cells that make intrinsic factor were removed.'",
   "'You need it only until the incision heals.' || B12 replacement is lifelong"],
  "After a gastrectomy, the cells that make intrinsic factor are removed, so B12 replacement is lifelong. Also watch for dumping syndrome.")

q("gcancer", "Which client has the most risk factors for gastric cancer?",
  ["A 30-year-old nonsmoker on a high-fiber diet || No listed risk factors",
   "*A 70-year-old smoker with pernicious anemia",
   "A 45-year-old with a healed appendectomy || This is not a listed risk factor",
   "A 25-year-old with a sliding hiatal hernia || This is not a listed risk factor"],
  "Gastric cancer risk factors include H. pylori, smoked, salted or preserved foods, smoking, pernicious anemia, atrophic gastritis and family history.")

q("enteral", "A 74-year-old has trouble swallowing after a stroke and will start tube feedings. Why is enteral nutrition chosen?",
  ["The client has a central line already in place || Enteral feeding needs a working gut, not a central line",
   "*The client's GI tract still works",
   "The client's gut cannot be used at all || That is when TPN is used",
   "The client must stay strictly NPO for surgery || Enteral nutrition is not chosen for this"],
  "Enteral nutrition requires a working GI tract and is used for trouble swallowing, neuro problems or poor intake.")

q("tpn", "Which client is the best candidate for TPN?",
  ["A client with trouble swallowing whose gut works || Enteral feeding fits a working gut",
   "A client who needs 3 days of IV nutrition by peripheral IV || PPN is short-term and peripheral",
   "*A client with a bowel obstruction needing weeks of nutrition",
   "A client who is eating a full regular diet || No IV nutrition is needed"],
  "TPN goes through a central line, is long-term and provides complete nutrition when the gut can't be used. PPN is short-term through a peripheral vein.")

q("tpn", "A 54-year-old is receiving TPN. Why does the nurse check blood glucose regularly?",
  ["To watch for early dumping syndrome || Dumping follows gastric surgery",
   "*TPN can cause high or low blood glucose",
   "To detect tardive dyskinesia early || This is linked to metoclopramide",
   "To confirm the central line is placed || Glucose checks do not confirm line placement"],
  "TPN complications include high or low glucose, line infection and fluid overload. Never stop TPN suddenly because of rebound hypoglycemia.")

q("dumping", "Which statement correctly compares early and late dumping syndrome?",
  ["Early comes 1 to 3 hours after eating from low blood sugar || Reversed: that is late dumping",
   "Late comes 10 to 30 minutes after eating from fluid shift || Reversed: that is early dumping",
   "*Early is a fluid shift; late is reactive low blood sugar",
   "Both types are caused by a weak lower esophageal sphincter || A weak sphincter causes GERD"],
  "Early dumping (10 to 30 minutes) is a fluid shift into the intestine. Late dumping (1 to 3 hours) is reactive hypoglycemia.")

q("pernicious", "A 66-year-old with pernicious anemia has tingling feet and trouble with balance. Which nursing priority fits these findings?",
  ["*Fall prevention",
   "Bleeding precautions || Bleeding is not the risk from these findings",
   "Contact precautions || These are used for infectious gastroenteritis",
   "A high-iron diet || Pernicious anemia is a B12 absorption problem"],
  "Pernicious anemia causes tingling and balance problems, so watch for falls. Without intrinsic factor B12 can't be absorbed, and nerve damage can become permanent.")

q("gastro", "An 82-year-old nursing home resident has had diarrhea from C. diff for 2 days. Which finding is most concerning?",
  ["Moist mouth and good skin turgor || These are normal hydration findings",
   "*Dry mouth, fast heart rate and less urine",
   "Steady urine output and a normal heart rate || These are normal findings",
   "Asking for a snack after lunch || This is not a dehydration sign"],
  "Fluid loss is the main danger in gastroenteritis; dehydration shows as dry mouth, fast heart rate, less urine and poor skin turgor. Older adults and young children are at highest risk.")

q("append", "A parent asks what usually causes appendicitis. Which explanation is accurate?",
  ["'An H. pylori infection of the appendix.' || H. pylori causes ulcers and gastritis",
   "'A weak sphincter lets acid reach the appendix.' || A weak sphincter causes GERD",
   "'A lack of intrinsic factor in the gut.' || This causes pernicious anemia",
   "*'A blockage, such as hard stool or swollen lymph tissue.'"],
  "Appendicitis usually starts with a blockage of the appendix (a hard stool or swollen lymph tissue), which leads to swelling and bacterial overgrowth.")

q("append", "A 16-year-old has abdominal pain. Which finding supports appendicitis rather than cholecystitis?",
  ["Stopping a breath when the right upper abdomen is pressed || This is Murphy's sign for cholecystitis",
   "*Rebound tenderness at McBurney's point",
   "Burning behind the breastbone after meals || This is GERD heartburn",
   "Lower left pain with a change in bowel habits || This fits diverticulitis"],
  "Appendicitis signs include pain that moves from the belly button to McBurney's point in the RLQ, rebound tenderness and guarding, low-grade fever, loss of appetite and nausea.")

q("append2", "A 21-year-old with suspected appendicitis asks for something to eat. Which response is best?",
  ["'Clear liquids are fine until your scan.' || The client is kept NPO",
   "*'You can't eat because surgery is likely soon.'",
   "'A light snack will settle your stomach.' || The client is kept NPO",
   "'Eat now, since surgery is not needed.' || Treatment is an appendectomy"],
  "A client with suspected appendicitis is kept NPO because emergency surgery is expected; prepare for an appendectomy.")

q("append2", "A 22-year-old awaiting an appendectomy says her pain suddenly dropped from 8 to 2 and she feels better. What should the nurse do?",
  ["Document the improvement and let the client rest || Sudden relief can mean rupture",
   "*Reassess and report, since sudden relief can mean rupture",
   "Offer a laxative now that the pain has eased || Laxatives can cause rupture",
   "Apply a heating pad to keep her comfortable || Heat can cause rupture"],
  "A sudden drop in pain suggests rupture, most likely 24 to 72 hours after symptoms start. A rigid abdomen and rising fever suggest peritonitis; never use heat, laxatives or enemas.")

q("divert", "A 67-year-old is admitted with a diverticulitis flare. Which orders does the nurse anticipate?",
  ["A high-fiber diet to start right away || High fiber prevents flares but is not used during one",
   "*IV antibiotics and bowel rest",
   "A regular diet as tolerated || The bowel is rested with NPO or clear liquids",
   "An upper endoscopy with biopsy || This is not part of flare treatment"],
  "Diverticulitis flare treatment: rest the bowel (NPO or clear liquids), IV antibiotics and pain control. A high-fiber diet prevents flares after one resolves.")

q("perf", "A 72-year-old with diverticulitis suddenly has severe pain, a rigid abdomen, fever, a fast heart rate and low blood pressure. Which complication does the nurse suspect?",
  ["*Perforation",
   "Dumping syndrome || Dumping follows gastric surgery",
   "Barrett's esophagus || This is a GERD complication",
   "Early gastritis || These are not gastritis findings"],
  "Perforation signs are sudden severe pain, rigid abdomen, fever, fast heart rate and low BP. Diverticulitis, peptic ulcers, a ruptured appendix and trauma can lead to it, and it needs emergency surgery.")

q("periton", "A 58-year-old with peritonitis has orders for large amounts of IV fluid. Why?",
  ["The fluid flushes bacteria out of the bowel || This is not why fluids are given",
   "The fluid prevents dumping syndrome || Dumping is unrelated to peritonitis",
   "*Fluid shifts out of the vessels into the abdomen",
   "The fluid lets the client eat sooner || The client stays NPO with an NG tube"],
  "Peritonitis is dangerous because fluid shifts out of the vessels into the abdomen, the bowel stops moving, and it can quickly become sepsis. Treatment includes IV antibiotics, large amounts of IV fluid, NPO with an NG tube, and surgery.")

q("sepsis", "A client with peritonitis is being treated for sepsis. Which finding signals septic shock?",
  ["A new fever || Fever is an earlier sepsis sign",
   "A fast heart rate || This is an earlier sepsis sign",
   "*Low blood pressure despite IV fluids",
   "Fast breathing || This is an earlier sepsis sign"],
  "Low blood pressure is a late, ominous sign of sepsis; septic shock is low BP despite fluids.")

q("signs", "A nurse reviews abdominal assessment with a student. Which statements are accurate? " + SATA,
  ["*Murphy's sign is checked in the right upper quadrant",
   "*McBurney's point lies halfway between the belly button and the hip bone",
   "McBurney's point is in the left lower quadrant || It is in the right lower quadrant",
   "*A positive Murphy's sign suggests cholecystitis",
   "A positive Murphy's sign suggests appendicitis || Murphy's sign suggests cholecystitis"],
  "Murphy's sign is checked in the RUQ and suggests cholecystitis. McBurney's point is in the RLQ halfway between the belly button and the hip bone and relates to appendicitis.")

q("signs", "Client A stops breathing in when the right upper abdomen is pressed. Client B has sharp pain at McBurney's point. Which statement is correct?",
  ["Client A likely has appendicitis; B has cholecystitis || Reversed",
   "Both clients most likely have appendicitis || Client A's finding is Murphy's sign",
   "*Client A likely has cholecystitis; B has appendicitis",
   "Both clients most likely have cholecystitis || McBurney's point relates to appendicitis"],
  "Murphy = upper (gallbladder): stopping inspiration on RUQ pressure suggests cholecystitis. McBurney = lower (appendix): RLQ pain suggests appendicitis.")
