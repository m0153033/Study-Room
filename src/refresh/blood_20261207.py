T = "blood"; SET = "20261207"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("comp", "A nurse reviews the parts of the blood with a nursing assistant. Which statement is accurate?",
  ["Platelets carry oxygen to the tissues || red blood cells carry oxygen",
   "White blood cells form clots to stop bleeding || platelets form clots",
   "*Plasma carries nutrients, hormones and waste",
   "Red blood cells fight infection || white blood cells fight infection"],
  "Red blood cells carry oxygen, white blood cells fight infection, platelets form clots, and plasma carries nutrients, hormones and waste.")

q("why", "The charge nurse reviews four clients. Which client most clearly needs a blood product?",
  ["A 37-year-old with GERD and normal labs || nothing is missing that a blood product would replace",
   "*A 19-year-old with hemophilia who is actively bleeding",
   "A 52-year-old recovering from a healed fracture with normal labs || there is no blood loss or deficiency",
   "A 44-year-old with seasonal allergies and a normal CBC || nothing is missing that a blood product would replace"],
  "Clients need blood products for blood loss, anemia, clotting disorders, low platelets and massive hemorrhage.")

q("prod", "A unit of cryoprecipitate arrives for a bleeding client. What is this product rich in?",
  ["Red cells, plasma and platelets together || this describes whole blood",
   "*Fibrinogen, factor VIII and von Willebrand factor",
   "Hemoglobin to raise oxygen-carrying capacity || this describes packed red blood cells",
   "Albumin and white blood cells || cryo is rich in fibrinogen and clotting factors"],
  "Cryoprecipitate is rich in fibrinogen, factor VIII and von Willebrand factor and is used for fibrinogen under 100 mg/dL.")

q("prod", "A new graduate asks about whole blood. Which statement by the preceptor is accurate?",
  ["'It is the product given for a low fibrinogen.' || cryoprecipitate is used for low fibrinogen",
   "'It is stored at room temperature like platelets.' || platelets are the product stored at room temperature",
   "'It is the first choice for chronic anemia.' || packed red blood cells treat anemia",
   "*'It is rarely used today, mainly for trauma.'"],
  "Whole blood replaces red cells, plasma and platelets together; it is rarely used today, mainly for trauma and massive hemorrhage.")

q("choose", "A 34-year-old with a GI bleed is dizzy with an Hgb of 6.9 g/dL and asks for iron pills instead of blood. Which response is best?",
  ["'Iron raises your platelets, not your hemoglobin.' || iron does not act on platelets",
   "'Iron pills are never used for anemia.' || iron is used, but it works slowly",
   "*'Iron takes days to weeks; red cells help you now.'",
   "'Iron would cause a transfusion reaction.' || iron does not cause transfusion reactions"],
  "Iron takes days to weeks to raise hemoglobin, so a symptomatic client with a very low Hgb gets packed red blood cells to restore oxygen-carrying capacity quickly.")

q("choose", "The nurse reviews four clients' labs. Which client should the nurse expect to receive platelets?",
  ["A client with platelets of 62,000/µL and no bleeding || this is above the transfusion thresholds",
   "A client with a normal platelet count and a small bruise || the platelet count is normal",
   "*A client with platelets of 42,000/µL bleeding from a wound",
   "A client with an Hgb of 6.8 g/dL and normal platelets || packed red blood cells are needed instead"],
  "Platelets are given under 10,000-20,000/µL, or under 50,000/µL with active bleeding.")

q("abo", "A 47-year-old has type B blood. Which donor red cell types are INCOMPATIBLE for this client? " + SATA,
  ["*Type A",
   "Type B || type B can receive B red cells",
   "*Type AB",
   "Type O || type B can receive O red cells",
   "None, since type B can receive any type || that describes type AB, the universal recipient"],
  "Type B has anti-A antibodies, so it can receive only B or O red cells; type A and type AB red cells carry the A antigen.")

q("abo", "A nursing student asks why a client with type O blood can receive only type O red cells. Which explanation is accurate?",
  ["'Type O plasma has no ABO antibodies.' || this describes type AB",
   "*'Type O plasma has both anti-A and anti-B antibodies.'",
   "'Type O red cells carry both A and B antigens.' || that describes type AB",
   "'Type O plasma has only anti-A antibodies.' || that describes type B"],
  "Antibodies target the antigens a person does not have. Type O has both anti-A and anti-B antibodies, so it can receive only type O red cells.")

q("rh", "A 33-year-old with A-positive blood needs red cells. Which donor unit is compatible?",
  ["B positive || type A has anti-B antibodies",
   "AB negative || type A has anti-B antibodies",
   "*O negative",
   "AB positive || type A has anti-B antibodies"],
  "Type A can receive A or O red cells, and an Rh-positive client can receive Rh-positive or Rh-negative, so O negative is compatible.")

