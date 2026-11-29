T = "e5ibd"; SET = "20261129"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

# overview
q("overview", "The nurse cares for one client with IBS and one with ulcerative colitis. Which finding would the nurse expect ONLY in the client with UC?",
  ["Episodes of gas and abdominal distention || Fits IBS symptoms",
   "Alternating diarrhea and constipation || Fits the IBS pattern",
   "*Tissue injury seen when the colon is examined",
   "Symptom management as the main treatment goal || That is IBS treatment"],
  "IBS is a functional disorder with no abnormalities when the colon is examined, treated with symptom management. IBD is autoimmune, with chronic inflammation, tissue injury and permanent structural changes.")

# immune
q("immune", "A client with Crohn's disease asks, 'Does this mean my immune system is weak, like someone on chemotherapy?' Which response is accurate?",
  ["'Yes, your immune response is too weak.' || Too little response = immunosuppressed",
   "*'No, in IBD the immune response is overactive against your bowel.'",
   "'No, your immune system isn't involved at all.' || IBD is autoimmune",
   "'Yes, a lasting bowel infection weakened it.' || It can't tell self from non-self"],
  "Too little immune response = immunosuppressed; too much = autoimmune. In IBD the immune system can't tell self from non-self and mounts an exaggerated attack on the bowel.")

# compare (HI)
q("compare", "A biopsy report shows inflammation through the full thickness of the small intestine wall, with healthy areas between affected segments. Which statement about this client's disease is accurate?",
  ["*It can occur anywhere from the mouth to the anus",
   "It always starts in the rectum and spreads up || That is UC",
   "It involves only the mucosal layer || That is UC",
   "It does not raise colon cancer risk || Both UC and Crohn's raise it"],
  "Full-thickness (transmural), patchy disease with skip areas is Crohn's, which can occur anywhere in the GI tract ('gum to bum'). UC is continuous and mucosal, rectum to colon only. Both raise colon cancer risk.")
q("compare", "A nursing student builds a chart comparing UC and Crohn's disease. Which entries are correct? " + SATA,
  ["*Distribution: UC continuous; Crohn's patchy",
   "*Appearance: UC ulcerative; Crohn's cobblestone",
   "Depth: UC transmural; Crohn's mucosal only || These are reversed",
   "*Colon cancer risk: increased in both",
   "Location: UC anywhere in the GI tract || UC is rectum to colon only"],
  "UC: continuous, mucosal, rectum to colon only, ulcerative appearance. Crohn's: patchy skip lesions, transmural, entire GI tract, cobblestone. Both share nutritional deficits and colon cancer risk.")

# ucassess (HI)
q("ucassess", "A client with suspected UC calls the clinic. Which description best matches typical ulcerative colitis?",
  ["'My stools are greasy and watery, with no blood.' || Fits Crohn's",
   "*'I keep rushing to the toilet and see blood and mucus.'",
   "'The pain is mostly low on my right side.' || Crohn's pain is often right lower",
   "'Stool is leaking from an opening on my skin.' || A fistula is a Crohn's complication"],
  "UC findings: frequent stools with blood and mucus, abdominal cramps, urgency, left lower abdominal pain, anemia and weight loss.")
q("ucassess", "A 37-year-old client with UC asks why her hemoglobin is low. Which explanation by the nurse is accurate?",
  ["'It means a fistula has formed.' || Fistulas are a Crohn's complication",
   "'It means UC has spread to your small intestine.' || UC stays in the rectum and colon",
   "*'Bleeding from your inflamed colon can cause anemia.'",
   "'It's unrelated to your UC.' || Anemia is an expected UC finding"],
  "UC findings include frequent stools with blood and mucus, cramps, urgency, left lower pain, anemia and weight loss; frequent diarrhea and bleeding can cause hypovolemia and anemia.")

