T = "e5slera"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

# big
q("big", "A 29-year-old client with SLE says her mother has RA. She asks how their two diseases compare. Which statement by the nurse is accurate?",
  ["*'Both are chronic autoimmune diseases, but lupus can reach many organs.'",
   "'Both diseases mainly target the synovial lining of the joints.' || Only RA mainly targets the synovium; SLE is multisystem",
   "'Lupus is a wear-and-tear disease, while RA is autoimmune.' || Both are autoimmune; neither is wear and tear",
   "'RA spreads to the kidneys, while lupus stays in the joints.' || This is reversed; SLE immune complexes reach the kidneys"],
  "RA and SLE are both chronic systemic autoimmune diseases with flares and remissions. RA mainly attacks the synovium; SLE is a multisystem autoantibody disease with immune complexes in the skin, joints, kidneys, blood, heart, lungs and nervous system.")

# rapatho (HI)
q("rapatho", "A 47-year-old client newly diagnosed with RA asks why her provider wants to control the joint inflammation early. Which explanation by the nurse is best?",
  ["*'Inflamed synovium can become pannus that erodes and scars the joint.'",
   "'Inflamed synovium makes uric acid crystals form inside the joint.' || Crystals are not part of RA; RA targets the synovium",
   "'Inflamed synovium turns into bony spurs on the ends of the fingers.' || Bone spurs fit wear-and-tear OA",
   "'Inflamed synovium lets bacteria spread from the joint into the blood.' || RA is autoimmune, not an infection"],
  "RA targets the synovial lining. Inflamed synovium thickens into pannus that invades and erodes cartilage and bone, and resulting scar tissue can immobilize the joint.")
q("rapatho", "A nursing student is making flash cards on arthritis. Which card about RA is labeled correctly?",
  ["*RA: the most common autoimmune arthritis",
   "RA: the most common arthritis in older adults || That describes OA",
   "RA: degenerative wear and tear of cartilage || That describes OA; RA is inflammatory and autoimmune",
   "RA: damage begins in cartilage, not synovium || RA primarily targets the synovial lining"],
  "RA is inflammatory and autoimmune, targets the synovial lining, and is often symmetric with systemic signs; it is the most common autoimmune arthritis. OA is degenerative wear and tear and the most common arthritis in older adults.")

# rarisk
q("rarisk", "A nurse reviews RA risk factors with a 36-year-old client whose aunt has RA. Which client statement needs correction?",
  ["'Being a woman raises my risk.' || Female sex is an RA risk factor",
   "'My family history raises my risk.' || Family history/genetics is a risk factor",
   "'Smoking is a risk I can change.' || Smoking is a risk factor that can be changed",
   "*'Every RA risk factor can be prevented.'"],
  "RA risk factors include family history/genetics, female sex, smoking and certain environmental exposures. Not every risk can be prevented.")

# ramani
q("ramani", "A nurse is assessing a 42-year-old client with early RA. Which joints does the nurse expect to be involved? " + SATA,
  ["*MCP joints of both hands",
   "*PIP joints of both hands",
   "*Both wrists",
   "*Joints of the feet",
   "A single hip on one side only || RA involvement is symmetric; larger joints come later",
   "Only the distal finger joints, with bony nodes || Bony distal nodes are not the RA pattern"],
  "RA typically causes symmetric involvement of the MCP and PIP joints of the hands, plus the wrists and feet; larger joints can be involved later.")

# raextra
q("raextra", "A 63-year-old client with RA has an enlarged spleen. The nurse suspects Felty syndrome. Which CBC finding fits this suspicion?",
  ["*A low neutrophil count",
   "A high neutrophil count || Felty syndrome includes neutropenia, not a high count",
   "A high red blood cell count || Felty syndrome includes anemia",
   "A high white cell count with fever only || Felty syndrome includes neutropenia"],
  "Felty syndrome is an extra-articular RA manifestation made up of splenomegaly, neutropenia and anemia, along with weight loss and low-grade fever.")

