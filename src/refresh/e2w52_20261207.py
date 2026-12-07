T = "e2w52"; SET = "20261207"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("bone", "A 45-year-old client asks the nurse what osteoclasts do. Which response is accurate?", [
  "'They build new bone tissue.' || Osteoblasts build bone",
  "*'They carry out bone resorption.'",
  "'They store calcium in the blood.' || This is not their role",
  "'They form cartilage in the joints.' || This is not their role"],
  "OsteoBlasts build bone; osteoclasts carry out resorption. Growth and removal balance until about age 30; after that resorption increases and bone mass decreases.")

q("calreg", "A client's serum calcium level is low. Which response does the nurse expect from the body?", [
  "Calcitonin rises and pulls calcium from bone || Calcitonin keeps calcium in bone",
  "Phosphorus rises and raises the calcium level || Rising phosphorus lowers calcium",
  "*PTH pulls calcium from bone into the blood",
  "Osteoblasts release calcium into the blood || Osteoblasts build bone"],
  "PTH pulls calcium from bone when serum calcium is low; calcitonin keeps calcium in bone. Rising phosphorus lowers calcium, and calcium is pulled from bone.")

q("risk", "A 58-year-old client has long-term use of a steroid. How does the nurse explain the link to osteoporosis?", [
  "'Steroids raise your phosphorus level.' || Kidney disease is the listed cause of high phosphorus",
  "'Steroids block vitamin D from sunlight.' || This is not the listed mechanism",
  "*'Steroids increase the calcium you lose.'",
  "'Steroids protect bone, so risk is lower.' || Long-term steroids increase risk"],
  "PPIs, steroids and anticonvulsants increase calcium excretion; smoking, alcohol, caffeine and soda impair absorption; kidney disease raises phosphorus.")

q("present", "Osteoporosis affects spongy bone first. Which body areas does the nurse expect to be affected early? " + SATA, [
  "*Spine",
  "*Ribs",
  "*Pelvis",
  "Skull || The skull is not listed as spongy bone affected first",
  "*Wrist"],
  "Osteoporosis begins in spongy (cancellous) bone of the spine, ribs, pelvis and wrist. Loss of height of 2 to 3 inches is one of the earliest signs.")

q("dexa", "A 52-year-old woman's DEXA report shows a T-score of -0.6. How should the nurse interpret this?", [
  "*Normal bone density",
  "Osteopenia || Osteopenia is -1 to -2.5",
  "Osteoporosis || Osteoporosis is below -2.5",
  "A result that requires a repeat test || The score falls within the normal range"],
  "DEXA T-scores: 0 to -1 normal; -1 to -2.5 osteopenia; below -2.5 osteoporosis.")

q("bisphos", "A client who has taken a bisphosphonate for several years asks which rare problem to watch for. Which response is accurate?", [
  "'Watch for a rash on your hands.' || This is not the listed rare adverse effect",
  "'Watch for ringing in your ears.' || This is not the listed rare adverse effect",
  "'Watch for a fast heartbeat at night.' || This is not the listed rare adverse effect",
  "*'Watch for loose teeth or exposed jawbone.'"],
  "A rare bisphosphonate adverse effect is osteonecrosis of the jaw. Alendronate is taken on an empty stomach with 8 oz of water, upright 30 minutes, and is not for GERD.")

q("calcitonin", "A nurse reviews calcitonin nasal spray with a 74-year-old client. Which client statement shows understanding?", [
  "'I use it straight from the fridge.' || It is used at room temperature",
  "*'I use one spray daily, switching nostrils.'",
  "'I use two sprays in each nostril daily.' || It is one spray daily",
  "'I stopped my calcium and vitamin D.' || Calcium and vitamin D continue"],
  "Calcitonin nasal spray is one spray daily, alternating nostrils, stored in the fridge but used at room temperature; continue calcium and vitamin D. It is a salmon derivative.")

q("othermeds", "A client asks how denosumab, a RANKL inhibitor, is given. Which response is accurate?", [
  "'By mouth every day.' || It is not an oral daily drug",
  "'One nasal spray each day.' || Calcitonin is the nasal spray",
  "*'Subcutaneously every 6 months.'",
  "'IV once every week.' || It is not given weekly IV"],
  "RANKL inhibitors block osteoclasts; denosumab is given SQ every 6 months. PTH analogs stimulate osteoblasts, and SERMs carry an emphasized clot risk.")

q("diet", "A 66-year-old client takes far more calcium than recommended. Which findings could result from over-supplementation? " + SATA, [
  "*Constipation",
  "*Kidney stones",
  "*Reduced iron and zinc absorption",
  "Diarrhea || Constipation, not diarrhea, is listed",
  "*Bradycardia"],
  "Calcium over-supplementation can cause constipation, kidney stones, reduced iron and zinc absorption, and bradycardia or cardiac arrest.")

q("exercise", "A nurse is explaining to a 71-year-old client how weight-bearing exercise strengthens bone. Which explanation is accurate?", [
  "*'Muscle pulling against bone increases density.'",
  "'It raises your PTH level to build bone.' || PTH pulls calcium from bone",
  "'It mainly burns calories to protect bone.' || This is not the mechanism",
  "'It lowers vitamin D so calcium stays put.' || This is not the mechanism"],
  "Muscle contraction against bone increases density and keeps calcium in bone. Walking, biking or weight training 30 minutes 3 times a week is recommended.")

q("falls", "A home health nurse visits an 83-year-old client with osteoporosis. Which finding is the priority to address?", [
  "The client takes vitamin D daily || This supports bone health",
  "*Scatter rugs in a dimly lit hallway",
  "The client walks 30 minutes 3 times a week || This is recommended exercise",
  "The client takes calcium with water || This supports absorption"],
  "Fall prevention is of utmost importance in osteoporosis because most injuries happen at home. Remove scatter rugs, ensure good lighting and review antihypertensives and sedating medications.")

q("vertebro", "A 69-year-old client has a new vertebral compression fracture. Which plan does the nurse expect first?", [
  "Kyphoplasty this week || Procedures are used after conservative care fails",
  "Vertebroplasty right away || Procedures are used after conservative care fails",
  "Spinal fusion || This is not the listed approach",
  "*Rest, pain management and temporary bracing"],
  "Conservative care (rest, pain management, temporary bracing) comes first. If it fails, vertebroplasty (cement) for recent fractures or kyphoplasty (balloon then cement) for fractures over 3 months old.")

q("procedure", "Four hours after vertebroplasty, a client has a headache. The dressing shows a clear ring around a central spot. Which action is best?", [
  "Document it as normal serous drainage || A halo sign with headache suggests a CSF leak",
  "Reinforce the dressing and recheck next shift || This delays reporting a CSF leak",
  "*Report a possible CSF leak to the provider",
  "Treat it as a cement allergy || This is not the listed concern"],
  "A halo or bullseye sign with headache suggests a CSF leak after vertebroplasty. The post-op priority is neurovascular assessment.")
