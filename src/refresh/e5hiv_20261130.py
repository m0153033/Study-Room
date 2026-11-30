T = "e5hiv"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

# what
q("what", "A nurse at a prenatal clinic reviews HIV risk. Which person's risk comes from perinatal exposure?",
  ["*An infant born to a mother with HIV",
   "An adult who shares injection equipment || That is a blood exposure risk",
   "An adult with several sexual partners || That is a sexual risk",
   "A sibling who shares cups with the infant || Saliva and routine contact don't spread HIV"],
  "HIV risk includes sharing injection equipment, condomless sex, multiple sexual partners and perinatal exposure.")

# trans
q("trans", "A home health aide asks whether she needs a gown and mask to empty the urinal of a client with HIV. Which response by the nurse is accurate?",
  ["*'Use standard precautions; urine doesn't spread HIV.'",
   "'Yes, wear a gown and mask for every visit.' || HIV status alone doesn't require isolation",
   "'Avoid the task; urine is a main way HIV spreads.' || HIV isn't spread by urine",
   "'Use airborne precautions and keep the door shut.' || HIV is not airborne"],
  "HIV isn't spread by routine contact, saliva, sweat, urine or feces. Standard precautions apply to every patient; HIV status alone doesn't require isolation.")

# vl (HI)
q("vl", "A 33-year-old client with HIV asks what 'undetectable' means on his lab report. Which response by the nurse is accurate?",
  ["*'The viral load is below the lab's threshold, often 40 to 75 copies.'",
   "'The viral load is under 200 copies, which is the same thing.' || Under 200 is suppression; suppressed isn't always undetectable",
   "'The virus is gone from your body, so treatment can stop.' || HIV persists for life; ART continues",
   "'Your CD4 count has returned to the normal range.' || Undetectable refers to viral load, not CD4"],
  "Undetectable means below the lab's threshold (often 40-75 copies/mL). Suppression is under 200 copies/mL; suppressed doesn't always mean undetectable.")
q("vl", "A client has taken ART for 3 months, and the viral load is now 350 copies/mL. How should the nurse interpret this result?",
  ["*Not yet suppressed, since suppression is under 200",
   "Suppressed, since the result is under 1,000 || Suppression is under 200 copies/mL",
   "Undetectable, since the result is very low || Undetectable is below the lab's threshold",
   "In the AIDS range, since the virus is detectable || AIDS is CD4 below 200 or a defining condition"],
  "Viral load measures HIV RNA copies per mL of blood. Suppression is under 200 copies/mL; undetectable is below the lab's threshold (often 40-75 copies/mL).")

# stages (HI)
q("stages", "A 55-year-old client with HIV has a CD4 count of 190 cells/mm³ and says, 'I can't have AIDS, because I feel fine.' Which response by the nurse is accurate?",
  ["*'A CD4 below 200 meets AIDS criteria, even without symptoms.'",
   "'You're right; AIDS requires symptoms to be present.' || AIDS = CD4 below 200 OR a defining condition",
   "'You're in the acute stage, since symptoms haven't started.' || Acute HIV follows a recent exposure",
   "'AIDS needs both a low CD4 and a cancer diagnosis.' || Either one alone is enough"],
  "AIDS (stage 3) = CD4 below 200 OR an AIDS-defining condition, such as Kaposi sarcoma, lymphoma or wasting.")
q("stages", "A 37-year-old client with chronic HIV has never taken treatment and asks how long this stage may last. Which response by the nurse is accurate?",
  ["*'Without treatment, about 10 to 15 years.'",
   "'Usually about 1 week before AIDS begins.' || Chronic HIV lasts about 10-15 years untreated",
   "'About 6 months, then it clears on its own.' || HIV persists for life",
   "'It never progresses, even without treatment.' || Untreated chronic HIV progresses"],
  "Chronic HIV (stage 2) is often asymptomatic, lasts about 10-15 years without treatment, and is still transmissible if the viral load is detectable.")

# cancer
q("cancer", "A nurse is teaching a client with HIV about AIDS-defining cancers. Which cancer should the nurse NOT include?",
  ["*Basal cell carcinoma",
   "Kaposi sarcoma || An AIDS-defining cancer",
   "Non-Hodgkin lymphoma || An AIDS-defining cancer",
   "Invasive cervical cancer || An AIDS-defining cancer"],
  "AIDS-defining cancers: Kaposi sarcoma, non-Hodgkin lymphoma, primary CNS lymphoma and invasive cervical cancer.")