# radx (HI)
q("radx", "A 40-year-old client being evaluated for RA asks why both anti-CCP and RF were drawn. Which response by the nurse is accurate?",
  ["*'Anti-CCP is the most specific RA antibody, and RF is also used.'",
   "'RF is more specific for RA than anti-CCP is, so both are drawn.' || Anti-CCP is the most specific",
   "'Either antibody alone is enough to confirm that you have RA.' || No single test confirms RA",
   "'Both antibodies measure how active the inflammation is.' || ESR and CRP track activity"],
  "No single test confirms RA. Antibodies include anti-CCP (most specific) and RF; ESR and CRP show inflammation and track activity; a CBC checks for anemia; imaging shows joint changes.")
q("radx", "A 52-year-old client with RA has more swollen joints than at the last visit, and her ESR has risen since then. How should the nurse interpret the ESR trend?",
  ["*The inflammation appears to be more active",
   "The RA diagnosis is now confirmed by this result || No single test confirms RA",
   "The client has most likely developed anemia || The CBC checks for anemia",
   "The joint damage is reversing with treatment || A rising ESR shows more inflammation"],
  "ESR and CRP show inflammation and track RA disease activity. No single test confirms RA; the CBC checks for anemia.")

# ranpharm (HI)
q("ranpharm", "A 56-year-old client with RA has stiff hands most mornings and sometimes has a sudden flare with a hot, swollen knee. Which teaching covers both situations?",
  ["*'A warm bath for the stiffness; cold for the hot, swollen knee.'",
   "'Cold for the stiffness; a hot soak for the hot, swollen knee.' || This is reversed",
   "'A hot soak for both the stiffness and the hot, swollen knee.' || Cold is used for acutely hot, swollen joints",
   "'Ice packs for both the stiffness and the hot, swollen knee.' || Moist heat relieves stiffness"],
  "Moist heat, such as a warm tub bath, relieves stiffness without an acute flare. Cold application is the priority for acutely swollen, hot, painful joints.")
q("ranpharm", "A 61-year-old client with RA asks why an occupational therapy referral was made. Which response by the nurse is best?",
  ["*'OT can provide splints and assistive devices to protect your joints.'",
   "'OT will keep you on complete bed rest to protect your joints.' || Bed rest is only for active inflammation; activity is encouraged",
   "'OT will plan high-impact running to strengthen your joints.' || Exercise should be low impact",
   "'OT is used only after joint surgery, not for comfort.' || PT and OT are part of routine RA comfort measures"],
  "RA comfort measures include low-impact exercise and ROM when tolerated, rest during active inflammation, splints and assistive devices, and PT/OT.")

# rameds (HI)
q("rameds", "A 50-year-old client who has taken methotrexate for RA for 4 months calls about new, easy bruising on her arms. Which action by the nurse is best?",
  ["*Report the bruising so blood counts and platelets can be checked",
   "Explain that bruising is expected and needs no follow-up || Easy bruising is a finding to report",
   "Advise taking an extra dose to calm the inflammation || Never adjust the dose; report the bruising",
   "Tell the client to stop all lab work until it fades || Lab monitoring continues on methotrexate"],
  "Methotrexate is a common first-line DMARD. Clients report mouth ulcers, easy bruising, cough or shortness of breath and fever; monitor CBC, liver tests and platelets.")
q("rameds", "A 45-year-old client with RA says, 'Prednisone works so well for my flares. Why do I need methotrexate too?' Which response by the nurse is best?",
  ["*'Steroids ease symptoms, but methotrexate helps limit joint damage.'",
   "'Prednisone will cure your RA if you take it long enough.' || Steroids don't cure RA",
   "'Prednisone protects your bones, so it is the safer long-term drug.' || Long-term steroids cause osteoporosis",
   "'Methotrexate is mainly for pain relief between your flares.' || DMARDs aim to limit inflammation and joint destruction"],
  "DMARDs such as first-line methotrexate aim to limit inflammation and joint destruction, not just relieve pain. Steroids may bridge flares while DMARDs take effect, but they don't replace DMARDs.")

