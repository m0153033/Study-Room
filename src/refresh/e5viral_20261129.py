T = "e5viral"; SET = "20261129"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

# basics
q("basics", "A school nurse plans a program to slow viral spread among first graders. Which childhood risk factor can the program most directly change?",
  ["Immature immune systems || Immune maturity can't be changed by teaching",
   "*Inadequate handwashing",
   "Thicker skin that traps viruses || Thicker skin is not a listed risk factor",
   "The RNA (ribonucleic acid) or DNA (deoxyribonucleic acid) inside viruses || Viral makeup is not a child risk factor"],
  "Children are more vulnerable to viral infections because of immature immune systems, close contact at school or daycare, inadequate handwashing and limited access to preventive care.")

# rota
q("rota", "The parent of a 2-year-old with suspected rotavirus describes the symptoms. Which reported finding would the nurse NOT attribute to rotavirus?",
  ["Severe, watery diarrhea || This is a typical rotavirus finding",
   "Vomiting and fever || These are typical rotavirus findings",
   "Abdominal pain || This is a typical rotavirus finding",
   "*White spots inside the cheeks"],
  "Rotavirus causes severe watery diarrhea, vomiting, fever and abdominal pain. White spots in the mouth (Koplik spots) are unique to measles.")

# rotacare (HI)
q("rotacare", "A 13-month-old with rotavirus has mild dehydration and is willing to drink. Which treatment does the nurse expect first?",
  ["IV (intravenous) fluids right away || IV fluids are for severe dehydration",
   "*Oral rehydration",
   "An antiviral to clear the virus || There is no specific antiviral for rotavirus",
   "Holding formula until stools firm up || Breastfeeding or formula should continue"],
  "Rotavirus treatment is oral rehydration, or IV fluids for severe dehydration; there is no specific antiviral. Continue breastfeeding or formula.")

q("rotacare", "An 8-month-old with rotavirus has been receiving oral rehydration. Which findings suggest the infant's hydration is improving? " + SATA,
  ["*Tears are present when crying",
   "*Wet diapers are becoming more frequent",
   "*The mouth is moist",
   "The fontanelle looks sunken || A sunken fontanelle is a dehydration sign",
   "The infant is lethargic || Lethargy is a dehydration sign"],
  "Dehydration signs in an infant include a sunken fontanelle, fewer wet diapers, no tears, lethargy, dry mouth, tachypnea and reduced urine. Recognizing and treating dehydration is the priority.")

# chicken (HI)
q("chicken", "A nonimmune pregnant aunt wants to visit her nephew, who has chickenpox. Which chickenpox complication is the nurse's main concern for her?",
  ["Splenic rupture || That is a complication of mononucleosis",
   "*Risks to the fetus",
   "Postherpetic neuralgia || That follows shingles, not chickenpox",
   "Reye syndrome from the rash || Reye syndrome is linked to giving aspirin"],
  "Chickenpox complications include pneumonia, neurologic problems and fetal risks. It spreads by air and by contact with lesions.")

q("chicken", "A 5-year-old is hospitalized with chickenpox and a fever. Which parts of the plan of care are appropriate? " + SATA,
  ["*Airborne precautions",
   "*Gown and gloves for contact precautions",
   "*Acetaminophen for fever as prescribed",
   "Aspirin for fever || Avoid aspirin because of Reye syndrome",
   "Assigning a nurse who never had chickenpox || Immune staff should care for the child"],
  "A hospitalized child with chickenpox needs airborne plus contact precautions with immune staff. Avoid aspirin because of Reye syndrome; acetaminophen can be used for fever.")

# shingles (HI)
q("shingles", "A 69-year-old has a band of painful vesicles on the left side of the back. Which history finding best supports herpes zoster?",
  ["The rash began at the hairline and moved down || That pattern fits measles",
   "*Burning and tingling in that spot 3 days before the rash",
   "Itchy spots appeared all over the body at once || That pattern fits chickenpox",
   "The rash began after starting amoxicillin || That is a clue for mononucleosis"],
  "Shingles classically causes a unilateral, painful stripe of vesicles along a dermatome. Burning, tingling or pain can come 1-5 days before the rash.")

q("shingles", "A nurse is preparing a teaching sheet on shingles for older adults. Which statements should be included? " + SATA,
  ["*It is reactivation of latent varicella-zoster virus",
   "*Older adults and people with weakened immunity are at higher risk",
   "*Shingles near the eye can threaten sight",
   "The rash usually covers both sides of the body || The rash is unilateral along a dermatome",
   "It is caused by a different virus than chickenpox || Both are caused by VZV (varicella-zoster virus)"],
  "Shingles is reactivation of latent VZV from the sensory dorsal root ganglia. Older adults and clients with weakened immunity are at higher risk. Ophthalmic shingles can threaten sight and needs urgent referral.")

