T = "e5bowel"; SET = "20261129"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

# anat
q("anat", "During a lower GI (gastrointestinal) review, a student is asked to name a structure that belongs to the LARGE intestine. Which answer is correct?",
  ["The jejunum || The jejunum is part of the small intestine",
   "The duodenum || The duodenum is part of the small intestine",
   "*The cecum",
   "The ileum || The ileum is the last part of the small intestine"],
  "The small intestine is the duodenum, jejunum and ileum. The ileum empties into the cecum through the ileocecal valve, which separates the small and large intestines.")

# types (HI)
q("types", "A 64-year-old with a low potassium level develops abdominal distention, and imaging shows no blockage. Which client statement shows understanding of the problem?",
  ["'Scar tissue is squeezing my bowel shut.' || Adhesions are a mechanical (patency) cause",
   "*'My bowel isn't moving, even though nothing is blocking it.'",
   "'Part of my bowel slid inside another part.' || That describes intussusception, a mechanical cause",
   "'A growth is narrowing the inside of my colon.' || A tumor is a mechanical (patency) cause"],
  "Ileus is a nonmechanical obstruction: impaired peristalsis with no physical blockage. Low potassium or magnesium is a listed cause.")

q("types", "A client is diagnosed with a nonmechanical obstruction (ileus). Which findings fit this diagnosis? " + SATA,
  ["*Imaging shows no physical blockage",
   "*Hypoactive or absent bowel sounds",
   "*A distended abdomen",
   "CT (computed tomography) shows the colon twisted on itself || A twist (volvulus) is a mechanical cause",
   "Ultrasound shows a bowel segment telescoping || Intussusception is a mechanical cause"],
  "Ileus is impaired peristalsis with no physical blockage; clients present with distention and hypoactive or absent bowel sounds. Volvulus and intussusception are mechanical (patency) causes.")

# mech
q("mech", "A 3-year-old is admitted with intussusception. Which treatment does the nurse anticipate?",
  ["A mu-opioid antagonist || That treats opioid-related ileus",
   "*Enema reduction or surgery",
   "Ambulation and a prokinetic agent || That treats postoperative ileus",
   "Manual disimpaction of stool || That treats fecal impaction"],
  "Intussusception, one bowel segment telescoping into another, is often discussed in pediatrics and is treated with enema reduction or surgery.")

# hernia (HI)
q("hernia", "A 57-year-old with a new epigastric hernia is being interviewed. Which history finding most likely contributed to the hernia?",
  ["A magnesium level below normal || Low magnesium is a cause of ileus, not hernia",
   "Daily opioid use for back pain || Opioids are a cause of ileus, not hernia",
   "*A chronic cough from years of smoking",
   "A parent who had colon polyps || Polyps relate to colorectal cancer risk, not hernia"],
  "A hernia forms from a weak spot in the muscular wall plus increased abdominal pressure, which rises with obesity, pregnancy, lifting, coughing and straining. Epigastric is a listed location.")

q("hernia", "A nurse is reviewing the three hernia stages with a new graduate. Which statements are accurate? " + SATA,
  ["*A reducible hernia's contents go back in",
   "*Incarcerated contents can't be pushed back in",
   "*A strangulated hernia has a compromised blood supply",
   "An incarcerated hernia has already lost its blood flow || Incarcerated hernias still have intact blood flow",
   "A strangulated hernia can safely wait for elective repair || Strangulation causes ischemia/necrosis and is an emergency"],
  "Reducible hernias go back in. Incarcerated (irreducible): contents can't be pushed back but blood flow is intact; it can progress. Strangulated: blood supply compromised, causing ischemia and necrosis; an emergency.")

