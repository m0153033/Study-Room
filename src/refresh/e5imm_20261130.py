T = "e5imm"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("cycle", "A nurse reviews the cell cycle with a client starting chemotherapy. Which statements about the phases are accurate? " + SATA, [
  "*G1 is when the cell prepares",
  "*S is when the cell makes its DNA",
  "*M is when the cell divides into two",
  "G0 is when the cell copies its DNA || G0 cells rest and do their specialized job",
  "G2 is when the cell divides into two || G2 prepares for mitosis; M divides"],
  "G1 prepares → S makes DNA → G2 prepares for mitosis → M divides. G0 = resting, doing its specialized job.")

q("types", "A client asks how the doctor decides whether a cancer is called a carcinoma, sarcoma, lymphoma or leukemia. Which response is accurate?", [
  "'It depends on how large the tumor has grown.' || Classification is by tissue of origin",
  "*'It depends on the tissue where the cancer starts.'",
  "'It depends on which chemotherapy drug is used.' || The drug doesn't name the cancer",
  "'It depends on whether it has spread to lymph.' || Spread is metastasis, not the type"],
  "Cancer is classified by the tissue where it starts: carcinoma = epithelial, sarcoma = bone/soft tissue, lymphoma = lymph, leukemia = blood-forming tissue.")

q("why", "A client's regimen includes one chemotherapy drug by mouth and two by IV. The client asks why the types and routes are mixed. Which response is best?", [
  "'Mixing routes keeps the drugs from reaching normal cells.' || Normal cells are still harmed",
  "'Mixing routes means you won't need treatment cycles.' || Chemo is still given in cycles",
  "*'Together they hit cancer cells in several cell-cycle phases.'",
  "'Mixing routes lets each drug target only resting G0 cells.' || Drugs hit S, G2 and M phases"],
  "Chemotherapy drugs are combined because different drugs hit different phases of the cell cycle; several types and routes together impact multiple phases.")

q("tox", "A client in the second month of chemotherapy says, 'I keep forgetting appointments and can't focus.' Which response by the nurse is accurate?", [
  "'This means the cancer has spread to your brain.' || Not supported; cognitive difficulty is a chemo effect",
  "'This is an allergic reaction to the chemo drug.' || Not an allergic reaction",
  "'Chemo doesn't affect thinking, so it's unrelated.' || Cognitive difficulty is a listed effect",
  "*'Trouble with thinking can be a chemotherapy effect.'"],
  "Chemo adverse effects include nausea/vomiting, alopecia, stomatitis, teratogenic effects, neuropathy, liver, kidney and lung damage, and cognitive difficulty.")

q("nadir", "A client on day 11 after chemotherapy asks what to eat this week. Which plan should the nurse reinforce?", [
  "*Wash fresh produce well and cook foods properly",
  "Eat raw fruits without washing to keep nutrients || Produce must be washed well",
  "Eat only foods that are served cold || Foods should be cooked properly",
  "Skip washing produce that already looks clean || Wash all fresh produce well"],
  "During the nadir (about day 10–14), follow neutropenic precautions: scrupulous handwashing, avoid ill people, wash fresh fruits and vegetables well and cook foods properly.")

q("nadir", "A client's neutrophils, platelets and hemoglobin are all very low 12 days after chemotherapy. The client asks if the next cycle will go ahead as planned. Which response is accurate?", [
  "'The next dose will be doubled to make up for it.' || Doses aren't increased for low counts",
  "'Low counts never affect the treatment schedule.' || A chemo 'vacation' may be ordered",
  "*'The provider may order a short break from chemo.'",
  "'Your counts are highest now, so it will go ahead.' || Counts are lowest at the nadir"],
  "For severe marrow suppression a chemo 'vacation' and/or filgrastim for severe neutropenia may be ordered. Nadir is about day 10–14.")

q("antimet", "A client receiving high-dose methotrexate asks why leucovorin was added to the plan. Which response is accurate?", [
  "'It protects your bladder from bleeding.' || That is mesna with cyclophosphamide",
  "*'It's a form of folic acid that counters marrow depression.'",
  "'It keeps the drug from leaking out of the vein.' || Not an extravasation treatment",
  "'It protects your heart during treatment.' || Dexrazoxane protects the heart with doxorubicin"],
  "Methotrexate is a folic acid analog. Leucovorin, a reduced form of folic acid, is the antidote for severe bone marrow depression from high-dose methotrexate.")

