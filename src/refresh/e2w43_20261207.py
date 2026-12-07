T = "e2w43"; SET = "20261207"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("variation", "A 35-year-old client taking phenytoin for seizures has swollen, overgrown gums. Which statement by the nurse best explains this finding?", [
  "'The gum cells have an abnormal, precancerous structure.' || That describes dysplasia",
  "'The gum tissue is dying from the medication.' || Not hyperplasia",
  "*'The drug causes an increase in normal gum cells.'",
  "'A malignant tumor is growing in the gums.' || Hyperplasia is normal cells"],
  "Hyperplasia is an increased number of normal cells in response to a stimulus, such as gingival hyperplasia from phenytoin or BPH. Dysplasia is abnormal cell structure that may be precancerous.")

q("benign", "A nurse reviews a biopsy report for a 64-year-old client. Which finding suggests the tumor is malignant?", [
  "Cells that adhere tightly to each other || Tight adherence is benign",
  "*Cells with a large nucleus and irregular borders",
  "A tumor surrounded by a capsule || Encapsulation is benign",
  "Cells with a normal (euploid) chromosome number || Euploid is benign"],
  "Malignant cells have irregular borders, no capsule, a large nucleus, loose adherence, aneuploid chromosomes, and can invade and metastasize. Benign tumors have clear borders, are often encapsulated, adhere tightly, are euploid and do not metastasize.")

q("carcino", "A tumor has begun forming new blood vessels to feed its growth. Which description matches this stage of carcinogenesis?", [
  "Initiation, when a carcinogen first alters DNA || Initiation is the DNA change",
  "Promotion, when hormones stimulate cell growth || Promotion is growth stimulation",
  "Metastasis, the first stage of carcinogenesis || Metastasis is the last stage",
  "*Progression, which involves angiogenesis and VEGF"],
  "Carcinogenesis moves from initiation (a carcinogen alters DNA) to promotion (hormones or proteins stimulate growth) to progression (angiogenesis/VEGF) to metastasis.")

q("prevent", "A 46-year-old smoker attends a health fair. Which action is an example of secondary cancer prevention?", [
  "Quitting smoking || That is primary prevention",
  "*Scheduling a screening colonoscopy",
  "Getting the HPV vaccine || That is primary prevention",
  "Wearing sunscreen to avoid UV exposure || That is primary prevention"],
  "Primary prevention keeps cancer from starting: no smoking, HPV vaccine, diet and UV avoidance. Secondary prevention is screening and early detection, such as colonoscopy from 45 every 10 years.")

q("caution", "A 70-year-old retired farmer mentions several changes at his clinic visit. Which report is a CAUTION warning sign that the nurse should follow up?", [
  "Trouble sleeping through the night || Not a CAUTION sign",
  "Mild joint stiffness in the morning || Not a CAUTION sign",
  "*A mole on his back that has changed color",
  "Weight gain since retiring || Not a CAUTION sign"],
  "CAUTION: Change in bowel or bladder habits, A sore that won't heal, Unusual bleeding or discharge, Thickening or lump, Indigestion or difficulty swallowing, Obvious change in a wart or mole, Nagging cough or hoarseness.")

q("tnm", "A client's report reads T2 N0 M0. Which interpretation by the nurse is accurate?", [
  "*No cancer is found in regional lymph nodes or distant sites",
  "The cancer has spread to two distant organs || M0 means no distant metastasis",
  "Two regional lymph nodes contain cancer || N0 means no node involvement",
  "The primary tumor cannot be measured || T2 describes tumor size and extent"],
  "In TNM staging, T is primary tumor size and extent, N is regional lymph nodes, and M is distant metastasis. Higher numbers are more concerning.")

q("surgery", "A 44-year-old woman with a BRCA mutation asks why her surgeon calls her planned mastectomy 'prophylactic.' Which response is accurate?", [
  "'It is done to relieve pain from an advanced tumor.' || That is palliative",
  "*'It removes high-risk tissue before cancer develops.'",
  "'It follows chemotherapy given to shrink the tumor.' || Timing of chemo does not define prophylactic",
  "'It removes a large part of a tumor to ease obstruction.' || That is palliative"],
  "Prophylactic surgery removes high-risk tissue, such as mastectomy with a BRCA mutation. Palliative surgery relieves obstruction, debulks, reduces pain and improves quality of life.")

q("extrad", "A 59-year-old client is receiving external beam radiation to the chest. Which skin-care plan is correct?", [
  "Apply a heating pad to soothe the area || Avoid heat and friction",
  "Use a scented lotion to prevent dryness || Only prescribed unscented lotion",
  "*Wash gently with mild soap and keep the area out of the sun",
  "Scrub away the ink markings after each session || Keep the markings"],
  "With external beam radiation, use mild soap, avoid friction and sun, use only prescribed unscented non-drying lotion, and keep the markings. The client and body fluids are not radioactive; expect dermatitis, fatigue and marrow suppression.")

q("brachy", "A 72-year-old man had permanent prostate seed implants placed. His wife asks whether his urine is dangerous. Which response is accurate?", [
  "'Yes, flush the toilet twice for the next 7 days.' || Urine is not radioactive",
  "'Yes, he must strain his urine from now on.' || Not needed",
  "'He must be isolated at home for a year.' || Not needed",
  "*'No, his urine and stool are not radioactive.'"],
  "Interstitial seed implants give off low radiation that dissipates over months; urine and stool are not radioactive, but close contact with pregnant people should be avoided. Systemic radiation, by contrast, makes body fluids radioactive.")