# megacolon (HI)
q("megacolon", "A client in a severe UC flare says the diarrhea has suddenly stopped, but the abdomen is swelling. Temperature is 102°F and heart rate is 130. Which action is the priority?",
  ["Document this as improvement, since stools slowed || Distention with fever is a red flag",
   "Give the PRN antidiarrheal to keep stools slowed || Dangerous with suspected megacolon",
   "*Notify the provider immediately of possible toxic megacolon",
   "Offer a high-fiber snack to restore bowel movements || Flare diet is low fiber"],
  "Marked distention with fever and tachycardia in severe UC can signal toxic megacolon or perforation and must be reported immediately. Antidiarrheals can be dangerous in severe UC or suspected toxic megacolon.")
q("megacolon", "A client with long-standing UC asks which complications are linked to the disease. Which statements by the nurse are accurate? " + SATA,
  ["*'Heavy bleeding from the bowel can occur.'",
   "*'The colon can perforate.'",
   "*'Your risk of colorectal cancer is higher.'",
   "'Strictures from full-thickness scarring are typical.' || That is Crohn's",
   "'Fistulas to the skin are typical.' || That is Crohn's"],
  "UC complications: hemorrhage, perforation, toxic megacolon and colorectal cancer. Crohn's complications: strictures, obstruction, fistulas and abscesses.")

# cdassess (HI)
q("cdassess", "A client with Crohn's disease has right lower abdominal pain, greasy stools and weight loss despite eating well. Which lab result does the nurse anticipate?",
  ["*Low serum albumin",
   "High serum albumin || Malabsorption lowers albumin",
   "High serum potassium || Diarrhea causes hypokalemia",
   "High serum sodium || Diarrhea causes hyponatremia"],
  "Crohn's causes malabsorption from inflamed bowel, with weight loss and low albumin. Frequent diarrhea causes hyponatremia and hypokalemia.")
q("cdassess", "The nurse returns calls from four clients with Crohn's disease. Which client should the nurse call FIRST?",
  ["Client with three loose stools since breakfast || Expected Crohn's finding",
   "Client asking whether to keep a food journal || Routine teaching",
   "*Client with vomiting, a swollen belly and no stool since yesterday",
   "Client with a usual mild right lower ache || Typical Crohn's pain"],
  "Crohn's transmural inflammation causes strictures and obstruction; cramping, vomiting and new distention with no stool suggest obstruction and must be reported.")

# dx
q("dx", "A client scheduled for endoscopy asks why the provider will take a biopsy. Which response is accurate?",
  ["'To measure how malnourished you are.' || Albumin shows malnutrition",
   "'To rule out an intestinal infection.' || Stool culture does that",
   "'To measure the thickness of your bowel wall.' || CT or MRI shows the wall",
   "*'To confirm the diagnosis by showing the tissue changes.'"],
  "Endoscopy with biopsy confirms the diagnosis. CT or MRI shows the bowel and bowel wall; stool culture rules out infection; albumin shows malnutrition; CBC/WBC shows anemia, infection and inflammation.")

# fe
q("fe", "A client in a Crohn's flare with frequent watery stools has a sodium of 129 and a potassium of 3.2. How does the nurse interpret these results?",
  ["Too much sodium in the diet || Both values are low",
   "*Electrolyte losses from frequent diarrhea",
   "Expected values in a flare; no follow-up needed || Low values need attention",
   "Signs of metabolic alkalosis || Diarrhea causes metabolic acidosis"],
  "Frequent diarrhea can cause hyponatremia, hypokalemia, hypomagnesemia, chloride loss, calcium deficiency, metabolic acidosis and dehydration.")

# nursing (HI)
q("nursing", "A client in a severe UC flare is receiving IV fluids. Which new finding should the nurse report FIRST?",
  ["One soft stool since the last check || Not an emergency",
   "*Blood pressure 86/50 with a heart rate of 124",
   "Asking when food will be allowed again || Routine question",
   "Mild perianal redness after frequent stools || Protect the skin; not urgent"],
  "Gross bleeding, severe pain or distention, fever and signs of shock must be reported immediately; frequent diarrhea and bleeding can cause hypovolemia.")