# partial (HI)
q("partial", "The nurse reads four shift notes on clients with bowel obstruction. Which entry is most consistent with a PARTIAL obstruction?",
  ["'No flatus or stool since admission.' || No stool or gas passing (obstipation) means complete obstruction",
   "*'Passed flatus twice; symptoms changing slowly.'",
   "'Symptoms worsening quickly; no gas passed.' || Rapid progression with no gas suggests complete obstruction",
   "'Obstipation noted for 24 hours.' || Obstipation defines complete obstruction"],
  "Partial obstruction: some stool (sometimes diarrhea) or gas passes, progression is slower, and conservative care may be tried. Complete obstruction: no stool or flatus, fast progression, medical emergency.")

q("partial", "A nurse is admitting a client with a bowel obstruction. Which data indicate the obstruction should be treated as a medical emergency? " + SATA,
  ["*No flatus has passed since yesterday",
   "*No stool has passed since yesterday",
   "*Symptoms are getting worse quickly",
   "A small, loose stool passed this morning || Some stool, even diarrhea, passing suggests partial obstruction",
   "Gas still passes now and then || Passing gas suggests partial obstruction"],
  "Complete obstruction: no passage of stool or flatus (obstipation), symptoms progress fast, and it is a medical emergency. Partial obstruction lets some stool or gas pass and progresses more slowly.")

# patho
q("patho", "A nurse traces what happens after the bowel becomes blocked. Which event occurs FIRST, right after the blockage forms?",
  ["Fluid leaks out of the blood vessels || This happens later, after lumen pressure rises",
   "*Peristalsis increases above the blockage",
   "Hypovolemic shock develops || Shock is the end of the sequence",
   "The bowel wall perforates || Perforation comes from continued stretching later on"],
  "Sequence: blockage, increased peristalsis, fluid and gas build up, higher lumen pressure, fluid leaks from vessels, hypovolemia/shock. Continued stretching can also cause perforation.")

# shock (HI)
q("shock", "A nursing assistant reports vital signs and output for four clients with bowel obstruction. Which report needs the nurse's immediate follow-up?",
  ["BP (blood pressure) 128/80, HR (heart rate) 82, alert and calm || These are stable findings",
   "Temperature normal; client is asking for a warm blanket || This is a comfort need, not a shock sign",
   "*Urine 10 mL in the past hour; HR (heart rate) 122",
   "Client passed a small amount of gas and is resting || Passing gas is not a shock sign"],
  "Decreased urine output with tachycardia, along with hypotension, tachypnea, anxiety, pallor and diaphoresis, signals hypovolemic shock from fluid shifting into the bowel lumen.")

q("shock", "A client with a small bowel obstruction is being moved to the ICU (intensive care unit). The client's son asks why. Which explanation by the nurse is accurate?",
  ["'He needs surgery to stop the fluid he is drinking.' || The fluid loss is from third-spacing, not drinking",
   "*'IV (intravenous) fluids alone haven't raised his pressure, so he may need vasopressors.'",
   "'His blood pressure is too high for this unit.' || Hypovolemic shock causes hypotension",
   "'The ICU is routine for anyone with a bowel blockage.' || ICU transfer is for shock not responding to fluids"],
  "Fluid shifts into the bowel lumen lower circulating volume, causing hypovolemic shock. Support circulation with prescribed IV fluid resuscitation and notify the provider; possible ICU transfer and vasopressors if fluids alone aren't enough.")

# sbolbo (HI)
q("sbolbo", "Client 1 began vomiting bile within hours of onset. Client 2 began vomiting late, and the emesis contains feces. How should the nurse interpret these findings?",
  ["Both fit a small bowel obstruction || Late feculent vomiting points to LBO (large bowel obstruction)",
   "*Client 1 fits SBO (small bowel obstruction); client 2 fits LBO (large bowel obstruction)",
   "Client 1 fits LBO; client 2 fits SBO || The patterns are reversed",
   "Both fit postoperative ileus || These vomiting patterns distinguish SBO from LBO"],
  "SBO: early, frequent vomiting that may contain bile. LBO: late vomiting that may contain feces, with prominent distention and absolute obstipation.")

