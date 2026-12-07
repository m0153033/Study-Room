T = "e5imm"; SET = "20261207"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("cycle", "A nurse groups chemotherapy classes by the cell-cycle phase they act on. Which class acts mostly in S and G1?", [
  "Antimitotics || These disrupt mitosis in G2 and M",
  "Platinum compounds || These cause cell-cycle arrest at G2/M",
  "*Alkylating agents",
  "Topoisomerase inhibitors || These act in S and G2"],
  "Alkylating agents act mostly in S and G1. Antimetabolites act in S phase, antimitotics in G2/M, platinum compounds arrest cells at G2/M, and topoisomerase inhibitors act in S/G2.")

q("types", "A nurse reviews four new admissions to an oncology unit. Which client's cancer does the nurse classify as a carcinoma?", [
  "A cancer that began in the lymph tissue of the neck || That is a lymphoma",
  "A cancer that began in the blood-forming tissue || That is a leukemia",
  "A cancer that began in the soft tissue of the leg || That is a sarcoma",
  "*A cancer that began in the epithelial lining of an organ"],
  "Cancer is classified by the tissue where it starts: carcinoma = epithelial, sarcoma = bone/soft tissue, lymphoma = lymph, leukemia = blood-forming tissue.")

q("why", "A 46-year-old bus driver asks, 'Why can't one big dose of chemo kill all the cancer at once?' Which response is best?", [
  "'A single dose would be too weak to harm any cell.' || Not the reason; timing with cell-cycle phases is",
  "*'Repeated doses reach cells as they move into vulnerable phases.'",
  "'Repeated doses build your immunity against the cancer.' || Chemo is not a vaccine",
  "'Repeated doses keep normal cells from being damaged.' || Normal dividing cells are still harmed"],
  "Chemo is given in cycles so the drug is available as cells grow back and enter susceptible phases of the cell cycle.")

q("tox", "A nurse reviews organ-related chemotherapy adverse effects with a 51-year-old client. Which should be included? " + SATA, [
  "*Liver damage",
  "*Kidney damage",
  "*Lung damage",
  "Increased bone marrow cell production || Chemo suppresses the marrow",
  "Faster hair growth || Chemo causes alopecia"],
  "Chemo destroys rapidly dividing normal cells the same way it destroys cancer cells. Adverse effects include N/V, alopecia, stomatitis, teratogenic effects, neuropathy, liver, kidney and lung damage, and cognitive difficulty.")

q("nadir", "A nursing student explains the chemotherapy nadir to a peer. Which statement needs correction?", [
  "'The nadir is usually about days 10 to 14.' || Accurate",
  "'Infection and bleeding risk peak at the nadir.' || Accurate",
  "*'At the nadir, fever is always an early sign of infection.'",
  "'The CBC is monitored to watch for low counts.' || Accurate"],
  "The nadir (about day 10–14) is when counts are lowest and infection and bleeding risk is greatest. In leukopenia, fever may be a late sign and pus may not form, so monitor closely.")

q("nadir", "A 45-year-old landscaper has a very low platelet count on day 12 after chemotherapy. Which client statement shows understanding of bleeding precautions?", [
  "'I'll keep using my straight razor, just more carefully.' || Use an electric razor",
  "'A firm-bristle brush will clean my gums better.' || Use a soft toothbrush",
  "'I'll rub my injection sites to keep bruises away.' || Apply prolonged pressure; don't massage",
  "*'I'll switch to an electric razor for shaving.'"],
  "At the nadir, bleeding risk is greatest. Use a soft toothbrush and electric razor, small-gauge needles and prolonged pressure, and watch for gum and GI bleeding (melena).")

q("antimet", "A 60-year-old client with rheumatoid arthritis is prescribed methotrexate and asks why she is taking a 'cancer drug.' Which response is accurate?", [
  "*'At lower doses, methotrexate is also used for rheumatoid arthritis.'",
  "'Your arthritis has turned into a type of cancer.' || Not supported; methotrexate has non-cancer uses",
  "'It is an antibiotic that clears infection in your joints.' || It is a folic acid analog",
  "'It is a hormone blocker that protects your joints.' || It is an antimetabolite"],
  "Methotrexate is a folic acid analog antimetabolite that is also used at lower doses for rheumatoid arthritis and psoriasis.")

