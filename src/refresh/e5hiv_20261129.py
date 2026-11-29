T = "e5hiv"; SET = "20261129"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

# what
q("what", "The husband of a newly diagnosed client asks whether HIV is a germ that a strong antibiotic course can clear. Which reply by the nurse is accurate?",
  ["'Yes, a full antibiotic course clears it.' || HIV is a retrovirus that persists for life",
   "'The body usually clears it within a year.' || HIV persists for life",
   "*'It's a retrovirus that stays for life; treatment controls it.'",
   "'It mainly destroys red blood cells.' || It attacks CD4 T lymphocytes"],
  "HIV is a retrovirus that attacks CD4 T lymphocytes, weakening cell-mediated immunity; it persists for life, and treatment controls it but doesn't cure it.")

# trans
q("trans", "A 66-year-old grandfather with HIV worries about passing the virus to his grandchildren during visits. Which activities carry NO transmission risk? " + SATA,
  ["*Sharing a bowl of popcorn",
   "*Hugging them goodbye",
   "*Using the same bathroom toilet",
   "Sharing his razor with traces of blood || Blood exposure can transmit HIV",
   "*Wiping a grandchild's sweaty forehead"],
  "HIV spreads through sex, blood exposure, and pregnancy, delivery or breastfeeding. It isn't spread by routine contact, saliva, sweat, urine or feces.")

# vl (HI)
q("vl", "A client on ART was undetectable at the last visit. Today's viral load is 180 copies/mL, and the lab's threshold is 50. How does the nurse interpret this result?",
  ["Still undetectable, since it is under 200 || It's above the lab's threshold",
   "*Still suppressed, but now detectable",
   "Not suppressed, so treatment has failed || Under 200 is suppression",
   "A viral load that defines AIDS || AIDS is CD4 below 200 or a defining condition"],
  "Suppression is a viral load under 200 copies/mL; undetectable is below the lab's threshold (often 40–75). Suppressed doesn't always mean undetectable.")
q("vl", "A nurse reviews HIV lab results with a group of students. Which pairings of a result and its meaning are accurate? " + SATA,
  ["*CD4 of 90 cells/mm³: marked immune compromise",
   "*Viral load of 120,000 copies/mL: high viral replication",
   "CD4 of 1,200 cells/mm³: AIDS range || Normal is about 500–1,600",
   "*Viral load below the lab threshold: undetectable",
   "Viral load of 600 copies/mL: suppressed || Suppression is under 200"],
  "High viral load = more replication; low CD4 = more immune compromise. Normal CD4 is about 500–1,600 cells/mm³. Suppression is under 200 copies/mL; undetectable is below the lab's threshold.")

# stages (HI)
q("stages", "The nurse reviews four clients with HIV. Which client has the HIGHEST risk of passing HIV to a sexual partner?",
  ["Client with AIDS who is undetectable on ART for a year || U = U: effectively no sexual spread",
   "*Client with fever, rash and swollen nodes 2 weeks after exposure",
   "Client with a CD4 of 700 who is undetectable on ART || U = U: effectively no sexual spread",
   "Client in stage 2 with no symptoms and a detectable load || Transmissible, but acute risk is highest"],
  "Recent exposure plus flu-like symptoms = acute HIV (stage 1): viral load is very high, so transmission risk is highest. Chronic HIV is still transmissible if detectable. U = U applies with sustained undetectable on ART.")
q("stages", "Which statements about chronic (stage 2) HIV are accurate? " + SATA,
  ["*It is often without symptoms",
   "*Untreated, it may last about 10–15 years",
   "*It can be passed on while the viral load is detectable",
   "It is defined by a CD4 below 200 cells/mm³ || That defines stage 3 (AIDS)",
   "It carries the highest transmission risk || That is acute HIV"],
  "Chronic HIV (stage 2) is often asymptomatic, lasts about 10–15 years without treatment, and is still transmissible if the viral load is detectable. Acute HIV has the highest risk; AIDS = CD4 below 200 or an AIDS-defining condition.")

# cancer
q("cancer", "During a home visit, the nurse inspects a client with AIDS. Which finding should the nurse report as a possible AIDS-defining cancer?",
  ["*A painless red-purple patch on the inner cheek",
   "White plaques on the tongue with painful swallowing || Suggests candidiasis",
   "Blurred vision with new floaters || Suggests CMV retinitis",
   "A dry cough with falling oxygen saturation || Suggests PJP"],
  "Kaposi sarcoma, an AIDS-defining cancer, causes red-purple lesions on the skin and in the mouth; screen skin and mouth. Other AIDS-defining cancers: non-Hodgkin lymphoma, primary CNS lymphoma, invasive cervical cancer.")