q("alkyl", "A client receiving cyclophosphamide has a white blood cell count well below normal. How should the nurse interpret this?", [
  "It is caused by hemorrhagic cystitis || Cystitis is a bladder effect, not marrow",
  "It only occurs with carmustine, not this drug || Leukopenia is listed for cyclophosphamide",
  "*Leukopenia is a listed effect of cyclophosphamide",
  "It means the drug leaked outside the vein || Extravasation causes tissue damage, not low WBC"],
  "Cyclophosphamide effects: hemorrhagic cystitis, alopecia, severe nausea and vomiting, leukopenia, hyperkalemia and hyponatremia. Monitor the CBC.")

q("alkyl", "A client is going home after an IV carmustine treatment. Which teaching points are accurate? " + SATA, [
  "*Report any new cough or shortness of breath",
  "*Be most careful about infection 4–6 weeks after each dose",
  "Expect your counts to be lowest on days 10–14 || Carmustine has a delayed 4–6 week nadir",
  "Drink extra fluids to keep your bladder from bleeding || That teaching is for cyclophosphamide",
  "*Pulmonary function tests will be checked during therapy"],
  "Carmustine (nitrosourea) crosses the blood-brain barrier, has a delayed nadir 4–6 weeks after each treatment and can cause irreversible pulmonary fibrosis; listen to breath sounds and monitor pulmonary function tests.")

q("vesicant", "A client is receiving a vesicant through a peripheral IV. Which nursing action BEST helps detect extravasation early?", [
  "Check the IV site once when the bag is finished || Assess the site often during the infusion",
  "*Check the IV site often for pain, swelling or redness",
  "Increase the rate so less time is spent infusing || Speed doesn't prevent leakage",
  "Check the urine color every hour of the infusion || Urine doesn't show extravasation"],
  "Assess the IV site often for pain, swelling or redness. A central line is used when possible. If extravasation is suspected, stop the infusion immediately.")

q("vesicant", "A nursing student asks why extravasation of a vesicant is treated as urgent. Which explanation is accurate?", [
  "'It causes the client's blood counts to drop at once.' || The concern is local tissue damage",
  "'It causes the bladder lining to bleed right away.' || That is hemorrhagic cystitis",
  "'It means the full dose must be repeated right away.' || The concern is tissue injury",
  "*'It can blister skin and cause tissue necrosis.'"],
  "A vesicant causes blistering and severe tissue damage if it leaks outside the vein; extravasation can cause necrosis, and near joints tendon or nerve injury.")

q("cis", "A nurse reviews when blood counts are lowest after different chemotherapy drugs. Which pairing is correct?", [
  "*Cisplatin — days 18–23 after treatment",
  "Carmustine — days 10–14 after treatment || Carmustine's nadir is 4–6 weeks",
  "Topotecan — 4–6 weeks after treatment || Topotecan's nadir is about day 12",
  "Cisplatin — 1 to 2 days after treatment || Cisplatin's critical time is days 18–23"],
  "Critical times for low counts: cisplatin days 18–23; carmustine 4–6 weeks; topotecan neutropenia about day 12; general nadir about day 10–14.")

q("cis", "A nurse finishes teaching a client who is starting cisplatin. Which client statement shows correct understanding?", [
  "'Nausea won't start until about a week later.' || It starts about 1 hour into the infusion",
  "'My urine may turn red for a couple of days.' || That is doxorubicin",
  "*'I'll report any ringing in my ears or muffled hearing.'",
  "'Tingling in my feet is expected, so I won't mention it.' || Peripheral neuropathy should be reported"],
  "Cisplatin is ototoxic and nephrotoxic, causes fluid retention, peripheral neuropathy and severe nausea and vomiting starting about 1 hour after the infusion begins. Assess hearing at baseline and ongoing.")