q("rh", "A client asks what it means that her blood is Rh-negative. Which explanation is accurate?",
  ["*'The D antigen is absent from your red cells.'",
   "'The D antigen is present on your red cells.' || that describes Rh-positive",
   "'You are the universal recipient for red cells.' || AB positive is the universal recipient",
   "'Your plasma has both anti-A and anti-B antibodies.' || that describes type O, not Rh status"],
  "Rh-positive means the D antigen is present; Rh-negative means it is absent. An Rh-negative client receives only Rh-negative red cells to prevent sensitization.")

q("jw", "A 39-year-old Jehovah's Witness says, 'I might accept albumin.' What is the nurse's best action?",
  ["Assume all Jehovah's Witnesses accept albumin || acceptance of fractions is a personal choice",
   "*Ask which fractions this client accepts and document it",
   "Offer platelets, since they are not red cells || platelets are always refused",
   "Tell the client that fractions are never allowed || some clients accept fractions by personal choice"],
  "Albumin and clotting factors may be accepted depending on personal choice; ask each client which fractions they accept and document their wishes clearly.")

q("jw", "A 58-year-old Jehovah's Witness is bleeding after surgery and refuses blood. Which order is an alternative the nurse may anticipate?",
  ["Fresh frozen plasma || plasma is always refused",
   "Platelets || platelets are always refused",
   "Packed red blood cells || red blood cells are always refused",
   "*Tranexamic acid"],
  "Jehovah's Witnesses always refuse red cells, white cells, platelets, plasma and whole blood. Alternatives include erythropoietin with iron, tranexamic acid and IV fluids.")

q("labs", "Which hemoglobin range is normal for an adult woman?",
  ["14-18 g/dL || this is the normal range for men",
   "7-8 g/dL || this is about where a red cell transfusion is given",
   "*12-16 g/dL",
   "4-6 g/dL || this is far below normal"],
  "Normal Hgb is 12-16 g/dL for women and 14-18 g/dL for men; a red cell transfusion is usually given around 7-8 g/dL or as ordered.")

q("pre", "Before hanging a unit of blood for a 49-year-old, which question is most important for the nurse to ask?",
  ["'Do you take your pills with food?' || this does not affect transfusion safety",
   "'When did you last have a bowel movement?' || this does not affect transfusion safety",
   "'Which arm do you prefer for the cuff?' || this does not affect transfusion safety",
   "*'Have you ever had a reaction to a transfusion?'"],
  "Before starting blood, ask about past transfusion reactions, take baseline vital signs, check for fluid overload or breathing problems, and confirm IV size, consent and order.")

q("pre", "Which item must be in place before blood is released for a client?",
  ["A single RN check at the nurses' station || two RNs verify at the bedside",
   "*A signed consent form",
   "A 22-24 gauge IV in the hand || blood needs an 18-20 gauge IV",
   "Vital signs taken after the first hour || baseline vitals are taken within 15 minutes before starting"],
  "Consent must be signed before blood is released. Also confirm a provider order, type and crossmatch, an 18-20 gauge IV and a two-RN bedside check.")

q("admin", "A nurse is about to hang platelets. Which statement by the nurse is correct?",
  ["'Platelets must run slowly over a full 4 hours.' || 4 hours is the limit for packed red cells",
   "'Platelets are kept in the refrigerator until used.' || platelets are stored at room temperature",
   "*'Platelets usually go in over 15 to 30 minutes.'",
   "'Platelets don't need vitals at 15 minutes.' || vitals are checked 15 minutes after any transfusion starts"],
  "Platelets are usually given over 15-30 minutes. Packed red blood cells are started within 30 minutes of pickup and finished within 4 hours.")

q("admin", "Fifteen minutes into a unit of packed red cells, a 66-year-old's vital signs match baseline. When are vital signs checked next?",
  ["Only when the unit is finished || vitals continue hourly",
   "*Every hour until the transfusion is done",
   "Every 4 hours until the transfusion is done || vitals are checked every hour",
   "Only if the client reports a problem || vitals follow a set schedule"],
  "Vital signs are taken before starting, 15 minutes after starting, then every hour until done.")

q("ns", "A nurse is setting up a blood transfusion. Which statement shows correct setup?",
  ["'I'll prime the tubing with the client's D5W.' || only normal saline is used with blood",
   "'I'll spike the blood into dry tubing.' || the Y-tubing is primed with normal saline",
   "'I'll dilute the blood with 0.45% saline.' || only 0.9% normal saline is used with blood",
   "*'I'll prime the Y-tubing with 0.9% normal saline.'"],
  "0.9% normal saline is the only fluid hung with blood. It is used to prime the Y-tubing, keep the IV open in new tubing after a reaction, and flush the line when the blood is done.")

q("ns", "A nursing student is about to inject an IV medication into a hanging unit of blood. What should the nurse do?",
  ["Let the student continue if the dose is small || never mix medications with blood",
   "*Stop the student; only normal saline goes with blood",
   "Have the student inject it into the Y-tubing instead || never mix medications with blood",
   "Have the student dilute it in D5W first || only normal saline is used with blood"],
  "Never mix medications or other solutions with blood; 0.9% normal saline is the only fluid used with a transfusion.")

