T = "e2w41"; SET = "20261207"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("path", "A 35-year-old carpenter smashes his thumb with a hammer. Which substances released by the injured cells start the pain signal? " + SATA, [
  "Enkephalins || The brain releases these as natural painkillers",
  "*Bradykinins",
  "*Prostaglandins",
  "Serotonin || The brain releases this as a natural painkiller",
  "*Substance P"],
  "Injured cells release substance P, bradykinins, histamine and prostaglandins, which stimulate nociceptors; the impulse travels to the spinal cord and then the brain. Serotonin, enkephalins and endorphins are the brain's natural painkillers.")

q("inflam", "A 16-year-old soccer player has a bruised shin that is red and warm but not yet swollen. Which change in the inflammatory response explains these two findings?", [
  "Sensitized nerve endings || These cause pain",
  "Increased capillary permeability || This causes swelling and edema",
  "*Dilation of blood vessels at the injury",
  "Release of natural painkillers || These reduce pain, not cause redness"],
  "In inflammation, vasodilation causes redness and warmth, increased capillary permeability causes swelling and edema, and sensitized nerve endings cause pain.")

q("cox1", "A 45-year-old office worker takes aspirin daily. She asks why it can cause stomach ulcers. Which explanation by the nurse is accurate?", [
  "'It increases platelet aggregation in the stomach wall.' || COX-1 inhibitors decrease platelet aggregation",
  "*'It removes the prostaglandin protection of the stomach lining.'",
  "'It narrows the blood vessels that feed the stomach.' || Vasoconstriction is a COX-2 effect",
  "'It damages the liver, which then irritates the stomach.' || Liver damage is the acetaminophen danger"],
  "Prostaglandins protect the gastric mucosa by stimulating mucus. COX-1 inhibitors such as aspirin remove that protection, causing GI ulcer and bleeding; they also decrease platelet aggregation and can cause kidney dysfunction.")

q("cox2", "A 66-year-old retired teacher taking celecoxib calls the clinic. Which report is the priority for follow-up?", [
  "Mild stomach upset after breakfast || Less urgent than signs of stroke",
  "Stiffness in the knees each morning || Expected arthritis symptom",
  "Feeling tired after a long walk || Not a listed COX-2 danger",
  "*Sudden trouble speaking and a drooping face"],
  "COX-2 inhibitors such as celecoxib increase platelet aggregation and cause vasoconstriction, leading to hypertension, clots, MI and stroke.")

q("apap", "A 29-year-old graduate student takes acetaminophen for a fever. Which statement describes where and how this drug works?", [
  "*It acts in the CNS, blocking spinal pain pathways and acting on the hypothalamus",
  "It blocks COX-1 in the stomach and decreases platelet aggregation || That describes COX-1 inhibitors",
  "It decreases capillary permeability to reduce swelling || That describes glucocorticoids",
  "It binds opioid receptors in the brain and GI tract || That describes opioid agonists"],
  "Acetaminophen works only in the CNS: it blocks spinal pain pathways and acts on the hypothalamus to reduce fever. It does not reduce inflammation; the maximum daily dose is 4,000 mg and the main danger is hepatotoxicity.")

q("opioid", "A 52-year-old client after abdominal surgery received tramadol. Which statement about this drug's effect on breathing is accurate?", [
  "'It suppresses breathing more often than other opioids.' || It is described as rare",
  "'It cannot affect breathing at all.' || It is rare, not impossible",
  "*'Slowed breathing from suppression of the brainstem is rare.'",
  "'Slowed breathing is its most common side effect.' || It is described as rare"],
  "Tramadol activates opioid receptors, but suppression of brainstem respiratory centers is described as rare. Opioid agonists in general cause sedation, hypotension, respiratory depression, euphoria and constipation.")

q("nalox", "A nursing student is asked to explain the difference between morphine and naloxone. Which statement is correct?", [
  "'Both drugs bind the opioid receptor to cause a response.' || Naloxone blocks the response",
  "'Morphine blocks the receptor; naloxone activates it.' || This reverses the roles",
  "'Naloxone works by blocking COX enzymes, not receptors.' || Naloxone binds opioid receptors",
  "*'Morphine binds to cause a response; naloxone binds to block it.'"],
  "An agonist binds a receptor to cause a response (morphine, fentanyl, hydromorphone). An antagonist such as naloxone binds the receptor to block or reverse the response.")

q("gout", "A 58-year-old truck driver with gout asks what causes the crystals in his joint. Which explanation by the nurse is accurate?", [
  "'Prostaglandins build up and harden in the joint.' || Gout crystals are uric acid",
  "*'Purines break down into uric acid, which forms crystals in the joint.'",
  "'Too little uric acid lets calcium settle in the joint.' || Gout involves excess uric acid",
  "'Substance P collects and crystallizes in the joint.' || Substance P stimulates nociceptors"],
  "Purines break down into uric acid, which deposits as crystals in joint spaces, especially the big toe. High-purine foods include red meat, organ meat, beer and seafood.")

q("allo", "A 63-year-old client with gout starts allopurinol. Which statement shows the client understands the teaching?", [
  "'I'll cut back on water so I don't retain fluid.' || Fluids should be increased",
  "'This medicine works by blocking COX-1.' || It decreases uric acid",
  "*'I'll drink more fluids to help prevent kidney stones.'",
  "'This medicine raises my uric acid level.' || It decreases uric acid"],
  "Antihyperuricemics such as allopurinol decrease uric acid. More uric acid excreted by the kidneys raises the risk of uric acid renal stones, so teach increased fluid intake.")

q("gluco", "A 39-year-old client with an inflamed joint asks how prednisone reduces swelling. Which explanation by the nurse is accurate?", [
  "'It increases capillary permeability to drain fluid.' || It decreases capillary permeability",
  "'It stimulates histamine release to calm the joint.' || It prevents histamine release",
  "'It works only in the brain to block pain signals.' || That describes acetaminophen",
  "*'It mimics cortisol and decreases capillary permeability.'"],
  "Glucocorticoids mimic cortisol, prevent release of leukotrienes, prostaglandins and histamine, and decrease capillary permeability, reducing pain, inflammation and edema.")

q("taper", "A nurse is teaching a 44-year-old client who has taken prednisone for a year. Why must the drug be tapered rather than stopped suddenly?", [
  "*'Your body's own steroid production is suppressed and needs time to recover.'",
  "'Stopping suddenly causes uric acid kidney stones.' || That is an allopurinol concern",
  "'Stopping suddenly raises blood sugar and blood pressure.' || Adrenal crisis causes hypoglycemia and hypotension",
  "'Tapering prevents stomach ulcers and bleeding.' || That is a COX-1 inhibitor concern"],
  "Long-term glucocorticoids suppress endogenous production, so abrupt withdrawal causes adrenal crisis with hypotension, hypoglycemia, fever, confusion and vomiting. Taper slowly.")