q("sbolbo", "A nursing student describes small bowel obstruction (SBO). Which statements by the student are correct? " + SATA,
  ["*'SBO makes up about 75 to 80 percent of obstructions.'",
   "*'Adhesions and hernias are common causes of SBO.'",
   "*'SBO is mostly treated conservatively.'",
   "'Volvulus is the most common cause of SBO.' || Volvulus is a common cause of LBO (large bowel obstruction)",
   "'Severe, prominent distention is typical of SBO.' || SBO causes mild distention; prominent distention fits LBO"],
  "SBO: 75-80% of obstructions, often adhesions or hernia, mostly conservative, with mild distention. LBO: 20-25%, often colorectal cancer or volvulus, often needs surgery, with prominent distention.")

# assess
q("assess", "A client with a suspected bowel obstruction has several tests ordered. Which one is a tumor marker?",
  ["CBC (complete blood count) || A CBC is a blood count, not a tumor marker",
   "Stool for occult blood (guaiac) || Guaiac tests stool for hidden blood",
   "*CEA (carcinoembryonic antigen)",
   "Abdominal x-ray || An x-ray is an imaging study"],
  "Diagnostics for obstruction include CBC and electrolytes, stool for occult blood (guaiac), abdominal x-ray or CT (computed tomography), MRI (magnetic resonance imaging), ultrasound, and tumor markers such as CEA.")

# nursing (HI)
q("nursing", "A client with a small bowel obstruction has an NG (nasogastric) tube to suction. Which instruction should the nurse give the nursing assistant?",
  ["'Offer ice chips whenever the client asks.' || The client stays NPO (nothing by mouth)",
   "*'Record all of the NG drainage in the output total.'",
   "'Turn off the suction while the client eats lunch.' || The client is NPO and needs ongoing decompression",
   "'Offer a high-fiber snack between meals.' || The client is NPO (nothing by mouth)"],
  "Strict I&O (intake and output) including NG output is extremely important because NG output adds to fluid and electrolyte loss. Care includes NPO with oral care, NG decompression and IV (intravenous) fluids.")

q("nursing", "A client with a bowel obstruction asks about the plan of care. Which explanations by the nurse are accurate? " + SATA,
  ["*'The IV (intravenous) fluids replace what you've lost and keep you maintained.'",
   "*'The tube in your nose decompresses your bowel.'",
   "*'We measure the tube drainage because it adds to your fluid losses.'",
   "'Drinking water will help push the blockage through.' || The client stays NPO (nothing by mouth)",
   "'The nose tube delivers your nutrition.' || The NG (nasogastric) tube is for decompression"],
  "Obstruction care: NPO with oral care, NG decompression (Salem sump), IV fluids for replacement and maintenance, and strict I&O (intake and output) including NG output, since NG output adds to fluid and electrolyte loss.")

# interv
q("interv", "A client whose bowel obstruction is caused by a colon tumor asks whether a laxative will clear it. Which response by the nurse is accurate?",
  ["'Yes, a stimulant laxative usually clears it.' || Laxatives are used for fecal impaction, not tumors",
   "'Walking and a prokinetic drug usually fix it.' || Those treat postoperative ileus",
   "*'Blockage from a tumor is usually treated with surgery.'",
   "'An enema reduction usually corrects this.' || Enema reduction is used for intussusception"],
  "Hernia, volvulus, tumor or stricture: usually surgery. Intussusception: surgery or enema reduction. Postoperative ileus: ambulation and prokinetics. Fecal impaction: fluids, fiber, softeners, laxatives, enemas, disimpaction.")

# meds (HI)
q("meds", "A client who has taken metoclopramide for several months develops new involuntary movements of the face and mouth. What should the nurse suspect?",
  ["Laxative dependence || Dependence is linked to long-term stimulant laxatives",
   "A thick mass blocking the bowel || That risk is with bulk-forming laxatives and low fluids",
   "*Tardive dyskinesia",
   "An MI (myocardial infarction) || MI risk is linked to alvimopan"],
  "Metoclopramide is a prokinetic that increases motility; the nurse monitors for tardive dyskinesia, an involuntary movement problem.")

