T = "e5skin"; SET = "20261129"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("patho", "A 61-year-old retired teacher's biopsy shows skin cancer cells only in the epidermis. She asks why the provider called this good news. Which response by the nurse is best?",
  ["'The epidermis heals faster than any other layer of the body.' || Healing speed is not why invasion depth matters",
   "*'The cancer hasn't reached the dermis, where the blood and lymph vessels are.'",
   "'Cancer in the epidermis is caused by a virus that clears on its own.' || Skin cancer is not a viral infection",
   "'Melanocytes live in the dermis, so they cannot be affected yet.' || Melanocytes are epidermal cells"],
  "Skin cancer is abnormal growth of epidermal cells (squamous cells, basal cells and melanocytes). Once it invades the dermis it can reach blood and lymph vessels and metastasize.")

q("uv", "A 26-year-old tanning salon employee asks which type of ultraviolet ray the tanning beds mainly give off. Which response by the nurse is accurate?",
  ["*'Mostly UVA, which reaches deeper into the skin than UVB.'",
   "'Mostly UVB, the shorter wave that causes most sunburns.' || Tanning beds mainly use UVA",
   "'Mostly UVB, which is present all year and goes the deepest.' || UVA is the year-round, deeper ray",
   "'Mostly UVA, which does not contribute to skin cancer at all.' || Both UVA and UVB contribute to skin cancer"],
  "Tanning beds mainly use UVA. UVA penetrates deeper and is present all year; UVB is shorter and causes sunburn. Both contribute to skin cancer, and tanning beds are a major risk factor.")

q("risk", "The nurse is reviewing a clinic schedule. Which client has a MAJOR risk factor for skin cancer?",
  ["A 38-year-old night-shift worker with brown eyes || Brown eyes and indoor work are not listed risks",
   "A 44-year-old with dark skin who rarely sunburns || Melanin-rich skin without burns is not a listed risk",
   "*A 52-year-old liver transplant recipient on transplant drugs",
   "A 29-year-old who wears a hat and avoids tanning beds || These are protective habits, not risks"],
  "Major risk factors include cumulative UV exposure, tanning beds, immunosuppression such as HIV or transplant medications, personal or family history of skin cancer, chemical exposure and smoking.")

q("precan", "A 31-year-old client with dysplastic nevi syndrome has dozens of moles on her back. Which assessment approach by the nurse is best?",
  ["Measure only the largest mole, since size is the only concern || ABCDE and the ugly duckling sign both matter",
   "*Compare the moles to each other and look for one that looks different",
   "Skip a close look, since atypical moles are expected in this syndrome || More moles raise concern and need monitoring",
   "Count the moles, since having more moles lowers the concern || More moles raise concern"],
  "Dysplastic nevi syndrome is many atypical moles, often familial; more moles raise concern. The ugly duckling sign, a mole that looks different from the person's other moles, is taught for monitoring.")

q("precan", "The nurse documents actinic keratosis on the scalp of a 70-year-old retired lifeguard. Which statements about this finding are accurate? " + SATA,
  ["*It appears as rough, scaly, red-brown patches",
   "*It is found on sun-exposed skin",
   "*It is a precancerous lesion",
   "It looks like a shiny, pearly bump with vessels || That describes basal cell carcinoma",
   "It most often progresses to malignant melanoma || It can progress to squamous cell carcinoma"],
  "Actinic (solar) keratosis is rough, scaly, red-brown patches on sun-exposed skin such as the ears and scalp. It is precancerous and can progress to squamous cell carcinoma.")

q("bcc", "A 73-year-old client says, 'My dermatologist said I have the most common and least aggressive kind of skin cancer.' Which diagnosis is the client describing?",
  ["Malignant melanoma || Melanoma is the most dangerous and highly metastatic type",
   "Squamous cell carcinoma || SCC is more aggressive than BCC",
   "*Basal cell carcinoma",
   "Actinic keratosis || Actinic keratosis is precancerous, not a skin cancer"],
  "BCC is the most common and least aggressive skin cancer; metastasis is rare. It is a smooth, raised, shiny/waxy pink lesion with small visible vessels and is often a sore that doesn't heal.")

