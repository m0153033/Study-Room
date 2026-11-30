T = "male"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("defs", "A nursing student asks why priapism is treated as a medical emergency. Which response by the nurse is accurate?", [
  "*'Immediate care is needed to prevent permanent tissue damage.'",
  "'It's a normal side effect that usually needs no follow-up.' || Priapism is an emergency, not an expected effect",
  "'It is defined as any erection that lasts about 10 minutes.' || Priapism is an erection lasting more than 4 hours",
  "'It means the client cannot develop an erection at all.' || That describes erectile dysfunction"],
  "Priapism is an erection lasting more than 4 hours. It is a medical emergency that needs immediate care to prevent permanent tissue damage.")

q("physio", "A client asks the nurse how an erection actually happens. Which explanation is accurate?", [
  "*'Nerve signals relax the inner tissue so blood fills and engorges it.'",
  "'Nerve signals tighten the tissue so blood is squeezed out of it.' || The tissue relaxes so blood can enter",
  "'Blood vessels in the penis constrict to trap blood inside.' || Blood enters as the tissue relaxes; vessels don't constrict",
  "'Testosterone alone causes it, without any nerve signals.' || An erection needs nerve signals (spark) and blood flow (flow)"],
  "An erection needs nerve signals ('spark') and adequate blood flow ('flow'). Nerve messages relax the inner tissue of the corpora cavernosa, blood fills the spaces, and an erection results.")

q("incid", "A 45-year-old client asks if ED is just a normal part of getting older. Which response by the nurse is accurate?", [
  "*'It becomes more common from about 40 to 70, but age isn't the only cause.'",
  "'It happens only in men over 90, so it's unusual at your age.' || Incidence rises around ages 40-70",
  "'Age is the single cause of ED, so nothing else needs checking.' || Chronic disease and other causes contribute",
  "'ED rates stay the same at every age throughout adult life.' || Incidence increases around ages 40-70"],
  "ED incidence increases around ages 40-70. Age brings more chronic disease and lower testosterone, but age isn't the only cause.")

q("organic", "Organic causes of ED fall into which categories? " + SATA, [
  "*Vascular",
  "*Neurologic",
  "*Hormonal",
  "*Surgery or trauma",
  "Performance anxiety || This is a psychogenic cause"],
  "Organic causes are vascular, neurologic, hormonal, medications, surgery/trauma and substances. Performance anxiety, depression, negative body image and relationship stress are psychogenic.")

q("organic", "A 57-year-old client with type 2 diabetes asks why his diabetes affects erections. Which response by the nurse is accurate?", [
  "*'Diabetes can damage both the nerves and the blood vessels.'",
  "'Diabetes affects only your mood, so the cause is psychogenic.' || Diabetes is an organic cause",
  "'Diabetes raises testosterone, which then blocks erections.' || Diabetes disrupts vascular and neurologic function",
  "'Diabetes isn't related to ED, so another cause must exist.' || Diabetes is a listed organic cause"],
  "Diabetes is an organic cause of ED; it disrupts vascular and neurologic function, affecting both the nerve 'spark' and the vascular 'flow.'")

q("psycho", "A 34-year-old client with ED whose workup isn't finished says, 'I'm sure it's all in my head.' Which response by the nurse is best?", [
  "*'Physical causes are ruled out before ED is called psychogenic.'",
  "'You're right; at your age it has to be psychological.' || Organic causes must be ruled out first",
  "'Psychogenic ED can't happen if your nerves are normal.' || Psychogenic ED can occur with normal nerves and vessels",
  "'Then you'll need a penile implant as the first treatment.' || Implants are for when less-invasive options fail"],
  "Clinicians rule out physical (organic) causes before calling ED psychogenic. Psychogenic ED can happen even when nerves and vessels work normally.")

q("assess", "The nurse is assessing the relationship and sexual context of a client with ED. Which approach is best?", [
  "*Ask about his partner without assuming the partner's gender",
  "Assume he has a wife and ask only about the marriage || Assess without assumptions or stigma",
  "Skip relationship questions since ED is only physical || A holistic bio-psycho-social approach is used",
  "Ask his partner the questions instead of the client || Assess the client directly; include a partner only if he wants"],
  "Assess the relationship and sexual context without assumptions or stigma, using a holistic bio-psycho-social approach rather than treating it as just a medication request.")

q("dx", "Which diagnostic test counts the erections a client has during sleep?", [
  "*Nocturnal penile tumescence test",
  "Penile Doppler ultrasound || This measures arterial blood flow after a vasoactive injection",
  "IIEF-5 questionnaire || This rates ED severity",
  "Morning serum testosterone || This checks for hypogonadism"],
  "A nocturnal penile tumescence test measures erections during sleep; 3-5 normal erections with normal labs and blood flow support a psychogenic cause once organic causes are excluded.")

q("dx", "A client with suspected hypogonadism has a serum testosterone level ordered for 4 p.m. Which action by the nurse is best?", [
  "*Ask that the draw be moved to the morning, before 11 a.m.",
  "Draw the level at 4 p.m. since timing does not matter || Testosterone is drawn in the morning before 11 a.m.",
  "Have the client eat a large meal before the blood draw || A large meal is not part of the timing rule",
  "Wait and draw the level at midnight while he is asleep || It is drawn in the morning before 11 a.m."],
  "If hypogonadism is suspected, serum testosterone is drawn in the morning before 11 a.m. Other labs include lipids, glucose or HbA1c and urine testing.")

