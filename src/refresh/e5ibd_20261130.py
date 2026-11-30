T = "e5ibd"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

# overview
q("overview", "A 31-year-old client with IBS asks whether she needs extra colon cancer screening like her brother, who has UC. Which response by the nurse is accurate?",
  ["*'IBD raises colon cancer risk; IBS does not.'",
   "'IBS raises colon cancer risk more than IBD does.' || IBS does not increase colon cancer risk",
   "'Both IBS and IBD raise colon cancer risk equally.' || Only IBD increases the risk",
   "'IBS will turn into UC, so screening is the same.' || IBS is a separate functional disorder"],
  "IBS is a functional GI disorder with no structural damage; IBD is autoimmune with chronic inflammation and permanent structural changes. IBD increases colon cancer risk; IBS does not.")

# immune
q("immune", "A nurse reviews the history of a 27-year-old woman newly diagnosed with Crohn's disease. Which item in her history is NOT a risk factor for autoimmune disease?",
  ["*She exercises regularly",
   "She is female || Female gender is a risk factor",
   "Her father has IBD || Genetic or family predisposition is a risk factor",
   "She had a stressful infection last year || Stress and infection are environmental triggers"],
  "Risk factors include genetic or family predisposition, an existing autoimmune condition, female gender, and environmental triggers such as smoking, stress, infection or chemical exposure.")

# compare (HI)
q("compare", "A 30-year-old client with Crohn's disease asks what the provider meant by calling the disease 'transmural.' Which response by the nurse is accurate?",
  ["*'The inflammation goes through every layer of the bowel wall.'",
   "'The inflammation stays in the inner lining of the colon only.' || Mucosal-only inflammation is UC",
   "'The inflammation starts in the rectum and spreads without gaps.' || Continuous spread from the rectum is UC",
   "'The bowel looks normal even though you have symptoms.' || A normal-appearing bowel fits IBS"],
  "Crohn's is patchy and transmural (all layers of the bowel wall) and can occur anywhere in the GI tract. UC is continuous and mucosal, rectum to colon only.")
q("compare", "Client A has continuous mucosal inflammation of the rectum and colon. Client B has patchy, transmural disease of the small intestine. Which statement about these clients is accurate?",
  ["*Both clients have increased colon cancer risk and may lose weight",
   "Only Client B has an increased risk of colon cancer || Both UC and Crohn's raise colon cancer risk",
   "Only Client A is at risk for anemia and weight loss || Both share nutritional deficits and anemia",
   "Client A's disease can spread to the mouth || UC is limited to the rectum and colon"],
  "Client A has UC; Client B has Crohn's. Both share nutritional deficits, anemia, weight loss, systemic complications and increased colon cancer risk.")

# ucassess (HI)
q("ucassess", "A nurse is teaching a client newly diagnosed with UC which parts of the bowel the disease affects. Which statements should the nurse include? " + SATA,
  ["*It begins in the rectum",
   "*It spreads continuously through the colon",
   "*It inflames the mucosal layer",
   "It can involve the small intestine || UC is limited to the rectum and colon",
   "It inflames every layer of the wall || Transmural inflammation is Crohn's"],
  "UC begins in the rectum and spreads continuously through the colon, affecting the mucosal layer only.")
q("ucassess", "A 35-year-old client in a UC flare has had frequent bloody stools for two weeks. Which lab result does the nurse anticipate?",
  ["*Low hemoglobin",
   "High serum albumin || Weight loss and nutritional deficits are expected",
   "High serum potassium || Diarrhea causes potassium loss",
   "High serum sodium || Diarrhea causes sodium loss"],
  "UC findings include frequent stools with blood and mucus, cramps, urgency, left lower pain, anemia and weight loss; frequent diarrhea and bleeding can cause hypovolemia and anemia.")

# megacolon (HI)
q("megacolon", "A nurse is monitoring a client in a severe UC flare for toxic megacolon. Which findings would suggest it is developing? " + SATA,
  ["*Marked abdominal distention",
   "*New fever",
   "*Tachycardia",
   "A fistula draining to the skin || Fistulas are a Crohn's complication",
   "Cramping that eases after a stool || Expected flare finding, not megacolon"],
  "Marked distention with fever and tachycardia in severe UC can signal toxic megacolon or perforation and must be reported immediately.")
