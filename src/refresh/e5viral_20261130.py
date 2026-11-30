T = "e5viral"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

# basics
q("basics", "A parent asks why her 4-year-old's viral cold was not treated with an antibiotic. Which response by the nurse is accurate?",
  ["'Antibiotics are saved for children over age 5.' || Age is not the reason; most antibiotics don't kill viruses",
   "*'Most antibiotics do not kill viruses.'",
   "'Viruses live outside cells, so drugs can't reach them.' || Viruses need host cells to replicate",
   "'Viral infections always clear within a day.' || Viral illness can range from no symptoms to severe"],
  "Viruses need host cells to replicate, contain RNA (ribonucleic acid) or DNA (deoxyribonucleic acid), can cause no symptoms or severe illness, and are not killed by most antibiotics.")

# rota
q("rota", "A daycare reports several toddlers with severe watery diarrhea, vomiting and fever. The director asks how long after exposure symptoms usually begin. Which response is accurate?",
  ["*'Usually within 1 to 3 days.'",
   "'Usually 7 to 14 days later.' || That is the incubation period for measles",
   "'Usually 4 to 6 weeks later.' || That is the incubation period for mononucleosis",
   "'Usually 2 to 8 days later.' || That timing is for RSV (respiratory syncytial virus)"],
  "Rotavirus mostly affects children under 5, causes severe watery diarrhea, vomiting, fever and abdominal pain, and has an incubation of 1-3 days. It is highly contagious and persists on surfaces.")

# rotacare (HI)
q("rotacare", "A breastfed 7-month-old has rotavirus. The mother asks whether she should stop nursing until the diarrhea ends. Which response by the nurse is best?",
  ["'Yes, switch to clear juice until the diarrhea stops.' || Breastfeeding should continue",
   "*'Keep breastfeeding, and we'll track diapers and intake.'",
   "'Stop nursing and give only water for a day.' || Breastfeeding should continue",
   "'Nursing is fine once an antiviral is started.' || There is no specific antiviral for rotavirus"],
  "Rotavirus care: oral rehydration (IV (intravenous) fluids if severe), continue breastfeeding or formula, and monitor stool frequency, intake and I&O (intake and output). There is no specific antiviral.")

q("rotacare", "The nurse is assessing a 9-month-old with rotavirus. Which findings suggest dehydration? " + SATA,
  ["*Crying without tears",
   "*Only one wet diaper since morning",
   "*Fast breathing and unusual sleepiness",
   "A bulging, firm fontanelle || Dehydration causes a sunken fontanelle",
   "Moist mouth and lips || Dehydration causes a dry mouth"],
  "Dehydration is the major danger with rotavirus. Signs in an infant include a sunken fontanelle, fewer wet diapers, no tears, lethargy, dry mouth, tachypnea and reduced urine.")

# chicken (HI)
q("chicken", "A 4-year-old with chickenpox has a fever of 102 F. The parent asks what to give. Which response by the nurse is best?",
  ["'Give a baby aspirin to lower the fever.' || Aspirin is avoided because of Reye syndrome",
   "*'Acetaminophen can be used for the fever.'",
   "'No fever medicine is allowed with chickenpox.' || Acetaminophen can be used",
   "'Give an antibiotic to stop the fever.' || Chickenpox is viral"],
  "For chickenpox, avoid aspirin because of Reye syndrome; acetaminophen can be used for fever. Comfort care also includes calamine, cool baths, trimmed nails and rest.")

q("chicken", "A nursing student describes the varicella-zoster virus (VZV). Which statements by the student are correct? " + SATA,
  ["*'Chickenpox is the first infection with VZV.'",
   "*'The virus stays latent in the dorsal root ganglia.'",
   "*'Chickenpox spreads by air and contact with lesions.'",
   "'The virus is cleared from the body after the rash.' || VZV stays latent and can reactivate as shingles",
   "'Chickenpox spreads only by the fecal-oral route.' || It spreads by air and contact with lesions"],
  "Chickenpox is the primary VZV infection, spread by air and contact with lesions. VZV stays latent in the sensory dorsal root ganglia, and shingles is reactivation of that latent virus.")

# shingles (HI)
q("shingles", "A 66-year-old reports 3 days of burning and tingling along the right side of the chest, with no rash yet. What should the nurse recognize?",
  ["Shingles is ruled out because there is no rash || Pain can come 1-5 days before the rash",
   "*These may be early symptoms before a shingles rash",
   "This is postherpetic neuralgia || That pain continues after the rash heals",
   "This pattern is typical of measles || Measles begins with fever, cough and conjunctivitis"],
  "Burning, tingling or pain can come 1-5 days before the shingles rash, which is a unilateral, painful stripe of vesicles along a dermatome.")

q("shingles", "A nurse is admitting a 74-year-old with herpes zoster. Which assessments should the nurse include? " + SATA,
  ["*Pain level and quality",
   "*Where the lesions are distributed",
   "*Neurologic symptoms",
   "Stool for occult blood || This is not part of shingles assessment",
   "Koplik spots inside the mouth || Koplik spots are unique to measles"],
  "For shingles, the nurse assesses pain, lesion distribution and neurologic symptoms. Ophthalmic shingles can threaten sight and needs urgent referral.")

