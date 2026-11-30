T = "e5skin"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

# patho
q("patho", "A nursing student asks which epidermal cells produce melanin. Which answer by the nurse is correct?",
  ["Squamous cells in the outer layer || Squamous cells form the outer layer but don't make melanin",
   "Basal cells in the lower epidermis || Basal cells are in the lower epidermis but don't make melanin",
   "*Melanocytes",
   "Cells of the dermis || Melanocytes are epidermal cells"],
  "The epidermis contains squamous cells (outer layer), basal cells (lower epidermis) and melanocytes, which make melanin. Skin cancer is abnormal growth of these epidermal cells.")

# uv
q("uv", "A client says, 'I only need sunscreen in summer, since that's when I burn.' Which response by the nurse is best?",
  ["'You're right; UV (ultraviolet) rays are only present in summer.' || UVA is present all year",
   "*'UVA rays are present all year and penetrate deeper.'",
   "'Only sunburn-causing rays lead to skin cancer.' || Both UVA and UVB contribute",
   "'UVB rays are the deeper rays seen in winter.' || UVB is shorter and causes sunburn"],
  "UVB is shorter and causes sunburn; UVA penetrates deeper and is present all year. Both contribute to skin cancer.")

# risk
q("risk", "A nurse is screening clients at a health fair. Which client has the MOST risk factors for skin cancer?",
  ["A 50-year-old with dark brown eyes who works indoors || Few listed risk factors",
   "*A 29-year-old kidney transplant recipient who smokes",
   "A 45-year-old with no sunburn history who wears hats || Protective behavior lowers risk",
   "A 38-year-old with few moles and no family history || Few listed risk factors"],
  "Major risk factors include cumulative UV (ultraviolet) exposure, tanning beds, immunosuppression such as transplant medications, personal or family history of skin cancer, chemical exposure and smoking. Skin cancer is increasingly seen in younger adults.")

# precan (HI)
q("precan", "A 67-year-old farmer has rough, scaly, red-brown patches on the tops of both ears. Why is follow-up for these patches important?",
  ["*They can progress to squamous cell carcinoma",
   "They are an early form of melanoma || Actinic keratosis can progress to SCC (squamous cell carcinoma)",
   "They mean the client has dysplastic nevi syndrome || That syndrome is many atypical moles",
   "They show cancer has already reached the dermis || They are precancerous"],
  "Actinic (solar) keratosis is rough, scaly, red-brown patches on sun-exposed skin such as the ears and scalp; it is precancerous and can progress to squamous cell carcinoma.")

q("precan", "A 26-year-old whose mother and sister have many atypical moles asks what to watch for. Which teaching by the nurse is best?",
  ["'Only moles on sun-exposed areas need checking.' || All moles are monitored",
   "'Having many moles lowers your concern.' || More moles raise concern",
   "*'Look for any mole that looks different from your others.'",
   "'Atypical moles are not linked to family history.' || Dysplastic nevi syndrome is often familial"],
  "Dysplastic nevi syndrome is many atypical moles, often familial; more moles raise concern. The ugly duckling sign (a mole that looks different from the person's other moles) is taught for monitoring.")

# bcc (HI)
q("bcc", "The nurse notes a shiny, pink, raised lesion with tiny visible blood vessels and a small dip in the center on a client's cheek. Which skin cancer does this most resemble?",
  ["Squamous cell carcinoma || SCC is red, thick and scaly and may ulcerate",
   "*Basal cell carcinoma",
   "Malignant melanoma || Melanoma is assessed with ABCDE",
   "Actinic keratosis || Actinic keratosis is rough, scaly, red-brown patches"],
  "Basal cell carcinoma is a smooth, raised, shiny/waxy pink lesion with visible small vessels; it may have a central depression and is often a sore that doesn't heal. Refer for dermatologic evaluation and biopsy.")

q("bcc", "A client with a confirmed superficial basal cell carcinoma asks about treatment choices. Which options might the nurse expect? " + SATA,
  ["*Curettage and electrodesiccation",
   "*Topical fluorouracil",
   "*Dermatologic evaluation and biopsy",
   "Standard chemotherapy as first-line care || Chemotherapy is for cancers that don't respond to other therapies",
   "No treatment, since it rarely spreads || BCC still needs evaluation, biopsy and treatment"],
  "Curettage and electrodesiccation is used for basal or squamous cell lesions, Mohs removes thin layers until no cancer cells remain, and topical fluorouracil treats actinic keratosis or superficial basal lesions. BCC rarely metastasizes but still needs treatment.")

