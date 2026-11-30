T = "e5bowel"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

# anat
q("anat", "A nurse is labeling a diagram of the lower GI (gastrointestinal) tract. Where should the ileocecal valve be placed?",
  ["Between the stomach and the duodenum || That location is the pyloric sphincter",
   "*Where the ileum empties into the cecum",
   "Between the sigmoid colon and the rectum || The ileocecal valve is not at the distal colon",
   "Where the duodenum meets the jejunum || Both are parts of the small intestine"],
  "The ileum empties into the cecum through the ileocecal valve, which separates the small and large intestines. The small intestine (duodenum, jejunum, ileum) absorbs nutrients; the large intestine absorbs water and carries out elimination.")

# types (HI)
q("types", "A 69-year-old on a medical unit has a distended abdomen. Which client is MOST likely to have a nonmechanical obstruction (ileus)?",
  ["A client with a known narrowing stricture of the colon || A stricture is a mechanical (patency) cause",
   "A client with a hard mass of stool lodged in the rectum || Fecal impaction is a mechanical cause",
   "*A client with vascular insufficiency and quiet bowel sounds",
   "A client with a bulge that cannot be pushed back in || An incarcerated hernia is a mechanical cause"],
  "Ileus is a peristalsis problem with no physical blockage. Causes: abdominal surgery, opioids, low potassium or magnesium, peritonitis, diabetes or Parkinson's, and vascular insufficiency. Strictures, fecal impaction and hernias are mechanical (patency) causes.")

q("types", "The nurse is comparing a mechanical bowel obstruction with an ileus. Which statements are accurate? " + SATA,
  ["*A mechanical obstruction is a physical blockage of the bowel",
   "*An ileus occurs when peristalsis is impaired",
   "*Adhesions and strictures cause mechanical obstruction",
   "An ileus is caused mainly by volvulus || Volvulus is a mechanical (patency) cause",
   "Opioids cause mechanical obstruction || Opioids are a listed cause of ileus"],
  "Bowel elimination depends on patency and peristalsis. Mechanical obstruction is a patency problem (adhesions, tumors, fecal impaction, volvulus, intussusception, strictures, hernias). Ileus is a peristalsis problem; opioids are a listed cause.")

# mech
q("mech", "A client with three prior abdominal surgeries asks how old surgeries could cause a new blockage. Which response by the nurse is accurate?",
  ["'Your bowel may have slid into the next segment.' || That describes intussusception",
   "*'Scar tissue from surgery can form bands that squeeze the bowel.'",
   "'Surgery weakens the bowel so it twists on itself.' || That describes volvulus, not adhesions",
   "'Surgery leaves the bowel unable to move on its own.' || That describes ileus, not a scar-tissue cause"],
  "Adhesions are scar tissue, often after abdominal surgery, that can constrict the bowel; they are a very common cause of obstruction.")

# hernia (HI)
q("hernia", "A client with an inguinal hernia that could be pushed back in this morning now reports severe pain, vomiting, and a temperature of 101.2 F. What should the nurse suspect?",
  ["*The hernia has become strangulated",
   "The hernia is still reducible || A reducible hernia goes back in and does not cause these signs",
   "The hernia is incarcerated with intact blood flow || Fever and severe pain point to compromised blood supply",
   "The client has developed a postoperative ileus || There was no surgery; these are signs of strangulation"],
  "Fever, severe pain, tachycardia and nausea/vomiting suggest strangulation: the blood supply is compromised, leading to ischemia and necrosis, an emergency.")

q("hernia", "A nurse is teaching a client how a hernia forms. Which factors raise abdominal pressure and add to hernia risk? " + SATA,
  ["*Lifting heavy objects at work",
   "*Straining during bowel movements",
   "*Being pregnant",
   "A low potassium level || Low potassium is a cause of ileus",
   "Taking opioids for pain || Opioids are a cause of ileus"],
  "A hernia forms from a weak spot in the muscular wall plus increased abdominal pressure, which rises with obesity, pregnancy, lifting, coughing and straining.")

# partial (HI)
q("partial", "A client with a bowel obstruction asks why the team is trying conservative care first instead of emergency surgery. Which finding supports this plan?",
  ["*The client is still passing some gas and loose stool",
   "No stool or gas has passed since admission || Obstipation means complete obstruction, an emergency",
   "Symptoms have worsened rapidly over a few hours || Fast progression points to complete obstruction",
   "The abdomen has become hard and rigid || Rigidity can signal perforation or peritonitis"],
  "Partial obstruction: some stool (sometimes diarrhea) or gas passes, progression is slower, and conservative care may be tried. Complete obstruction: no stool or flatus, fast progression, a medical emergency.")