# zostertx
q("zostertx", "A client's shingles rash appeared this morning. The client wants to wait a week before seeing whether an antiviral is needed. Which response by the nurse is best?",
  ["'Antivirals work best if started after the lesions crust.' || Therapy should begin early",
   "*'Antivirals work best when started within 24 to 72 hours of the rash.'",
   "'Antivirals are only used for chickenpox in children.' || Acyclovir is used for shingles",
   "'Waiting is fine since antivirals are given at any time.' || Timing matters for antiviral therapy"],
  "Antiviral therapy for shingles ideally begins within 24-72 hours of rash onset. With acyclovir, monitor kidney function, encourage hydration and teach to finish the course.")

# vzvvax
q("vzvvax", "A 31-year-old receiving chemotherapy asks if she is too young for the shingles vaccine. Which response by the nurse is accurate?",
  ["'It is only given to adults 50 and older.' || Adults 19 and older with immunocompromise qualify",
   "*'Adults 19 and older with a weakened immune system can receive it.'",
   "'You'll need it every year during treatment.' || The shingles vaccine is not annual",
   "'It is a childhood vaccine given with MMR (measles, mumps, rubella).' || That describes the varicella vaccine"],
  "The shingles vaccine is for adults 50 and older, or 19 and older with immunocompromise, and it is not annual.")

# ebv
q("ebv", "A 20-year-old with sore throat and fever was given amoxicillin and developed a rash. The Monospot test was negative. Which statement by the nurse is accurate?",
  ["'The negative test rules out mononucleosis.' || A Monospot can be falsely negative",
   "'The rash proves a true penicillin allergy.' || The rash isn't necessarily a true allergy",
   "*'EBV (Epstein-Barr virus) serology can confirm mononucleosis.'",
   "'Mononucleosis only occurs in young children.' || It is common in adolescents and young adults"],
  "A rash after amoxicillin is a classic EBV clue and isn't necessarily a true allergy; a Monospot can be falsely negative, so EBV serology confirms.")

# spleen (HI)
q("spleen", "A college student with mononucleosis reports sudden left shoulder pain after being bumped during intramural basketball. What does the nurse suspect?",
  ["A muscle strain from the game || Left shoulder pain after trauma in mono suggests Kehr sign",
   "*Splenic rupture with referred pain (Kehr sign)",
   "Expected fatigue from mononucleosis || This is not expected fatigue",
   "Postherpetic neuralgia || That is nerve pain after shingles"],
  "Splenic rupture causes sudden severe LUQ (left upper quadrant) pain radiating to the left shoulder (Kehr sign), with dizziness, tachycardia, pallor and hypotension. Contact sports are avoided for 4-6 weeks.")

q("spleen", "A 17-year-old with mononucleosis is being discharged. Which instructions should the nurse include? " + SATA,
  ["*Do not share cups or forks while symptomatic",
   "*Avoid alcohol",
   "*Get rest and stay hydrated",
   "Return to football practice in 1 week || Avoid contact sports for 4-6 weeks",
   "Lift weights to rebuild strength now || Strenuous contact activity risks splenic rupture"],
  "Mono teaching: avoid sharing drinks and utensils while symptomatic, avoid alcohol because the liver can be involved, avoid contact sports for 4-6 weeks because the enlarged spleen can rupture, and rest and hydrate.")

# flu
q("flu", "The nurse is screening clients during flu season. Which client is at HIGH risk for complications of influenza?",
  ["A healthy 30-year-old office worker || Healthy young adults are not listed as high risk",
   "*A 36-year-old with chronic heart disease",
   "A 25-year-old who runs marathons || Fitness is not a listed risk factor",
   "A 40-year-old with seasonal allergies || Allergies are not a listed risk factor"],
  "Clients at high risk for influenza include older adults, pregnancy, immunocompromise, and chronic heart or lung disease.")

# flutx (HI)
q("flutx", "A client started on oseltamivir yesterday reports nausea. Which response by the nurse is best?",
  ["'Stop the medication, since this is an allergy.' || Nausea is a common adverse effect, not an allergy",
   "*'Nausea is a common side effect of this drug.'",
   "'This means the flu has turned into pneumonia.' || Nausea is an expected adverse effect",
   "'The drug works as your flu vaccine, so finish it.' || Oseltamivir is not a vaccine"],
  "Oseltamivir ideally starts within 24-48 hours of symptoms, especially for high-risk clients; nausea and vomiting are common adverse effects. It is not a vaccine.")

q("flutx", "The nurse is caring for a 72-year-old admitted with influenza. Which assessments are priorities? " + SATA,
  ["*Respiratory rate and work of breathing",
   "*Oxygen saturation",
   "*Lung sounds",
   "*Intake and output",
   "Stoma color and moisture || This is an ostomy assessment, not a flu priority"],
  "Priority influenza assessments are respiratory rate and work of breathing, oxygenation, lung sounds, temperature and I&O (intake and output).")