# scc (HI)
q("scc", "A 74-year-old has a thick, red, scaly sore on the lower lip that sometimes bleeds and hurts. Which skin cancer does this finding suggest?",
  ["Basal cell carcinoma || BCC is smooth, shiny and waxy pink",
   "*Squamous cell carcinoma",
   "Dysplastic nevi syndrome || That syndrome is many atypical moles",
   "Actinic keratosis || AK is rough, scaly, red-brown patches"],
  "Squamous cell carcinoma is a red, thick, scaly lesion that may ulcerate, hurt and bleed; it is common on the lips, ears and nose. Refer for dermatologic evaluation; biopsy determines the lesion type.")

q("scc", "A client asks how squamous cell carcinoma compares with basal cell carcinoma. Which statement by the nurse is accurate?",
  ["'Squamous cell is the most common and least aggressive.' || That describes BCC",
   "'Both are equally likely to spread.' || SCC is more likely to metastasize than BCC",
   "*'Squamous cell is more aggressive and more likely to spread.'",
   "'Squamous cell is the most dangerous skin cancer.' || Melanoma is the most dangerous"],
  "SCC (squamous cell carcinoma) is more aggressive and more likely to metastasize than BCC (basal cell carcinoma). Malignant melanoma is the most dangerous and highly metastatic skin cancer.")

# mel (HI)
q("mel", "A client with a history of melanoma asks why the nurse is checking inside the mouth and between the toes. Which response is best?",
  ["'Melanoma only appears where the sun hits.' || Melanoma can occur anywhere",
   "*'Melanoma can occur anywhere, so we check all of your skin.'",
   "'We are looking for actinic keratosis.' || AK appears on sun-exposed skin",
   "'This is routine for basal cell carcinoma.' || The whole-skin check is emphasized for melanoma"],
  "Melanoma can occur anywhere, including the eyes and mucosal surfaces, not just sun-exposed skin, so the entire skin surface is assessed.")

q("mel", "A client with melanoma is scheduled for a sentinel lymph node biopsy. Which explanation by the nurse is accurate?",
  ["'The lesion is removed one thin layer at a time.' || That describes Mohs surgery",
   "'The tumor is frozen with liquid nitrogen.' || That describes cryosurgery",
   "*'A tracer or dye finds the first node the tumor drains to.'",
   "'A light-activated drug destroys the tumor.' || That describes photodynamic therapy"],
  "Sentinel lymph node biopsy uses a tracer or dye near the tumor to find the first draining node and check whether melanoma has spread.")

# abcde (HI)
q("abcde", "A client says, 'The edges of this mole look blurry and notched.' Which ABCDE letter does this finding represent?",
  ["Asymmetry || Asymmetry means one half doesn't match the other",
   "*Border irregularity",
   "Color variation || Color variation is multiple colors within the mole",
   "Evolving || Evolving is a change over time"],
  "ABCDE: Asymmetry, Border irregularity, Color variation, Diameter over 6 mm (about a pencil eraser), Evolving (changing size, shape, color or appearance).")

q("abcde", "The nurse is examining a client's moles. Which findings are ABCDE warning signs? " + SATA,
  ["*A mole larger than a pencil eraser",
   "*A mole whose halves do not match",
   "*A mole that has changed shape this year",
   "A mole that is uniformly dark brown || D means diameter, not darkness",
   "A small mole with smooth, even edges || Smooth edges are not a warning sign"],
  "ABCDE: Asymmetry, Border irregularity, Color variation, Diameter over 6 mm (about a pencil eraser), Evolving. D stands for diameter over 6 mm, not darkness.")

# biopsy
q("biopsy", "A client has a large lesion, and the provider plans to remove only part of it for diagnosis. Which biopsy type is this?",
  ["Excisional biopsy || Excisional removes the whole lesion plus a margin",
   "Shave biopsy || Shave removes superficial tissue",
   "Punch biopsy || Punch takes a cylindrical sample to a set depth",
   "*Incisional biopsy"],
  "Incisional biopsy removes part of a larger lesion. Shave is superficial, punch is a cylindrical sample to a set depth, and excisional removes the whole lesion plus a margin.")

# local
q("local", "A client had photodynamic therapy this morning for actinic keratosis. Which discharge instruction is most important?",
  ["*'Avoid sunlight for about 48 hours.'",
   "'Expect a pale, white scar by tonight.' || A pale scar is an expected effect of cryosurgery",
   "'Apply ice packs to freeze the area.' || Freezing describes cryosurgery",
   "'Spend time outdoors to activate the drug.' || Sunlight should be avoided"],
  "Photodynamic therapy uses a light-sensitizing agent activated with blue light; avoid sunlight for about 48 hours. Redness, pain and swelling can occur.")