q("meds", "A client is started on alvimopan after bowel surgery. Which statements by the nurse are accurate? " + SATA,
  ["*'It binds opioid receptors in your gut.'",
   "*'It helps prevent postoperative ileus.'",
   "*'It's limited to short-term use, up to 15 doses.'",
   "'You'll take it every day for months.' || It is short-term only because of MI (myocardial infarction) risk",
   "'It adds bulk to your stool.' || Bulk-forming describes psyllium"],
  "Alvimopan binds GI (gastrointestinal) opioid receptors to prevent postoperative ileus. Short-term use only, up to 15 doses, because of MI (myocardial infarction) risk.")

# crc
q("crc", "A 55-year-old asks which colorectal cancer risk factors can be changed through lifestyle. Which factors should the nurse identify? " + SATA,
  ["*Smoking",
   "*Physical inactivity",
   "*A diet high in animal fat",
   "Age over 50 || Age is a risk factor but cannot be changed",
   "A family history of colorectal cancer || Family history cannot be changed"],
  "CRC (colorectal cancer) risks: age over 50, diet high in animal fat, smoking and alcohol, inflammatory bowel disease, physical inactivity, family or personal history, Lynch syndrome and FAP (familial adenomatous polyposis).")

# fap
q("fap", "The nurse reviews four clients' records. Which client's findings best match familial adenomatous polyposis (FAP)?",
  ["A 50-year-old with one small polyp found on screening || FAP causes hundreds to thousands of polyps",
   "*An 18-year-old with hundreds of colon polyps",
   "A 40-year-old with an inherited DNA (deoxyribonucleic acid) repair defect || That describes Lynch syndrome",
   "A 70-year-old whose colon has twisted on itself || That describes volvulus"],
  "FAP: hundreds to thousands of polyps, starting as early as the teen years, with near 100% lifetime cancer risk. Lynch syndrome is an inherited risk from impaired DNA repair.")

# scope
q("scope", "The nurse gives a client instructions for the day before a colonoscopy. Which instruction is correct?",
  ["'Eat a high-fiber dinner the night before.' || A liquid diet is followed for about 24 hours",
   "'Stop the bowel prep after your first bowel movement.' || Prep continues until no solid material passes",
   "*'Have only liquids for about 24 hours before the test.'",
   "'Bring a snack to eat just before the procedure.' || The client is NPO (nothing by mouth) as ordered"],
  "Before colonoscopy: liquid diet for about 24 hours, bowel prep until no solid material is passing, NPO as ordered, hold anticoagulants as instructed with PT/INR (prothrombin time/international normalized ratio) and PTT checked, and confirm consent.")

# surg (HI)
q("surg", "A client after an abdominoperineal resection (APR) asks why there is a dressing near the buttocks. Which response by the nurse is accurate?",
  ["'A rectal stump was left there for later reconnection.' || That describes the Hartmann procedure",
   "*'Your rectum and anus were removed, leaving a perineal wound.'",
   "'A polyp was removed from there through a scope.' || That describes polypectomy",
   "'Your upper rectum was reconnected there.' || That describes low anterior resection"],
  "APR results in a permanent colostomy and a perineal wound; the nurse monitors both abdominal and perineal sites. Hartmann leaves a rectal stump with a temporary colostomy.")

q("surg", "The nurse is caring for clients after colorectal cancer surgery. Which surgeries leave the client with a colostomy? " + SATA,
  ["*Abdominoperineal resection (APR)",
   "*Hartmann procedure",
   "Low anterior resection || The upper rectum is removed and the bowel reconnected",
   "Polypectomy || A polyp is removed during endoscopy; no stoma is made",
   "Colectomy with the ends joined by anastomosis || The ends are joined, so no colostomy is formed"],
  "APR: permanent colostomy and perineal wound. Hartmann: rectal stump with a temporary colostomy; reconnection may be possible later. Low anterior resection reconnects. Colectomy ends may be joined by anastomosis.")