q("alkyl", "A 33-year-old office manager starting cyclophosphamide asks whether she will lose her hair. Which response is best?", [
  "'Only carmustine causes hair loss, not this drug.' || Alopecia is a listed cyclophosphamide effect",
  "'Hair loss from this drug is permanent.' || The hair grows back",
  "*'Hair loss is likely, and your hair will grow back.'",
  "'This drug never affects the hair follicles.' || Alopecia is a listed effect"],
  "Cyclophosphamide effects include alopecia, severe nausea and vomiting, leukopenia, hyperkalemia, hyponatremia and hemorrhagic cystitis. Tell clients early about hair loss; it grows back.")

q("alkyl", "A nurse is preparing an IV carmustine infusion. Which precaution reflects this drug's properties?", [
  "Give mesna with the dose to protect the bladder || Mesna is given with cyclophosphamide",
  "Expect the lowest counts on days 10 to 14 || Carmustine's critical time is 4–6 weeks",
  "*Check the IV site often, since it can be a vesicant",
  "Check hearing before the dose for ototoxicity || Ototoxicity is a cisplatin effect"],
  "Carmustine is a nitrosourea alkylating agent that crosses the blood-brain barrier, can be a vesicant IV, has a delayed nadir of 4–6 weeks and can cause irreversible pulmonary fibrosis.")

q("vesicant", "A nurse explains possible results of vesicant extravasation to a client. Which should be included? " + SATA, [
  "*Blistering of the skin",
  "*Tissue necrosis",
  "Hemorrhagic cystitis || This is a cyclophosphamide bladder effect",
  "*Tendon or nerve injury if near a joint",
  "Ringing in the ears || Ototoxicity is a cisplatin effect"],
  "A vesicant causes blistering and severe tissue damage if it leaks outside the vein; extravasation can cause necrosis, and near the wrist, antecubital space or other joints, tendon or nerve injury.")

q("vesicant", "During a peripheral carmustine infusion, a 54-year-old client's IV site becomes swollen and painful. Which action should the nurse take FIRST?", [
  "Apply a cold pack to the site || Done later per protocol, after stopping",
  "*Stop the infusion",
  "Prepare a sodium bicarbonate infusion || Done later as ordered, after stopping",
  "Notify the provider || Done right after the infusion is stopped"],
  "Stop the infusion immediately, then notify the provider and follow the drug-specific protocol. For carmustine that is cold therapy and bicarbonate as ordered.")

q("cis", "A client will receive cisplatin over several cycles. How does the nurse expect the CBC to be monitored?", [
  "Only once, after the final treatment || Too late to catch low counts",
  "Only if the client develops a fever || CBC is checked routinely",
  "*Before each treatment and weekly after",
  "Only on the day of each infusion || Counts are lowest on days 18–23"],
  "Monitor the CBC before each cisplatin treatment and weekly after. The critical time for low counts after cisplatin is days 18–23.")

q("cis", "A nurse is caring for four clients receiving cisplatin. Which finding requires the nurse's immediate action?", [
  "Mild nausea starting an hour into the infusion || Expected; antiemetics are given",
  "*Wheezing and low blood pressure during the infusion",
  "Tingling in the toes that began last month || Report, but not an emergency",
  "A question about taking antiemetics at home || Teaching need, not urgent"],
  "Wheezing and hypotension suggest anaphylaxis to platinum; epinephrine should be ready. Cisplatin also causes severe nausea and vomiting about 1 hour into the infusion, ototoxicity, nephrotoxicity, fluid retention and peripheral neuropathy.")

q("doxo", "A client the day after a doxorubicin infusion says her tears look reddish. Which response is best?", [
  "'Your eyes are bleeding; go to the emergency room now.' || Red tears are a temporary drug effect",
  "'This is an allergic reaction to the drug.' || Not an allergic reaction",
  "*'Red tears or urine can happen for a short time after this drug.'",
  "'This means your liver is failing.' || Not a sign of liver failure"],
  "Doxorubicin can cause temporary red urine or tears (red urine for up to 2 days). It is cardiotoxic and a vesicant; monitor cardiac function, the IV site, CBC and liver function.")