# oi (HI)
q("oi", "A nurse is assessing a client with AIDS and a very low CD4 count. Which question best screens for CMV retinitis?",
  ["*'Have you noticed blurred vision or floaters?'",
   "'Do you have white patches in your mouth?' || That screens for candidiasis",
   "'Do you have a dry cough or trouble breathing?' || That screens for PJP",
   "'Have you noticed red-purple spots on your skin?' || That screens for Kaposi sarcoma"],
  "CMV retinitis causes blurred vision, floaters and vision loss; CMV can also cause colitis or esophagitis.")
q("oi", "A client with HIV has a CD4 count of 70 cells/mm³. Which new findings should the nurse report promptly? " + SATA,
  ["*New confusion",
   "*Dry cough with dyspnea",
   "*New floaters in one eye",
   "*Unplanned weight loss",
   "Feeling well on ART this week || Not a finding that needs reporting"],
  "Clients with HIV report fever above 100.4°F, new cough or dyspnea, confusion and weight loss. Dry cough and dyspnea suggest PJP; floaters suggest CMV retinitis; confusion suggests toxoplasmosis or CNS lymphoma, and neurologic changes are reported promptly.")

# test
q("test", "A client's 4th-generation antigen/antibody test is reactive. The client asks why another test was drawn. Which response by the nurse is accurate?",
  ["*'A differentiation assay is the next step after a reactive result.'",
   "'A reactive result is final, so this test checks your CD4.' || A reactive screen is followed by a differentiation assay",
   "'A Western blot is always the next step after this result.' || The sequence uses an HIV-1/2 differentiation assay",
   "'A home self-test is used next to confirm the result.' || Home tests need lab confirmation"],
  "Sequence: 4th-generation antigen/antibody test, then HIV-1/2 differentiation assay if reactive, then NAT if unclear.")

# monitor
q("monitor", "A client who has taken every ART dose has a rising viral load and a falling CD4 count at two visits. Which action by the nurse is best?",
  ["*Notify the provider to evaluate for possible resistance",
   "Reassure the client that the trend shows improvement || Rising viral load and falling CD4 are not improvement",
   "Advise the client to stop ART until the next visit || Don't stop ART without guidance",
   "Wait a year before rechecking the viral load || The trend needs prompt evaluation"],
  "A rising viral load with a falling CD4 on ART suggests possible resistance; notify the provider for evaluation.")

# art (HI)
q("art", "A client on ART has a cold and plans to buy an over-the-counter cold medicine. Which response by the nurse is best?",
  ["*'Check with your provider first, since OTC medicines can interact.'",
   "'OTC medicines are always safe to take with ART.' || OTC medicines can interact with ART",
   "'Skip your ART doses while you take the cold medicine.' || Don't stop ART without guidance",
   "'Take the cold medicine instead of tonight's ART dose.' || ART continues daily"],
  "ART interactions include St. John's wort, grapefruit with some regimens, and OTC medicines and supplements; don't stop ART without guidance.")
q("art", "A nurse teaches a client starting ART about red flags. Which client statements show understanding? " + SATA,
  ["*'I'll call right away if my eyes turn yellow.'",
   "*'I'll report it if I start feeling depressed.'",
   "*'A rash that blisters means I call right away.'",
   "'I'll stop my pills if I feel mildly nauseated.' || Mild nausea may be manageable; don't stop ART",
   "'Grapefruit is fine with every ART regimen.' || Grapefruit interacts with some regimens"],
  "Report jaundice, dark urine, severe or blistering rash and new depression immediately. Mild nausea, diarrhea or fatigue may be manageable; don't stop ART without guidance.")

# adhere (HI)
q("adhere", "A 29-year-old flight attendant says she misses ART doses when she travels across time zones. Which intervention fits this barrier best?",
  ["*Set a phone alarm, use a pillbox and link doses to a habit",
   "Refer her to social work for help paying for copays || Cost is not her barrier",
   "Refer her to mental health and peer support || Hopelessness is not her barrier",
   "Advise skipping doses on travel days || Missed doses allow resistance"],
  "Forgets doses: phone alarm or pillbox and linking doses to a daily habit. Missed doses let HIV replicate and become resistant.")
