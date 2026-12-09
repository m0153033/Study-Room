T = "e5ibd"

CASES = {
  "uc_a": {"title": "Severe ulcerative colitis flare", "tabs": [
     ["Nurses' notes",
      "0800: A 32-year-old client is admitted with a severe ulcerative colitis flare. The client reports frequent stools "
      "with blood and mucus, urgency, cramping in the left lower abdomen and recent weight loss. Perianal skin is reddened. "
      "1400: The client states the diarrhea has suddenly slowed, but the belly is swelling. The abdomen is markedly distended."],
     ["Vital signs",
      "0800: T 37.6 °C (99.7 °F) · HR 98 · RR 18 · BP 116/72 · "
      "1400: T 39.1 °C (102.4 °F) · HR 128 · RR 24 · BP 100/62"],
     ["Lab results",
      "Hemoglobin: low · Sodium: low · Potassium: low · Stool culture: no intestinal infection found"],
     ["Orders",
      "NPO (nothing by mouth) bowel rest with IV (intravenous) fluids · IV methylprednisolone · "
      "Antidiarrheal PRN (as needed) · Perianal skin protection · Vital signs, weight, intake and output, stool output"]]},
}

Q = [
  # ---------- Case study: severe UC flare -> possible toxic megacolon ----------
  {"type": "highlight", "case": "uc_a", "c": "megacolon",
   "q": "Review the 1400 reassessment. Click the findings that require immediate follow-up by the nurse.",
   "text": "1400: Client states, 'The diarrhea has slowed down, but my belly is swelling.' The [[*abdomen is markedly distended]]. "
           "[[*Temperature is 39.1 °C (102.4 °F)]] and [[*heart rate is 128]]. [[IV (intravenous) fluids are infusing as ordered]]. "
           "[[Perianal skin is protected with a barrier]]. The client [[asks about the Crohn's & Colitis Foundation]] "
           "and says the [[cramping eased after the last stool]].",
   "r": "Marked distention with fever and tachycardia in a severe UC (ulcerative colitis) flare can signal toxic megacolon or "
        "perforation and must be reported immediately. Running IV fluids, perianal skin protection and support resources are "
        "expected parts of flare care, and cramping that eases after a stool is not an emergency."},

  {"type": "matrix", "case": "uc_a", "c": "ucassess",
   "q": "For each finding, indicate whether it is an expected finding of the client's UC (ulcerative colitis) flare or a sign that a UC complication may be developing.",
   "cols": ["Expected UC finding", "Possible UC complication"],
   "rows": [
     ["Frequent stools with blood and mucus", 0, "A typical UC finding."],
     ["Cramping in the left lower abdomen with urgency", 0, "UC pain is often left lower abdomen with cramps and urgency."],
     ["Low hemoglobin", 0, "Anemia is an expected UC finding; bleeding from the inflamed colon causes it."],
     ["Recent weight loss", 0, "Weight loss is a typical UC finding."],
     ["New marked abdominal distention with fever", 1, "Can signal toxic megacolon or perforation."],
     ["Heart rate 128 with a falling blood pressure", 1, "Signs of shock must be reported; they can signal hemorrhage or perforation."]],
   "r": "UC findings include frequent stools with blood and mucus, cramps, urgency, left lower pain, anemia and weight loss. "
        "UC complications are hemorrhage, perforation, toxic megacolon and colorectal cancer; marked distention, fever and signs of shock point to a complication."},

  {"type": "mc", "case": "uc_a", "c": "megacolon",
   "q": "Based on the 1400 findings, which problem is the nurse's priority concern?",
   "opts": [
     "*Possible toxic megacolon or perforation",
     "Anemia from bleeding of the inflamed colon || Anemia is an expected UC finding; it is not the most urgent threat here.",
     "Breakdown of the reddened perianal skin || Perianal skin protection is routine flare care, not the priority over a possible perforation.",
     "Knowledge gap about the remission diet || Diet teaching can wait; the client may have a life-threatening complication."],
   "r": "In a severe UC (ulcerative colitis) flare, marked distention with fever and tachycardia can signal toxic megacolon or perforation "
        "and must be reported immediately. Slowed diarrhea with a swelling abdomen is not improvement."},

  {"type": "sata", "case": "uc_a", "c": "nursing",
   "q": "Which actions are indicated for the client at this time? Select all that apply.",
   "opts": [
     "*Hold the PRN (as needed) antidiarrheal",
     "*Report the distention, fever and heart rate to the provider immediately",
     "*Keep the client NPO (nothing by mouth) with IV (intravenous) fluids as ordered",
     "*Monitor vital signs, intake and output, and stool output",
     "Give the antidiarrheal to keep the stools slowed || Antidiarrheals can be dangerous in severe UC or suspected toxic megacolon.",
     "Offer a high-fiber snack to restore bowel movements || A severe flare calls for NPO bowel rest; high fiber is not part of flare care."],
   "r": "Antidiarrheals need caution and can be dangerous in severe UC (ulcerative colitis) or suspected toxic megacolon. Fever and severe "
        "distention must be reported immediately. Severe flare care includes NPO bowel rest with IV fluids and monitoring of vital signs, weight, I&O (intake and output) and stools."},

  {"type": "mc", "case": "uc_a", "c": "megacolon",
   "q": "Which action should the nurse take first?",
   "opts": [
     "*Notify the provider immediately of possible toxic megacolon",
     "Give the PRN (as needed) antidiarrheal and recheck in 4 hours || Antidiarrheals can be dangerous in suspected toxic megacolon, and waiting delays care.",
     "Document the slowed stools as improvement of the flare || Slowed stools with a swelling abdomen, fever and tachycardia are not improvement.",
     "Reinforce teaching about the flare diet || Teaching does not address a possible life-threatening complication."],
   "r": "Marked distention with fever and tachycardia in severe UC (ulcerative colitis) can signal toxic megacolon or perforation and must be "
        "reported immediately. Antidiarrheals can be dangerous in severe UC or suspected toxic megacolon."},

  {"type": "matrix", "case": "uc_a", "c": "nursing",
   "q": "The provider was notified and treatment was started. The next morning, the nurse reassesses the client. For each finding, indicate whether it shows the client's condition has improved or has not improved.",
   "cols": ["Improved", "Not improved"],
   "rows": [
     ["Abdomen soft with no distention", 0, "Distention has resolved."],
     ["Temperature 37.2 °C (99.0 °F)", 0, "Fever has resolved."],
     ["Heart rate 84 with BP (blood pressure) 118/74", 0, "No tachycardia or signs of shock."],
     ["Large amount of bright red blood from the rectum", 1, "Gross bleeding can signal hemorrhage and must be reported."],
     ["Urine output decreased since the last shift", 1, "Decreased urine output suggests dehydration from diarrhea and bleeding losses."]],
   "r": "Resolved distention, fever and tachycardia show improvement. Gross bleeding must be reported immediately, and decreased urine output "
        "is a sign of dehydration; frequent diarrhea and bleeding can cause hypovolemia and anemia."},

  # ---------- Bowtie ----------
  {"type": "bowtie", "c": "fe",
   "q": "A 45-year-old client in a severe Crohn's flare has had many watery stools for 3 days. The client reports dizziness on standing. "
        "HR 118 lying down, BP drops on standing, urine output is decreased, and weight is down since admission. Sodium and potassium are low. "
        "Complete the diagram: the condition the client is most likely experiencing, 2 actions to take, and 2 parameters to monitor.",
   "cond": [
     "*Dehydration from diarrhea losses",
     "Fluid overload || Dizziness on standing, tachycardia and decreased urine output point to fluid loss, not overload.",
     "Metabolic alkalosis || Frequent diarrhea causes metabolic acidosis, not alkalosis.",
     "Toxic megacolon || Toxic megacolon is a UC (ulcerative colitis) complication with marked distention and fever."],
   "act": [
     "*Maintain NPO (nothing by mouth) bowel rest with IV (intravenous) fluids as ordered",
     "*Give the prescribed corticosteroid for the flare",
     "Encourage large, high-fiber meals || A severe flare calls for NPO bowel rest; flare diets are low fiber with small meals.",
     "Give antidiarrheals freely for comfort || Antidiarrheals need caution in IBD (inflammatory bowel disease).",
     "Limit IV fluids to reduce stool volume || The client is dehydrated and needs IV fluids as ordered."],
   "mon": [
     "*Heart rate and orthostatic blood pressure",
     "*Intake and output and daily weight",
     "Peak flow readings || Peak flow does not reflect fluid status.",
     "Pupil size and reaction || Pupil checks do not reflect fluid losses.",
     "Food preferences || Preferences do not show whether fluid losses are corrected."],
   "r": "Frequent diarrhea can cause hyponatremia, hypokalemia, metabolic acidosis and dehydration; tachycardia, orthostatic changes, decreased "
        "urine output and rapid weight loss suggest dehydration. Severe flare care: NPO bowel rest with IV fluids, corticosteroids, and monitoring of vital signs, weight and I&O (intake and output)."},

  # ---------- Standalone matrix ----------
  {"type": "matrix", "c": "compare",
   "q": "A nursing student is comparing the two forms of inflammatory bowel disease. For each feature, indicate whether it describes ulcerative colitis or Crohn's disease.",
   "cols": ["Ulcerative colitis", "Crohn's disease"],
   "rows": [
     ["Continuous inflammation that begins in the rectum", 0, "UC begins in the rectum and spreads continuously through the colon."],
     ["Inflammation through all layers of the bowel wall", 1, "Crohn's is transmural."],
     ["Cobblestone appearance", 1, "Crohn's has a cobblestone appearance; UC looks ulcerative."],
     ["Inflammation limited to the mucosal layer", 0, "UC affects the mucosal layer only."],
     ["Can occur anywhere from the mouth to the anus", 1, "Crohn's can involve the entire GI (gastrointestinal) tract ('gum to bum')."],
     ["Patchy skip lesions with healthy bowel between them", 1, "Skip lesions are classic for Crohn's."]],
   "r": "UC (ulcerative colitis): continuous, mucosal, rectum to colon only, ulcerative appearance. Crohn's: patchy skip lesions, transmural, "
        "entire GI tract, cobblestone appearance."},

  # ---------- Standalone cloze ----------
  {"type": "cloze", "c": "asa",
   "q": "A nurse is teaching a client with UC (ulcerative colitis) who is starting sulfasalazine. Complete the sentence.",
   "text": "Sulfasalazine is a {0} that is taken by mouth to {1}. The nurse teaches the client to take {2} and to avoid {3}.",
   "opts": [
     ["*5-ASA (5-aminosalicylic acid) anti-inflammatory",
      "corticosteroid || The corticosteroids on the slide are methylprednisolone and prednisone.",
      "biologic || The biologics are ustekinumab, adalimumab, risankizumab and vedolizumab."],
     ["*maintain remission",
      "control an acute flare short term || Short-term flare control is the role of corticosteroids.",
      "cure the disease || 5-ASA drugs maintain remission; they do not cure IBD (inflammatory bowel disease)."],
     ["*a folic acid supplement",
      "TB screening before each dose || TB screening is required before starting biologics.",
      "a daily antidiarrheal || Antidiarrheals need caution in IBD (inflammatory bowel disease); they are not sulfasalazine teaching."],
     ["*sun exposure",
      "calcium-rich foods || Calcium-rich foods are part of the remission diet.",
      "drinking 8-10 glasses of fluid a day || Hydration with 8-10 glasses a day is recommended in IBD."]],
   "r": "Sulfasalazine and mesalamine are 5-ASA anti-inflammatories that maintain remission; sulfasalazine is taken by mouth. "
        "Sulfasalazine teaching: take folic acid supplementation and avoid sun exposure."},

  # ---------- Standalone order ----------
  {"type": "order", "c": "tpn",
   "q": "A nurse is starting a new bag of TPN (total parenteral nutrition) for a client with Crohn's disease and planning its care. Place the actions in the order the nurse will perform them.",
   "items": [
     "Check the bag label for accuracy against the order",
     "Attach new tubing that has a micron filter",
     "Start the TPN on an infusion pump through a line used for TPN only",
     "Check a fingerstick glucose 6 hours after starting",
     "Change the TPN tubing 24 hours after it was hung",
     "Change the central line dressing on day 7"],
   "r": "Check the label for accuracy before hanging TPN, use tubing with a micron filter, run it on an infusion pump and give no other "
        "medications in the line. Then follow the schedule: fingerstick glucose every 6 hours, tubing every 24 hours, central dressing every 7 days."},

  # ---------- Standalone highlight ----------
  {"type": "highlight", "c": "nutri",
   "q": "A client in a Crohn's flare describes yesterday's eating. Click the choices that need follow-up by the nurse.",
   "text": "'Yesterday I had [[*bran cereal for breakfast]] and [[a ripe banana]]. Lunch was [[*a raw kale salad with almonds]] "
           "and [[baked chicken]]. For dinner I ate [[fully cooked carrots with the skin removed]]. I've been eating "
           "[[*three large meals a day]], and I'm [[*limiting my fluids so my stools stay firmer]]. I also [[write down everything I eat]].'",
   "r": "Flare diet: soft, bland, low-fiber foods such as bananas, fully cooked skinless vegetables and lean protein. In both phases, "
        "drink 8-10 glasses a day, eat small frequent meals and keep a food journal. Bran, raw vegetables and nuts, large meals and limiting fluids need follow-up."},
]