# zostertx
q("zostertx", "A 71-year-old taking acyclovir for shingles asks why the nurse keeps encouraging fluids. Which response is accurate?",
  ["'Fluids help the blisters crust faster.' || Hydration is encouraged to protect the kidneys",
   "*'Staying hydrated helps protect your kidneys on this drug.'",
   "'Fluids replace the need to finish the course.' || The full course must still be finished",
   "'Fluids stop you from spreading the virus.' || Avoiding contacts until lesions crust limits spread"],
  "With acyclovir, monitor kidney function, encourage hydration and teach to finish the full course. Hydration protects the kidneys during acyclovir therapy.")

# vzvvax
q("vzvvax", "A clinic nurse reviews four charts. Which client should be offered the shingles vaccine?",
  ["A healthy 42-year-old || Healthy adults are advised at 50 and older",
   "*A healthy 61-year-old",
   "A healthy 27-year-old || Under 50, only those with immunocompromise qualify",
   "A healthy 10-year-old || Children get the varicella vaccine, not the shingles vaccine"],
  "The shingles vaccine is recommended for adults 50 and older, or 19 and older with immunocompromise. It is not given annually.")

# ebv
q("ebv", "A 17-year-old has had profound fatigue and a sore throat for a week. Which assessment finding most supports mononucleosis?",
  ["Koplik spots inside the cheeks || These are unique to measles",
   "A painful stripe of vesicles on one side || That pattern fits shingles",
   "*Swollen posterior cervical lymph nodes",
   "Severe watery diarrhea and vomiting || These fit rotavirus"],
  "Classic mono findings: profound fatigue, sore throat and fever, posterior cervical lymphadenopathy, and possible enlarged spleen and liver.")

# spleen (HI)
q("spleen", "A 20-year-old with mononucleosis calls the nurse line with sudden severe left upper abdominal pain and lightheadedness. Which instruction is best?",
  ["'Rest and call back if it lasts until tomorrow.' || These signs suggest splenic rupture, an emergency",
   "'Try a saltwater gargle and fluids.' || Gargles are for sore throat, not this emergency",
   "*'Get emergency care right away.'",
   "'Take an extra dose of acetaminophen.' || This needs emergency evaluation, not analgesia"],
  "Sudden severe LUQ (left upper quadrant) pain with dizziness suggests splenic rupture, an emergency; tachycardia, pallor, hypotension and left shoulder pain (Kehr sign) may also occur.")

q("spleen", "A 16-year-old with mononucleosis plays several sports. Which activities should the nurse advise the teen to avoid for now? " + SATA,
  ["*Tackle football",
   "*Wrestling",
   "*Sharing a water bottle with teammates",
   "*Drinking alcohol at parties",
   "Drinking plenty of fluids || Hydration is encouraged in mono"],
  "Avoid contact sports for 4-6 weeks because the enlarged spleen can rupture; avoid sharing drinks and utensils while symptomatic; avoid alcohol because the liver can be involved; rest and hydrate.")

# flu
q("flu", "A parent asks the nurse about the rapid flu test done on her 6-year-old. Which response is accurate?",
  ["'It takes about 2 days, and it is never wrong.' || Rapid tests return in 10-15 minutes and can miss flu",
   "*'Results take 10-15 minutes, but a negative may not rule out flu.'",
   "'It is more sensitive than a PCR (polymerase chain reaction) test.' || Rapid tests have lower sensitivity",
   "'A negative result means it is definitely not flu.' || Sensitivity is lower, especially in children"],
  "Rapid flu tests return in 10-15 minutes but have lower sensitivity, especially in children; a negative result doesn't always rule out flu.")

# flutx (HI)
q("flutx", "A healthy 35-year-old asks for oseltamivir on day 5 of flu symptoms. What does the nurse understand about its timing?",
  ["It works only after pneumonia develops || It is not reserved for pneumonia",
   "It is meant to be started after 2 weeks of illness || It is best started early",
   "*It works best started within 24-48 hours of symptoms",
   "It is given before flu season in place of a vaccine || It is a treatment, not a vaccine"],
  "Oseltamivir should ideally be started within 24-48 hours of symptoms, especially for high-risk clients. Common adverse effects are nausea and vomiting.")

q("flutx", "A nurse teaches a family about the annual flu vaccine. Which statements are accurate? " + SATA,
  ["*It can be given starting at 6 months of age",
   "*It is usually offered beginning in September or October",
   "*It lowers the risk of severe illness and hospitalization",
   "One dose protects for life || It is given every year",
   "It is only for adults over 65 || It is given from 6 months of age"],
  "The annual flu vaccine can be given from 6 months of age, is usually offered beginning September/October, and reduces severe illness and hospitalization. Older adults may get high-dose or adjuvanted vaccine.")