q("partial", "A nursing student asks what 'obstipation' means. Which explanation by the nurse is correct?",
  ["'Loose, diarrhea-like stool from a partial blockage.' || Some stool passing fits partial obstruction",
   "'Passing gas but no stool for a day.' || Obstipation means no stool AND no flatus",
   "*'No stool or gas passes, as in a complete obstruction.'",
   "'Hard stool that passes with a lot of straining.' || That is not the definition of obstipation"],
  "Obstipation is no passage of stool or flatus, seen with complete obstruction, which progresses fast and is a medical emergency.")

# patho
q("patho", "A client with a bowel obstruction asks why the IV (intravenous) fluids are needed when the problem is in the bowel. Which explanation by the nurse is accurate?",
  ["'The blockage stops your kidneys from making urine.' || The fluid problem comes from third-spacing",
   "*'Pressure in the bowel pulls fluid out of your blood vessels.'",
   "'The bowel is absorbing too much water from the stool.' || Fluid leaks into the lumen, not out of it",
   "'The fluids flush the blockage through the bowel.' || IV fluids replace volume; they don't clear the blockage"],
  "Rising lumen pressure makes fluid and electrolytes leak from the vessels into the bowel lumen. This third-spacing lowers circulating volume and can cause hypovolemic shock.")

# shock (HI)
q("shock", "A client with a large bowel obstruction becomes restless and confused. BP (blood pressure) is 86/52 and HR (heart rate) 118. What is the nurse's priority action?",
  ["Give a prescribed stool softener || A softener does not address circulating volume",
   "Encourage the client to drink clear liquids || The client stays NPO (nothing by mouth)",
   "*Support circulation with prescribed IV (intravenous) fluids and notify the provider",
   "Help the client walk to stimulate the bowel || Ambulation is unsafe with signs of shock"],
  "Altered mental status, hypotension and tachycardia signal hypovolemic shock from third-spacing. Support circulation with prescribed IV fluid resuscitation and notify the provider; possible ICU (intensive care unit) transfer and vasopressors if fluids alone aren't enough.")

q("shock", "A nurse is caring for a client who has third-spaced a large amount of fluid into the bowel. Which assessment findings point to hypovolemic shock? " + SATA,
  ["*Respiratory rate of 28",
   "*Pale, sweaty skin",
   "*New confusion about place and time",
   "Heart rate of 54 || Shock causes tachycardia",
   "Urine output well above baseline || Shock causes decreased urine output"],
  "Hypovolemic shock: hypotension, tachycardia, tachypnea, decreased urine output, anxiety, pallor and diaphoresis. Altered mental status reflects poor brain perfusion.")

# sbolbo (HI)
q("sbolbo", "A client reports a steady, aching pain in the lower abdomen. The abdomen is very distended, and no stool or gas has passed. Which condition do these findings suggest?",
  ["Small bowel obstruction || SBO pain is central, colicky and intermittent with mild distention",
   "*Large bowel obstruction",
   "Partial obstruction || Partial obstruction still lets some stool or gas pass",
   "Reducible hernia || A reducible hernia goes back in and does not cause obstipation"],
  "LBO (large bowel obstruction): prominent distention, continuous aching lower abdominal pain, late vomiting that may contain feces, and absolute obstipation. SBO (small bowel obstruction): central colicky pain and mild distention.")

q("sbolbo", "A nurse is comparing small and large bowel obstruction. Which pairings are correct? " + SATA,
  ["*SBO (small bowel obstruction): mild distention",
   "*LBO (large bowel obstruction): often caused by colorectal cancer",
   "*LBO: often needs surgery",
   "SBO: makes up only 20-25% of cases || SBO is 75-80% of obstructions",
   "LBO: early vomiting that contains bile || Early bilious vomiting fits SBO"],
  "SBO: 75-80% of obstructions, often adhesions or hernia, mostly conservative, mild distention, early vomiting that may contain bile. LBO: 20-25%, often colorectal cancer or volvulus, often needs surgery, prominent distention.")

# assess
q("assess", "The nurse is about to assess the abdomen of a client with a suspected obstruction. Which action comes right after inspection?",
  ["Palpating each quadrant for tenderness || Palpation comes last",
   "Percussing for dullness or tympany || Percussion follows auscultation",
   "*Listening to bowel sounds in each quadrant",
   "Asking the client to cough || This is not part of the assessment order"],
  "Abdominal assessment order: inspect, auscultate, percuss, palpate. Auscultate before palpating, listening at least a minute per quadrant if needed.")