q("nursing", "Which nursing actions fit the plan of care for a client in a severe UC flare? " + SATA,
  ["*Keep the client NPO with IV fluids as ordered",
   "*Apply protection to the perianal skin",
   "*Weigh the client and record intake and output",
   "Offer bran muffins to bulk up stools || Flare diet is low fiber",
   "Give antidiarrheals freely for comfort || Use caution in severe UC"],
  "Severe flare care: NPO bowel rest with IV fluids, corticosteroids, nutrition support such as parenteral nutrition, perianal skin protection, and monitoring of vital signs, weight, I&O and stools. Antidiarrheals need caution.")

# steroid
q("steroid", "A client in a Crohn's flare asks which of the listed medicines is meant to calm the flare short term. Which medicine does the nurse identify?",
  ["Mesalamine || A 5-ASA for maintenance",
   "Azathioprine || Immunomodulator; takes weeks to months",
   "*Prednisone",
   "Adalimumab || A biologic for maintenance"],
  "Corticosteroids (methylprednisolone by mouth, rectally or IV; prednisone by mouth) give short-term control of acute exacerbations; the other drugs maintain remission.")

# asa (HI)
q("asa", "A client with UC is taking mesalamine. Which client statement needs correction?",
  ["'It can be given as a rectal form.' || Accurate",
   "'It helps keep my disease in remission.' || Accurate",
   "*'It's for flares, so I'll stop once I feel better.'",
   "'It's an anti-inflammatory medicine.' || Accurate"],
  "Sulfasalazine and mesalamine are 5-ASA anti-inflammatories that maintain remission; mesalamine comes in oral and rectal forms.")
q("asa", "A landscaper who works outdoors is starting sulfasalazine for UC. Which instructions should the nurse include? " + SATA,
  ["*Use sun protection while working outside",
   "*Take the prescribed folic acid supplement",
   "*Keep taking it when symptoms settle",
   "Get TB screening before each dose || That is for biologics",
   "Expect to receive it by IV infusion || It is taken by mouth"],
  "Sulfasalazine is an oral 5-ASA for maintenance; teach folic acid supplementation and avoiding sun exposure.")

# immuno
q("immuno", "A client with Crohn's disease and limited insurance asks which maintenance option, methotrexate or vedolizumab, is likely less expensive. Which response is accurate?",
  ["'Vedolizumab is the cheaper choice.' || Biologics are very expensive",
   "'Both cost about the same.' || Immunomodulators are inexpensive",
   "*'Methotrexate is an inexpensive daily pill.'",
   "'Methotrexate is given by IV infusion.' || It's taken by mouth"],
  "Immunomodulators (azathioprine, methotrexate, mercaptopurine) are inexpensive oral daily drugs that take weeks to months to work. Biologics are very expensive and are self-injected or given by IV infusion.")

# bio (HI)
q("bio", "A client who self-injects adalimumab has chills and a temperature of 101.8°F the day before the next dose. Which action is best?",
  ["Inject as scheduled; fever is expected || Biologics raise infection risk",
   "*Contact the provider before the next injection",
   "Skip reporting and increase fluids || Report signs of infection",
   "Switch to sulfasalazine until it passes || Report infection; don't switch drugs"],
  "Biologics suppress immunity: screen for infection and TB first, report signs of infection and monitor during injections and infusions.")
q("bio", "Which medication requires TB screening before the first dose?",
  ["Mesalamine || A 5-ASA; TB screening is for biologics",
   "Sulfasalazine || A 5-ASA; teach folic acid and sun avoidance",
   "Prednisone || A short-term steroid for flares",
   "*Ustekinumab"],
  "Biologics (ustekinumab, adalimumab, risankizumab, vedolizumab) suppress immunity: screen for infection and TB first.")