q("doxo", "A client asks what kind of drug doxorubicin is. Which response is accurate?", [
  "'It's an antibiotic that clears infections during chemo.' || It treats cancer only",
  "*'It's an antitumor antibiotic that disrupts cancer cell DNA.'",
  "'It's a platinum compound that stops cells at G2/M.' || That is cisplatin",
  "'It's a vinca alkaloid that stops the mitotic spindle.' || That is vincristine"],
  "Doxorubicin is an anthracycline antitumor antibiotic that interferes with cancer cell DNA; antitumor antibiotics treat cancer only. It is cardiotoxic and a vesicant.")

q("doxo", "Before a scheduled doxorubicin dose, the nurse reviews the client's data. Which finding should the nurse report before giving the drug?", [
  "The client was diagnosed with breast cancer || Breast cancer is not a contraindication",
  "The client had red urine after the last dose || Red urine for up to 2 days is expected",
  "*Today's CBC shows severe bone marrow suppression",
  "The client is upset about losing her hair || Hair loss is expected and reversible"],
  "Doxorubicin is contraindicated in existing cardiac disorders, existing marrow suppression and after a prior full course of doxorubicin. Monitor cardiac function, CBC and liver function.")

q("antimit", "A nurse reviews the care plan for a client receiving vincristine. Which item should the nurse question?", [
  "Monitor bowel sounds and bowel function || Correct: vincristine causes severe constipation",
  "Check Achilles reflexes and hand/foot strength || Correct: detects neuropathy",
  "*Give a stool softener only after 7 days with no stool",
  "Assess the IV site for extravasation || Correct: vincristine has an extravasation protocol"],
  "Vincristine causes peripheral neuropathy and severe constipation that can lead to ileus or obstruction. Prevent constipation with fluids and ordered stool softeners.")

q("antimit", "A client asks why an antihistamine, a corticosteroid and an H2 blocker are given before the solvent form of paclitaxel. Which response is accurate?", [
  "'They keep your heart rate from slowing.' || Cardiac monitoring is used for bradycardia",
  "'They protect your bladder from bleeding.' || That is mesna with cyclophosphamide",
  "'They keep you from getting constipated.' || Constipation is a vincristine concern",
  "*'They help prevent an allergic reaction.'"],
  "Solvent paclitaxel is premedicated 30 minutes before with an antihistamine, a corticosteroid and an H2 blocker to prevent allergic reactions, then infused over 3 hours with an in-line filter.")

q("topo", "A client is going home after a topotecan infusion. Which instruction is the priority?", [
  "'Report red urine over the next two days.' || Red urine is a doxorubicin effect",
  "'Report any ringing in your ears.' || Ototoxicity is a cisplatin effect",
  "*'Report fever or unusual bleeding right away.'",
  "'Report no bowel movement for 3 days.' || Severe constipation is a vincristine effect"],
  "Topotecan (topoisomerase inhibitor) causes severe bone marrow suppression; watch for neutropenia and thrombocytopenia. Its neutropenia nadir is about day 12.")

q("horm", "A nurse returns calls from four clients on hormonal cancer drugs. Which client should the nurse call FIRST?", [
  "Leuprolide: 'I've been having hot flashes.' || An expected effect",
  "Anastrozole: 'My muscles ache a little.' || Acetaminophen may be used if approved",
  "*Tamoxifen: 'I have sudden chest pain and can't breathe.'",
  "Flutamide: 'When is my next liver test?' || A routine question"],
  "Tamoxifen raises the risk of blood clots (DVT, PE, stroke); sudden chest pain or shortness of breath must be reported right away.")

q("horm", "A postmenopausal client taking anastrozole asks why a bisphosphonate was also prescribed. Which response is accurate?", [
  "'It prevents blood clots from the anastrozole.' || Clots are a tamoxifen risk",
  "*'Anastrozole can thin your bones and raise fracture risk.'",
  "'It protects your liver from anastrozole.' || Liver toxicity is a flutamide risk",
  "'It treats the early hormone flare.' || A flare occurs with leuprolide"],
  "Anastrozole (aromatase inhibitor) lowers estrogen production and can cause osteoporosis; a bisphosphonate may be prescribed for fracture risk. Teach calcium, vitamin D and weight-bearing exercise.")