q("bcc", "A nursing student is presenting a case of basal cell carcinoma in post-conference. Which statement by the student needs correction?",
  ["'It can have a central depression in the lesion.' || BCC may have a central depression; this is accurate",
   "'It is often a sore that just doesn't heal.' || BCC is often described this way; this is accurate",
   "*'It is the skin cancer most likely to spread.'",
   "'It looks waxy pink with small visible vessels.' || This is the typical BCC look; this is accurate"],
  "BCC is the most common and least aggressive skin cancer, and metastasis is rare. Melanoma is the most likely to metastasize. BCC is a smooth, raised, shiny/waxy pink lesion with small visible vessels that may have a central depression.")

q("scc", "The nurse is teaching a skin cancer class. Which order lists the three skin cancers from LEAST to MOST likely to metastasize?",
  ["Melanoma, squamous cell carcinoma, basal cell carcinoma || This order is reversed",
   "*Basal cell carcinoma, squamous cell carcinoma, melanoma",
   "Squamous cell carcinoma, basal cell carcinoma, melanoma || SCC is more aggressive than BCC",
   "Basal cell carcinoma, melanoma, squamous cell carcinoma || Melanoma is the most metastatic"],
  "BCC is the least aggressive and rarely metastasizes. SCC is more aggressive and more likely to metastasize than BCC. Malignant melanoma is the most dangerous and highly metastatic skin cancer.")

q("scc", "A home health nurse inspects the skin of an 80-year-old client with a history of untreated actinic keratosis. Which sites should the nurse check closely for squamous cell carcinoma? " + SATA,
  ["*The lips",
   "*The ears",
   "*The nose",
   "The soles of the feet || The lips, ears and nose are the common SCC sites",
   "The nail beds of the toes || The lips, ears and nose are the common SCC sites"],
  "Squamous cell carcinoma is a red, thick, scaly lesion that may ulcerate, hurt and bleed. It is common on the lips, ears and nose and can arise from untreated actinic keratosis.")

q("mel", "A 40-year-old with a new melanoma diagnosis asks why his lymph nodes must be checked when his father's basal cell carcinoma never needed that. Which response by the nurse is best?",
  ["'Lymph nodes are checked for every type of skin lesion.' || Node checks are stressed because melanoma spreads easily",
   "'Melanoma rarely spreads, so this is only a formality.' || Melanoma is highly metastatic",
   "'Your melanoma is less aggressive than his basal cell was.' || Melanoma is the most dangerous type",
   "*'Melanoma spreads much more readily, so nodes are checked for spread.'"],
  "Malignant melanoma is the most dangerous and highly metastatic skin cancer; BCC rarely metastasizes. Sentinel lymph node biopsy uses a tracer or dye near the tumor to find the first draining node and check for spread.")

q("mel", "A 45-year-old client is diagnosed with malignant melanoma. Which statements by the nurse are accurate? " + SATA,
  ["*'Early detection and treatment are critical with melanoma.'",
   "*'Your whole skin surface, even areas the sun never reaches, will be checked.'",
   "*'If it spreads, immunotherapy or targeted therapy may be used.'",
   "'Topical fluorouracil cream is the usual first treatment.' || Topical fluorouracil treats actinic keratosis or superficial basal lesions",
   "'Melanoma only develops on skin that gets a lot of sun.' || Melanoma can occur anywhere, including eyes and mucosa"],
  "Malignant melanoma is the most dangerous and highly metastatic skin cancer; early detection and treatment are critical. It can occur anywhere, so the entire skin surface is assessed. Immunotherapy and targeted therapy are used for advanced or metastatic disease.")