# periop
q("periop", "The night before her colectomy and new stoma, a 59-year-old says, 'I'm scared of how I'll look afterward.' Which nursing action best addresses this concern?",
  ["Delay all ostomy teaching until after discharge || Explaining the surgery and ostomy is part of preop care",
   "Give the prescribed antibiotics on time || Antibiotics are needed but don't address body image",
   "*Offer psychosocial support for body-image changes",
   "Start a high-fiber diet before surgery || Diet does not address this concern"],
  "Preop care before CRC (colorectal cancer) surgery with an ostomy: psychosocial support for body-image changes, wound/ostomy nurse consult for stoma site planning, explaining the surgery and ostomy, prescribed antibiotics, and respiratory hygiene and activity teaching.")

# ostomy (HI)
q("ostomy", "A client with a sigmoid colostomy asks why her output is firmer than her brother's ileostomy output. Which explanation by the nurse is accurate?",
  ["'Your stoma is larger, so stool slows down.' || Stoma size does not set stool consistency",
   "'Ileostomies always have a blockage above them.' || Ileostomy output is liquid because water isn't absorbed",
   "*'More water is absorbed the closer the stoma is to the rectum.'",
   "'Your small intestine absorbs extra water.' || The large intestine absorbs water"],
  "The closer to the rectum, the more water absorbed and the firmer the stool: ileostomy liquid, descending colostomy semisolid, sigmoid colostomy more solid.")

q("ostomy", "A nurse is teaching about the output expected from different ostomies. Which pairings are correct? " + SATA,
  ["*Ileostomy: liquid output",
   "*Descending colostomy: semisolid output",
   "*Sigmoid colostomy: more solid output",
   "Ileostomy: formed, solid output || Ileostomy output is liquid",
   "Sigmoid colostomy: liquid output || Sigmoid output is the most solid"],
  "The closer to the rectum, the more water absorbed and the firmer the stool: ileostomy liquid, descending colostomy semisolid, sigmoid colostomy more solid.")

# ostteach (HI)
q("ostteach", "A client with a new ileostomy finds the pouch about half full 4 hours after emptying it. Which instruction by the nurse is best?",
  ["'Wait until it is completely full to save supplies.' || Empty before the pouch is 1/3 full",
   "'Change the whole appliance every time it fills.' || The appliance is changed about twice a week",
   "*'Empty it now, and aim to empty it before it is one-third full.'",
   "'Empty it only once a day at bedtime.' || It is often emptied every 4-6 hours"],
  "Empty the pouch before it is 1/3 full, often every 4-6 hours; change the appliance about twice a week.")

q("ostteach", "A client with a new descending colostomy is learning self-care. Which teaching points are correct? " + SATA,
  ["*Irrigation may be used with instruction and orders",
   "*Clean the skin around the stoma with warm water",
   "*Check the peristomal skin for irritation",
   "Cut the barrier 1 inch larger than the stoma || Cut it to within 1/8 inch of the stoma",
   "Wait until the pouch is full to empty it || Empty before it is 1/3 full"],
  "Irrigation applies only to descending or sigmoid colostomies and requires instruction and orders. Clean with warm water, check peristomal skin, cut the barrier within 1/8 inch, and empty before 1/3 full.")

# screen
q("screen", "A nurse reviews colorectal cancer screening with an average-risk client. Which client statement needs correction?",
  ["'A colonoscopy is repeated every 10 years.' || This is correct",
   "'A stool blood test is done every year.' || This is correct",
   "*'I don't need any screening until I'm 60.'",
   "'CT (computed tomography) colonography is done every 5 years.' || This is correct"],
  "Average-risk screening begins at 45: annual stool blood test, stool DNA (deoxyribonucleic acid)/RNA (ribonucleic acid) test every 3 years, colonoscopy every 10 years, or CT colonography every 5 years.")