q("adhere", "A client admits missing several ART doses last month. Which nurse response is most therapeutic?",
  ["*'Thank you for telling me. What made those days hard?'",
   "'Why can't you just take your pills like you should?' || Judgmental 'why' question",
   "'If you keep this up, you'll end up with AIDS.' || Threatening and stigmatizing",
   "'I'll have to tell the provider you're noncompliant.' || Labeling creates stigma"],
  "Open-ended, nonjudgmental questions find barriers to adherence so the intervention can match them; avoid stigma.")

# prep (HI)
q("prep", "An HIV-negative 28-year-old asks whether PrEP only comes as a pill. Which response by the nurse is accurate?",
  ["*'It comes as a daily pill or a long-acting injection.'",
   "'It only comes as a 28-day course of pills.' || That describes PEP",
   "'It's only started within 72 hours of an exposure.' || That describes PEP",
   "'It's a lifelong treatment for people with HIV.' || That describes ART"],
  "PrEP: HIV-negative person, before possible exposure, daily oral or long-acting injectable, with HIV testing before and during; it doesn't prevent other STIs.")
q("prep", "A nurse is sorting four clients by the prevention or treatment they need. Which client needs ART rather than PrEP or PEP?",
  ["*A client newly diagnosed with HIV",
   "An HIV-negative client whose condom broke last night || That client needs PEP",
   "An HIV-negative client whose partner has HIV || That client is a PrEP candidate",
   "An HIV-negative client who shared needles today || That client needs PEP"],
  "ART: ongoing, lifelong HIV treatment. PrEP: HIV-negative person, before possible exposure. PEP: after exposure, within 72 hours, for 28 days.")

# preg (HI)
q("preg", "A pregnant client with HIV has a viral load of exactly 1,000 copies/mL near delivery. Which birth plan does the lecture support?",
  ["*Scheduled cesarean birth",
   "Vaginal birth, since the load is not over 1,000 || 1,000 or more supports cesarean",
   "Stopping ART before delivery || ART continues through delivery",
   "Vaginal birth with invasive fetal monitoring || Not supported"],
  "Near delivery, a viral load under 1,000 favors vaginal birth; 1,000 or more supports a scheduled cesarean. Continue ART through pregnancy, delivery and postpartum.")
q("preg", "A mother with HIV who has had a sustained undetectable viral load decides to breastfeed after counseling. Which response by the nurse is best?",
  ["*'I'll support your choice; the risk is under 1%, though not zero.'",
   "'Breastfeeding is never allowed for any mother with HIV.' || Use nonjudgmental, shared counseling",
   "'Breastfeeding has zero risk because you're undetectable.' || Risk is less than 1%, not zero",
   "'You should stop your ART while you're breastfeeding.' || ART continues postpartum"],
  "Formula or donor milk removes the risk; breastfeeding risk with sustained undetectable is less than 1%, not zero. Provide nonjudgmental, shared counseling, and continue ART postpartum.")

# needle (HI)
q("needle", "A nurse started PEP 6 hours after a needlestick and asks what comes next. Which response is accurate?",
  ["*'Take it for 28 days and get follow-up HIV testing.'",
   "'Take it for 3 days; no testing is needed after.' || PEP is taken for 28 days with follow-up testing",
   "'Stop it once the source client's labs come back.' || PEP is taken for 28 days",
   "'Take it for life, the same as ART.' || PEP is a 28-day course"],
  "PEP: start as soon as possible, ideally within 24 hours and no later than 72 hours, take it for 28 days, with follow-up HIV testing.")
q("needle", "A nurse is stuck by a used needle while discarding it. Which sequence of actions is correct?",
  ["*Wash the site, report it, then get urgent PEP evaluation",
   "Squeeze the site, soak it in bleach, then report later || Wash with soap and water; report promptly",
   "Finish the shift, then report and wash the site || Report and seek evaluation now",
   "Wait for the source client's labs, then decide || Don't wait for source results"],
  "Wash the site with soap and water, report promptly and seek urgent PEP evaluation without waiting for source labs; PEP ideally starts within 24 hours and no later than 72.")

# nursing
q("nursing", "A 48-year-old client with HIV says, 'I've lost 8 pounds this month without trying, but I feel okay.' Which action by the nurse is best?",
  ["*Report the unplanned weight loss to the provider",
   "Praise the client for the healthy weight loss || Unplanned weight loss must be reported",
   "Wait until the next routine visit to recheck || Report weight loss promptly",
   "Advise the client to stop ART to boost appetite || Don't stop ART"],
  "Clients with HIV report temperature above 100.4°F, new cough or dyspnea, confusion and weight loss.")
