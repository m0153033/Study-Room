T = "e5hiv"

CASES = {
  "hiv_a": {"title": "Cough and low oxygen in advanced HIV", "tabs": [
     ["Nurses' notes", "1000: A 38-year-old client with HIV comes to the clinic with a dry cough for 5 days, fever and "
      "shortness of breath when walking to the bathroom. Reports white patches on the tongue and pain when swallowing. "
      "States, 'I stopped taking my ART about 4 months ago when I lost my job and couldn't afford the copays.' "
      "Lives with a roommate and shares a bathroom."],
     ["Vital signs", "T 38.8 °C (101.8 °F) · HR 112 · RR 26 · BP 116/72 · SpO2 88% on room air"],
     ["Lab results", "CD4 count 140 cells/mm³ · Viral load 85,000 copies/mL"]]},
}

Q = [
  # ---------- Case study: clinical judgment steps ----------
  {"type": "highlight", "c": "oi", "case": "hiv_a",
   "q": "Review the nurse's intake note. Select the findings that require follow-up.",
   "text": "The client [[works as a graphic artist]] and reports a [[*dry cough for 5 days]] with a "
           "[[*temperature of 101.8 °F]]. The client gets [[*short of breath walking to the bathroom]] and has "
           "[[*white patches on the tongue with pain when swallowing]]. The client [[shares a bathroom with a roommate]], "
           "[[hugged a sister at the door]] and [[ate a well-cooked chicken dinner last night]].",
   "r": "Clients with HIV report fever above 100.4 °F, new cough or dyspnea; white mouth plaques with painful swallowing "
        "suggest candidiasis, possibly esophageal. Routine contact, shared toilets and well-cooked food carry no risk."},

  {"type": "cloze", "c": "oi", "case": "hiv_a",
   "q": "Complete the statement linking the client's findings to their likely causes.",
   "text": "With a CD4 count of 140 cells/mm³, the client is in {0}. The dry cough, fever, dyspnea and SpO2 of 88% "
           "are most consistent with {1}, and the white tongue patches with painful swallowing suggest {2}.",
   "opts": [
     ["*stage 3 (AIDS)",
      "stage 2 (chronic HIV) || A CD4 below 200 meets AIDS criteria, even without symptoms.",
      "stage 1 (acute HIV) || Acute HIV is flu-like illness soon after a recent exposure, not a CD4 below 200."],
     ["*Pneumocystis jirovecii pneumonia (PJP)",
      "CMV retinitis || CMV retinitis causes blurred vision and floaters, not cough and hypoxia.",
      "Mycobacterium avium complex (MAC) || MAC causes fever, night sweats, diarrhea and weight loss.",
      "Kaposi sarcoma || Kaposi sarcoma causes red-purple lesions on the skin and in the mouth."],
     ["*candidiasis, possibly esophageal",
      "Kaposi sarcoma || Kaposi sarcoma lesions are red-purple, not white plaques.",
      "toxoplasmosis || Toxoplasmosis causes headache, confusion or seizure."]],
   "r": "AIDS = CD4 below 200 or an AIDS-defining condition. PJP causes dry cough, fever, dyspnea and hypoxia; white "
        "mouth plaques with painful swallowing suggest candidiasis with esophageal involvement."},

  {"type": "mc", "c": "oi", "case": "hiv_a",
   "q": "Which concern is the nurse's priority for this client?",
   "opts": [
     "*Impaired oxygenation from possible PJP",
     "Painful swallowing from possible candidiasis || A real concern, but hypoxia is the priority cue.",
     "Missed ART doses due to the copay barrier || Needs to be addressed, but not before the low oxygen saturation.",
     "HIV spread to the roommate through the shared bathroom || HIV isn't spread by routine contact, urine or feces."],
   "r": "Dry cough, fever, dyspnea and hypoxia suggest PJP (Pneumocystis jirovecii pneumonia), and hypoxia is the "
        "priority cue."},

  {"type": "matrix", "c": "oi", "case": "hiv_a",
   "q": "For each nursing action, indicate whether it is indicated or not indicated for this client.",
   "cols": ["Indicated", "Not indicated"],
   "rows": [
     ["Report the SpO2 of 88% and the dyspnea to the provider promptly", 0, "Hypoxia is the priority cue; new cough or dyspnea is reported."],
     ["Refer the client to social work or case management for the copays", 0, "A cost barrier is matched with a social work or case management referral."],
     ["Use standard precautions during care", 0, "Standard precautions apply to every patient; HIV status alone doesn't require isolation."],
     ["Tell the roommate to use a separate bathroom", 1, "HIV isn't spread by routine contact, urine or feces."],
     ["Tell the client, 'You'll keep getting sicker if you stay noncompliant.'", 1, "Use open-ended, nonjudgmental questions and avoid stigma."],
     ["Use a pillbox and phone alarm as the main fix for the copay barrier", 1, "A pillbox and alarm fit forgotten doses, not a cost barrier."]],
   "r": "Hypoxia from possible PJP is the priority and is reported promptly. Match the adherence intervention to the "
        "barrier (cost: social work or case management), avoid stigma, and use standard precautions."},

  {"type": "mc", "c": "oi", "case": "hiv_a",
   "q": "Which action should the nurse take FIRST?",
   "opts": [
     "*Report the SpO2 of 88% and the dyspnea to the provider now",
     "Refer the client to social work for help with copays || Important for adherence, but the hypoxia comes first.",
     "Ask more about the white patches and painful swallowing || Candidiasis is a concern, but hypoxia is the priority.",
     "Teach hand hygiene and avoiding sick contacts || Teaching can wait; the low oxygen saturation cannot."],
   "r": "Dry cough, fever, dyspnea and hypoxia suggest PJP (Pneumocystis jirovecii pneumonia); hypoxia is the priority "
        "cue and new cough or dyspnea is reported."},

  {"type": "matrix", "c": "vl", "case": "hiv_a",
   "q": "Three months later, the PJP has been treated and, with copay help, the client is back on ART. For each "
        "finding, indicate whether it shows expected progress or needs follow-up.",
   "cols": ["Expected progress", "Needs follow-up"],
   "rows": [
     ["Viral load fell from 85,000 to 150 copies/mL", 0, "Under 200 copies/mL means viral suppression."],
     ["CD4 count rose from 140 to 260 cells/mm³", 0, "A rising CD4 shows the immune system recovering; a falling CD4 means weakening."],
     ["Breathing comfortably with no cough", 0, "Cough and dyspnea from PJP have resolved."],
     ["New floaters in the left eye", 1, "Floaters suggest CMV retinitis, which can cause vision loss; report it."],
     ["Temperature of 100.9 °F since last night", 1, "Clients with HIV report a temperature above 100.4 °F."],
     ["States, 'My viral load is low now, so I can stop ART soon.'", 1, "ART continues for life; undetectable or suppressed doesn't mean cured."]],
   "r": "A viral load under 200 copies/mL is suppression and a rising CD4 means less immune compromise. New floaters, "
        "fever above 100.4 °F and a plan to stop ART need follow-up."},

  # ---------- Bowtie ----------
  {"type": "bowtie", "c": "needle",
   "q": "A nurse is stuck by a used needle right after giving an injection to a client with HIV. The source client's "
        "labs won't be back for several hours. Complete the diagram: the condition the nurse is most likely facing, "
        "2 actions to take now, and 2 parameters to monitor.",
   "cond": [
     "*Occupational HIV exposure needing urgent PEP evaluation",
     "Acute HIV (stage 1) needing lifelong ART || Acute HIV is flu-like illness weeks after exposure; this is a new exposure.",
     "Exposure that can wait until the source labs return || PEP evaluation starts now; don't wait for source labs.",
     "Exposure that calls for starting PrEP || PrEP is taken before a possible exposure, not after one."],
   "act": [
     "*Wash the site with soap and water",
     "*Report it now and get urgent PEP evaluation",
     "Squeeze the site and soak it in bleach || Wash with soap and water instead.",
     "Finish the shift, then report the stick || Report promptly; PEP ideally starts within 24 hours.",
     "Wait for the source client's labs before acting || Begin PEP evaluation now; don't wait for results."],
   "mon": [
     "*Completion of the full 28-day PEP course",
     "*Follow-up HIV testing results",
     "Daily temperature to decide whether PEP is needed || Waiting for symptoms is unsafe; evaluation is urgent.",
     "A home antibody test 1 week later to rule out HIV || Antibody or home tests can miss early infection.",
     "Healing of the puncture site as the cue to stop PEP || PEP is taken for 28 days regardless of the site."],
   "r": "A needlestick is an occupational exposure: wash the site with soap and water, report promptly and get urgent PEP "
        "evaluation (ideally within 24 hours, no later than 72) without waiting for source labs. PEP is taken for "
        "28 days with follow-up HIV testing."},

  # ---------- Standalone ----------
  {"type": "cloze", "c": "preg",
   "q": "Complete the nurse's plan for a pregnant client with HIV.",
   "text": "The client's viral load near delivery is 1,300 copies/mL, so the lecture supports {0}. The client should "
           "{1} ART through delivery and the postpartum period. The newborn's HIV status is checked with {2} at set times.",
   "opts": [
     ["*a scheduled cesarean birth",
      "a planned vaginal birth || A viral load under 1,000 favors vaginal birth; 1,300 is 1,000 or more.",
      "a vaginal birth with invasive fetal monitoring || A viral load of 1,000 or more supports a scheduled cesarean."],
     ["*continue",
      "stop || ART continues through pregnancy, delivery and postpartum.",
      "take only during labor || ART continues through pregnancy, delivery and postpartum, not just labor."],
     ["*an infant NAT",
      "an antibody test || Maternal antibodies can persist up to 18 months, so antibody tests mislead.",
      "a CD4 count || A CD4 count shows immune status; infants are tested with NAT."]],
   "r": "Near delivery, a viral load under 1,000 favors vaginal birth and 1,000 or more supports a scheduled cesarean. "
        "Continue ART through pregnancy, delivery and postpartum. Infants get NAT because maternal antibodies can "
        "persist up to 18 months."},

  {"type": "order", "c": "test",
   "q": "A 25-year-old calls the clinic after a positive home HIV self-test. Place the testing steps in the order the "
        "nurse expects.",
   "items": [
     "Explain that a positive self-test needs lab confirmation",
     "Draw a 4th-generation antigen/antibody test",
     "Run an HIV-1/2 differentiation assay if the first test is reactive",
     "Run an HIV nucleic acid test (NAT) if the results are unclear"],
   "r": "A positive self-test needs lab confirmation. Sequence: 4th-generation antigen/antibody test, then HIV-1/2 "
        "differentiation assay if reactive, then NAT if unclear."},

  {"type": "highlight", "c": "art",
   "q": "A client who started ART 5 weeks ago calls the clinic. Select the findings the nurse should report to the "
        "provider immediately.",
   "text": "'Overall I'm okay. I get [[mild nausea after my morning dose]] and feel [[a little tired in the afternoons]]. "
           "Yesterday I noticed [[*my urine looks dark, like tea]], and [[*the whites of my eyes look yellow]]. I've had "
           "[[an occasional loose stool]]. There's [[*a rash on my chest that's starting to blister]], and I've "
           "[[*felt down and lost interest in things]] this week. I [[take my pills at the same time every morning]].'",
   "r": "Report severe or blistering rash, jaundice, dark urine or new depression immediately. Mild nausea, diarrhea or "
        "fatigue may be manageable; don't stop ART without guidance."},
]