# nursing (HI)
q("nursing", "A client with a bowel obstruction who is NPO (nothing by mouth) with an NG (nasogastric) tube says, 'My mouth is so dry.' Which action is best?",
  ["Offer a glass of water with a straw || The client must remain NPO",
   "*Provide frequent oral care",
   "Clamp the NG tube for an hour || The tube is needed for decompression",
   "Give a piece of hard candy to suck on || The client must remain NPO"],
  "Obstruction care includes NPO with oral care, NG decompression (Salem sump), IV (intravenous) fluids for replacement and maintenance, and strict I&O (intake and output) including NG output.")

q("nursing", "A client being treated for small bowel obstruction rated pain 7/10 an hour ago and now says, 'It suddenly doesn't hurt at all.' Which action should the nurse take first?",
  ["Document that the obstruction has resolved || A sudden pain change can mean perforation",
   "Remove the NG (nasogastric) tube as no longer needed || Removing it is not indicated",
   "*Assess the abdomen and vital signs, then report",
   "Offer clear liquids since the pain is gone || The client stays NPO (nothing by mouth)"],
  "Any sudden increase or decrease in pain can mean perforation; abdominal rigidity and a rising heart rate must be reported promptly. Monitor VS (vital signs), pain and the abdomen.")

# interv
q("interv", "A 78-year-old in long-term care is found to have a fecal impaction. Which plan does the nurse expect?",
  ["*Fluids, fiber, softeners, enemas and possible manual removal",
   "Emergency surgery as the first step || Surgery is not the first step for impaction",
   "A mu-opioid antagonist alone || That treats opioid-related ileus",
   "Enema reduction under imaging || That treats intussusception"],
  "Fecal impaction is treated with fluids and fiber, stool softeners and laxatives, enemas, manual disimpaction and ambulation, not surgery as the first step.")

# meds (HI)
q("meds", "A client who has used bisacodyl every day for years says, 'I can't go without it now.' What is the nurse's best interpretation?",
  ["*Long-term stimulant laxative use can cause dependence",
   "The client is developing tardive dyskinesia || That is a risk with metoclopramide",
   "The client needs more fluids with a bulk agent || That teaching applies to psyllium",
   "The drug is limited to 15 doses for heart risk || That applies to alvimopan"],
  "Bisacodyl is a stimulant laxative; long-term use can cause dependence.")

q("meds", "A client is prescribed docusate. Which teaching points should the nurse include? " + SATA,
  ["*'It works by softening your stool.'",
   "*'Keep drinking enough fluids.'",
   "*'It may take 1 to 3 days to work.'",
   "'Keep taking it even if diarrhea starts.' || Stop it if diarrhea occurs",
   "'Watch for involuntary face movements.' || Tardive dyskinesia is a metoclopramide risk"],
  "Docusate softens stool. Teach: maintain fluid intake, stop it if diarrhea occurs, and it may take 1-3 days to work.")

# crc
q("crc", "A 62-year-old reports feeling tired, and labs show anemia. The client mentions stools have become narrower lately. What should the nurse recognize?",
  ["These are expected changes of normal aging || They are listed colorectal cancer symptoms",
   "*These findings may point to colorectal cancer",
   "These findings are typical of an ileus || Ileus causes distention and quiet bowel sounds",
   "These findings point to a reducible hernia || A hernia does not cause these changes"],
  "CRC (colorectal cancer) symptoms: change in bowel habits or stool caliber, rectal bleeding, anemia and fatigue from occult bleeding, unintended weight loss, incomplete emptying, bloating and anorexia.")

# fap
q("fap", "A client's genetic testing shows Lynch syndrome. The client asks what this means. Which response by the nurse is accurate?",
  ["'You will develop hundreds of polyps as a teen.' || That describes FAP (familial adenomatous polyposis)",
   "*'It's an inherited problem with DNA (deoxyribonucleic acid) repair that raises cancer risk.'",
   "'It's caused by a high-fat diet and can be reversed.' || Lynch syndrome is inherited",
   "'It's a type of hernia that may need surgery.' || Lynch syndrome is not a hernia"],
  "Lynch syndrome is an inherited cancer risk linked to impaired DNA repair and accounts for 2-4% of CRC (colorectal cancer). FAP causes hundreds to thousands of polyps from the teen years.")

# scope
q("scope", "A client returns from a colonoscopy where several biopsies were taken. Which finding should the nurse report right away?",
  ["Mild cramping with passing of gas || This is expected after colonoscopy",
   "Drowsiness from sedation || This is expected after sedation",
   "*A hard, rigid abdomen with severe pain",
   "Asking when food can be eaten again || This is a routine question"],
  "After colonoscopy, monitor for bleeding and perforation. Biopsies are likely, so bleeding risk matters. Severe pain with a hard, rigid abdomen is the most concerning finding.")