q("megacolon", "A nurse is building a complications chart. Which group of complications belongs under UC rather than Crohn's disease?",
  ["*Hemorrhage, perforation and toxic megacolon",
   "Strictures, obstruction and fistulas || These are Crohn's complications",
   "Abscesses, fistulas and strictures || These are Crohn's complications",
   "Fistulas, obstruction and abscesses || These are Crohn's complications"],
  "UC complications: hemorrhage, perforation, toxic megacolon and colorectal cancer. Crohn's complications: strictures, obstruction, fistulas and abscesses.")

# cdassess (HI)
q("cdassess", "A 29-year-old client with Crohn's disease describes loose, greasy stools with little or no blood. How should the nurse interpret this report?",
  ["*It fits the typical stool pattern of Crohn's disease",
   "It signals that toxic megacolon is developing || Toxic megacolon is a UC complication",
   "It means the disease has changed into UC || UC stools typically contain blood and mucus",
   "It shows the client has IBS instead || Greasy stools with malabsorption fit Crohn's"],
  "Crohn's: loose, watery or greasy stools, often right lower pain, malabsorption and weight loss; blood is less typical than in UC.")
q("cdassess", "A 40-year-old client with Crohn's disease has a known stricture of the small intestine. Which teaching is most important?",
  ["*Report cramping, vomiting and distention with no stool",
   "Expect toxic megacolon to develop over time || Toxic megacolon is a UC complication",
   "Strictures heal on their own, so no reporting is needed || Strictures can cause obstruction",
   "Report only a feeling of hunger before meals || Hunger is not a complication sign"],
  "Crohn's transmural inflammation causes strictures and obstruction, fistulas and abscesses. Report new distention or constipation, cramping and vomiting.")

# dx
q("dx", "A client with suspected IBD already had an endoscopy scheduled and asks why a CT scan or MRI was also ordered. Which response by the nurse is accurate?",
  ["*'It shows the bowel and the bowel wall.'",
   "'It rules out an intestinal infection.' || Stool culture rules out infection",
   "'It measures how malnourished you are.' || Albumin shows malnutrition",
   "'It checks your blood for anemia.' || The CBC shows anemia"],
  "CT or MRI shows the bowel and bowel wall; endoscopy with biopsy confirms the diagnosis; stool culture rules out infection; albumin shows malnutrition; CBC/WBC shows anemia, infection and inflammation.")

# fe
q("fe", "A nursing student reviews the effects of frequent IBD diarrhea. Which statement by the student is accurate?",
  ["*'Diarrhea can cause chloride loss and low magnesium.'",
   "'Diarrhea can cause a high serum potassium.' || Diarrhea causes hypokalemia",
   "'Diarrhea can cause metabolic alkalosis.' || Diarrhea causes metabolic acidosis",
   "'Diarrhea can cause fluid overload.' || Diarrhea causes dehydration"],
  "Frequent diarrhea can cause hyponatremia, hypokalemia, hypomagnesemia, chloride loss, calcium deficiency, metabolic acidosis and dehydration.")

# nursing (HI)
q("nursing", "A 43-year-old client admitted in a severe Crohn's flare is placed on NPO bowel rest. Which intervention supports nutrition while the bowel rests?",
  ["*Parenteral nutrition as ordered",
   "Large, high-fiber meals at set times || The client is NPO, and fiber is avoided in a flare",
   "Unrestricted oral intake as tolerated || The client is on NPO bowel rest",
   "Hourly antidiarrheals so food can be eaten || Antidiarrheals need caution"],
  "Severe flare care: NPO bowel rest with IV fluids, corticosteroids, nutrition support such as parenteral nutrition, perianal skin protection, and monitoring of vital signs, weight, I&O and stools.")