# nutri (HI)
q("nutri", "A client whose UC is in remission asks for a dinner idea. Which meal fits the remission diet best?",
  ["Frozen pepperoni pizza || Avoid processed foods",
   "*Baked salmon, brown rice and broccoli with milk",
   "Hot dogs with packaged chips || Avoid processed foods",
   "Plain broth and white toast only || Too limited; add fiber in remission"],
  "Remission diet: fiber-rich whole foods, lean protein, calcium-rich foods and avoiding processed foods.")
q("nutri", "The nurse reviews the food journal of a client in a Crohn's flare. Which entries need follow-up? " + SATA,
  ["*Raw kale salad with almonds",
   "*Bran cereal at breakfast",
   "Mashed ripe banana || Fits the flare diet",
   "Well-cooked, skinless carrots || Fits the flare diet",
   "*Three large meals a day"],
  "Flare diet: soft, bland, low fiber, such as bananas, fully cooked skinless vegetables and lean protein. In both phases: small frequent meals, hydration, a food journal and avoiding trigger foods.")

# tpn (HI)
q("tpn", "Before hanging a new TPN bag, the nurse sees that the label does not match the order. Which action is best?",
  ["Hang it and correct the order later || Check the label for accuracy first",
   "Hang it by gravity until pharmacy calls || Always use an infusion pump",
   "*Hold the bag and clarify before hanging it",
   "Add the missing items into the bag || Clarify the order; don't alter the bag"],
  "TPN: check the label for accuracy, run on an infusion pump, use tubing with a micron filter, keep ports sterile and give no other medications in the line.")
q("tpn", "A client receiving TPN had a fingerstick glucose at 0600. When is the next fingerstick glucose due?",
  ["0700 || Checks are every 6 hours",
   "*1200",
   "1800 || That is 12 hours later",
   "0600 tomorrow || Checks are every 6 hours"],
  "TPN: fingerstick glucose every 6 hours, tubing every 24 hours with a micron filter, central dressing every 7 days; monitor labs, weight and I&O.")

# surg (HI)
q("surg", "The nurse cares for two surgical clients: one with Crohn's having a bowel resection and one with UC having a proctocolectomy. Which expectation is accurate?",
  ["Both surgeries are expected to cure the disease || Crohn's can return",
   "*Crohn's can recur; removing the colon can be definitive for UC",
   "Both clients will have an internal J-pouch || J-pouch is a UC option",
   "UC is likely to return after its surgery || Colon removal can be definitive"],
  "Crohn's: bowel resection for complications, though disease can return. UC: J-pouch or proctocolectomy with permanent ileostomy; removing the colon can be definitive.")
q("surg", "Which client statements after IBD surgery show correct understanding? " + SATA,
  ["*After a Crohn's resection: 'It could come back elsewhere.'",
   "*After a J-pouch: 'My pouch is inside, made from small intestine.'",
   "After proctocolectomy: 'My stoma will be closed later.' || The ileostomy is permanent",
   "After a Crohn's resection: 'A J-pouch next will cure me.' || J-pouch is a UC surgery",
   "*After proctocolectomy: 'My colon and rectum were removed.'"],
  "A J-pouch is an internal reservoir made from the end of the small intestine after the colon and rectum are removed. Proctocolectomy with permanent ileostomy leaves a permanent stoma. Crohn's resection treats complications; disease can return.")

# health
q("health", "A client with UC had a first colorectal cancer screening 8 years after diagnosis. The client asks how often screening continues. Which response is accurate?",
  ["'Every month from now on.' || It's every 1–3 years",
   "'Only once more, at age 75.' || It's every 1–3 years",
   "'No more is needed after one normal test.' || Screening continues",
   "*'Every 1 to 3 years, based on your risk.'"],
  "Colorectal cancer screening in IBD starts about 8 years after diagnosis or symptom onset, then every 1–3 years, individualized to risk.")