# biologic
q("biologic", "A 53-year-old client with RA takes ibuprofen and is starting etanercept. She asks how the two drugs differ. Which response by the nurse is accurate?",
  ["*'Etanercept is a DMARD that slows the disease; ibuprofen eases symptoms.'",
   "'Ibuprofen is the drug that slows the disease; etanercept eases pain.' || This is reversed",
   "'Both drugs work the same way, so you only need one of them.' || Only etanercept is a DMARD",
   "'Etanercept boosts your immune system to fight the inflammation.' || Biologics suppress the immune system"],
  "DMARDs such as etanercept relieve symptoms and slow disease progression. NSAIDs relieve pain and inflammation but don't prevent progression. Biologics suppress the immune system.")

# ranurse
q("ranurse", "A home health nurse observes a 69-year-old client with RA doing household tasks. Which action shows correct joint protection?",
  ["*Using a jar opener instead of twisting lids by hand",
   "Carrying heavy grocery bags hooked on the fingers || Heavy loads on the fingers stress the joints",
   "Stopping all activity so the joints never wear out || Low-impact movement is encouraged",
   "Starting daily high-impact aerobics for strength || Movement should be low impact"],
  "RA teaching includes energy conservation, joint protection, adaptive equipment and low-impact movement.")

# slepatho
q("slepatho", "A nursing student asks what 'loss of self-tolerance' leads to in SLE. Which answer by the nurse is accurate?",
  ["*The body makes autoantibodies against its own tissues",
   "Bacteria multiply inside the joints and organs || SLE is autoimmune, not infectious",
   "Cartilage wears down faster than normal with age || That describes OA",
   "The synovium thickens into pannus that erodes bone || That describes RA"],
  "In SLE, loss of self-tolerance creates autoantibodies; immune complexes deposit in tissues and cause inflammation.")

# sletrig (HI)
q("sletrig", "A 27-year-old client with SLE had a flare two weeks after starting a new prescription. In which trigger category does the nurse place this event?",
  ["*Environmental: certain medications",
   "Genetic: HLA-DR2 and HLA-DR3 variants || Genes are not a recent event",
   "Hormonal: estrogen || The event was a new medication",
   "Not a known lupus trigger || Certain medications are a known trigger"],
  "SLE results from genetics (HLA-DR2, HLA-DR3 variants) plus environmental triggers (UV light, infections, certain medications) and hormones (estrogen).")
q("sletrig", "A nurse is explaining what combines to cause SLE. Which factors should the nurse include? " + SATA,
  ["*HLA-DR2 and HLA-DR3 gene variants",
   "*Environmental triggers such as UV light",
   "*Hormones such as estrogen",
   "Cartilage wear and tear over time || That describes OA",
   "A high-purine diet || Not an SLE trigger"],
  "SLE results from genetics (HLA-DR2, HLA-DR3 variants) plus environmental triggers (UV light, infections, certain medications) and hormones (estrogen).")

# ravsle (HI)
q("ravsle", "A nursing student asks why a client with SLE can develop protein in the urine while a client with RA usually does not. Which explanation by the nurse is accurate?",
  ["*'SLE immune complexes deposit in the kidneys; RA centers on the synovium.'",
   "'RA pannus protects the kidneys, but SLE has no pannus.' || Pannus is a joint process and doesn't protect organs",
   "'SLE pannus spreads from the joints and erodes the kidneys.' || Pannus forms in RA, not SLE",
   "'RA is a wear-and-tear disease that never reaches organs.' || RA is autoimmune, not wear and tear"],
  "RA attacks the synovial membrane and forms pannus that erodes cartilage and bone. SLE forms autoantibodies and immune complexes that inflame many organs, including the skin, kidneys, joints and blood vessels.")