# oi (HI)
q("oi", "A client with advanced HIV asks how the clinic will check for tuberculosis. Which client statement shows understanding?",
  ["'My viral load test will also show TB.' || Viral load reflects HIV replication",
   "'My CD4 count tells whether I have TB.' || CD4 reflects immune status",
   "*'I'll have an IGRA blood test or a PPD skin test.'",
   "'TB screening isn't needed with HIV.' || TB is screened in advanced HIV"],
  "TB is screened with IGRA (interferon-gamma release assay) or PPD (purified protein derivative). Viral load reflects HIV replication; CD4 reflects immune status.")
q("oi", "A client with a very low CD4 count has painful swallowing. Besides candidiasis, which opportunistic infection can also involve the esophagus?",
  ["Mycobacterium avium complex || Fever, night sweats, diarrhea, weight loss",
   "Toxoplasmosis || Headache, confusion, seizures",
   "*Cytomegalovirus",
   "Pneumocystis jirovecii pneumonia || Dry cough, dyspnea, hypoxia"],
  "Candidiasis with painful swallowing suggests esophageal involvement. CMV causes retinitis and can also cause colitis or esophagitis.")

# test
q("test", "Six days after a high-risk exposure, a client asks why the clinic drew an HIV nucleic acid test instead of an antibody test. Which response is accurate?",
  ["'It measures your CD4 cells.' || CD4 reflects immune status",
   "*'It finds the virus's genetic material before antibodies form.'",
   "'Antibody tests are the most reliable this early.' || They can miss the window period",
   "'It's the first test used in routine screening.' || 4th-generation test comes first"],
  "NAT finds viral genetic material before antibodies form, so it's used when early infection is suspected. Antibody-only tests can miss early infection. Routine sequence: 4th-generation antigen/antibody test, HIV-1/2 differentiation assay if reactive, NAT if unclear.")

# monitor
q("monitor", "The nurse reviews lab plans for four clients with HIV. Which plan should the nurse clarify with the provider?",
  ["Undetectable on ART: viral load every 3–4 months || Matches the schedule",
   "Still detectable on ART: viral load every 4–8 weeks || Matches the schedule",
   "*Started ART 2 weeks ago: first viral load in 1 year",
   "Stable on ART: CD4 count every 3–6 months || Matches the schedule"],
  "Viral load: 2–8 weeks after starting ART, every 4–8 weeks until undetectable, then every 3–4 months. CD4 every 3–6 months.")

# art (HI)
q("art", "A client who started ART last month calls with several concerns. Which reports may be manageable while the client keeps taking ART and talks with the provider? " + SATA,
  ["*Mild nausea after doses",
   "*Mild tiredness in the afternoon",
   "Yellowing of the whites of the eyes || Report immediately: toxicity",
   "*Occasional mild loose stools",
   "A rash that is starting to blister || Report immediately: severe skin reaction"],
  "Mild nausea, diarrhea or fatigue may be manageable; don't stop ART without guidance. Report severe rash, jaundice, dark urine or new depression immediately.")
q("art", "A 48-year-old client who has been undetectable for 3 years asks for a 'break' from ART over the summer. Which response is best?",
  ["'A short break is safe once you're undetectable.' || Undetectable isn't cured",
   "*'ART continues for life; undetectable doesn't mean cured.'",
   "'You can stop since your CD4 is in the normal range.' || ART continues regardless",
   "'Taking it only on weekdays is enough now.' || Missed doses allow resistance"],
  "ART is taken for life and continues even after the viral load is undetectable; undetectable doesn't mean cured. Missed doses let HIV replicate and become resistant.")

# adhere (HI)
q("adhere", "A nurse is talking with a client who has missed several ART doses. Which nurse statement is most likely to create stigma and block honest reporting?",
  ["'What makes some days harder than others?' || Open-ended and nonjudgmental",
   "'Walk me through what happens on a missed day.' || Open-ended and nonjudgmental",
   "*'People who skip doses are being irresponsible.'",
   "'How have the pills been sitting with you?' || Open-ended and nonjudgmental"],
  "Open-ended, nonjudgmental questions find barriers to adherence; avoid stigma.")
