T = "e5viral"

CASES = {
  "rota_a": {"title": "Infant with rotavirus and fluid loss", "tabs": [
     ["Nurses' notes",
      "1000: A 9-month-old is admitted with 2 days of severe watery diarrhea and vomiting. She attends daycare, where "
      "several children have had rotavirus. The mother is breastfeeding. The infant is lethargic, cries without tears, "
      "has a dry mouth and a sunken anterior fontanelle, and has had only one wet diaper since this morning. "
      "Breathing is fast at rest."],
     ["Vital signs", "T 38.3 °C (100.9 °F) · HR 168 · RR 56 · SpO2 98% on room air"],
     ["Lab results", "Stool antigen EIA: positive for rotavirus"]]},
}

Q = [
  # ---------- Case study: rotavirus dehydration (rotacare) ----------
  {"type": "highlight", "c": "rotacare", "case": "rota_a",
   "q": "Step 1 (recognize cues). Highlight the findings in the nurse's admission note that indicate dehydration.",
   "text": "The infant [[*cries without tears]] and has a [[*sunken anterior fontanelle]]. She has had "
           "[[*only one wet diaper since this morning]] and is [[*lethargic]]. The mother says the baby "
           "[[attends daycare]], has [[a temperature of 38.3 °C (100.9 °F)]] and [[has abdominal pain]] with the diarrhea.",
   "r": "Dehydration signs in an infant with rotavirus include a sunken fontanelle, fewer wet diapers, no tears, lethargy, "
        "dry mouth, tachypnea and reduced urine. Fever and abdominal pain are rotavirus findings, and daycare is the "
        "exposure setting, but none of these is a sign of dehydration."},

  {"type": "cloze", "c": "rotacare", "case": "rota_a",
   "q": "Step 2 (analyze cues). Complete the statement about this infant's findings.",
   "text": "The infant's no tears, dry mouth and sunken fontanelle point to {0}, the major danger of rotavirus. "
           "She most likely caught the virus by {1} at daycare.",
   "opts": [
     ["*dehydration",
      "splenic rupture || Splenic rupture is a danger of mononucleosis, not rotavirus.",
      "encephalitis || Encephalitis is a complication of measles, not the main danger of rotavirus.",
      "bronchiolitis || Bronchiolitis is caused by RSV; these signs reflect fluid loss."],
     ["*the fecal-oral route through hands and surfaces",
      "airborne spread that lingers for 2 hours || Lingering in the air for up to 2 hours describes measles.",
      "saliva from shared cups and utensils || Spread through saliva describes mononucleosis.",
      "mosquito bites on the playground || Rotavirus spreads fecal-oral, not by insect bites."]],
   "r": "Dehydration is the major danger with rotavirus; signs include no tears, dry mouth and a sunken fontanelle. "
        "Rotavirus spreads by the fecal-oral route through hands, surfaces, food or water and persists on surfaces."},

  {"type": "mc", "c": "rotacare", "case": "rota_a",
   "q": "Step 3 (prioritize hypotheses). Which problem is the nurse's priority for this infant?",
   "opts": [
     "*Dehydration from fluid loss with diarrhea and vomiting",
     "Spread of rotavirus to other infants on the unit || Contact precautions matter, but recognizing and treating dehydration is the priority.",
     "Respiratory distress from RSV bronchiolitis || The fast breathing here is a dehydration sign; the stool test confirms rotavirus.",
     "Pneumonia as a complication of influenza || Nothing in the chart suggests influenza; the findings fit dehydration from rotavirus."],
   "r": "Dehydration is the major danger with rotavirus, and recognizing and treating it is the priority. This infant has "
        "several signs: lethargy, no tears, dry mouth, sunken fontanelle, fewer wet diapers and tachypnea."},

  {"type": "matrix", "c": "rotacare", "case": "rota_a",
   "q": "Step 4 (generate solutions). For each intervention, indicate whether it is indicated or not indicated for this infant.",
   "cols": ["Indicated", "Not indicated"],
   "rows": [
     ["Rehydrate orally, or with IV fluids if dehydration is severe", 0, "Oral rehydration, or IV fluids for severe dehydration, is the treatment."],
     ["Continue breastfeeding", 0, "Breastfeeding or formula should continue."],
     ["Monitor stool frequency, intake and I&O", 0, "Stool frequency, intake and I&O are monitored."],
     ["Use standard and contact precautions", 0, "Rotavirus spreads on hands and surfaces, so contact precautions are used."],
     ["Start an antiviral to clear the rotavirus", 1, "There is no specific antiviral for rotavirus."],
     ["Place the infant in an airborne negative-pressure room", 1, "Airborne precautions are for measles and chickenpox, not rotavirus."]],
   "r": "Rotavirus care is oral rehydration (IV fluids if severe), continued breastfeeding or formula, and monitoring "
        "stool frequency, intake and I&O, with soap-and-water hand hygiene, surface disinfection and standard and "
        "contact precautions. There is no specific antiviral."},

  {"type": "mc", "c": "rotacare", "case": "rota_a",
   "q": "Step 5 (take action). The provider documents that the infant's dehydration is severe. Which prescription should the nurse anticipate?",
   "opts": [
     "*IV fluids to rehydrate the infant",
     "An antiviral to stop the diarrhea || Rotavirus has no specific antiviral.",
     "Holding breast milk until the stools are formed || Breastfeeding should continue during rotavirus.",
     "Transfer to an airborne negative-pressure room || Rotavirus needs contact precautions, not airborne."],
   "r": "Rotavirus treatment is oral rehydration, or IV fluids for severe dehydration; there is no specific antiviral, "
        "and breastfeeding or formula continues."},

  {"type": "matrix", "c": "rotacare", "case": "rota_a",
   "q": "Step 6 (evaluate outcomes). After rehydration, the nurse reassesses the infant. For each finding, indicate whether it shows improvement or no improvement in hydration.",
   "cols": ["Improved", "Not improved"],
   "rows": [
     ["Tears are present when she cries", 0, "No tears is a dehydration sign, so tears show improvement."],
     ["Her mouth is moist", 0, "A dry mouth is a dehydration sign, so a moist mouth shows improvement."],
     ["Wet diapers are becoming more frequent", 0, "Fewer wet diapers is a dehydration sign, so more show improvement."],
     ["The anterior fontanelle is still sunken", 1, "A sunken fontanelle remains a sign of dehydration."],
     ["She is still lethargic", 1, "Lethargy is a sign of dehydration."],
     ["Her breathing is still fast at rest", 1, "Tachypnea is listed as a dehydration sign."]],
   "r": "Dehydration signs in an infant are a sunken fontanelle, fewer wet diapers, no tears, lethargy, dry mouth, "
        "tachypnea and reduced urine. Their reversal shows the rehydration is working."},

  # ---------- Bowtie: measles ----------
  {"type": "bowtie", "c": "measles",
   "q": "An unvaccinated 4-year-old is admitted with 4 days of high fever, cough and red, watery eyes. The nurse sees "
        "small white spots inside the cheeks, and a maculopapular rash began at the hairline this morning and is spreading "
        "downward. Complete the diagram: the condition the child is most likely experiencing, 2 actions the nurse should "
        "take, and 2 parameters the nurse should monitor.",
   "cond": [
     "*Measles",
     "Chickenpox || Chickenpox causes an itchy vesicular rash, not Koplik spots and a rash that spreads down from the hairline.",
     "Shingles || Shingles is a unilateral, painful stripe of vesicles along a dermatome.",
     "Mononucleosis || Mono causes fatigue, sore throat and posterior cervical lymphadenopathy, not Koplik spots."],
   "act": [
     "*Place the child in a negative-pressure airborne room",
     "*Notify public health about the case",
     "Use droplet precautions with a surgical mask || Measles is airborne and can stay in the air for up to 2 hours.",
     "Keep the room lights bright to watch the rash || Lights are dimmed for photophobia.",
     "Keep the head of the bed flat || The head of the bed is elevated for comfort."],
   "mon": [
     "*Neurologic changes",
     "*Breathing and lung status",
     "Left upper quadrant pain || Splenic rupture is a mononucleosis danger, not a measles complication.",
     "Pain along one dermatome || Dermatomal pain relates to shingles and postherpetic neuralgia.",
     "Stool frequency for watery diarrhea || Severe watery diarrhea is a rotavirus finding."],
   "r": "A 3-5 day prodrome of high fever, cough, conjunctivitis and Koplik spots (unique to measles) followed by a "
        "maculopapular rash from the hairline downward is measles. Care uses airborne precautions and public health "
        "notification. Complications include otitis media, pneumonia, encephalitis and pregnancy complications, so the "
        "nurse watches breathing, hydration and neurologic changes."},

  # ---------- Standalone matrix: isolation ----------
  {"type": "matrix", "c": "iso",
   "q": "The charge nurse is reviewing new admissions on a pediatric unit. For each client, indicate the isolation precaution needed.",
   "cols": ["Airborne", "Droplet", "Contact"],
   "rows": [
     ["A 4-year-old with measles", 0, "Measles is airborne and can stay in the air for up to 2 hours."],
     ["A 10-year-old with influenza", 1, "Influenza uses droplet precautions."],
     ["A 1-year-old with rotavirus", 2, "Rotavirus spreads on hands and surfaces, so contact precautions are used."],
     ["A 3-month-old with RSV", 2, "RSV spreads on hands and surfaces, so contact precautions are used."]],
   "r": "Measles and chickenpox require airborne precautions, influenza is droplet, rotavirus and RSV are contact "
        "because they spread on hands and surfaces, and mononucleosis is standard."},

  # ---------- Standalone cloze: oseltamivir & influenza nursing ----------
  {"type": "cloze", "c": "flutx",
   "q": "A 70-year-old with chronic heart disease developed fever, chills and body aches yesterday and is prescribed oseltamivir. Complete the nurse's plan.",
   "text": "Oseltamivir works best when started within {0} of symptoms, especially for high-risk clients. The nurse teaches "
           "that {1} are common adverse effects, and monitors {2} as priority assessments.",
   "opts": [
     ["*24-48 hours",
      "24-72 hours of rash onset || This is the ideal window for antivirals in shingles.",
      "2 weeks || Oseltamivir is not meant to start after 2 weeks of illness.",
      "the onset of pneumonia || Oseltamivir should not wait for pneumonia to develop."],
     ["*nausea and vomiting",
      "changes in kidney function || Kidney monitoring is taught with acyclovir; oseltamivir's common effects are nausea and vomiting.",
      "photophobia and red eyes || Photophobia and conjunctivitis are measles findings.",
      "nerve pain lasting months || Lasting nerve pain describes postherpetic neuralgia after shingles."],
     ["*respiratory rate, work of breathing and oxygenation",
      "lesion distribution along a dermatome || This is a shingles assessment.",
      "stool frequency and fontanelle || These are rotavirus dehydration checks in infants.",
      "left upper quadrant tenderness || This is checked for splenic rupture in mononucleosis."]],
   "r": "Oseltamivir should ideally be started within 24-48 hours of symptoms, especially for high-risk clients such as "
        "those with chronic heart disease; nausea and vomiting are common adverse effects. Priority influenza assessments "
        "are respiratory rate and work of breathing, oxygenation, lung sounds, temperature and I&O."},

  # ---------- Standalone order: shingles course ----------
  {"type": "order", "c": "shingles",
   "q": "A 72-year-old asks how shingles develops. Place the events in the order in which they occur.",
   "items": [
     "Primary varicella-zoster virus infection causes chickenpox",
     "The virus stays latent in the sensory dorsal root ganglia",
     "The latent virus reactivates, often with older age or weakened immunity",
     "Burning, tingling or pain begins in one area of skin",
     "A unilateral, painful stripe of vesicles appears along a dermatome",
     "Nerve pain continues after the rash heals (postherpetic neuralgia)"],
   "r": "Chickenpox is the primary VZV infection; the virus stays latent in the sensory dorsal root ganglia and "
        "reactivates as shingles, more often in older adults and clients with weakened immunity. Burning, tingling or pain "
        "can come 1-5 days before the unilateral dermatomal rash, and postherpetic neuralgia can continue after the rash heals."},

  # ---------- Standalone highlight: chickenpox home care ----------
  {"type": "highlight", "c": "chicken",
   "q": "The nurse reviews home care with the parent of a 6-year-old with chickenpox. Highlight the parent's statements that need correction.",
   "text": "\"I'll [[*give him aspirin when his fever goes up]] and [[keep his fingernails trimmed short]]. For the itching "
           "I'll [[use calamine lotion]] and [[give him cool baths]]. I'll make sure he [[gets plenty of rest]], and "
           "[[*he can go back to school once his fever breaks]].\"",
   "r": "Aspirin is avoided in chickenpox because of Reye syndrome; acetaminophen can be used for fever. The child returns "
        "to school only when all lesions have crusted. Calamine, cool baths, trimmed nails and rest are correct comfort care."},
]
