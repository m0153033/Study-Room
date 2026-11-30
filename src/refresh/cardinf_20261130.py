T = "cardinf"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("risk", "A client asks what can cause an infection of the heart. Which causes should the nurse include? " + SATA,
  ["*Viruses",
   "*Fungi",
   "*Parasites",
   "*The COVID-19 vaccine",
   "A low-fat diet || Not a listed cause of cardiac infection"],
  "Causes of cardiac infection: bacteria (most common), viruses, fungi, parasites and the COVID-19 vaccine.")

q("labs", "A transthoracic echo is done for suspected endocarditis, and a TEE is ordered next. Which explanation for the TEE is correct?",
  ["TEE is noninvasive and safer than TTE || TEE is invasive",
   "*TEE is more accurate, especially for mitral and tricuspid valves",
   "TEE measures the ESR and hsCRP || These are blood tests, not imaging",
   "TEE records the rhythm at home for 3 days || That describes a Holter monitor"],
  "TEE is invasive but more accurate than TTE for vegetations, especially for the mitral/tricuspid valves.")

q("rfpath", "A parent asks how rheumatic fever can cause heart valve problems many years later. Which explanation is correct?",
  ["'Growths of bacteria slowly build up on the valves.' || That describes endocarditis vegetations",
   "*'Repeated attacks scar the valves, causing narrowing or leaking.'",
   "'Painful finger nodules spread to the valves.' || Aschoff bodies are myocardial nodules",
   "'The jerky movements strain the valves over time.' || Sydenham chorea doesn't damage valves"],
  "Repeated rheumatic fever attacks cause valve fibrosis, leading to stenosis or regurgitation, sometimes decades later.")

q("jones", "A nurse is reviewing the HEART mnemonic for rheumatic fever. Which letter pairing is correct?",
  ["H: high fever || H stands for heart failure",
   "E: endocarditis || E stands for enlarged heart",
   "*A: migratory arthritis",
   "T: tamponade || T stands for twitching (Sydenham chorea)"],
  "HEART = Heart failure, Enlarged heart, Arthritis (migratory), Rash (erythema marginatum), Twitching (Sydenham chorea).")

q("jones", "A nurse reviews lab results for a 12-year-old with suspected rheumatic fever. Which results provide evidence of a prior strep infection? " + SATA,
  ["*A throat culture positive for strep",
   "*An ASO titer of 310 IU",
   "An ASO titer of 150 IU || Evidence requires an ASO titer above 200 IU",
   "Positive blood cultures with a vegetation || That is evidence for endocarditis",
   "An hsCRP of 0.5 mg/L || This is a normal inflammation marker"],
  "The modified Jones criteria require evidence of prior strep (throat culture or ASO titer above 200 IU) plus 2 major, or 1 major plus 2 minor.")

q("rftx", "On day 6 of penicillin for rheumatic fever, a child feels better and the parent wants to stop the medicine. Which response is best?",
  ["'Stopping is fine once the fever is gone.' || The full course must be completed",
   "*'Finish the full 10-day course even if your child feels well.'",
   "'Switch to erythromycin for the remaining days.' || Erythromycin is for penicillin sensitivity",
   "'Give the rest only if the sore throat returns.' || Doses are not saved for symptoms"],
  "Acute rheumatic fever is treated with penicillin (erythromycin if penicillin-sensitive); complete the full 10-day course.")

q("rftx", "A 19-year-old with valve damage from rheumatic fever asks how long antibiotic prophylaxis will last. Which response is correct?",
  ["'Only until your next sore throat heals.' || Prophylaxis is long-term",
   "'Exactly one month after the illness.' || Prophylaxis lasts years",
   "*'For years, possibly lifelong, depending on heart damage.'",
   "'Only right before dental procedures.' || That describes endocarditis prophylaxis"],
  "Long-term prophylaxis after rheumatic fever is monthly IM penicillin G or daily oral penicillin for 5-10 years, until age 21-40, or lifelong based on heart damage.")

q("iepath", "A nursing student asks which heart valves are usually involved in infective endocarditis. Which response is correct?",
  ["The pulmonic valve only || Usually the mitral or tricuspid valve",
   "*The mitral or tricuspid valve",
   "No valves; the pericardium is infected || That describes pericarditis",
   "No valves; the heart muscle is infected || That describes myocarditis"],
  "In infective endocarditis, organisms stick to a damaged valve, usually mitral or tricuspid, and form vegetations that destroy the valve and can embolize.")

q("iesigns", "A nurse is assessing a client with infective endocarditis. Which finding would the nurse find by inspecting the conjunctiva?",
  ["*Petechiae",
   "Roth spots || These are retinal and seen on eye exam",
   "Osler nodes || These are painful finger-pad nodules",
   "Janeway lesions || These are painless spots on palms and soles"],
  "IE findings include petechiae on the conjunctiva or palms, splinter hemorrhages, Janeway lesions, Osler nodes and Roth spots (white-centered retinal hemorrhages).")