q("ravsle", "Client A has RA and Client B has SLE. Which assessment focus best matches each disease process?",
  ["*A: joint erosion and deformity; B: organ involvement such as kidneys",
   "A: kidney damage from immune complexes; B: joint erosion from pannus || This is reversed",
   "A and B: joint erosion and deformity as the main concern || SLE joint disease usually isn't erosive",
   "A and B: kidney damage as the main concern for both || RA centers on the synovium"],
  "RA forms pannus that erodes cartilage and bone, causing narrowing, erosions and deformity. SLE forms immune complexes that inflame many organs; its joint disease isn't usually erosive, and organ damage, especially the kidneys, is the major concern.")

# sleskin (HI)
q("sleskin", "A nurse reviews summer plans with four clients who have SLE. Which client is following photosensitivity teaching?",
  ["*A client who uses sun protection and limits direct sun on a hike",
   "A client who uses a tanning bed to prepare for a beach trip || Avoid tanning beds",
   "A client who sunbathes to help dry out her facial rash || Extra sun can trigger a flare",
   "A client who spends long afternoons in direct sun at the pool || Avoid excess sun"],
  "Photosensitivity is common in SLE; avoid excess sun, use sun protection and avoid tanning beds to prevent flares.")
q("sleskin", "A 23-year-old client with SLE has a malar rash and patchy hair loss and says she hates how she looks. Which nursing actions are appropriate? " + SATA,
  ["*Provide gentle skin care",
   "*Explore her body-image concerns",
   "*Reinforce sun protection to prevent flares",
   "Scrub the rash firmly each day || Skin care should be gentle",
   "Suggest a tanning bed to blend the rash || Tanning beds can trigger flares"],
  "SLE skin findings include malar rash, photosensitivity, discoid lesions, alopecia and oral or nasal ulcers. Offer gentle skin care, address body-image concerns, and teach sun protection and avoiding tanning beds.")

# sleorgan
q("sleorgan", "A nurse reviews the labs of a 34-year-old client with SLE who has new bruising. The platelet count is low. How should the nurse interpret this?",
  ["*Thrombocytopenia is a known blood finding of SLE",
   "Polycythemia is the expected SLE blood pattern || SLE causes low counts, not polycythemia",
   "The low platelets point to RA rather than SLE || Cytopenias are SLE blood findings",
   "Low platelets are unrelated to lupus || Thrombocytopenia occurs with SLE"],
  "SLE blood involvement includes anemia, leukopenia and thrombocytopenia. Nervous system findings include headache, seizures and cognitive or mood changes.")

# slerenal (HI)
q("slerenal", "A 31-year-old client with SLE asks which home check would best help catch kidney trouble early. Which response by the nurse is best?",
  ["*'Track your blood pressure and daily weight for any rise.'",
   "'Track your grip strength in both hands each morning.' || Grip strength doesn't detect kidney involvement",
   "'Track how much hair you lose each week.' || Hair loss is a skin finding",
   "'Track how many minutes your joints stay stiff.' || Joint stiffness doesn't detect kidney involvement"],
  "Lupus nephritis presents with proteinuria, hematuria, edema, hypertension and rising creatinine. Renal function and vital signs are the priority; monitor BP, weight and edema.")
q("slerenal", "A nursing student describes lupus nephritis during a care conference. Which statement by the student needs correction?",
  ["'It can show up as protein and blood in the urine.' || Accurate: proteinuria and hematuria",
   "'Edema and high blood pressure can be signs.' || Accurate: edema and hypertension",
   "'It can progress to kidney failure needing dialysis.' || Accurate",
   "*'Concentrated urine is its only warning sign.'"],
  "Lupus nephritis presents with proteinuria, hematuria, edema, hypertension and rising creatinine; it can progress to kidney failure needing dialysis or transplant and needs prompt evaluation.")