q("adhere", "A nurse plans adherence support for clients with different barriers. Which barrier-and-intervention pairings are correct? " + SATA,
  ["*Rotating shifts and forgets doses: pillbox with a phone alarm",
   "*Queasy after doses: notify provider, small frequent meals",
   "Lost insurance and can't pay: peer support group only || Cost needs social work or case management",
   "*Feels alone since diagnosis: mental health and peer support",
   "Nausea after doses: hold ART until it passes || Don't stop ART without guidance"],
  "Forgets doses: phone alarm or pillbox, link to a daily habit. Nausea: notify the provider and suggest small, frequent meals. Cost: social work or case management. Hopeless or isolated: mental health referral and peer support.")

# prep (HI)
q("prep", "An HIV-negative 24-year-old had condomless sex with a partner of unknown status 4 days ago and asks to start PEP. Which response is accurate?",
  ["'Start PEP now and take it for 3 days.' || PEP is 28 days, within 72 hours",
   "'Start PrEP now to cover this exposure.' || PrEP is taken before exposure",
   "'Start lifelong ART today.' || ART is treatment for people with HIV",
   "*'PEP must begin within 72 hours, so that window has passed.'"],
  "PEP: after exposure, as soon as possible (ideally within 24 hours, no later than 72 hours), for 28 days, with follow-up HIV testing. PrEP is for HIV-negative people before possible exposure.")
q("prep", "Which comparison of PrEP and PEP is accurate?",
  ["*PrEP is taken before a possible exposure; PEP starts after one",
   "PrEP lasts 28 days; PEP is taken on an ongoing basis || These are reversed",
   "Both PrEP and PEP protect against other STIs || PrEP doesn't prevent other STIs",
   "PEP needs no HIV testing after the course ends || Follow-up testing is required"],
  "PrEP: HIV-negative person, before possible exposure, with HIV testing before and during; doesn't prevent other STIs. PEP: after exposure, within 72 hours, for 28 days, with follow-up HIV testing.")

# preg (HI)
q("preg", "A pregnant client with HIV has a viral load of 950 copies/mL near delivery. Which birth plan does the lecture support?",
  ["Scheduled cesarean, since the load is detectable || Cesarean is for 1,000 or more",
   "*Vaginal birth, since the load is under 1,000",
   "Scheduled cesarean, since the load is over 200 || The cutoff is 1,000",
   "Stopping ART so the baby isn't exposed || Continue ART through delivery"],
  "Near delivery, a viral load under 1,000 favors vaginal birth; 1,000 or more supports a scheduled cesarean. Continue ART through pregnancy, delivery and postpartum.")
q("preg", "The nurse prepares discharge teaching for a mother with HIV and her high-risk newborn. Which points are accurate? " + SATA,
  ["*The baby receives a three-drug regimen",
   "*The baby has NAT testing at set times through 4–6 months",
   "*The mother keeps taking ART after delivery",
   "An antibody test at 2 months will confirm the baby's status || Maternal antibodies persist up to 18 months",
   "The baby needs only about 2 weeks of medication || That's for a low-risk infant"],
  "High-risk infants get a three-drug regimen and NAT at birth, 14–21 days, 1–2 months and 4–6 months; NAT is used because maternal antibodies can persist up to 18 months. Continue ART postpartum.")

# needle (HI)
q("needle", "A nurse who had a needlestick asks how long PEP would be taken if it is started. Which answer is accurate?",
  ["For 72 hours || 72 hours is the latest time to start",
   "For 24 hours || 24 hours is the ideal start window",
   "*For 28 days",
   "For life || Lifelong treatment is ART"],
  "PEP after occupational exposure: start as soon as possible, ideally within 24 hours and no later than 72 hours, and take it for 28 days.")
q("needle", "A charge nurse observes four staff members. Which nurse is following safe practice to prevent occupational HIV exposure?",
  ["Nurse who recaps with two hands before walking to the sharps box || Never recap with two hands",
   "Nurse who skips eye protection for a splash-prone irrigation || Use eye protection with splashes",
   "*Nurse who activates the safety device and discards the needle right away",
   "Nurse who skips gloves for a blood draw on a client without HIV || Standard precautions for every patient"],
  "Prevent occupational exposure with gloves, eye protection when splashes are possible, sharps safety devices and immediate sharps container disposal; standard precautions apply to every patient.")

# nursing
q("nursing", "A client with HIV says, 'I've met someone new, and I'm not sure how or when to tell them about my HIV.' Which nursing approach is best?",
  ["Advise the client to avoid new relationships || Support sexual health without stigma",
   "*Support disclosure planning and link to community resources",
   "Tell the client disclosure isn't a nursing concern || Nurses support disclosure",
   "Advise never telling partners about the diagnosis || Nurses support disclosure"],
  "Nursing teaching for HIV includes supporting sexual health, disclosure and community resources without stigma.")