q("iesigns", "A nurse documents assessment findings for a client with infective endocarditis. Which entry is accurate?",
  ["'Painful finger-pad nodules: Janeway lesions' || Painful finger-pad nodules are Osler nodes",
   "*'Painless red spots on both soles: Janeway lesions'",
   "'White-centered retinal bleeds: splinter hemorrhages' || These are Roth spots",
   "'Reddish-brown nail-bed lines: Roth spots' || These are splinter hemorrhages"],
  "Janeway lesions = painless palms/soles; Osler nodes = painful finger pads ('ouch'); splinter hemorrhages = nail-bed lines from microemboli; Roth spots = white-centered retinal hemorrhages.")

q("duke", "A nurse is reviewing the modified Duke criteria. Which statement is correct?",
  ["They are used to diagnose rheumatic fever || Jones criteria diagnose rheumatic fever",
   "*Positive blood cultures plus a vegetation on echo are the central evidence",
   "An ASO titer above 200 IU is a key criterion || ASO titer is evidence for Jones",
   "One major plus one minor criterion confirms it || 1 major needs 3 minor"],
  "The modified Duke criteria diagnose infective endocarditis. Central evidence: positive blood cultures plus vegetation on echo. Confirm with 2 major, 1 major + 3 minor, or 5 minor criteria.")

q("duke", "Which combination of modified Duke criteria confirms infective endocarditis?",
  ["1 major plus 2 minor criteria || 1 major needs 3 minor",
   "4 minor criteria || 5 minor criteria are needed",
   "*2 major criteria",
   "1 major criterion alone || 1 major needs 3 minor"],
  "Modified Duke criteria confirm IE with 2 major, 1 major plus 3 minor, or 5 minor criteria.")

q("iecomp", "A client is admitted with infective endocarditis. Which nursing assessment is essential to detect an embolic complication early?",
  ["Daily ASO titers || ASO titer is for rheumatic fever",
   "*Frequent neuro checks",
   "Inspecting the trunk for a rash || Erythema marginatum is rheumatic fever",
   "Watching for jerky movements || Sydenham chorea is rheumatic fever"],
  "Vegetations can embolize and cause an embolic stroke, so frequent neuro checks are essential. The big threats are sepsis, heart failure and embolic events.")

q("iecomp", "A nurse reviews the complications of infective endocarditis. Which statement is accurate?",
  ["Splenic infarct pain radiates to the right shoulder || It radiates to the left shoulder",
   "Embolic events are rare in endocarditis || Embolic events are a big threat",
   "*Heart failure is the most common complication",
   "Right heart failure causes crackles and dyspnea || Those are left heart failure signs"],
  "Heart failure is the most common complication of IE. Left HF: fatigue, SOB, crackles. Right HF: edema, weight gain, anorexia. Splenic infarct pain radiates to the left shoulder.")

q("ietx", "Which client with infective endocarditis would the nurse expect to receive anticoagulation?",
  ["A client with a vegetation over 15 mm || This is a surgery indication",
   "Every client, to dissolve vegetations || Routine anticoagulation is avoided",
   "*A client who also has atrial fibrillation",
   "A client who just had an embolic stroke || It could become an intracranial bleed"],
  "Routine anticoagulation is avoided in IE because an embolic stroke could turn into an intracranial hemorrhage. Anticoagulate only with another indication, like a prosthetic valve or AFib.")

q("ienurse", "A nurse auscultates the heart of a client with infective endocarditis each shift. What is the main purpose?",
  ["To hear a pericardial friction rub || A rub points to pericarditis",
   "*To detect a new murmur",
   "To confirm placement of the PICC line || Auscultation does not confirm line placement",
   "To count the rate with the 6-second method || That method uses a rhythm strip"],
  "Nursing care for IE includes cardiac auscultation for a new murmur, frequent neuro checks and sterile PICC care. Stable valve function is an evaluation outcome.")

q("myo", "A client taking clozapine develops chest pain, palpitations and elevated troponin with no coronary blockage. Which condition is most likely?",
  ["Rheumatic fever || This follows strep pharyngitis",
   "Infective endocarditis || This involves vegetations on valves",
   "*Myocarditis",
   "Constrictive pericarditis || This is a thick, stiff pericardium"],
  "Drug hypersensitivity (such as clozapine) is a non-infectious cause of myocarditis, the 'great mimicker' that can look like an MI without a coronary blockage. Labs: elevated troponin, BNP, CRP, ESR.")

q("myotx", "A client's myocarditis is found to be autoimmune. Which therapy does the nurse expect?",
  ["An antiviral || Antivirals are for a specific virus found early",
   "*IVIG or steroids",
   "Diltiazem || Non-dihydropyridine CCBs are avoided",
   "Monthly penicillin prophylaxis || That follows rheumatic fever"],
  "Myocarditis: antivirals only if a specific virus is identified early; IVIG or steroids for autoimmune forms. Avoid diltiazem and verapamil.")

q("myotx", "A client with myocarditis also has pericardial involvement. Which medication does the nurse expect to be added?",
  ["Verapamil || Non-dihydropyridine CCBs worsen heart failure",
   "*Colchicine",
   "Diltiazem || Non-dihydropyridine CCBs worsen heart failure",
   "Vancomycin || Used for endocarditis, not myocarditis"],
  "Myocarditis therapies: oxygen to keep SpO2 above 94%, ACE inhibitor, beta blocker and diuretics, colchicine if the pericardium is involved, AICD or LVAD for severe disease.")