# surg (HI)
q("surg", "A client had a low anterior resection yesterday. Which item on the care plan should the nurse question?",
  ["Encourage incentive spirometer use || This is appropriate postoperative care",
   "*Take temperatures rectally every 4 hours",
   "Monitor the abdominal incision || This is appropriate postoperative care",
   "Give IV (intravenous) fluids as ordered || This is appropriate postoperative care"],
  "Low anterior resection removes the upper rectum and reconnects; the anastomosis is low, so nothing goes per rectum. Clarify suppositories, enemas and rectal temperatures.")

q("surg", "A client is scheduled for a Hartmann procedure. Which statement by the client shows correct understanding?",
  ["'My rectum and anus will be removed for good.' || That describes APR (abdominoperineal resection)",
   "'The polyp will be removed through a scope.' || That describes polypectomy",
   "*'I'll have a colostomy that might be reversed later.'",
   "'My bowel will be reconnected during this surgery.' || Hartmann creates a temporary colostomy"],
  "The Hartmann procedure leaves a rectal stump and creates a temporary colostomy; reconnection may be possible later. APR results in a permanent colostomy and a perineal wound.")

# periop
q("periop", "Two days after a colectomy, the client asks when regular meals can start. Which response by the nurse is accurate?",
  ["'You can order anything you want for lunch today.' || Diet is advanced slowly as prescribed",
   "'You'll begin with high-fiber foods to restart your bowel.' || The goal is a low-residue diet",
   "*'Your diet will be advanced as prescribed toward low-residue foods.'",
   "'You'll stay on liquids from now on.' || The diet is advanced over time"],
  "After colon surgery: NPO (nothing by mouth) at first, then advanced as prescribed toward a low-residue diet. Monitor I&O (intake and output), abdomen, bowel sounds, NG (nasogastric), drains, wounds and ostomy output.")

# ostomy (HI)
q("ostomy", "The nurse assesses a new colostomy on the second postoperative day. Which finding should be reported to the provider?",
  ["Pink, moist and shiny tissue || This is a healthy stoma",
   "Stoma raised slightly above the skin || A healthy stoma is raised",
   "*Stoma that is dark purple to black",
   "A small amount of output in the pouch || Output is expected"],
  "A healthy stoma is pink, moist, shiny and raised (PMS). Report dark or black color, retraction, excessive protrusion ('elephant trunk'), excoriated skin and leakage.")

q("ostomy", "A client asks why the stoma must be re-measured during the first several weeks at home. Which response by the nurse is accurate?",
  ["'The stoma grows larger as you heal.' || The stoma shrinks as swelling goes down",
   "*'The stoma shrinks as the swelling goes down.'",
   "'The output changes from solid to liquid.' || Output depends on stoma location, not time",
   "'Re-measuring checks for an elephant trunk.' || Re-measuring is done to fit the barrier"],
  "The stoma shrinks over the first several weeks as swelling goes down, so re-measure regularly and cut the barrier to fit.")

# ostteach (HI)
q("ostteach", "A client with an ileostomy asks about irrigating it to control output, as a friend with a colostomy does. Which response by the nurse is correct?",
  ["'Irrigate it each morning with warm water.' || Irrigation does not apply to an ileostomy",
   "*'Irrigation is used only for descending or sigmoid colostomies.'",
   "'Irrigate whenever the pouch is one-third full.' || Empty the pouch at 1/3 full; don't irrigate",
   "'Irrigation can be done without any orders.' || Irrigation requires instruction and orders"],
  "Colostomy irrigation applies only to descending or sigmoid colostomies and requires instruction and orders.")

q("ostteach", "The nurse is preparing an 81-year-old to manage a new colostomy at home. Which factors should the nurse assess? " + SATA,
  ["*Vision",
   "*Hand dexterity",
   "*Concerns about body image and sexuality",
   "*Ability to manage supplies independently",
   "Favorite type of clothing fabric || This is not a listed self-care factor"],
  "Lifespan considerations affect ostomy self-care: assess vision, hand dexterity, ability to manage supplies independently, and body image and sexuality concerns.")

# screen
q("screen", "An average-risk 45-year-old prefers a stool DNA (deoxyribonucleic acid)/RNA (ribonucleic acid) test for colorectal cancer screening. How often should it be repeated?",
  ["Every year || The annual option is the stool blood test",
   "*Every 3 years",
   "Every 5 years || That interval is for CT (computed tomography) colonography",
   "Every 10 years || That interval is for colonoscopy"],
  "Average-risk screening begins at 45: annual stool blood test, stool DNA/RNA test every 3 years, colonoscopy every 10 years, or CT colonography every 5 years.")