q("abcde", "A 34-year-old client's mole is 4 mm, one even brown color, with smooth edges and matching halves, but it has grown from 2 mm over the last 2 months. Which statement about this mole is accurate?",
  ["It is not a concern because it is smaller than 6 mm || A change in size is still a warning sign",
   "*It shows evolving, which is a warning sign to refer",
   "It is not a concern because its color is even || Evolving alone is an ABCDE warning sign",
   "It shows border irregularity, so it needs a biopsy || The edges are smooth; the warning sign is evolving"],
  "ABCDE: Asymmetry, Border irregularity, Color variation, Diameter over 6 mm, Evolving (changing size, shape, color or appearance). Refer for dermatologic evaluation; biopsy determines the lesion type.")

q("abcde", "The nurse teaches a 20-year-old college student the ABCDE guide. Which statements by the student show understanding? " + SATA,
  ["*'B means the edges are ragged, notched or blurry.'",
   "*'D means a mole wider than a pencil eraser.'",
   "*'C means a mole has more than one color in it.'",
   "'A means any mole that appears after age 20.' || A stands for asymmetry",
   "'E means a mole that is the same as it was years ago.' || E means evolving, or changing"],
  "ABCDE: Asymmetry, Border irregularity, Color variation, Diameter over 6 mm (about a pencil eraser), Evolving (changing size, shape, color or appearance).")

q("biopsy", "A 44-year-old's small mole is suspicious for melanoma and can be removed completely. Which biopsy should the nurse expect the provider to plan?",
  ["Shave biopsy of the superficial tissue || Shave removes only superficial tissue",
   "Incisional biopsy of part of the lesion || Incisional is for part of a larger lesion",
   "*Excisional biopsy of the lesion with a margin",
   "Punch biopsy of a cylinder of tissue || Excisional is preferred for suspected melanoma"],
  "Excisional biopsy removes the whole lesion plus a margin of healthy tissue and is preferred for suspected melanoma when size permits. Shave is superficial, punch is a cylindrical sample to a set depth, and incisional removes part of a larger lesion.")

q("local", "The nurse reviews four clients with skin lesions. For which client would the nurse expect laser or radiation treatment to be considered?",
  ["A client with a small basal lesion on the forearm || Laser or radiation is for hard-to-remove areas",
   "*A client with a lesion on the edge of the eyelid",
   "A client who needs skin harvested for a graft || Laser or radiation is not used to harvest grafts",
   "A client with several normal moles on the back || Normal moles are not treated with laser or radiation"],
  "Laser or radiation is used for lesions in hard-to-remove areas, such as around the eyelids, nose or facial nerves, to spare delicate structures.")

q("surg", "The nurse is reviewing four clients' plans. Which client is the most appropriate candidate for curettage and electrodesiccation?",
  ["A client with melanoma that has spread to lymph nodes || Advanced melanoma uses immunotherapy or targeted therapy",
   "*A client with a small basal cell lesion on the arm",
   "A client who needs a node check for melanoma spread || That calls for sentinel lymph node biopsy",
   "A client with a large lesion needing graft closure || That fits wide excision with a flap or graft"],
  "Curettage and electrodesiccation scrapes the lesion and destroys remaining tissue with heat; it is used for basal or squamous cell lesions. Wide excision may need a flap or graft, and sentinel node biopsy checks for melanoma spread.")

q("surg", "A nursing student explains skin cancer procedures to a client's family. Which statement by the student needs correction?",
  ["'Mohs checks each thin layer under a microscope.' || This accurately describes Mohs surgery",
   "'A sentinel node biopsy uses a tracer or a dye.' || This accurately describes sentinel node biopsy",
   "'Curettage scrapes the lesion, then heat is used.' || This accurately describes curettage and electrodesiccation",
   "*'Wide excision takes only the lesion, so no graft.'"],
  "Wide excision removes the lesion plus surrounding tissue, and a flap or skin graft may be needed to close the wound. Mohs removes one thin layer at a time checked under a microscope; sentinel node biopsy uses a tracer or dye.")