q("peri", "A nurse listens for a pericardial friction rub. Which sound quality does the nurse expect?",
  ["A soft, blowing sound heard with the bell || The rub is scratchy and heard with the diaphragm",
   "*A scratchy, grating sound that comes and goes",
   "A constant whooshing sound over the carotid || That is not a pericardial rub",
   "A musical wheeze over the lung fields || That is a lung sound"],
  "The pericardial friction rub is scratchy/grating, intermittent and position-dependent, heard at the left lower sternal border with the diaphragm.")

q("peri", "A client's chest x-ray shows a 'water-bottle heart.' Which test does the nurse expect next to show the effusion and tamponade risk?",
  ["Holter monitor || Holter records rhythm at home",
   "Throat culture || Used for strep, not effusion",
   "*Echocardiogram",
   "ASO titer || Used for prior strep"],
  "A water-bottle heart on chest x-ray suggests a large pericardial effusion. Echo shows effusion and tamponade risk.")

q("perimi", "A client with acute pericarditis is very anxious and says, 'I'm sure I'm having a heart attack.' Which nursing action is best?",
  ["Tell the client the pain is caused by anxiety || Dismisses a real condition",
   "Give nitroglycerin to prove it isn't an MI || Relief with nitro is an MI feature",
   "*Explain how pericarditis differs from an MI",
   "Avoid discussing the diagnosis for now || Explaining lowers anxiety"],
  "Reassure and explain the difference to lower anxiety. Pericarditis: sharp pleuritic pain, relief sitting up and leaning forward, diffuse ST elevation, friction rub. MI: crushing pain, relief with nitro/rest, localized ST elevation, S3/S4.")

q("tamp", "A client with pericarditis develops hypotension, JVD and muffled heart sounds. Which procedure should the nurse prepare for?",
  ["Pericardiectomy || Definitive treatment for constrictive pericarditis",
   "*Emergency pericardiocentesis",
   "Starting an anticoagulant infusion || Bleeding into the sac worsens tamponade",
   "An NSAID with colchicine || First-line for pericarditis, not tamponade"],
  "Beck's triad (hypotension, JVD, muffled heart sounds) with pulsus paradoxus = tamponade, requiring emergency pericardiocentesis.")

q("tamp", "A client with a large pericardial effusion has QRS complexes that change in size from beat to beat. How should the nurse interpret this?",
  ["A normal variation in the QRS || Not a normal finding",
   "*Electrical alternans from a large effusion or tamponade",
   "Mobitz II heart block || Mobitz II is a fixed PR with a dropped beat",
   "Pacemaker spikes || Spikes are not beat-to-beat QRS size changes"],
  "Electrical alternans is beat-to-beat variation in QRS size or direction seen with a large effusion or tamponade.")

q("constrict", "Which cardiac condition resembles diastolic heart failure?",
  ["Acute pericarditis || Presents with sharp, positional pain",
   "Infective endocarditis || Presents with fever and a new murmur",
   "*Chronic constrictive pericarditis",
   "Rheumatic fever || An immune response after strep"],
  "In chronic constrictive pericarditis, repeated inflammation makes the pericardium thick and stiff like a corset, impairing filling; it resembles diastolic heart failure.")

q("peritx", "A nurse is comparing pericardial procedures. Which description is correct?",
  ["Pericardiectomy: a needle drains fluid one time || Pericardiectomy removes the scarred sac",
   "*Pericardial window: part of the sac is removed for continuous drainage",
   "Pericardiocentesis: the entire scarred sac is removed || That is pericardiectomy",
   "Pericardial window: a damaged valve is replaced || The window involves the pericardium"],
  "A pericardial window removes part of the pericardium so fluid drains continuously. Pericardiectomy removes the scarred sac. Pericardiocentesis drains fluid with a needle.")

q("peritx", "A client starting an NSAID and colchicine for acute pericarditis asks when the pain will ease. Which response is correct?",
  ["'Only after 3 to 6 months.' || Relief often begins within 48 hours",
   "*'Relief often begins within 48 hours.'",
   "'Within minutes of the first dose.' || Relief often begins within 48 hours",
   "'After 4 to 6 weeks of treatment.' || That is the IV antibiotic length for IE"],
  "First-line for acute pericarditis is an NSAID plus colchicine. Take NSAIDs with food or yogurt; pain relief often begins within 48 hours.")

q("perinurse", "A nurse reviews orders for a client with acute pericarditis. Which order should the nurse question?",
  ["Colchicine by mouth daily || First-line with an NSAID",
   "*Aspirin as needed for pain",
   "Upright positioning with an over-bed table || Correct comfort position",
   "Bed rest during the acute phase || Correct activity order"],
  "Make all team members aware to avoid aspirin and anticoagulants in pericarditis. Position upright and leaning forward; bed rest in the acute phase, then gradually increase activity.")
