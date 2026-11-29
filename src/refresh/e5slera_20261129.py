T = "e5slera"; SET = "20261129"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("big", "A nurse is writing one teaching point that fits both a client with RA and a client with SLE. Which statement should the nurse use?",
 ["'The joint lining is the main target of your disease.' || The synovium is the main target in RA, not SLE",
  "*'Your disease is chronic and may flare and then quiet down.'",
  "'Immune complexes in your kidneys are the main concern.' || Immune complexes in many organs describe SLE",
  "'Your disease comes from wear and tear on the joints.' || Neither is degenerative; that describes OA"],
 "RA and SLE are both chronic systemic autoimmune diseases with flares and remissions. RA mainly attacks the synovium; SLE is a multisystem autoantibody disease with immune complexes in many organs.")

q("rapatho", "An imaging report for a 51-year-old client with RA describes thickened, inflamed synovial tissue growing into the cartilage of the wrist. Which term should the nurse recognize?",
 ["Rheumatoid nodule || Nodules are firm lumps under the skin",
  "*Pannus",
  "Discoid lesion || Discoid lesions are an SLE skin finding",
  "Bone spur || Bone spurs fit wear-and-tear OA"],
 "Pannus is thickened, inflamed synovial tissue that invades and erodes cartilage and bone; resulting scar tissue can immobilize the joint.")

q("rapatho", "A 72-year-old has osteoarthritis and his 34-year-old daughter has RA. The daughter asks how her disease differs. Which response by the nurse is accurate?",
 ["'Yours is degenerative wear and tear, like your father's.' || OA is wear and tear; RA is inflammatory and autoimmune",
  "'Yours is the most common arthritis seen in older adults.' || OA is the most common arthritis in older adults",
  "*'Yours is autoimmune, often symmetric, and can cause systemic signs.'",
  "'Yours starts with cartilage thinning, then bone rubs on bone.' || RA starts with inflamed synovium"],
 "RA is inflammatory and autoimmune, often symmetric with systemic signs, and is the most common autoimmune arthritis. OA is degenerative wear and tear and the most common arthritis in older adults.")

q("rarisk", "A nurse takes a history from a 39-year-old woman with new joint pain. Which findings are risk factors for RA? " + SATA,
 ["*She is female",
  "*Her sister has RA",
  "*She smokes a pack a day",
  "She eats a high-purine diet || A high-purine diet is not an RA risk factor",
  "She sprained an ankle last year || Past injury is not a listed RA risk factor"],
 "RA risk factors include family history/genetics, female sex, smoking and certain environmental exposures. Not every risk can be prevented.")

q("ramani", "A 62-year-old with advanced RA has marked ulnar deviation and cannot button her blouse or open her pill bottles. Which area of function is the joint destruction most directly affecting?",
 ["Kidney function || Joint deformity does not reflect kidney involvement",
  "*Self-care and mobility",
  "Vision and hearing || Joint deformity does not affect the senses",
  "Swallowing safety || Aspiration risk is not an RA joint concern"],
 "Later RA can cause ulnar deviation, swan-neck and boutonniere deformities. Joint destruction can limit self-care and mobility.")

q("raextra", "A nurse is reviewing extra-articular findings of RA with a student. Which statements are accurate? " + SATA,
 ["*Felty syndrome includes splenomegaly and neutropenia",
  "*Dry eyes and dry mouth suggest Sjogren syndrome",
  "*Chronic inflammation raises heart disease risk",
  "A butterfly rash is a common RA finding || The malar (butterfly) rash is an SLE finding",
  "Pannus grows into and blocks the coronary arteries || Heart risk comes from inflammation and drug effects"],
 "Systemic RA findings include fatigue, low-grade fever, weight loss, rheumatoid nodules, anemia and dry eyes and mouth (Sjogren syndrome). Felty syndrome is splenomegaly, neutropenia and anemia. Heart disease risk rises from chronic inflammation plus side effects of drugs like methotrexate and steroids.")

q("radx", "A 41-year-old client's anti-CCP comes back positive. She asks, 'What does that tell you?' Which response by the nurse is best?",
 ["'It shows how active the inflammation is from week to week.' || ESR and CRP track activity",
  "*'It's the most specific antibody for RA, used with other findings.'",
  "'It confirms lupus, so the joint pain is from SLE.' || Anti-dsDNA and anti-Smith are SLE antibodies",
  "'It confirms RA by itself, so no other tests are needed.' || No single test confirms RA"],
 "Anti-CCP is the most specific antibody for RA. No single test confirms RA; history, exam, joint pattern, inflammatory markers, antibodies and imaging are combined.")