q("tx", "Which statement about the overall management of ED reflects the lecture?", [
  "*Management is usually multimodal",
  "One treatment always works alone || Management is usually multimodal",
  "Implants are tried before anything else || Implants are for when less-invasive options are inadequate",
  "Lifestyle has no role in treating ED || Lifestyle and chronic-disease control come first"],
  "The treatment framework starts with lifestyle changes and chronic-disease control, then a PDE-5 inhibitor with correct teaching for organic ED. Management is usually multimodal.")

q("pde5", "Which PDE-5 inhibitors are taken about 1 hour before sexual activity? " + SATA, [
  "*Sildenafil",
  "*Vardenafil",
  "*Avanafil",
  "Tadalafil || Tadalafil has about a 2-hour lead-in or is taken daily",
  "Alprostadil || Alprostadil is an injection, not a PDE-5 inhibitor"],
  "Sildenafil, vardenafil and avanafil are taken about 1 hour before activity, avoiding large meals and alcohol. Tadalafil can be daily or as required with about a 2-hour lead-in and may last up to 36 hours.")

q("pde5", "A client says his avanafil 'just doesn't work.' Which action should the nurse take FIRST?", [
  "*Review when he takes it and whether stimulation occurs",
  "Tell him to take a double dose the next time || Doubling the dose is not the teaching; check use first",
  "Refer him for a penile implant right away || Implants are for when less-invasive options fail",
  "Suggest he take it with a nitrate for a stronger effect || PDE-5 inhibitors are never combined with nitrates"],
  "Perceived failure is often an education failure. PDE-5 inhibitors need correct timing and sexual stimulation, and the drug should be tried on at least 6 separate occasions.")

q("pde5safe", "A client who took sildenafil earlier today arrives with chest pain, and the provider is considering nitroglycerin. Which information is the nurse's priority to report?", [
  "*His recent sildenafil use, since nitrates can cause severe hypotension",
  "His facial flushing, since that means an allergy to sildenafil || Flushing is an expected vasodilation effect",
  "His nasal congestion, since that is a sign of priapism || Congestion is an expected vasodilation effect",
  "His mild headache, since it means sildenafil didn't work || Headache is an expected vasodilation effect"],
  "PDE-5 inhibitors are never combined with nitrates because life-threatening hypotension can occur. Headache, flushing and nasal congestion are expected vasodilation effects.")

q("pde5safe", "For which client should a PDE-5 inhibitor be used with CAUTION rather than never combined?", [
  "*A client taking another vasodilating antihypertensive",
  "A client taking isosorbide for angina || Nitrates are never combined with PDE-5 inhibitors",
  "A client who uses recreational 'poppers' || Poppers are never combined with PDE-5 inhibitors",
  "A client using nitroglycerin for chest pain || Nitrates are never combined with PDE-5 inhibitors"],
  "Never combine PDE-5 inhibitors with nitrates or poppers (life-threatening hypotension and syncope). Use caution with other vasodilating antihypertensives.")

q("vad", "A client asks how a vacuum assistive device differs from an inflatable penile implant. Which response by the nurse is accurate?", [
  "*'The vacuum device is noninvasive; an implant is surgical.'",
  "'Both are placed surgically and can't be reversed.' || Only the implant is surgical and irreversible",
  "'The vacuum device injects a drug; an implant uses suction.' || The vacuum device uses suction; neither injects a drug",
  "'The implant is tried first; the vacuum device is last.' || Implants are for when less-invasive options fail"],
  "The vacuum assistive device is noninvasive: suction draws blood into the penis and a band at the base maintains it. Penile implants are surgical and irreversible and are used when less-invasive options are inadequate.")

q("vad", "The nurse is teaching a client about a vacuum assistive device. Which statements are accurate? " + SATA, [
  "*Suction draws blood into the penis",
  "*A band at the base keeps the erection",
  "*Remove the band within 30 minutes",
  "The band may be left on overnight || Longer use interrupts blood flow and causes ischemia",
  "The device is placed during surgery || The device is noninvasive"],
  "With the vacuum device, suction draws blood into the penis and a band at the base maintains it. Remove the band within 30 minutes; longer use interrupts blood flow and can cause ischemia and permanent injury.")

q("inject", "Which ED treatment works rapidly, in about 10 to 15 minutes?", [
  "*Intracavernosal alprostadil",
  "Tadalafil taken as required || Tadalafil has about a 2-hour lead-in",
  "Sildenafil taken by mouth || Sildenafil is taken about 1 hour before",
  "Cognitive behavioral therapy || CBT may need several sessions"],
  "Intracavernosal alprostadil is injected into the penile shaft at the 10 o'clock or 2 o'clock position and works rapidly, in about 10-15 minutes.")

q("cbt", "A 29-year-old client with performance anxiety asks what cognitive behavioral therapy will involve. Which response by the nurse is accurate?", [
  "*'It helps you spot distorted thoughts and reframe them.'",
  "'It replaces low testosterone to bring back desire.' || That is hormone replacement",
  "'It is a single session that fixes the problem quickly.' || Several sessions may be needed",
  "'It uses suction and a band to create an erection.' || That is a vacuum device"],
  "CBT for psychogenic ED changes thinking and behavior patterns: recognize distorted thoughts and unrealistic expectations, reframe thinking with a present-focused, problem-solving approach, and build confidence. Several sessions may be needed.")

q("nurse", "Which tasks are part of the nurse's role for a client with ED? " + SATA, [
  "*Sensitive assessment",
  "*Safety screening",
  "*Adherence support",
  "*Referrals",
  "Leading CBT sessions || The psychologist or therapist provides CBT"],
  "The nurse handles sensitive assessment, teaching, safety screening, adherence and referrals. The psychologist or therapist addresses anxiety, depression and CBT.")