q("post", "A transfusion ends for a 73-year-old with no reaction. Where do the empty blood bag and tubing usually go?",
  ["Back to the blood bank for testing || this is done after a reaction",
   "They stay in the room for the next unit || they are discarded per policy",
   "*Discarded per policy, usually as biohazard",
   "The tubing is saved and reused || tubing is not reused"],
  "After a transfusion without a reaction, flush the line with normal saline, discard the bag and tubing per policy (usually biohazard), document and watch for delayed reactions. After a reaction they go back to the blood bank.")

q("ahtr", "Eight minutes into a unit of blood, which client statement should make the nurse suspect a serious reaction?",
  ["'Could I have some water, please?' || this is not a reaction sign",
   "'The room feels a bit bright.' || this is not a reaction sign",
   "*'I suddenly feel like something is very wrong.'",
   "'I'd like to watch some TV now.' || this is not a reaction sign"],
  "Sudden anxiety or a feeling of doom can be an early sign of a serious reaction, along with back or flank pain, dark red urine, low blood pressure, chills and fever.")

q("ahtr", "A transfusion is stopped for a 41-year-old with back pain, dark urine and low blood pressure. Which order should the nurse question?",
  ["Normal saline 100-200 mL/hr or a bolus || this is an expected order",
   "*Restart the same unit once the BP improves",
   "Labs to check for DIC || this is an expected order",
   "IV diuretics || this is an expected order"],
  "After a serious reaction with back pain, dark urine and low BP, expect normal saline, IV diuretics, labs for DIC and transfer to the ICU. The same unit is not restarted.")

q("fnh", "A nurse explains fever during a transfusion to a student. Which statement is correct?",
  ["'I'll keep the blood running and give acetaminophen.' || stop the transfusion first",
   "*'A temperature rise of 1°C or more means I stop and assess.'",
   "'After acetaminophen, I can restart without the provider.' || restart only if the provider approves",
   "'Chills alone are not a reason to stop the blood.' || shaking chills are a reason to stop"],
  "Any temperature rise of 1°C (about 2°F) or more, shaking chills, or new headache or malaise means stop and assess; give acetaminophen as ordered and restart only if the provider approves.")

q("allergy", "A client receiving blood suddenly wheezes and the blood pressure drops. Which medication does the nurse expect to give as ordered?",
  ["Furosemide || diuretics are for fluid overload",
   "Acetaminophen || this is given for fever",
   "*Epinephrine",
   "An antihistamine, then restart the unit || this severe reaction is not restarted"],
  "For wheezing, trouble breathing and a BP drop, stop the transfusion, support the airway, give epinephrine as ordered and notify the provider. This reaction can start within seconds to minutes.")

q("lung", "A client has trouble breathing during a transfusion. Which finding points to fluid overload?",
  ["Low blood pressure with a fever || this fits a severe breathing reaction, not overload",
   "Hives with itching on the chest || these are allergic reaction signs",
   "Flank pain with dark red urine || these are signs of a serious reaction, not overload",
   "*Rising blood pressure with distended neck veins"],
  "Fluid overload signs are rising blood pressure, distended neck veins, crackles and shortness of breath: stop the transfusion, sit the client upright, give oxygen and a diuretic as ordered.")

q("delayed", "Before discharge, a 34-year-old who received two units of blood reviews teaching. Which statement shows understanding?",
  ["'Reactions only happen while the blood is running.' || reactions can appear days to weeks later",
   "'Delayed reactions are always more severe than early ones.' || delayed reactions are usually milder",
   "*'I'll call if I get a fever or dark urine in the next few weeks.'",
   "'Itching a week from now is normal and needs no call.' || itching or rash should be reported"],
  "Transfusion reactions can appear days to weeks later and are usually milder; clients should report fever, itching or rash, dark urine and shortness of breath.")

q("steps", "Which sequence of actions for a suspected transfusion reaction is correct?",
  ["*Stop, notify provider, notify blood bank, samples, document, advise",
   "Notify blood bank, stop, samples, notify provider, advise, document || stopping the transfusion is always first",
   "Stop, samples, document, notify provider, advise, notify blood bank || the provider and blood bank are notified before samples",
   "Document, stop, notify provider, advise, samples, notify blood bank || stopping the transfusion is always first"],
  "The order is stop, notify the provider, notify the blood bank, collect samples, document and advise the client.")

q("steps", "A transfusion has been stopped and the provider notified of a suspected reaction. What does the nurse do next?",
  ["Collect urine and blood samples || samples come after notifying the blood bank",
   "*Notify the blood bank",
   "Document the reaction || documentation comes after samples",
   "Advise the client about prevention || this is the last step"],
  "After stopping the transfusion and keeping the line open with normal saline in new tubing, notify the provider, then the blood bank, then collect samples, document and advise the client.")