q("radx", "A nurse reviews the order set for a 36-year-old being evaluated for RA. Which items belong in the RA workup? " + SATA,
 ["*Rheumatoid factor",
  "*CRP level",
  "*Hand imaging",
  "Anti-Smith antibody || Anti-Smith is an SLE antibody",
  "Kidney biopsy || Kidney biopsy confirms lupus nephritis"],
 "RA diagnosis combines history, exam, joint pattern, inflammatory markers (ESR, CRP), antibodies (anti-CCP is most specific; RF), a CBC for anemia and imaging. Anti-Smith and kidney biopsy belong to the SLE workup.")

q("ranpharm", "A 58-year-old client with RA wakes with stiff hands but no swelling or heat and wants to make breakfast. Which suggestion by the nurse is best first?",
 ["*'A warm tub bath first may loosen your stiff joints.'",
  "'Put ice packs on your hands every hour this morning.' || Cold is for acutely hot, swollen joints",
  "'Stay in bed until the stiffness goes away completely.' || Bed rest is not the measure for stiffness",
  "'Keep your hands still so the joints are not harmed.' || Movement is encouraged when tolerated"],
 "Moist heat, such as a warm tub bath, relieves stiffness without an acute flare. Cold application is for acutely swollen, hot, painful joints.")

q("ranpharm", "A nurse supervises an assistive staff member caring for a client with RA whose knees are acutely hot, swollen and painful. Which action by the staff member requires the nurse to step in?",
 ["Placing cold packs on the swollen knees || Cold is the priority for acutely hot, swollen joints",
  "Helping the client rest the inflamed knees || Rest is appropriate during active inflammation",
  "*Wrapping the hot knees in a heating pad",
  "Positioning a splint to support a joint || Splints support inflamed joints"],
 "Cold is the priority comfort measure for acutely swollen, hot, painful joints; moist heat is for stiffness without a flare. Rest during active inflammation, and splints and assistive devices support the joints.")

q("rameds", "A 55-year-old client has taken methotrexate for RA for 3 months and calls about a new dry cough and shortness of breath. Which action by the nurse is best?",
 ["Explain that a cough is an expected effect of the drug || Cough or shortness of breath must be reported",
  "Advise the client to double the next dose for relief || Never adjust the dose; report the symptoms",
  "*Report the cough and shortness of breath to the provider",
  "Tell the client to rest and call back in a few weeks || These symptoms need prompt reporting"],
 "Methotrexate is a common first-line DMARD. Clients report mouth ulcers, easy bruising, cough or shortness of breath and fever or other signs of infection; monitor CBC, liver tests and platelets.")

q("rameds", "A nurse is explaining the roles of RA medications to a client. Which statements are accurate? " + SATA,
 ["*NSAIDs ease pain and swelling but don't slow the disease",
  "*Methotrexate is a common first-line DMARD",
  "*A steroid injected into a joint can give local relief",
  "Prednisone can take the place of a DMARD long term || Steroids don't replace DMARDs",
  "Ibuprofen prevents joint destruction over time || NSAIDs don't prevent progression"],
 "NSAIDs relieve pain and inflammation but don't prevent disease progression. DMARDs such as first-line methotrexate aim to limit inflammation and joint destruction. Intra-articular steroid injections give local relief; steroids don't replace DMARDs.")

q("biologic", "A 48-year-old client with RA is due for an etanercept dose and reports a temperature of 101 F with chills. Which action by the nurse is best?",
 ["Give the dose, since fever is expected with this drug || Fever may signal infection on an immune suppressant",
  "*Report the fever to the provider promptly",
  "Give the dose and recheck the temperature next week || Fever needs prompt reporting",
  "Tell the client to skip lab work until the fever ends || Lab monitoring should not be skipped"],
 "Biologics such as etanercept and JAK inhibitors suppress the immune system, so fever or other signs of infection are reported. Lab monitoring continues.")

q("ranurse", "A home health nurse visits a 71-year-old client with long-standing RA. Which areas should the nurse assess? " + SATA,
 ["*Ability to perform ADLs",
  "*Range of motion and mobility",
  "*Emotional impact of the disease",
  "Visual acuity as the main focus || Visual acuity alone is not the RA priority",
  "Aspiration risk at each meal || Aspiration is not an RA priority"],
 "RA priority assessments include pain, stiffness and swelling, range of motion and mobility, ability to perform ADLs, and emotional impact and medication tolerance. Monitor for infection, medication toxicity and progressive disability.")

q("slepatho", "Which sequence best describes how tissue damage develops in SLE?",
 ["Synovium thickens, pannus forms, then cartilage erodes || That is the RA process",
  "Cartilage wears thin, then bone rubs on bone || That is degenerative OA",
  "*Self-tolerance is lost, autoantibodies form, immune complexes deposit and inflame",
  "Bacteria enter the blood, then lodge in the kidneys || SLE is autoimmune, not an infection"],
 "In SLE, loss of self-tolerance creates autoantibodies; immune complexes deposit in tissues such as the kidneys, skin, joints and blood vessels and cause inflammation.")