# measles (HI)
q("measles", "A nurse explains the usual course of measles to the parent of an unvaccinated child. Which description is in the correct order?",
  ["Rash first, then fever and cough a week later || The prodrome comes before the rash",
   "*Fever, cough, red eyes and Koplik spots, then a rash from the face downward",
   "Watery diarrhea, then a rash on the feet moving upward || Diarrhea fits rotavirus; the rash moves downward",
   "A one-sided stripe of vesicles, then fever || That pattern fits shingles"],
  "The measles prodrome is 3-5 days of high fever, cough, conjunctivitis and Koplik spots, followed by a maculopapular rash that starts at the hairline/face and spreads downward.")

q("measles", "An unvaccinated child was exposed to measles at a birthday party. Which statements by the nurse are accurate? " + SATA,
  ["*'Measles is airborne and can stay in the air up to 2 hours.'",
   "*'Symptoms usually start 7 to 14 days after exposure.'",
   "*'Koplik spots in the mouth are unique to measles.'",
   "'It spreads only by touching an infected child.' || Measles is airborne",
   "'The rash usually starts on the feet.' || It starts at the hairline/face and spreads down"],
  "Measles is airborne and can stay in the air for up to 2 hours; incubation is 7-14 days. Koplik spots are unique to measles.")

# measlescare
q("measlescare", "The nurse reviews admission orders for a 3-year-old with measles. Which order should the nurse question?",
  ["Dim the room lights || Dimming lights helps photophobia",
   "Cool-mist humidifier at the bedside || A cool-mist humidifier is a comfort measure",
   "Elevate the head of the bed || Elevating the head of the bed is a comfort measure",
   "*Droplet precautions with a surgical mask"],
  "Measles requires airborne precautions and public health notification. Comfort care includes dimming lights for photophobia, a cool-mist humidifier, elevating the head of the bed, and fever management and hydration.")

# rsv (HI)
q("rsv", "The nurse in an urgent care clinic has four clients with suspected RSV (respiratory syncytial virus). Which client should the nurse see first?",
  ["A healthy 30-year-old with a sore throat || Mild symptoms in a healthy adult are lower priority",
   "*A 3-month-old with retractions and nasal flaring",
   "A 2-year-old with a mild cough who is feeding well || Feeding well with mild cough is not distress",
   "A healthy 40-year-old with a runny nose || Mild symptoms are lower priority"],
  "Priority signs of respiratory distress in infants with RSV are apnea, retractions, nasal flaring, tachypnea and wheezing. RSV can cause bronchiolitis or pneumonia.")

q("rsv", "A nurse is reviewing RSV (respiratory syncytial virus) with a parent group. Which statements are accurate? " + SATA,
  ["*RSV is most common from fall to early spring",
   "*Symptoms appear 2 to 8 days after exposure",
   "*RSV can cause bronchiolitis in infants",
   "Oseltamivir is the treatment for RSV || Oseltamivir treats influenza; RSV care is supportive",
   "RSV is spread only through airborne particles || RSV spreads on hands and surfaces (contact)"],
  "RSV is most common fall to early spring; symptoms appear 2-8 days after exposure and people are contagious about 3-8 days. It can cause bronchiolitis or pneumonia; care is supportive. RSV uses contact precautions.")

# rsvprev
q("rsvprev", "A nurse reviews four clients' records. Which client is a candidate for the adult RSV (respiratory syncytial virus) vaccine?",
  ["A healthy 55-year-old with no risk factors || Ages 50-74 qualify only with increased risk",
   "*A 77-year-old who has never had the vaccine",
   "A healthy 30-year-old office worker || The vaccine is for older or higher-risk adults",
   "A 70-year-old who got the vaccine last year || It is one dose, not annual"],
  "The adult RSV vaccine is for adults 75 and older, or 50-74 with increased risk, as one dose that is not annual.")

# iso (HI)
q("iso", "A nurse receives four new admissions. Which client requires a negative-pressure airborne room?",
  ["A 9-year-old with influenza || Influenza uses droplet precautions",
   "A 4-month-old with RSV (respiratory syncytial virus) || RSV uses contact precautions",
   "*A 6-year-old with chickenpox",
   "An 18-year-old with mononucleosis || Mono uses standard precautions"],
  "Measles and chickenpox require airborne precautions (hospitalized varicella also contact). Influenza is droplet, rotavirus and RSV are contact, and mononucleosis is standard.")

q("iso", "A new nurse describes isolation precautions for viral illnesses. Which statements are correct? " + SATA,
  ["*'Influenza needs droplet precautions.'",
   "*'Mononucleosis needs only standard precautions.'",
   "*'Measles needs airborne precautions.'",
   "'Rotavirus needs droplet precautions.' || Rotavirus uses contact precautions",
   "'RSV (respiratory syncytial virus) needs airborne precautions.' || RSV uses contact precautions"],
  "Measles and chickenpox are airborne, influenza is droplet, rotavirus and RSV are contact (they spread on hands and surfaces), and mononucleosis, spread by saliva, is standard.")