q("nursing", "A nurse receives report on four clients with IBD. Which client finding must be reported to the provider immediately?",
  ["*Temperature of 102.4°F with severe abdominal pain",
   "Two soft stools since the start of the shift || Not a red-flag finding",
   "Asking for a diet handout for remission || Teaching need, not urgent",
   "Mild perianal redness after frequent stools || Needs skin protection, not urgent report"],
  "Gross bleeding, severe abdominal pain or distention, fever and signs of shock must be reported immediately; they can signal hemorrhage or perforation.")

# steroid
q("steroid", "A nurse is comparing the two corticosteroids on the IBD slide. Which statement is accurate?",
  ["*Prednisone is given by mouth; methylprednisolone by mouth, rectally or IV",
   "Prednisone is given IV only; methylprednisolone is given by mouth only || Routes are mixed up",
   "Both are taken for life to keep the disease in remission || Steroids are short-term for flares",
   "Both are 5-ASA anti-inflammatories used for maintenance || They are corticosteroids for acute flares"],
  "Corticosteroids (methylprednisolone by mouth, rectally or IV; prednisone by mouth) give short-term control of acute exacerbations; other drugs maintain remission.")

# asa (HI)
q("asa", "A nurse reviews medication lists for four clients with UC. Which client needs teaching about avoiding sun exposure?",
  ["*The client taking sulfasalazine",
   "The client taking prednisone for a flare || Sun avoidance is taught for sulfasalazine",
   "The client receiving vedolizumab infusions || Biologic teaching centers on infection and TB",
   "The client taking azathioprine daily || Teaching centers on CBC, liver tests and infection"],
  "Sulfasalazine is an oral 5-ASA for maintenance; teach folic acid supplementation and avoiding sun exposure.")
q("asa", "A 38-year-old client in UC remission asks which of her medicines is the 5-ASA anti-inflammatory. Which medicine does the nurse identify?",
  ["*Mesalamine",
   "Prednisone || A corticosteroid for acute flares",
   "Adalimumab || A biologic",
   "Mercaptopurine || An immunomodulator"],
  "Sulfasalazine and mesalamine are the 5-ASA anti-inflammatories that maintain remission; mesalamine comes in oral and rectal forms.")

# immuno
q("immuno", "A 34-year-old client with Crohn's disease started mercaptopurine 10 days ago and says, 'It isn't working yet.' Which response by the nurse is best?",
  ["*'This type of drug can take weeks to months to help.'",
   "'It should have worked within a few days by now.' || Immunomodulators take weeks to months",
   "'Switch to injecting it so it works faster.' || It is an oral daily drug",
   "'Stop it, since the blood tests aren't needed.' || CBC and liver monitoring are needed"],
  "Immunomodulators (azathioprine, methotrexate, mercaptopurine) broadly suppress immunity, are inexpensive oral daily drugs and take weeks to months to work; monitor CBC and liver function.")

# bio (HI)
q("bio", "A 32-year-old client is starting risankizumab for Crohn's disease. Which client statements show understanding? " + SATA,
  ["*'I had TB screening before my first dose.'",
   "*'I'll report a fever or other signs of infection.'",
   "*'This drug helps keep my disease in remission.'",
   "'This is a pill I'll take every day.' || Biologics are given by IV infusion or SQ injection",
   "'I'll use it only during acute flares.' || Biologics are maintenance drugs"],
  "Biologics suppress immunity: screen for infection and TB first, report signs of infection and monitor during injections and infusions. They are maintenance drugs given by IV infusion or subcutaneous injection.")
q("bio", "A client who switched from azathioprine to ustekinumab says, 'I felt better much sooner this time.' Which explanation by the nurse is accurate?",
  ["*'Biologics target specific immune proteins and work in a few weeks.'",
   "'Biologics broadly suppress the whole immune system right away.' || That describes immunomodulators",
   "'Biologics are cheaper, so the dose can be much higher.' || Biologics are very expensive",
   "'Biologics are steroids that act quickly on a flare.' || Biologics are not corticosteroids"],
  "Biologics target specific immune proteins, work in a few weeks and are very expensive. Immunomodulators broadly suppress immunity and take weeks to months.")