q("chemo", "A nurse is preparing to care for a client receiving chemotherapy. Which actions are correct? " + SATA, [
  "*Use body-fluid precautions for 48 hours after chemo",
  "*Ensure only trained staff handle chemo, with PPE",
  "Use a peripheral IV to avoid central line risks || A port or central line reduces extravasation",
  "*Expect a port or central line to reduce extravasation injury",
  "Stop body-fluid precautions after 6 hours || Precautions last 48 hours"],
  "Only trained staff handle chemotherapy, with PPE. Body-fluid precautions are used for 48 hours after chemo, and a port or central line helps reduce extravasation injury. Neoadjuvant chemo is before surgery; adjuvant is after.")

q("nadir", "A client whose platelets are low after chemotherapy is planning daily activities. Which plan needs correction by the nurse?", [
  "Shaving with an electric razor || Correct bleeding precaution",
  "*Playing in a weekend flag-football game",
  "Brushing with a soft toothbrush || Correct bleeding precaution",
  "Avoiding straining with bowel movements || Correct bleeding precaution"],
  "Thrombocytopenia needs bleeding precautions: electric razor, soft toothbrush, avoid straining and contact sports. Nadir, the lowest counts, occurs 7-10 days after chemo, with recovery over another 5-7 days.")

q("sideeff", "A 41-year-old client with mouth sores from chemotherapy asks for help. Which nursing action is most appropriate?", [
  "Offer an alcohol-based mouthwash after meals || Avoid alcohol mouthwash",
  "Encourage spicy foods to boost appetite || Irritates the mouth",
  "Suggest brushing firmly to keep sores clean || Not part of mucositis care",
  "*Offer ice pops and a baking-soda rinse"],
  "Mucositis care includes ice or ice pops, frequent oral care, baking-soda rinses and avoiding alcohol mouthwash. For fertility changes, offer sperm or egg banking before treatment.")

q("svc", "A nurse is caring for a client with superior vena cava syndrome. Which order should the nurse question?", [
  "Elevate the head of the bed || Correct SVC care",
  "*Infuse a large IV fluid bolus",
  "Maintain strict intake and output || Correct SVC care",
  "Encourage rest and monitor ABCs || Correct SVC care"],
  "In SVC syndrome a tumor compresses the superior vena cava, most often from lung cancer. Care includes monitoring ABCs, elevating the HOB, rest, strict I&O and avoiding fluid overload.")

q("scc", "A 66-year-old client with metastatic prostate cancer reports new back pain, and spinal cord compression is suspected. Which test does the nurse expect?", [
  "*An MRI of the spine",
  "A plain x-ray of the back || MRI is the gold standard",
  "A lumbar puncture || MRI is the gold standard",
  "An ultrasound of the spine || MRI is the gold standard"],
  "MRI is the gold standard for suspected spinal cord compression. Intervene within 24 hours to prevent paralysis; treatment is surgery, radiation or steroids, with frequent neuro checks.")

q("hypercal", "A client with cancer-related hypercalcemia is receiving rapid IV rehydration. Which medication does the nurse expect to give next?", [
  "Calcium carbonate || Avoid calcium products",
  "Calcitonin alone || Calcium rebounds when used alone",
  "*Furosemide",
  "Potassium chloride || Not part of hypercalcemia treatment"],
  "Hypercalcemia (10.6 or higher) is treated with rapid rehydration, then furosemide, plus bisphosphonates. Calcitonin works fast but is not used alone because of rebound.")

q("tls", "A client receiving chemotherapy has rising potassium and phosphorus levels. Which serious complications is the nurse monitoring for with tumor lysis syndrome? " + SATA, [
  "*Dysrhythmias",
  "*Seizures",
  "*Renal failure",
  "Bone fractures || Not a listed TLS complication",
  "Superior vena cava blockage || That is SVC syndrome"],
  "In tumor lysis syndrome dying cells spill potassium, uric acid and phosphorus, with low calcium, leading to dysrhythmias, seizures and renal failure. Care includes telemetry, IV hydration, a low K/phos renal diet and allopurinol.")

q("siadh", "A client with small-cell lung cancer and SIADH has a falling sodium level. Which nursing actions are appropriate? " + SATA, [
  "*Weigh the client daily",
  "*Track intake and output",
  "Encourage 3-4 quarts of fluid daily || That worsens dilutional hyponatremia",
  "*Restrict fluids as ordered",
  "Give extra free water with meals || That worsens dilutional hyponatremia"],
  "In SIADH, excess ADH causes water retention and dilutional hyponatremia; around 110 mEq/L seizures can occur. Care includes fluid restriction, I&O and daily weights.")

q("neutro", "A client with chemotherapy-related neutropenia feels warm. How should the nurse check the temperature?", [
  "Rectally, for the most accurate reading || No rectal temps in neutropenia",
  "*Orally or by the axillary route",
  "Rectally, then confirm orally || No rectal temps in neutropenia",
  "Skip it until the next scheduled vital signs || Fever must be reported right away"],
  "In neutropenia use oral or axillary temperatures only, and report fever immediately. Neutropenic fever (101°F or higher with ANC under 500) requires two culture sets, then prompt antibiotics.")