# sledx (HI)
q("sledx", "A 28-year-old client with suspected SLE has a positive ANA and a positive anti-Smith. How should the nurse interpret the anti-Smith result?",
  ["*It adds specificity for SLE beyond the ANA result",
   "It points to RA rather than SLE || Anti-CCP is the most specific RA antibody",
   "It is more sensitive than ANA, so ANA is not needed || Anti-Smith is less sensitive than ANA",
   "It confirms that lupus is affecting the kidneys || A kidney biopsy confirms lupus nephritis"],
  "ANA is often positive in SLE but not diagnostic alone. Anti-Smith is more specific but less sensitive than ANA; anti-dsDNA is also more specific and helps assess activity. A kidney biopsy confirms lupus nephritis.")
q("sledx", "A 30-year-old client with SLE asks why a CBC is part of her lupus workup. Which response by the nurse is accurate?",
  ["*'It checks for blood-cell abnormalities that lupus can cause.'",
   "'It confirms whether lupus is affecting your kidneys.' || A kidney biopsy confirms lupus nephritis",
   "'It is the most specific antibody test for lupus.' || Anti-dsDNA and anti-Smith are more specific antibodies",
   "'It diagnoses lupus by itself without other tests.' || No single test diagnoses SLE"],
  "In SLE, the CBC checks for blood-cell abnormalities. Urinalysis, creatinine and BUN check kidney involvement; a kidney biopsy confirms lupus nephritis; anti-dsDNA and anti-Smith are more specific antibodies.")

# slemeds (HI)
q("slemeds", "A 37-year-old client who takes hydroxychloroquine for SLE reports new blurred vision. Which action by the nurse is best?",
  ["*Report it, since the drug can cause retinal changes",
   "Explain that blurred vision is an expected lupus finding || Vision changes on this drug need follow-up",
   "Advise doubling the dose to prevent the next flare || Never adjust the dose; report the change",
   "Tell the client eye exams are no longer needed || Eye exams are needed about every 6 months"],
  "Hydroxychloroquine can cause retinal changes, so vision exams are needed about every 6 months; it reduces flare frequency.")
q("slemeds", "A 32-year-old client with SLE who took naproxen for mild joint aches now has moderate-to-severe disease. Which medication does the nurse anticipate being added?",
  ["*Mycophenolate mofetil, an immunosuppressant",
   "A second NSAID to replace naproxen || NSAIDs are for mild joint symptoms",
   "Oseltamivir to calm the immune response || Oseltamivir is not an SLE drug",
   "Belimumab to raise B-lymphocyte activity || Belimumab decreases B-lymphocyte activity"],
  "SLE drugs: NSAIDs for mild joint symptoms, hydroxychloroquine, corticosteroids for active or organ-threatening disease, and immunosuppressants (azathioprine, mycophenolate mofetil, cyclophosphamide) for moderate-to-severe disease.")

# slenurse (HI)
q("slenurse", "The husband of a 44-year-old client with SLE who takes mycophenolate mofetil says she has had new headaches and seems confused since yesterday. Which action by the nurse is best?",
  ["*Assess further and report the new neurologic changes promptly",
   "Explain that confusion is a normal effect of being tired || New neurologic changes are reported",
   "Advise her to rest in the sun to improve her mood || Sun exposure can trigger flares",
   "Suggest stopping her medicine until she feels clearer || Don't stop medicines without guidance"],
  "SLE monitoring includes BP, weight and edema, I&O and urine findings, temperature and infection signs, and new neurologic changes.")
q("slenurse", "A 21-year-old college student with SLE says her lupus always flares during final exams. Which intervention by the nurse is best?",
  ["*Teach stress management and help her plan rest periods",
   "Encourage her to push through fatigue to finish strong || Rest and pacing help prevent flares",
   "Suggest skipping her medicines during exam weeks || Treatment adherence prevents flares",
   "Advise outdoor study breaks in the midday sun || Sun exposure can trigger flares"],
  "SLE flare prevention includes sun protection, adequate rest and activity pacing, stress management, treatment adherence and keeping lab follow-ups.")