q("graft", "A 63-year-old needs a graft to cover a large wound on the back after a wide excision. Which graft would the nurse expect to be meshed to stretch over the area?",
  ["A full-thickness graft of the whole dermis || Full-thickness grafts are stitched in place, not meshed",
   "*A split-thickness graft of epidermis and some dermis",
   "A graft taken only from a cadaver donor || The lecture describes autografts from the client",
   "A cylinder of skin from a punch biopsy || A punch biopsy is a diagnostic sample, not a graft"],
  "A split-thickness graft is epidermis plus superficial dermis and can be meshed to cover a larger area. A full-thickness graft includes the entire epidermis and dermis and is stitched into position.")

q("donor", "On day 4 after a split-thickness graft, a 42-year-old client worries that the thigh donor site is still wet and weeping. Which response by the nurse is best?",
  ["'Wet drainage means infection, so I'll remove the dressing.' || Weeping is expected; the dressing stays on",
   "*'Weeping for about 3 to 5 days is expected before it dries.'",
   "'The drainage means fluid is trapped under your graft.' || Trapped fluid is a graft-site concern, not donor weeping",
   "'A bulky pressure dressing on the thigh will stop it.' || Bulky pressure dressings are for the graft site"],
  "Donor site: wet, weeping drainage for about 3-5 days, then a dry phase; the nonadherent dressing stays in place until it lifts off as it heals; discoloration is expected.")

q("donor", "A 55-year-old client is being discharged after a skin graft with a donor site on the buttock. Which statements by the client show understanding? " + SATA,
  ["*'The donor site may hurt more than the graft does.'",
   "*'The donor site may look discolored for a while.'",
   "*'I'll protect the donor site from sun for about a year.'",
   "'I'll put a bulky pressure dressing over the donor site.' || The bulky pressure dressing is for the graft site",
   "'I'll pull the donor dressing off once it starts to dry.' || The dressing stays until it lifts off as it heals"],
  "Donor site: wet, weeping drainage for about 3-5 days, then a dry phase; the nonadherent dressing stays until it lifts off; discoloration is expected; the donor site is often more painful than the graft site; teach sun protection for about a year.")

q("systemic", "A client with metastatic melanoma is starting a drug that blocks tumor growth signals and new tumor blood-vessel formation. Which type of therapy is this?",
  ["Immunotherapy || Immunotherapy helps the body recognize and attack malignant cells",
   "Photodynamic therapy || PDT is a light-sensitizing agent activated with blue light",
   "*Targeted therapy",
   "Cryosurgery || Cryosurgery freezes the lesion with liquid nitrogen"],
  "Targeted therapy blocks growth signals and/or tumor blood-vessel formation. Immunotherapy helps the body recognize and attack malignant cells and build immune memory. Both are used for advanced or metastatic disease.")

q("promo", "The nurse reviews outdoor plans from four clients. Which plan best follows sun-protection teaching?",
  ["Applies SPF 30 at the door and walks at 1 p.m. || Apply 30 minutes before and avoid 11 a.m.-3 p.m.",
   "*Applies SPF 30 at 8:30 and walks at 9 a.m. in a wide hat",
   "Uses last year's expired SPF 15 for a 10 a.m. hike || Sunscreen has a shelf life; check expiration",
   "Visits a tanning booth first to build a base tan || Avoid tanning booths"],
  "Sun protection: avoid peak sun (about 11 a.m. to 3 p.m.), wear long sleeves, a wide-brimmed hat and sunglasses, avoid tanning booths, apply SPF 15-30 sunscreen about 30 minutes before going out, and check the expiration date.")

q("promo", "The nurse teaches skin self-examination to a 27-year-old dental hygienist. Which instructions should the nurse include? " + SATA,
  ["*Do the exam after a bath or shower",
   "*Use a full-length mirror and a handheld mirror",
   "*Learn what your usual moles look like",
   "Check your skin only once a year on your birthday || 'Birthday suit on your birthday' means a yearly professional exam",
   "Check only the skin that gets the most sun || Assess the whole skin surface"],
  "Do the self-exam after a bath or shower in a well-lit room using full-length and handheld mirrors. Know your usual moles and use ABCDE. 'Check your birthday suit on your birthday' means an annual professional skin check.")