q("sletrig", "A nurse is sorting SLE triggers into categories for a care plan. Which trigger belongs in the hormonal category?",
 ["UV light || UV light is an environmental trigger",
  "Infections || Infections are an environmental trigger",
  "*Estrogen",
  "Certain medications || Medications are an environmental trigger"],
 "SLE results from genetics (HLA-DR2 and HLA-DR3 variants) plus environmental triggers (UV light, infections, certain medications) and hormones (estrogen).")

q("sletrig", "A nurse is preparing a lupus awareness flyer for a community center. Which statements belong on the flyer? " + SATA,
 ["*Women carry a higher burden of SLE",
  "*Black/African American and Hispanic clients carry a higher burden",
  "*UV light from the sun or tanning beds can trigger lupus",
  "Men over 80 carry the highest burden of SLE || Women, Black and Hispanic clients carry more burden",
  "Cold weather alone is the main cause of lupus || Cold weather is not a listed trigger"],
 "Women, Black/African American clients and Hispanic clients carry a higher burden of SLE. Triggers include genetics (HLA-DR2, HLA-DR3), UV light, infections, certain medications and estrogen. Teach sun protection and avoiding tanning beds.")

q("ravsle", "A 32-year-old client with SLE and joint pain is surprised that her hand x-rays show no erosions. She asks if the diagnosis is wrong. Which response by the nurse is best?",
 ["'Lupus never involves the joints, so it must be RA.' || SLE does cause joint symptoms",
  "*'That's expected; lupus joint disease usually isn't erosive like RA.'",
  "'Lupus forms pannus later, so erosions will show soon.' || Pannus forms in RA, not SLE",
  "'No erosions means your lupus is cured now.' || SLE is chronic with flares and remissions"],
 "RA attacks the synovial membrane and forms pannus that erodes cartilage and bone, causing narrowing, erosions and deformity. SLE forms immune complexes that inflame many organs; its joint disease isn't usually erosive.")

q("ravsle", "A nurse is building a concept map that contrasts RA and SLE. Which pairings of disease and process are correct? " + SATA,
 ["*RA: pannus erodes cartilage and bone",
  "*SLE: immune complexes inflame skin, kidneys and vessels",
  "*RA: joint-space narrowing, erosions and deformity",
  "SLE: synovium thickens into pannus || Pannus is an RA process",
  "RA: immune complexes deposit mainly in the kidneys || That describes SLE"],
 "RA attacks the synovial membrane and forms pannus that erodes cartilage and bone, causing narrowing, erosions and deformity. SLE forms autoantibodies and immune complexes that inflame many organs, including the skin, kidneys, joints and blood vessels.")

q("sleskin", "A 33-year-old client with SLE is attending her sister's outdoor summer wedding. Which statement by the client shows understanding of photosensitivity?",
 ["'I'll use a tanning bed first so I won't burn.' || Avoid tanning beds",
  "'Some extra sun should help fade my rash.' || Extra sun can trigger a flare",
  "*'I'll use sun protection and limit direct sun.'",
  "'Sunlight has no effect on my lupus at all.' || Photosensitivity is common in SLE"],
 "Photosensitivity is common in SLE; avoid excess sun, use sun protection and avoid tanning beds to prevent flares.")

q("sleskin", "A nurse performs a skin and mucosal assessment on a 28-year-old client with SLE. Which findings are consistent with SLE? " + SATA,
 ["*A red rash over the cheeks and bridge of the nose",
  "*Ulcers inside the nose",
  "*Discoid lesions",
  "Rheumatoid nodules near the elbow || Rheumatoid nodules are an RA finding",
  "Ulnar deviation of the fingers || Ulnar deviation is an RA deformity"],
 "SLE skin and mucosal findings include the malar (butterfly) rash, photosensitivity, discoid lesions, alopecia and oral or nasal ulcers.")

q("sleorgan", "A 30-year-old client with SLE says her fingers turn white and numb when she holds a cold drink. Which SLE finding should the nurse document?",
 ["Felty syndrome || Felty syndrome is an RA finding",
  "*Raynaud phenomenon",
  "Sjogren syndrome || Sjogren syndrome causes dry eyes and mouth",
  "Swan-neck deformity || Swan-neck deformity is an RA joint deformity"],
 "SLE cardiopulmonary and vascular findings include pleuritis or pleural effusion, pericarditis, Raynaud phenomenon and vasculitis.")