q("doxo", "A client completed doxorubicin therapy last year. Which symptoms should the nurse teach the client to report? " + SATA, [
  "*Palpitations",
  "*Shortness of breath",
  "Hair growing back in || Hair loss from doxorubicin is reversible",
  "*Chest pain",
  "Red urine on the day of an infusion || Expected, temporary effect"],
  "Doxorubicin (anthracycline) is cardiotoxic, and heart damage can show up months or years later. Report palpitations, shortness of breath or chest pain.")

q("antimit", "A nursing student asks how vincristine and paclitaxel damage cancer cells. Which answer is accurate?", [
  "'They break DNA bonds and cause abnormal pairing.' || That is how alkylating agents work",
  "'They look like folate and block DNA replication.' || That describes antimetabolites",
  "'They block the enzyme that untangles DNA.' || That describes topoisomerase inhibitors",
  "*'They stop the mitotic spindle during G2 and M.'"],
  "Antimitotics disrupt mitosis during G2 and M phase. Vincristine and paclitaxel stop the mitotic spindle.")

q("antimit", "Ten minutes into a paclitaxel infusion, a 57-year-old client develops flushing, itching and difficulty breathing. What does the nurse recognize?", [
  "*A hypersensitivity reaction",
  "Severe bradycardia || Bradycardia shows as a slow heart rate",
  "Bone marrow suppression || Marrow suppression shows as low counts later",
  "Peripheral neuropathy || Neuropathy shows as numbness and tingling"],
  "Paclitaxel can cause hypersensitivity reactions, severe bradycardia and marrow suppression. The solvent form is premedicated with an antihistamine, a corticosteroid and an H2 blocker to prevent allergic reactions.")

q("topo", "A nurse teaches a client receiving topotecan. Which client statement needs correction?", [
  "'I'll report bleeding gums or new bruises.' || Accurate; watch for thrombocytopenia",
  "'My infection risk is highest around day 12.' || Accurate; neutropenia nadir is about day 12",
  "*'My main risk from this drug is blood clots.'",
  "'Filgrastim is given 24 hours after the infusion ends.' || Accurate timing"],
  "Topotecan, a topoisomerase inhibitor, causes severe bone marrow suppression (neutropenia, thrombocytopenia). Its neutropenia nadir is about day 12; filgrastim is given 24 hours after the infusion is complete. Blood clots are a tamoxifen risk.")

q("horm", "A 63-year-old client taking anastrozole reports muscle aches. Which response is best?", [
  "'Taking estrogen will ease the aches.' || Estrogen opposes the drug's purpose",
  "*'Acetaminophen may be used if your provider approves.'",
  "'Muscle aches mean a blood clot is forming.' || Clot risk is a tamoxifen concern",
  "'Stop the drug until the aches go away.' || Don't stop without the provider"],
  "Anastrozole, an aromatase inhibitor, lowers estrogen production in postmenopausal hormone-sensitive breast cancer. Acetaminophen may be taken for muscle pain if approved; also teach calcium, vitamin D and weight-bearing exercise.")

q("horm", "A 59-year-old client taking tamoxifen calls with sudden weakness on one side of her body. How should the nurse interpret this?", [
  "An expected hot flash that will pass || Not a hot flash",
  "Bone loss, which is tamoxifen's main risk || Bone loss is linked to anastrozole and leuprolide",
  "*A possible stroke from tamoxifen's clot risk",
  "Liver toxicity that needs monthly tests || Liver toxicity is a flutamide concern"],
  "Tamoxifen raises the risk of blood clots (DVT, PE, stroke). Sudden chest pain or one-sided weakness must be reported right away.")

