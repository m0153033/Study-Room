T = "e2w61"; SET = "20261207"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("fiveps", "A nurse is checking the 5 Ps on a 50-year-old roofer with a casted lower leg. Which findings are LATE signs? " + SATA, [
  "Paresthesia in the toes || Paresthesia is an early sign",
  "*Pulselessness in the foot",
  "Pain in the leg || Pain is listed first, not late",
  "*Paralysis of the toes",
  "Pallor of the foot || Pallor comes before the late signs"],
  "The 5 Ps are pain, pallor/poikilothermia, paresthesia, pulselessness and paralysis. Paresthesia is early; pulselessness and paralysis are late.")

q("painscale", "One hour after an IV analgesic, a client with a casted forearm fracture rates pain higher than before the dose. What is the nurse's best interpretation?", [
  "The client is developing drug tolerance || Increasing pain after analgesia suggests compartment syndrome",
  "This is normal fracture healing || Pain should not increase after analgesia",
  "*Possible compartment syndrome needing prompt follow-up",
  "The client is seeking more medication || This is not the listed concern"],
  "Reassess pain after analgesia; increasing pain may indicate compartment syndrome.")

q("labs", "An 80-year-old client fell and may have a pelvic fracture. Which imaging test is best for this complex area?", [
  "Plain X-ray || X-ray shows simple fractures",
  "*CT scan",
  "ALP level || ALP reflects bone healing, not imaging",
  "CK level || CK reflects muscle destruction"],
  "X-ray shows fractures; CT shows complex areas such as the pelvis and spine; MRI shows soft tissue.")

q("soft", "A nurse is teaching a sprain clinic class. Which statement by a participant shows understanding?", [
  "'A sprain is a stretched muscle or tendon.' || That is a strain",
  "'POLICE means keeping all weight off the ankle.' || POLICE uses optimal loading",
  "*'A sprain injures a ligament joining bone to bone.'",
  "'I should ice the ankle for an hour at a time.' || Ice 10 to 15 minutes every few hours"],
  "A sprain is a ligament injury (bone to bone); a strain is muscle or tendon. POLICE: Protection, Optimal Loading, Ice 10 to 15 minutes every few hours, Compression, Elevation.")

q("fxtype", "A 17-year-old motorcyclist has a tibia fracture with bone visible through a skin wound. Which risk is the nurse's main concern?", [
  "Physical abuse || Abuse is assessed with spiral fractures in children",
  "*Infection",
  "Greenstick deformity || That is a partial break in children",
  "Phantom limb pain || That follows amputation"],
  "An open (compound) fracture, where bone penetrates the skin, carries the highest infection risk.")

q("healing", "A client with a fracture 4 weeks ago asks what stage of healing is happening now. Which stage fits this time frame?", [
  "Hematoma formation || This occurs in the first 24 to 72 hours",
  "Consolidation and remodeling || This can take up to a year",
  "*Callus formation",
  "No healing has started yet || Healing begins with hematoma formation"],
  "Bone healing: hematoma (24 to 72 hours), granulation, callus (3 to 6 weeks), true bone, then consolidation and remodeling (up to 1 year).")

q("cast", "A client with a new forearm cast says, 'It itches, so I slide a pencil under it.' Which response is best?", [
  "'That is fine if the pencil is clean.' || Nothing goes inside a cast",
  "*'Please don't put anything inside your cast.'",
  "'Trim the edge so the pencil fits easier.' || Do not trim the cast yourself",
  "'Pour a little water in to ease the itch.' || Keep the cast dry"],
  "Cast care: keep it dry, elevate it, and put nothing inside. Report 5-P changes, foul odor or tightness.")

q("traction", "A nurse is caring for a client in skin traction. Which weight range does the nurse expect?", [
  "*5 to 10 lb",
  "15 to 30 lb || That is skeletal traction",
  "40 to 50 lb || Not the listed range",
  "No weight is used || Skin traction uses weight"],
  "Skin traction uses a Velcro boot with 5 to 10 lb. Skeletal traction uses pins or tongs with 15 to 30 lb and needs pin-site care.")