q("slerenal", "A 34-year-old client with SLE has gained 2 kg in 3 days, has puffy ankles and a BP of 158/96. Which action by the nurse is best?",
 ["Elevate the legs and recheck at next month's visit || These signs need prompt evaluation",
  "Apply cold packs and teach joint rest || These are not joint findings",
  "*Report possible lupus nephritis to the provider promptly",
  "Encourage more sun to help with fluid loss || Sun can trigger SLE flares"],
 "Lupus nephritis presents with proteinuria, hematuria, edema, hypertension and rising creatinine; it is the SLE red flag that needs prompt evaluation and can progress to kidney failure.")

q("slerenal", "A nurse explains to a client with SLE why lupus nephritis is called the red flag. Which statements are accurate? " + SATA,
 ["*It can progress to kidney failure",
  "*Dialysis or transplant may be needed",
  "*It can show as protein and blood in the urine",
  "It always clears up without any treatment || It needs prompt evaluation",
  "Its only sign is more concentrated urine || Signs include proteinuria, hematuria, edema and hypertension"],
 "Lupus nephritis presents with proteinuria, hematuria, edema, hypertension and rising creatinine. It can progress to kidney failure needing dialysis or transplant, so it needs prompt evaluation.")

q("sledx", "Which SLE antibody is often positive in lupus but cannot diagnose the disease by itself?",
 ["Anti-dsDNA || Anti-dsDNA is more specific and helps assess activity",
  "*ANA",
  "Anti-Smith || Anti-Smith is more specific than ANA",
  "Anti-CCP || Anti-CCP is the most specific antibody for RA"],
 "ANA is often positive in SLE but not diagnostic alone. Anti-dsDNA and anti-Smith are more specific; anti-Smith is less sensitive than ANA.")

q("sledx", "Which lab pattern would the nurse expect in a client during an active SLE flare?",
 ["Rising C3/C4 with a positive anti-CCP || Complement drops in active SLE; anti-CCP is for RA",
  "*Positive anti-dsDNA with falling C3/C4",
  "Normal complement with a negative ANA || This pattern does not suggest active SLE",
  "Positive RF with rising C3/C4 levels || RF is an RA antibody; complement drops"],
 "Anti-dsDNA is more specific for SLE and helps assess activity; complement (C3/C4) may drop during active disease.")

q("slemeds", "A nurse is reviewing an SLE medication plan. Which pairings of drug and monitoring are correct? " + SATA,
 ["*Hydroxychloroquine: regular eye exams",
  "*NSAIDs: GI and kidney adverse effects",
  "*Cyclophosphamide: blood counts and infection",
  "Belimumab: watch for rising B-lymphocyte activity || Belimumab decreases B-lymphocyte activity",
  "Corticosteroids: used only for mild joint aches || Steroids are for active or organ-threatening disease"],
 "Hydroxychloroquine can cause retinal changes, so vision exams are needed about every 6 months. NSAIDs need GI and kidney monitoring. Immunosuppressants such as cyclophosphamide need monitoring of blood counts, infection and organ toxicity. Belimumab decreases B-lymphocyte activity.")

q("slemeds", "A 29-year-old client with SLE takes ibuprofen for mild joint aches and asks why her kidney labs are watched. Which response by the nurse is best?",
 ["'Ibuprofen protects the kidneys from lupus damage.' || NSAIDs carry kidney adverse effects",
  "*'Lupus can already harm the kidneys, and NSAIDs can too.'",
  "'Kidney labs check how well the drug eases joint pain.' || Kidney labs watch for adverse effects",
  "'Kidney labs are needed only with hydroxychloroquine.' || NSAIDs need GI and kidney monitoring"],
 "NSAIDs are used for mild SLE joint symptoms; monitor GI and kidney adverse effects because SLE already threatens the kidneys.")

q("slenurse", "A 36-year-old client with SLE takes azathioprine and asks why the nurse wants her to check her temperature at home. Which response by the nurse is best?",
 ["'Fever is the main sign that your kidneys are failing.' || Kidney signs are edema, BP and urine changes",
  "'Temperature checks show how well your rash is healing.' || Temperature is checked for infection",
  "*'Your medicine raises infection risk, so report any fever.'",
  "'A low fever can be ignored unless it lasts a month.' || Fever on immunosuppression is reported promptly"],
 "Immunosuppressive drugs raise infection risk, so fever in a client with SLE on immunosuppression is reported promptly and infection precautions are reinforced.")

q("slenurse", "A nurse reviews the habits of a 40-year-old client with SLE. Which behaviors show effective flare prevention? " + SATA,
 ["*She keeps her medicine schedule even on good days",
  "*She plans rest breaks during her workday",
  "*She keeps every lab follow-up visit",
  "She skips labs when she feels well || Keep lab follow-ups",
  "She pushes through fatigue to build stamina || Rest and activity pacing prevent flares"],
 "SLE flare prevention includes sun protection, adequate rest and activity pacing, stress management, treatment adherence and keeping lab follow-ups.")