# measles (HI)
q("measles", "A parent describes her child's illness: 4 days of high fever, cough and red eyes, and today a rash began on the face. Which finding inside the mouth would most support measles?",
  ["*Koplik spots",
   "Swollen, bleeding gums || This is not a listed measles finding",
   "A strawberry-colored tongue || This is not a listed measles finding",
   "Painful clustered vesicles || Vesicles fit chickenpox or shingles"],
  "The measles prodrome is 3-5 days of high fever, cough, conjunctivitis and Koplik spots, followed by a maculopapular rash that starts at the hairline/face and spreads downward. Koplik spots are unique to measles.")

q("measles", "A child with measles was in a clinic exam room that is now empty. Why should the room not be used right away?",
  ["*Measles can stay in the air for up to 2 hours",
   "Measles spreads mainly through shared saliva || Mono spreads through saliva",
   "Measles spreads only through stool on surfaces || Rotavirus spreads by the fecal-oral route",
   "Measles needs droplet precautions for 24 hours || Measles is airborne"],
  "Measles is very contagious because it is airborne and can stay in the air for up to 2 hours. Incubation is 7-14 days.")

# measlescare
q("measlescare", "A 4-year-old with measles squints and covers his eyes when the overhead light is on. Which action by the nurse is best?",
  ["*Dim the lights in the room",
   "Apply calamine lotion to the eyelids || Calamine is chickenpox comfort care",
   "Place the child in a droplet room || Measles requires airborne precautions",
   "Keep the head of the bed flat || Elevating the head of the bed is used"],
  "Measles comfort care includes dimming lights for photophobia, a cool-mist humidifier, elevating the head of the bed, and fever management and hydration; airborne precautions are used and public health is notified.")

# rsv (HI)
q("rsv", "The nurse is teaching the parents of a 2-month-old with RSV (respiratory syncytial virus) before discharge. Which signs should prompt them to seek urgent care? " + SATA,
  ["*Pauses in breathing",
   "*Skin pulling in between the ribs",
   "*Nostrils flaring with each breath",
   "A mild runny nose || This alone is not a sign of distress",
   "Sleeping after a full feeding || This is expected"],
  "Priority signs of respiratory distress in infants with RSV are apnea, retractions, nasal flaring, tachypnea and wheezing. Parents are taught when to seek urgent care.")

q("rsv", "A 5-month-old with RSV (respiratory syncytial virus) bronchiolitis is taking only half of usual feedings. Why does the nurse closely monitor this infant's feeding?",
  ["Poor feeding means the infant needs an antibiotic || RSV is viral and care is supportive",
   "*Poor feeding can lead to dehydration",
   "Poor feeding is the first sign of measles || This is not a measles sign",
   "Poor feeding means the infant is no longer contagious || Contagiousness lasts about 3-8 days"],
  "RSV can cause bronchiolitis or pneumonia, and poor feeding can cause dehydration. Nursing care monitors oxygenation, respiratory effort, hydration and feeding.")

# rsvprev
q("rsvprev", "A mother did not receive the RSV (respiratory syncytial virus) vaccine during pregnancy. Her newborn is entering the first RSV season. What does the nurse anticipate?",
  ["The infant gets no protection this season || Infant antibody is an option",
   "*A long-acting antibody such as nirsevimab for the infant",
   "The adult RSV vaccine given to the infant || The adult vaccine is for older adults",
   "Both the maternal vaccine and antibody for the infant || Most infants need one, not both"],
  "Infants entering their first RSV season can receive a long-acting monoclonal antibody such as nirsevimab or clesrovimab when the mother did not receive the RSV vaccine in pregnancy. Most infants need one or the other, not both.")

# iso (HI)
q("iso", "A 15-year-old is admitted with mononucleosis. Which precaution does the nurse use?",
  ["Airborne precautions || Airborne is for measles and chickenpox",
   "Droplet precautions || Droplet is for influenza",
   "*Standard precautions",
   "Contact precautions || Contact is for RSV (respiratory syncytial virus) and rotavirus"],
  "Mononucleosis spreads mainly through saliva and uses standard precautions. Measles and chickenpox are airborne, influenza is droplet, and rotavirus and RSV are contact.")

q("iso", "The charge nurse has one negative-pressure room and several new admissions. Which clients require airborne precautions? " + SATA,
  ["*A 3-year-old with measles",
   "*A 6-year-old with chickenpox",
   "A 70-year-old with influenza || Influenza is droplet",
   "A 1-year-old with rotavirus || Rotavirus is contact",
   "An 18-year-old with mononucleosis || Mono is standard"],
  "Measles and chickenpox require airborne precautions (hospitalized varicella also contact). Influenza is droplet, rotavirus and RSV (respiratory syncytial virus) are contact, and mononucleosis is standard.")