q("target", "A nurse verifies a new order for interferon alfa. In which units does the nurse expect the dose to be written?", [
  "Milligrams || Interferon is not dosed in mg",
  "Milliliters || Interferon is not dosed in mL",
  "Grams || Not the unit used for interferon",
  "*Million units"],
  "Interferon alfa, a biologic response modifier, is dosed in million units (MU), not mg or mL. Watch for flu-like symptoms, mood changes, marrow suppression and liver dysfunction.")

q("hivgoal", "A 25-year-old client is newly started on combination antiretroviral therapy. Which client statement shows understanding of the treatment goal?", [
  "'I want my CD4 count to go down.' || Effective therapy raises CD4",
  "*'I want my viral load to become undetectable.'",
  "'Once I feel fine, I can stop the pills.' || Missed doses cause resistance",
  "'The goal is to cure the virus in a few weeks.' || Therapy does not cure HIV"],
  "Adherence leads to a lower viral load (ideally undetectable), a higher CD4 count and less resistance.")

q("hivgoal", "A nurse reviews the HIV life cycle. Which drug blocks the step that comes right before protease maturation?", [
  "Zidovudine || Blocks reverse transcription, an earlier step",
  "Enfuvirtide || Blocks entry, the first step",
  "*Raltegravir",
  "Ritonavir || Blocks protease maturation itself"],
  "Life cycle order: entry → reverse transcription → integration → protease maturation. Raltegravir is an integrase inhibitor, so it blocks the integration step.")

q("entry", "Maraviroc is ordered for a client whose HIV is not CCR5-tropic. What should the nurse do?", [
  "Give the dose as ordered || The virus must be CCR5-tropic",
  "*Question the order with the provider",
  "Give the dose by subcutaneous injection || Enfuvirtide is the injected drug",
  "Give it only after a CK level returns || CK is checked for raltegravir"],
  "Maraviroc blocks CCR5 co-receptors, so the client's HIV must be confirmed CCR5-tropic before it is started. Monitor for liver injury.")

q("rti", "A client has taken zidovudine for 2 months. Which findings suggest the drug's signature adverse effect? " + SATA, [
  "*Fatigue with a low hemoglobin",
  "Rash with fever and mouth lesions || Rash is a delavirdine effect",
  "*A low neutrophil count",
  "A rising creatine kinase level || Muscle injury is a raltegravir effect",
  "Redness at injection sites || Injection-site reactions are an enfuvirtide effect"],
  "Zidovudine (NRTI) causes severe bone marrow suppression: anemia in 2–4 weeks and neutropenia after about 6 weeks. Monitor hemoglobin and neutrophils monthly.")

q("rti", "A nursing student describes zidovudine and delavirdine. Which statement is accurate?", [
  "*'Both block the reverse transcription step, before integration.'",
  "'Both are given as twice-daily subcutaneous injections.' || That describes enfuvirtide",
  "'Both need CCR5-tropic HIV confirmed before starting.' || That applies to maraviroc",
  "'Both boost levels of other antiretrovirals.' || That describes ritonavir"],
  "Reverse transcriptase inhibitors block conversion of viral RNA into DNA, which comes before integration. Zidovudine is a nucleoside RTI; delavirdine is a non-nucleoside RTI.")

q("pi", "A client has taken ritonavir for several years. Which effects of this drug should the nurse monitor for? " + SATA, [
  "*Rising blood glucose",
  "*Lipid changes",
  "Severe rash as the signature effect || Rash is the delavirdine signature effect",
  "*Lowered bone density",
  "Muscle injury with a high CK || That is a raltegravir effect"],
  "Ritonavir (protease inhibitor) raises glucose and lipids, causes fat redistribution, lowers bone density and has many drug interactions.")

q("pi", "A 44-year-old client taking ritonavir has a new prescription for alprazolam for anxiety. Which action is best?", [
  "Give alprazolam at a different time than ritonavir || Spacing doses doesn't make it safe",
  "Give it, since anxiety drugs don't interact || Ritonavir has many interactions",
  "Hold ritonavir and give alprazolam || Don't stop antiretrovirals",
  "*Clarify the order, since the two are contraindicated"],
  "Ritonavir has many drug interactions; simvastatin, lovastatin, midazolam, alprazolam and St. John's wort are contraindicated with protease inhibitors.")