# surg (HI)
q("surg", "A client is having a skin cancer removed in stages, with each thin layer checked under a microscope before more is taken. Which procedure is this?",
  ["Wide excision || Wide excision removes the lesion plus surrounding tissue at once",
   "*Mohs surgery",
   "Curettage and electrodesiccation || That scrapes the lesion and uses heat",
   "Sentinel lymph node biopsy || That finds the first draining node"],
  "Mohs micrographic surgery removes one thin layer at a time and checks it under a microscope until no cancer cells remain.")

q("surg", "After a wide excision of a melanoma on the back, a client asks why a skin graft is planned. Which response by the nurse is accurate?",
  ["'The graft replaces the lymph nodes that were removed.' || A graft covers the wound",
   "*'A large area of tissue was removed, so a graft may be needed to close it.'",
   "'Grafts are used after every curettage procedure.' || Curettage does not require a graft",
   "'The graft is used to check the layers under a microscope.' || That describes Mohs"],
  "Wide excision removes the lesion plus surrounding tissue and may need a flap or skin graft to close the wound. Sentinel node biopsy checks for melanoma spread.")

# graft
q("graft", "A client asks why the split-thickness donor site on the thigh will still be able to sweat and grow hair. Which response is accurate?",
  ["*'Only the epidermis and upper dermis were taken, so follicles and sweat glands remain.'",
   "'The full thickness of skin was taken, then replaced.' || A full-thickness graft takes the entire dermis",
   "'New follicles grow back from the graft site.' || The donor site keeps its own follicles",
   "'Donor skin came from another person.' || An autograft is the client's own skin"],
  "A split-thickness graft is epidermis plus superficial dermis, harvested with a dermatome, and can be meshed; its donor site keeps follicles and sweat glands. Thigh and buttock are common donor areas.")

# donor (HI)
q("donor", "One day after a skin graft to the forearm, the nurse sees a fluid-filled bulge under the graft. What is the nurse's best action?",
  ["Document it as an expected finding || Trapped fluid keeps the graft from adhering",
   "*Report it, since trapped fluid can keep the graft from adhering",
   "Remove the bulky dressing to let it air out || The pressure dressing stays about 3-5 days",
   "Lower the arm below the heart || The graft site is elevated"],
  "Graft site care: bulky pressure dressing for about 3-5 days, immobilize and elevate, monitor color, vascularization and adherence, and watch for blood or fluid trapped under the graft that keeps it from adhering.")

q("donor", "A client 2 days after a split-thickness graft says the thigh donor site hurts more than the graft site and asks to peel off the dressing. Which response by the nurse is best?",
  ["'Peel it off now so the area can dry out.' || The dressing stays until it lifts off",
   "*'More pain here is common; the dressing stays until it lifts off.'",
   "'Pain at the donor site means it's infected.' || The donor site is often more painful",
   "'We'll change it to a bulky pressure dressing.' || A bulky pressure dressing is for the graft site"],
  "Donor site: wet, weeping drainage for about 3-5 days, then a dry phase; the nonadherent dressing stays until it lifts off; discoloration is expected; it is often more painful than the graft site. Treat pain.")

# systemic
q("systemic", "A client with metastatic melanoma asks how immunotherapy works. Which explanation is accurate?",
  ["'It freezes tumor cells with liquid nitrogen.' || That describes cryosurgery",
   "*'It helps your body recognize and attack cancer cells.'",
   "'It blocks blood vessels from forming in the tumor.' || That describes targeted therapy",
   "'It removes the cancer one layer at a time.' || That describes Mohs surgery"],
  "Immunotherapy helps the body recognize and attack malignant cells and build immune memory. Targeted therapy blocks growth signals and/or tumor blood-vessel formation. Both are used for advanced or metastatic disease.")

# promo (HI)
q("promo", "A lifeguard asks how to use sunscreen during a shift. Which instruction by the nurse is correct?",
  ["'Apply once in the morning; it lasts all day.' || Reapply every 2 hours",
   "'Apply right as you walk out the door.' || Apply about 30 minutes before going out",
   "*'Reapply often, at least every 2 hours, especially after swimming.'",
   "'Last year's bottle is fine; sunscreen doesn't expire.' || Sunscreen has a shelf life"],
  "Apply SPF (sun protection factor) 15-30 sunscreen about 30 minutes before going out, reapply every 2 hours and more often when swimming or sweating, and check the expiration date.")

q("promo", "The nurse tells a client to 'check your birthday suit on your birthday.' What does this mean?",
  ["Do a self skin exam only once a year || Self-exams check usual moles regularly",
   "*Get a professional skin exam once a year",
   "Use a tanning booth before birthday events || Tanning booths should be avoided",
   "Replace sunscreen bottles every birthday || The saying refers to an annual skin exam"],
  "'Check your birthday suit on your birthday' means an annual professional skin check. Know your usual moles and use ABCDE; self-exam is done after a bath or shower in a well-lit room with full-length and handheld mirrors.")
