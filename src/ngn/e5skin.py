T = "e5skin"
CASES = {
  "skin_a": {"title": "Changing mole on the upper back", "tabs": [
     ["Nurses' notes", "1000: A 36-year-old client comes to the dermatology clinic because a partner noticed a mole on the upper back has changed. "
      "The client reports using a tanning bed twice a week for several years and states a parent was treated for skin cancer. "
      "The client works indoors at a bank, has brown eyes and takes no daily medications."],
     ["Skin assessment", "Upper back mole: 8 mm across (larger than a pencil eraser); one half does not match the other; edges notched and blurry; "
      "shades of brown, black and red. Partner reports it has grown and darkened over the last 3 months. "
      "Other moles: 3 mm, round, one even tan color, smooth edges."],
     ["Vital signs", "T 36.8 °C (98.2 °F) · HR 76 · RR 16 · BP 122/78 · SpO2 99% on room air"]]},
}
Q = [
  # ---- Case study: clinical judgment steps 1-6 ----
  {"type": "highlight", "c": "abcde", "case": "skin_a",
   "q": "Highlight the findings in this summary of the nurse's note that require follow-up.",
   "text": "Client [[*uses a tanning bed twice a week]], [[works indoors at a bank]] and has [[brown eyes]]. "
           "A [[*parent was treated for skin cancer]]. Takes [[no daily medications]]. "
           "The upper back mole is [[*8 mm across with notched edges]] and [[*has grown over the last 3 months]].",
   "r": "Tanning beds and a family history of skin cancer are major risk factors, and a diameter over 6 mm, border irregularity "
        "and evolving are ABCDE warning signs. Brown eyes and indoor work are not listed risk factors, and taking no "
        "transplant medications means no immunosuppression risk."},
  {"type": "cloze", "c": "abcde", "case": "skin_a",
   "q": "Complete the sentence about the upper back mole.",
   "text": "Using the ABCDE guide, the mole's 8 mm size meets {0}, the halves that do not match show {1}, and the growth over 3 months shows {2}.",
   "opts": [
     ["*D: diameter over 6 mm",
      "D: darkness of the mole || D stands for diameter over 6 mm (about a pencil eraser), not darkness.",
      "B: border irregularity || Border refers to ragged, notched or blurry edges, not size."],
     ["C: color variation || Color variation means more than one color in the mole, not mismatched halves.",
      "*A: asymmetry",
      "E: evolving || Evolving means changing size, shape, color or appearance, not mismatched halves."],
     ["D: diameter over 6 mm || Diameter is the size at one point in time; change over time is evolving.",
      "A: asymmetry || Asymmetry means one half does not match the other half.",
      "*E: evolving"]],
   "r": "ABCDE: Asymmetry (one half doesn't match the other), Border irregularity, Color variation, Diameter over 6 mm "
        "(about a pencil eraser) and Evolving (changing size, shape, color or appearance)."},
  {"type": "mc", "c": "mel", "case": "skin_a",
   "q": "Based on the client's findings, which concern should the nurse treat as the priority?",
   "opts": [
     "*Possible malignant melanoma, the most dangerous and highly metastatic skin cancer",
     "Possible basal cell carcinoma, which rarely spreads to other areas || Basal cell carcinoma is a shiny, waxy pink lesion with small visible vessels, not a mole with mixed colors and irregular edges.",
     "Possible actinic keratosis, a precancerous lesion on sun-exposed skin || Actinic keratosis is rough, scaly, red-brown patches such as on the ears and scalp, not a changing mole.",
     "A normal mole that needs no further follow-up from the clinic || The mole shows several ABCDE warning signs, so it needs dermatologic evaluation and biopsy."],
   "r": "An irregular mole with mixed colors that is larger than 6 mm and changing shows ABCDE warning signs. Malignant melanoma "
        "is the most dangerous and highly metastatic skin cancer, so early detection and treatment are critical."},
  {"type": "sata", "c": "abcde", "case": "skin_a",
   "q": "Which actions should the nurse include in the client's plan of care? Select all that apply.",
   "opts": [
     "*Refer the client for dermatologic evaluation and biopsy",
     "*Assess the entire skin surface, including the eyes and mucosal surfaces",
     "*Teach the client to avoid tanning booths",
     "Remove the mole with cryotherapy during this visit || A new, changing lesion is referred for evaluation; biopsy determines its type before treatment.",
     "Recheck the mole in one year if it keeps growing || Waiting delays care; early detection and treatment are critical.",
     "Tell the client that the mole is a melanoma || Only a biopsy determines the lesion type."],
   "r": "After finding a new, changing lesion, the nurse refers it for dermatologic evaluation, since biopsy determines the type, "
        "and assesses the whole skin; melanoma can occur anywhere, including the eyes and mucosal surfaces. Tanning beds are a "
        "major risk factor, so avoiding tanning booths is part of sun-protection teaching."},
  {"type": "mc", "c": "biopsy", "case": "skin_a",
   "q": "The provider plans to remove the entire mole plus a margin of healthy skin. The client asks why the provider will not just shave off the top. Which response by the nurse is best?",
   "opts": [
     "*'Taking the whole mole with a margin is preferred when melanoma is suspected.'",
     "'A shave biopsy reaches deeper tissue than the one being planned.' || A shave biopsy removes only superficial tissue.",
     "'Only part of the mole is needed to find out what type it is.' || Removing part of a larger lesion is an incisional biopsy; this plan removes the whole mole.",
     "'The whole mole is removed mainly to improve how the area looks.' || The biopsy is done to determine the lesion type, not for appearance."],
   "r": "An excisional biopsy removes the whole lesion plus a margin of healthy tissue and is preferred for suspected melanoma "
        "when size permits. Shave removes superficial tissue, punch takes a cylindrical sample and incisional removes part of a larger lesion."},
  {"type": "matrix", "c": "mel", "case": "skin_a",
   "q": "The biopsy confirms malignant melanoma, and the client is scheduled for a wide excision and a sentinel lymph node biopsy. After teaching, indicate whether each client statement shows understanding or needs more teaching.",
   "cols": ["Shows understanding", "Needs more teaching"],
   "rows": [
     ["'A tracer or dye will show the first lymph node the tumor drains to.'", 0, "Sentinel lymph node biopsy uses a tracer or dye near the tumor to find the first draining node."],
     ["'You will check all of my skin, even inside my mouth.'", 0, "Melanoma can occur anywhere, including mucosal surfaces, so the entire skin surface is assessed."],
     ["'A flap or skin graft may be needed to close the wound.'", 0, "Wide excision removes the lesion plus surrounding tissue and may need a flap or skin graft."],
     ["'Melanoma rarely spreads, so the node check is just routine.'", 1, "Melanoma is the most dangerous and highly metastatic skin cancer; the node biopsy checks for spread."],
     ["'I can keep using the tanning bed during the winter.'", 1, "Tanning beds are a major risk factor; teach the client to avoid tanning booths."],
     ["'I'll do my skin self-exam in a dim room so moles stand out.'", 1, "The self-exam is done after a bath or shower in a well-lit room with full-length and handheld mirrors."]],
   "r": "Melanoma is highly metastatic and can occur anywhere, so the whole skin is assessed and a sentinel lymph node biopsy "
        "(tracer or dye) checks for spread. Wide excision may need a flap or graft. Avoid tanning booths and do self-exams in a well-lit room."},

  # ---- Bowtie ----
  {"type": "bowtie", "c": "donor",
   "q": "A 58-year-old client is 1 day post wide excision of a lesion on the forearm, closed with a split-thickness skin graft from the thigh. "
        "At the edge of the bulky pressure dressing, the nurse sees a fluid-filled bulge under the graft. The thigh donor site has wet, weeping "
        "drainage, and the client says the thigh hurts more than the forearm. Complete the diagram: the condition the client is most likely "
        "experiencing, 2 actions the nurse should take and 2 parameters the nurse should monitor.",
   "cond": [
     "*Fluid trapped under the graft that keeps it from adhering",
     "Abnormal drainage that shows the donor site is failing || Wet, weeping drainage for about 3-5 days is expected at the donor site.",
     "Graft failure shown by the greater donor-site pain || The donor site is often more painful than the graft site; this is expected.",
     "Normal graft vascularization that begins within 36 hours || Vascularization is expected, but fluid under the graft is not; it keeps the graft from adhering."],
   "act": [
     "*Report the fluid trapped under the graft",
     "*Keep the forearm immobilized and elevated",
     "Remove the bulky dressing so the graft can air out || The bulky pressure dressing stays on for about 3-5 days to keep the graft in contact with the wound bed.",
     "Peel off the donor-site dressing to check healing || The nonadherent donor dressing stays in place until it lifts off as the site heals.",
     "Encourage hourly active exercise of the grafted arm || The graft site is immobilized and elevated, not exercised."],
   "mon": [
     "*Graft color and vascularization",
     "*Graft adherence to the wound bed",
     "Mole diameter using the ABCDE guide || ABCDE is used to assess moles, not a skin graft.",
     "Sun exposure over the next 48 hours || Avoiding sun for about 48 hours is teaching after photodynamic therapy, not graft care.",
     "Lymph node uptake of a tracer dye || A tracer or dye is used in sentinel lymph node biopsy, not to monitor a graft."],
   "r": "Blood or fluid trapped under a graft keeps it from adhering to the wound bed, so the nurse reports it and preserves graft-wound "
        "contact: bulky pressure dressing for about 3-5 days, immobilize and elevate, and monitor color, vascularization and adherence. "
        "Weeping drainage and greater pain at the donor site are expected."},

  # ---- Standalone matrix ----
  {"type": "matrix", "c": "bcc",
   "q": "For each description, indicate the skin cancer it best matches.",
   "cols": ["Basal cell carcinoma", "Squamous cell carcinoma", "Malignant melanoma"],
   "rows": [
     ["Smooth, raised, shiny or waxy pink lesion with small visible vessels", 0, "This is the typical look of basal cell carcinoma, often a sore that doesn't heal."],
     ["The most common and least aggressive skin cancer; metastasis is rare", 0, "Basal cell carcinoma is the most common and least aggressive skin cancer."],
     ["Red, thick, scaly lesion that may ulcerate, hurt and bleed", 1, "This is the typical look of squamous cell carcinoma, common on the lips, ears and nose."],
     ["Can arise from an untreated actinic keratosis", 1, "Untreated actinic keratosis can progress to squamous cell carcinoma."],
     ["The most dangerous and highly metastatic skin cancer", 2, "Malignant melanoma is the most dangerous and highly metastatic skin cancer."],
     ["Can occur anywhere, including the eyes and mucosal surfaces", 2, "Melanoma is not limited to sun-exposed skin, so the entire skin surface is assessed."]],
   "r": "BCC is a shiny, waxy pink lesion with small vessels and is the most common, least aggressive type. SCC is red, thick and "
        "scaly, can arise from untreated actinic keratosis and is more aggressive than BCC. Melanoma is the most dangerous, highly "
        "metastatic type and can occur anywhere."},

  # ---- Standalone cloze ----
  {"type": "cloze", "c": "precan",
   "q": "Complete the nurse's teaching notes about precancerous skin conditions.",
   "text": "Rough, scaly, red-brown patches on the ears and scalp are most likely {0}, which can progress to {1}. "
           "A client with many atypical moles that run in the family has {2} and should watch for {3}.",
   "opts": [
     ["*actinic keratosis",
      "basal cell carcinoma || Basal cell carcinoma is a smooth, shiny or waxy pink lesion with small visible vessels.",
      "malignant melanoma || These rough, scaly, red-brown patches on sun-exposed skin are a precancerous lesion, not melanoma."],
     ["basal cell carcinoma || Actinic keratosis progresses to squamous cell carcinoma, not basal cell carcinoma.",
      "*squamous cell carcinoma",
      "malignant melanoma || Actinic keratosis is not an early form of melanoma; it can progress to squamous cell carcinoma."],
     ["actinic keratosis || Actinic keratosis is scaly patches on sun-exposed skin, not many atypical moles.",
      "squamous cell carcinoma || Squamous cell carcinoma is a red, thick, scaly lesion, not many atypical moles.",
      "*dysplastic nevi syndrome"],
     ["*a mole that looks different from the client's other moles",
      "a freckle that fades during the winter months || A fading freckle is not the ugly duckling sign.",
      "fewer worries as more moles appear over time || More moles raise concern in dysplastic nevi syndrome."]],
   "r": "Actinic (solar) keratosis is rough, scaly, red-brown patches on sun-exposed skin and can progress to squamous cell carcinoma. "
        "Dysplastic nevi syndrome is many atypical moles, often familial; more moles raise concern, and the ugly duckling sign "
        "(a mole that looks different from the others) is taught."},

  # ---- Standalone order ----
  {"type": "order", "c": "surg",
   "q": "A client's skin cancer on the nose is being removed with Mohs micrographic surgery. Place the steps of the procedure in order.",
   "items": [
     "Remove one thin layer of the tumor",
     "Check the removed layer under a microscope",
     "Remove another thin layer if cancer cells are still seen",
     "Stop once the microscope shows no cancer cells remain"],
   "r": "Mohs micrographic surgery removes one thin layer at a time and checks it under a microscope, repeating until no cancer cells remain."},

  # ---- Standalone highlight ----
  {"type": "highlight", "c": "promo",
   "q": "A 34-year-old landscaper describes a usual workday. Highlight the statements that need correction.",
   "text": "'I [[*put sunscreen on right as I walk out the door]]. I [[check the expiration date on my SPF 30 bottle]]. "
           "I [[wear a wide-brimmed hat and sunglasses]]. I [[*reapply sunscreen once at lunch, even when I'm sweating]]. "
           "I [[*do my mowing from noon until 2 p.m.]] I [[stay away from tanning booths]].'",
   "r": "Apply SPF (sun protection factor) 15-30 sunscreen about 30 minutes before going out, reapply every 2 hours and more often "
        "when sweating, and avoid peak sun (about 11 a.m. to 3 p.m.). Checking expiration, a wide-brimmed hat, sunglasses and "
        "avoiding tanning booths are correct."},
]