q("pins", "A client had an ORIF with external fixation pins placed yesterday. Which assessment plan is correct?", [
  "Check pin sites once a day || Pin sites are checked every 8 to 12 hours",
  "Check pin sites only if painful || Pin sites are checked routinely",
  "*Check pin sites every 8 to 12 hours and distal 5 Ps",
  "Check pin sites once a week || Pin sites are checked every 8 to 12 hours"],
  "Pin sites are assessed every 8 to 12 hours or per policy, with distal 5 Ps monitored. Worsening drainage, odor or redness suggests infection.")

q("amp", "A client with an amputation 2 days ago reports tingling and burning in the removed leg. Which explanation is accurate?", [
  "*'This is phantom limb pain and can be treated.'",
  "'This is a sign of bleeding at the site.' || Hemorrhage shows low BP and fast HR",
  "'This means your stump is infected.' || These are phantom limb symptoms",
  "'This feeling is in your mind only.' || Phantom limb pain is real and treated"],
  "Phantom limb pain includes burning, cramping and tingling and is treated with neuropathic or antiepileptic medications such as gabapentin or pregabalin.")

q("ampcare", "A nurse prioritizes care for a client just back from an above-knee amputation. Which concern comes first?", [
  "Discussing body image || Psychosocial support follows ABCs",
  "Planning prosthesis fitting || This is not a first post-op priority",
  "*Airway, breathing and vital signs",
  "Prone positioning schedule || Contracture prevention follows ABCs"],
  "After amputation, ABCs and vital signs come first, then bleeding, infection, pain, contracture prevention and psychosocial support.")

q("crutch", "A client with a left leg injury will go UP stairs on crutches. Which instruction is correct?", [
  "*'Step up first with your right (good) leg.'",
  "'Step up first with your left (injured) leg.' || Go up with the good leg",
  "'Put the crutches on the step first.' || Go up with the good leg",
  "'Rest your armpits on the pads.' || Weight goes through the hands"],
  "Stairs: up with the good, down with the bad. Pads sit 1.5 to 2 inches below the axilla with weight through the hands and elbows at about 30 degrees.")

q("acs", "A client with a casted forearm has suspected compartment syndrome. Which order does the nurse anticipate?", [
  "Elevate the arm well above the heart || Keep it at heart level",
  "Wrap the arm more tightly || Remove restrictions",
  "*Check the 5 Ps every 15 minutes",
  "Recheck the arm in 4 hours || Check the 5 Ps every 15 minutes"],
  "For suspected compartment syndrome, remove restrictions, keep the limb at heart level, check the 5 Ps every 15 minutes, notify the provider and prepare for fasciotomy.")

q("fes", "Which client is at greatest risk for fat embolism syndrome right now?", [
  "*A client 20 hours after a femur fracture",
  "A client 2 weeks after an ankle sprain || A sprain is not a long-bone fracture",
  "A client 1 month after a wrist fracture || FES appears 12 to 48 hours after fracture",
  "A client with carpal tunnel syndrome || This is not a fracture"],
  "Fat embolism syndrome appears 12 to 48 hours after a long-bone fracture, affecting lungs and brain with petechiae. ABCs, oxygen and ABGs.")

q("rhabdo", "A client with rhabdomyolysis is on aggressive isotonic IV fluids. Which hourly urine output goal does the nurse expect?", [
  "30 mL/hr || This is lower than the rhabdo goal",
  "50 mL/hr || This is lower than the rhabdo goal",
  "*200 to 300 mL/hr",
  "1,000 mL/hr || This is not the listed goal"],
  "Rhabdomyolysis: myoglobin can cause AKI. Give aggressive isotonic IV fluids with urine output about 200 to 300 mL/hr, keep strict I&O and monitor the ECG for high potassium.")

q("carpal", "A 38-year-old cashier has carpal tunnel syndrome. Which statement by the client fits this condition?", [
  "'My little finger is numb all day.' || The little finger is not median-nerve supplied",
  "*'The tingling in my fingers gets worse at night.'",
  "'All five fingers tingle equally.' || Only thumb to half the ring finger",
  "'My ring and little fingers tingle.' || Thumb, index, middle and half ring"],
  "Carpal tunnel affects the median nerve: thumb, index, middle and half of the ring finger. Symptoms are worse at night; thenar atrophy is late.")