q("target", "A nurse teaches a client starting interferon alfa. Which client statement needs correction?", [
  "'I may take acetaminophen beforehand if approved.' || Correct: helps flu-like symptoms",
  "'My blood counts and liver tests will be checked.' || Correct: marrow suppression and liver dysfunction",
  "*'Feeling down or sad isn't worth mentioning.'",
  "'Flu-like symptoms are common with this drug.' || Correct: an expected effect"],
  "Interferon alfa (biologic response modifier) can cause flu-like symptoms, mood changes, bone marrow suppression and liver dysfunction. Watch for depression.")

q("hivgoal", "A nurse writes an expected outcome for a client on combination antiretroviral therapy. Which outcome is appropriate?", [
  "The client's CD4 count will decrease within 3 months || CD4 should increase",
  "*The viral load will fall, ideally to undetectable",
  "The client will take the drugs only when symptoms occur || Take exactly as prescribed",
  "The HIV infection will be cured within a few weeks || Therapy does not cure HIV"],
  "Adherence → lower viral load (ideally undetectable), higher CD4 count and less resistance.")

q("hivgoal", "A client on zidovudine and raltegravir asks why two drugs from different classes are needed. Which response is best?", [
  "'Two classes let you skip doses safely.' || Missed doses lead to resistance",
  "'The second drug only treats side effects.' || Both drugs block the virus",
  "'Two classes together will cure the virus.' || Therapy does not cure HIV",
  "*'Each blocks a different step and lowers resistance.'"],
  "Combination therapy uses 2 or more drugs that block different steps of the viral life cycle (entry, reverse transcription, integration, protease maturation), reducing the chance of resistance.")

q("entry", "A client taking maraviroc calls the clinic. Which reports need prompt follow-up? " + SATA, [
  "*A new itchy rash",
  "*Pain in the abdomen",
  "*Yellowing of the eyes",
  "Ringing in both ears || Not a listed maraviroc effect",
  "Red urine after each dose || That is a doxorubicin effect"],
  "Maraviroc blocks CCR5 co-receptors and can cause liver injury; allergic signs like rash often come before liver damage. Report rash, abdominal pain and jaundice.")

q("rti", "A nurse plans care for a client starting zidovudine. Which actions are appropriate? " + SATA, [
  "*Monitor hemoglobin monthly",
  "*Monitor neutrophils monthly",
  "*Expect epoetin alfa if anemia develops",
  "Check creatine kinase for muscle injury || That is raltegravir",
  "Watch for rash as its signature effect || Rash is the delavirdine signature effect"],
  "Zidovudine (NRTI) causes severe bone marrow suppression: anemia in 2–4 weeks, neutropenia after about 6 weeks. Monitor Hgb and neutrophils monthly; epoetin alfa or filgrastim may be given.")

q("rti", "A client has taken delavirdine for 2 months. Which lab finding should concern the nurse MOST?", [
  "A falling hemoglobin || Signature effect of zidovudine",
  "A rising creatine kinase || Signature effect of raltegravir",
  "*Rising liver function test results",
  "A rising INR with warfarin || Linked to flutamide"],
  "Delavirdine (NNRTI) can cause rash, including Stevens-Johnson syndrome, and liver toxicity.")

q("pi", "A client has taken ritonavir for 2 years and says, 'My arms and face are thinner, but my belly is bigger.' How should the nurse interpret this?", [
  "*Fat redistribution, a known ritonavir effect",
  "Muscle injury, which needs a CK level || Muscle injury is a raltegravir effect",
  "Fluid retention leading to pulmonary edema || That is an imatinib effect",
  "A sign the viral load is rising again || Not a viral load sign"],
  "Ritonavir (protease inhibitor) causes fat redistribution (thin arms, legs and face; abdominal fat; buffalo hump), raises glucose and lipids, and has many drug interactions.")

q("pi", "A client takes both ritonavir and raltegravir. Which monitoring should the nurse expect? " + SATA, [
  "*Blood glucose",
  "*Lipid levels",
  "*Creatine kinase",
  "Hearing tests || Ototoxicity is a cisplatin concern",
  "Urine for blood || Hemorrhagic cystitis is a cyclophosphamide concern"],
  "Ritonavir raises glucose and lipids, so these are monitored. Raltegravir (integrase inhibitor) can cause muscle injury with a high CK.")