# nutri (HI)
q("nutri", "A 26-year-old client in a UC flare asks which vegetable she can have with dinner. Which choice fits the flare diet?",
  ["*Peeled, fully cooked carrots",
   "Raw celery sticks with dip || Raw vegetables fit remission, not a flare",
   "A raw spinach salad || Raw vegetables fit remission, not a flare",
   "Raw peppers in a grain bowl || Raw vegetables and whole grains fit remission"],
  "Flare diet: soft, bland, low-fiber foods such as bananas, fully cooked skinless vegetables and lean protein.")
q("nutri", "A 44-year-old client with Crohn's disease says, 'I can't tell which foods make my symptoms worse.' Which response by the nurse is best?",
  ["*'Keep a food journal so you can find and avoid trigger foods.'",
   "'Eat only clear liquids from now on to be safe.' || Neither the flare nor the remission diet is clear liquids only",
   "'Eat three large meals so you can spot reactions.' || Small, frequent meals are recommended",
   "'Limit fluids so your stools stay firmer.' || Drink 8-10 glasses a day"],
  "In both remission and flare: drink 8-10 glasses a day, eat small frequent meals, keep a food journal and avoid trigger foods.")

# tpn (HI)
q("tpn", "A nurse caring for a client on TPN notes the central line dressing is dated 8 days ago and is clean and intact. Which action is best?",
  ["*Change the central line dressing now",
   "Leave it until it loosens or falls off || The dressing is changed every 7 days",
   "Change only the tubing and filter || The dressing is overdue too",
   "Wait until the next tubing change || The dressing is changed every 7 days"],
  "TPN: central dressing change every 7 days, tubing every 24 hours with a micron filter, fingerstick glucose every 6 hours; keep all ports sterile. Central line infection is the priority risk.")
q("tpn", "A nurse observes a new graduate managing a client's TPN. Which action requires the nurse to intervene?",
  ["*Hanging new TPN tubing without a micron filter",
   "Running the TPN on an infusion pump || Correct practice",
   "Checking the bag label against the order || Correct practice",
   "Keeping all ports on the line sterile || Correct practice"],
  "TPN: infusion pump, check the label, fingerstick glucose every 6 hours, tubing every 24 hours with a micron filter, central dressing every 7 days, no other medications in the line, sterile ports.")

# surg (HI)
q("surg", "A nurse reviews four surgical clients. Which client is most likely having a proctocolectomy with permanent ileostomy?",
  ["*A client with UC who needs surgery",
   "A client with Crohn's and a stricture || Crohn's uses bowel resection for complications",
   "A client with IBS and alternating stools || IBS is treated with symptom management",
   "A client with Crohn's and an abscess || Crohn's uses bowel resection for complications"],
  "Crohn's: bowel resection for complications, though disease can return. UC: J-pouch or proctocolectomy with permanent ileostomy; removing the colon can be definitive.")
q("surg", "A client with UC is reviewing surgical options with the nurse. Which procedures are used for UC? " + SATA,
  ["*J-pouch (ileal pouch-anal anastomosis)",
   "*Proctocolectomy with permanent ileostomy",
   "Bowel resection of diseased segments || That is the Crohn's surgery",
   "Appendectomy || Not an IBD surgery",
   "Placement of a stent in the colon || Not an IBD surgery"],
  "UC: J-pouch or proctocolectomy with permanent ileostomy; removing the colon and rectum can be definitive. Crohn's: bowel resection for complications.")

# health
q("health", "A 36-year-old client with Crohn's disease in remission asks what she can do to help prevent future flares. Which response by the nurse is best?",
  ["*'Avoid trigger foods, reduce stress and stay hydrated.'",
   "'Stop your maintenance medicine while you feel well.' || Maintenance drugs keep remission",
   "'Limit fluids so your stools stay firm.' || Hydration helps prevent exacerbations",
   "'Eat mostly processed foods, since they are gentle.' || Avoid processed foods in remission"],
  "Health promotion to prevent exacerbations: avoid trigger foods, reduce stress and stay hydrated; maintenance drugs keep the disease in remission.")
