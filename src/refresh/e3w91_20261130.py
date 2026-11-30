T = "e3w91"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("delvsdem", "A nurse compares two new admissions: one client has had memory loss growing slowly for 4 years, and the other became confused 2 days ago. Which statement about these clients is accurate?",
  ["*The client confused for 2 days needs evaluation for a reversible cause",
   "Both clients most likely have an irreversible dementia || Sudden confusion over days suggests delirium, which is often reversible",
   "The client with 4 years of decline most likely has delirium || Slow, gradual decline fits dementia",
   "Neither client needs any assessment of the cause || Acute change needs evaluation"],
  "Delirium: acute onset over hours to days, fluctuating, often reversible when the cause is treated. Dementia: chronic, gradual, progressive.")

q("deltypes", "A nurse is teaching new staff about the three types of delirium. Which description matches MIXED delirium?",
  ["Quiet, withdrawn and slow all day || That is hypoactive delirium",
   "Restless, aggressive and climbing out of bed || That is hyperactive delirium",
   "*Swinging between agitation and lethargy",
   "Slow memory loss without any agitation || That fits dementia, not a delirium type"],
  "Hyperactive: agitated, restless, aggressive. Hypoactive: quiet, withdrawn, lethargic, slow (easily missed). Mixed: alternates between the two.")

q("delcause", "An 84-year-old client moved to a long-term care facility last week. Which factors in the history could PREDISPOSE this client to delirium? " + SATA,
  ["*Has had dementia for several years",
   "*Has been confined to bed since a fall",
   "*Has been sleeping poorly in the new room",
   "Walks daily with a steady gait || Mobility is protective; immobility is the risk",
   "Wears working glasses and hearing aids || Sensory overload or underload is the risk"],
  "Predisposing: older age, dementia or brain injury, sensory overload/underload, immobility, sleep deprivation, psychosocial stress. Relocation and poor sleep are also listed triggers.")

q("cam", "A nurse uses the CAM on a client whose confusion began this morning. The client cannot keep focus long enough to answer questions but is alert and logical. Which further finding would make the CAM positive?",
  ["*The client becomes drowsy and hard to keep awake",
   "The client has trouble recalling events from childhood || Long-term memory loss is not a CAM feature",
   "The client reports seeing insects on the wall || Hallucinations are not one of the CAM features",
   "The client's temperature rises to a low-grade fever || Fever is a possible cause, not a CAM feature"],
  "CAM positive = feature 1 (acute onset/fluctuating) + feature 2 (inattention) + either feature 3 (disorganized thinking) or 4 (altered LOC). Drowsiness is altered LOC.")

q("delcare", "A client with delirium from pneumonia is restless and frightened at night. Which nursing action is MOST appropriate?",
  ["Turn off all lights and close the door || Sensory underload worsens delirium; reorient instead",
   "*Give antibiotics as ordered and reorient calmly",
   "Explain firmly that the fears are not real || Arguing does not help the client",
   "Apply wrist restraints for the whole night || Least restrictive measures come first"],
  "Delirium care: treat the cause as ordered, prevent injury, provide a calm, safe environment with reorientation, and support the family.")

q("adover", "The adult son of a client with Alzheimer's asks if he can do anything to lower his own risk. Which response is accurate?",
  ["'Taking vitamin C daily will prevent it.' || There is no proven prevention",
   "'Since you're a man, you have no risk at all.' || Gender is a risk factor, but men can still develop it",
   "*'There's no proven prevention, but a healthy lifestyle is encouraged.'",
   "'Doing puzzles every day will stop it completely.' || There is no proven prevention"],
  "No proven prevention; encourage exercise, nutritious diet, no smoking, limited alcohol. Age, gender and genetics are the most important risk factors.")

q("adstage", "A client with Alzheimer's no longer speaks, cannot walk and has started having tremors. Which stage is this, and what is the care focus?",
  ["Early stage; teach memory aids || Early stage clients are still independent",
   "Middle stage; prevent wandering || Wandering fits clients who are still mobile",
   "*Late stage; comfort, skin and basic care",
   "Middle stage; manage the finances || Impaired finances appear earlier, with mobility intact"],
  "Late/severe: loss of verbal ability and mobility, possible tremors/seizures, fully dependent; focus on comfort, skin and basic care.")

q("addx", "A client's MMSE score is 14 out of 30. How should the nurse interpret this result?",
  ["Mild impairment, since most points were earned || A lower score means more impairment",
   "*Significant cognitive impairment is present",
   "The client has confirmed Alzheimer's disease || Alzheimer's is confirmed at autopsy",
   "The score shows how well the heart is working || MMSE screens cognition, not the heart"],
  "MMSE scores 0–30; a lower score means more severe impairment. It tests orientation, registration, attention/calculation, recall and language.")

q("nonpharm", "A client in the middle stage of Alzheimer's becomes agitated in the early evening. Which nursing approach should the nurse try FIRST?",
  ["*Lower the noise and redirect calmly to a familiar activity",
   "Ask the provider for an antipsychotic medication || Antipsychotics are a last resort",
   "Explain the time of day and why calm is needed || Logical arguing doesn't help; redirect",
   "Move the client to a busy lounge for company || Limit overstimulation"],
  "Nonpharmacologic approaches come first: limit overstimulation, calm voice, redirect rather than confront. Antipsychotics are a last resort.")

q("nonpharm", "A nurse is helping a client with Alzheimer's get dressed. Which approach supports the client's remaining independence?",
  ["Dress the client quickly to save time || Promote self-care instead of doing everything",
   "Offer five outfits and let the client choose || Too many choices at once confuse the client",
   "*Lay clothes out in order and give one step at a time",
   "Give all dressing steps at once, then leave || One simple step at a time, with supervision"],
  "Promote self-management: lay out clothes in order, give one simple step at a time in a calm voice, and keep a routine.")

q("safety", "A family member reports that a client with moderate Alzheimer's left the house and has not been found after 20 minutes. What should the nurse advise?",
  ["Wait a few hours in case he comes home || Alert police immediately",
   "*Call the police right away and give them a photo",
   "Rely on his GPS watch and stop searching || Tracking devices aren't foolproof",
   "Call the provider before doing anything else || The police are called immediately"],
  "Wandering plan: keep a current photo, ID/GPS and a response plan; alert police immediately. Tracking devices aren't foolproof.")

q("safety", "A nurse is planning discharge teaching for the wife of a client newly diagnosed with Alzheimer's. Which topics should the nurse include? " + SATA,
  ["*Arranging power of attorney while he can take part",
   "*Contacting the local Alzheimer's Association chapter",
   "*Using respite care to prevent caregiver strain",
   "Handling all care alone to keep routine steady || Caregivers need support to prevent strain",
   "Leaving the car keys within easy reach || Remove access to hazards"],
  "Family support: Alzheimer's Association, day care, respite, case management. Legal planning (POA, guardianship, advance directives) early. Watch for caregiver stress and elder abuse.")

q("other", "A client's chart lists vascular neurocognitive disorder. Which history finding would the nurse expect to support this diagnosis?",
  ["*Prior TIAs from reduced cerebral blood flow",
   "A parent with the same autosomal dominant disease || That fits Huntington disease",
   "A diagnosis of Creutzfeldt–Jakob disease || That is a prion disease",
   "Personality and language change as the first sign || That fits frontotemporal disorder"],
  "Vascular: reduced cerebral blood flow/TIAs. Lewy body: hallucinations, REM sleep problems, parkinsonism. Frontotemporal: personality/behavior/language. Huntington: autosomal dominant. Prion: Creutzfeldt–Jakob.")
