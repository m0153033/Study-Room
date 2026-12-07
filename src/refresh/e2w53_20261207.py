T = "e2w53"; SET = "20261207"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("patho", "A nurse is teaching a 61-year-old dental hygienist about osteoarthritis. Which change occurs first in the joint?", [
  "Bone thickens and forms osteophytes || This is the last change",
  "*Cartilage softens and thins",
  "The joint space narrows || This follows cartilage thinning",
  "Bone rubs directly on bone || This follows joint space narrowing"],
  "In OA, cartilage softens and thins, the joint space narrows, bone rubs bone, then bone thickens and forms osteophytes. OA is chronic and progressive.")

q("oarisk", "A 66-year-old warehouse worker with knee OA who is obese asks how losing weight will help. Which response is accurate?", [
  "'It will rebuild the cartilage you lost.' || OA is managed, not cured",
  "*'It lowers joint stress and pain and slows wear.'",
  "'It will dissolve the bone spurs.' || Weight loss does not remove osteophytes",
  "'It mostly lowers your uric acid.' || Uric acid is not part of OA"],
  "Obesity stresses joints; weight control decreases joint stress and pain and slows degeneration. OA risk factors include age over 60, obesity, repetitive use, women, smoking and genetics.")

q("oapresent", "A client with OA has bony nodes on the finger joints closest to the fingertips. How should the nurse document these?", [
  "Bouchard's nodes || Bouchard's nodes are on proximal joints",
  "Gouty tophi || Uric acid deposits are not OA",
  "*Heberden's nodes",
  "Rheumatoid nodules || RA is systemic, not OA"],
  "Heberden's nodes are on the distal finger joints; Bouchard's nodes are on the proximal joints. OA is local, with stiffness after inactivity and crepitus.")

q("oadx", "A provider orders an ESR and CRP for a client being evaluated for OA. What do these tests reflect?", [
  "*Inflammation",
  "Cartilage health || MRI evaluates cartilage",
  "Joint space narrowing || X-ray shows narrowing",
  "A confirmed OA diagnosis || No single lab diagnoses OA"],
  "No single lab diagnoses OA. ESR and CRP reflect inflammation, RF rules out RA, X-ray shows narrowing and osteophytes, and MRI evaluates cartilage.")

q("oameds", "A client with OA received a cortisone injection in the knee and asks for another one next week. Which response by the nurse is accurate?", [
  "'You can have one every week.' || Cortisone injections are limited",
  "'There is no limit on these shots.' || Cortisone injections are limited",
  "'They are given daily for a month.' || Cortisone injections are limited",
  "*'They are limited to about 4 times a year.'"],
  "Cortisone injection into an OA joint is limited to about 4 times a year; hyaluronic acid is about 2 times a year. Acetaminophen, max 4 g/day, is the primary pain-relief choice.")

q("nonpharm", "A 67-year-old client with knee OA wants an exercise that strengthens muscles without pounding the joints. Which choice is best?", [
  "Jogging on pavement || High impact stresses the joint",
  "*Swimming laps",
  "Jumping rope || High impact stresses the joint",
  "Heavy weightlifting || Not the recommended low-impact choice"],
  "Swimming is probably best for OA: the water's resistance strengthens muscles and it is low impact.")

q("surgind", "A nurse is teaching about hip replacement. Which statement is accurate?", [
  "*'About 70% of hip replacements are from OA.'",
  "'Most hip replacements are from fractures.' || About 70% are from OA",
  "'It is done as soon as OA is diagnosed.' || It is for severe pain and loss of function",
  "'Mild crepitus is the usual reason to replace.' || It is for severe pain and loss of function"],
  "About 70% of hip replacements are from osteoarthritis. Severe pain plus loss of function or inadequate pain control indicates arthroplasty.")

q("preop", "A client asks when the antibiotic will be given for an upcoming knee replacement. Which response is accurate?", [
  "'For one week after you go home.' || This is not the listed timing",
  "*'Within 1 hour before the incision.'",
  "'Only if you get a fever afterward.' || The antibiotic is given before incision",
  "'The night before, at bedtime.' || This is not the listed timing"],
  "Before joint replacement, the antibiotic is given within 1 hour of incision. Pre-op teaching includes cough and deep breathing, incentive spirometer, SCDs and pain control; no infection anywhere is allowed.")

q("postop", "A client is 10 days after total hip replacement and asks if blood clots are still a concern. Which response is accurate?", [
  "'No, clot risk ends after the first 2 days.' || DVT/PE risk peaks up to 2 weeks",
  "'No, once you walk the risk is gone.' || Prophylaxis continues about 1 month",
  "*'Yes, risk peaks up to 2 weeks; prevention lasts about a month.'",
  "'Yes, so stay in bed until it passes.' || Early ambulation helps prevent DVT"],
  "DVT and PE risk peaks up to 2 weeks after joint replacement, and prophylaxis lasts about 1 month. Prevention: SCDs, anticoagulant and early ambulation.")

q("hip", "A nurse sees a client who had posterior-approach total hip replacement yesterday. Which observation requires intervention?", [
  "The client uses a raised toilet seat || This is correct",
  "An abduction pillow is between the legs || This is correct",
  "The client uses a long-handled grabber || This is correct",
  "*The client leans forward to pull up socks"],
  "Hip precautions: no flexion past 90 degrees, no crossing legs, keep the hip abducted, and use a raised toilet seat and long-handled grabber.")

q("knee", "A client asks why the nurse focuses on bending and straightening after total knee replacement. Which response is accurate?", [
  "'To prevent the new knee from dislocating.' || Dislocation is a hip concern",
  "'To keep the legs the same length.' || This is not the main knee concern",
  "'To keep the leg abducted.' || Abduction is for hip precautions",
  "*'To prevent scar tissue and contracture.'"],
  "The main concern after total knee replacement is scar tissue and contracture; progress ROM with bending and full extension. Use ice packs the first 24 hours and a knee immobilizer initially.")

q("wb", "A client with a cemented total hip replacement asks why the client next door with a press-fit hip is not putting full weight on the leg. Which response is accurate?", [
  "'Cemented hips must stay non-weight-bearing.' || Cemented hips often tolerate PWB/FWB",
  "*'Press-fit hips need time for bone to grow in.'",
  "'Press-fit hips need 3 months of bed rest.' || Bed rest is not required",
  "'Both types follow the same order.' || Orders differ by fixation type"],
  "Press-fit is porous and bone grows in over about 3 months, so it may need NWB or toe-touch at first. Cemented hips often tolerate PWB or FWB. Know the ordered weight-bearing status first.")
