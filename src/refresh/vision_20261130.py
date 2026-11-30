T = "vision"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("sensory", "The nurse reviews four clients on an eye clinic list. Which client has a sensory DEFICIT?", [
  "A client whose sight is totally absent after an injury || Total absence of a sense is sensory deprivation",
  "*A client with low vision who now needs glasses",
  "A client unable to process alarms and lights in the ICU || Inability to process excess stimuli is sensory overload",
  "A client confused by noise and constant bright lights || Being unable to process excessive stimuli is sensory overload"],
  "A sensory deficit means part of a sense is impaired, such as low vision. Deprivation is the absence of a sense (total blindness), and overload is the inability to process excessive or multiple stimuli.")

q("history", "A nurse orients to an eye clinic. Which actions are part of the nurse's role with visual variations? " + SATA, [
  "*Obtain an ocular history",
  "*Prevent further vision loss",
  "*Help clients adapt to impaired vision",
  "*Identify at-risk clients and refer them",
  "Prescribe corrective lenses for the client || Prescribing lenses is not one of the nurse's four roles"],
  "The nurse's role: obtain an ocular history, identify at-risk clients (such as those with hypertension or diabetes) and refer them, prevent further vision loss, and help clients adapt to impaired vision.")

q("external", "The nurse documents ectropion on an 84-year-old's admission assessment. Which description of this finding is accurate?", [
  "*The lower lid turns outward as muscles weaken with age",
  "The eyelashes turn inward toward the eye surface || Lashes turning inward is trichiasis",
  "The upper eyelid droops down over part of the eye || A drooping upper lid is ptosis",
  "The eyeballs move in an involuntary rhythmic way || Involuntary rhythmic oscillation is nystagmus"],
  "Ectropion is the lower lid turning outward; it is more common in older adults as muscles weaken (about 2%). Trichiasis is lashes turning inward, ptosis is a drooping upper lid, and nystagmus is involuntary rhythmic oscillation of the eyes.")

q("acuity", "A 70-year-old who cannot read needs distance vision tested. Which approach is correct?", [
  "*Use a picture or number chart at 20 feet, one eye at a time",
  "Use a letter chart held 14 inches away with both eyes open || 14 inches is for near vision; use pictures and test each eye",
  "Skip distance testing since the client cannot read letters || Use pictures or numbers rather than skipping the test",
  "Have a relative read the chart aloud for the client || The client must respond; use a picture or number chart"],
  "Distance vision is tested at 20 feet with a standardized chart and near vision at 14 inches. Each eye is tested separately, and pictures or numbers are used if the client can't read English or is illiterate.")

q("color", "A school nurse is screening a group of 7-year-old boys for color-vision deficiency. Which tool should the nurse use?", [
  "*Ishihara polychromatic plates",
  "A direct ophthalmoscope || This views the retina for hemorrhages, lipid deposits and drusen",
  "A slit-lamp microscope || This magnifies the eye 10-40 times; it doesn't screen color",
  "A Snellen letter chart || This tests distance acuity, not color vision"],
  "Ishihara polychromatic plates screen for color-vision deficiency. Inherited red-green deficiency affects about 8% of men versus 0.5% of women.")

q("amsler", "A client with macular degeneration calls to say several squares on her home Amsler grid now look faded. Which response by the nurse is best?", [
  "*'That's an abnormal change; it should be reported to your provider.'",
  "'Faded squares are expected with age, so keep checking yearly.' || Faded squares are abnormal, and the grid is used daily",
  "'The grid only checks eye pressure, so this isn't a concern.' || The grid detects macular changes, not pressure",
  "'Look at it from 20 feet away and it should look normal.' || Distance testing at 20 feet is for the Snellen chart"],
  "The Amsler grid detects macular changes early. It is checked daily at home, and faded squares or wavy lines are abnormal and are reported.")

q("scopes", "During direct ophthalmoscopy, the provider sees small, yellow, globular deposits on the retina. Which condition are these linked to?", [
  "*Macular degeneration (drusen)",
  "Hypertension (flame-shaped hemorrhages) || Hypertension causes flame-shaped hemorrhages, not yellow globules",
  "Angle-closure glaucoma (colored halos) || Halos are a symptom the client reports, not a retinal finding",
  "Bacterial conjunctivitis (crusting) || Crusting is a discharge finding, not a retinal deposit"],
  "Direct ophthalmoscopy, done in a darkened room, looks for intraretinal hemorrhages (flame-shaped with hypertension), yellow lipid deposits (high cholesterol or diabetes) and drusen, the small yellow globular deposits of macular degeneration.")

q("tono", "A client asks what tonometry will tell the provider. Which response by the nurse is accurate?", [
  "*'It measures the pressure in your eye to see your glaucoma risk.'",
  "'It checks whether the center of your vision is distorted.' || That describes the Amsler grid for macular problems",
  "'It tests whether you can tell red from green.' || Color vision is screened with Ishihara plates",
  "'It checks how well you read letters from 20 feet.' || That is distance acuity with a Snellen chart"],
  "Tonometry is the most common and reliable way to measure IOP and determines glaucoma risk. Numbing drops are placed and the provider gently flattens a small area of cornea.")

q("cataract", "A 77-year-old asks how her cataract differs from her friend's macular degeneration. Which description of a cataract is accurate?", [
  "*Clouding of the lens that makes vision blurry or hazy",
  "Loss of central vision with drusen on the retina || This describes macular degeneration",
  "Slow peripheral vision loss as eye pressure builds || This describes open-angle glaucoma",
  "Inflammation of the membrane covering the eye || This describes conjunctivitis"],
  "A cataract is clouding of the eye's lens that makes vision blurry, hazy or less colorful. Cataracts develop slowly in one or both eyes; about half of people have one by age 75.")

q("cataract", "A 64-year-old who had radiation therapy to the head asks if this affects his eyes. Which statement by the nurse is accurate?", [
  "*'A history of radiation is a risk factor for cataracts.'",
  "'Radiation only matters for clients younger than 40.' || Radiation and older age are both cataract risks",
  "'Cataracts are caused only by a low-sodium diet.' || Diet is not a listed risk; trauma, diabetes, age and radiation are",
  "'Radiation causes cataracts suddenly, within a day.' || Cataracts develop slowly"],
  "Cataract risk factors include eye trauma, diabetes or other chronic disease, older age and a history of radiation. Cataracts develop slowly in one or both eyes.")

q("catcare", "The day after cataract surgery, a client wants to pick up her 15-lb grandchild. Which response by the nurse is best?", [
  "*'Please avoid lifting more than 5 lb to keep eye pressure down.'",
  "'That's fine if you bend at the waist slowly to lift.' || Bending at the waist also raises eye pressure",
  "'It's fine to lift as long as you wear your sunglasses.' || Sunglasses reduce photophobia; they don't protect against lifting",
  "'Lift the child, then take cough medicine afterward.' || Lifting over 5 lb raises IOP regardless of cough medicine"],
  "After cataract surgery, avoid bending at the waist, coughing and lifting over 5 lb to prevent a rise in IOP. Call for prescribed cough medicine if coughing.")

q("catcare", "A client develops a frequent cough the evening after cataract surgery. Which action by the nurse is best?", [
  "*Obtain the prescribed cough medicine for the client",
  "Encourage forceful coughing to keep the lungs clear || Coughing raises IOP after cataract surgery",
  "Lower the head of the bed flat to ease the cough || The HOB stays at 30-40 degrees, not flat",
  "Turn the client onto the operative side to rest || Position the client off the operative side"],
  "After cataract surgery, coughing, bending and lifting over 5 lb raise IOP, so the nurse gets prescribed cough medicine if needed. Keep the HOB at 30-40 degrees and off the operative side.")

q("blind", "A 68-year-old with best-corrected acuity of 20/200 in the better eye asks whether any help is available. Which response by the nurse is accurate?", [
  "*'You may qualify for government financial assistance.'",
  "'Legal blindness means you can't perceive any light at all.' || Legal blindness is defined by 20/200 or a field of 20 degrees or less",
  "'Help is only available to clients younger than 65.' || About half of legally blind clients are 65 or older",
  "'Legal blindness is judged by your worse eye, not this one.' || It is defined by the better eye with best correction"],
  "Legal blindness is best-corrected acuity of 20/200 or worse in the better eye, or a widest visual field of 20 degrees or less. About half of legally blind clients are 65 or older, and they may qualify for government financial assistance.")

q("blindcare", "The nurse brings breakfast to a client who is blind. Which statement by the nurse is most appropriate?", [
  "*'Your coffee is at 2 o'clock and the toast is at 9 o'clock.'",
  "'I'll go ahead and feed you so nothing gets spilled.' || Ask 'How can I help you?' rather than assuming",
  "'I'll explain the tray to your wife when she gets here.' || Speak to the client directly and respectfully",
  "'Here is your tray,' said in a much louder voice. || Blindness doesn't require a raised voice"],
  "When caring for a blind client, describe item locations or use the clock method, ask 'How can I help you?', and speak honestly and respectfully as with anyone.")

q("blindcare", "A nursing student is caring for a client who is blind. Which student statement needs correction?", [
  "*'I won't say \"see you later\" since that might upset him.'",
  "'I'll tell him my name before I touch him.' || This is correct; introduce yourself before touching",
  "'I'll keep his cane where he can reach it.' || This is correct; keep assistive devices nearby",
  "'I'll let him know when I'm leaving the room.' || This is correct; state when you leave"],
  "Words like 'see' and 'look' are fine; speak honestly and respectfully as with anyone. Introduce yourself, state when you leave, describe locations and keep assistive devices nearby.")

q("glauc", "Which client report is most consistent with primary OPEN-angle glaucoma?", [
  "*'My side vision seems to have slowly narrowed.'",
  "'My eye suddenly hurts badly and I'm vomiting.' || Sudden severe pain with vomiting points to angle-closure glaucoma",
  "'I suddenly see colored halos and my eye aches.' || Sudden halos with pain point to angle-closure glaucoma",
  "'I can't see the center of things anymore.' || Central vision loss points to macular degeneration"],
  "Primary open-angle glaucoma is the most common type; pressure builds slowly with gradual peripheral vision loss and usually no other symptoms (the 'silent thief of sight').")

q("glauc", "A client newly diagnosed with glaucoma asks what the condition is. Which explanation by the nurse is accurate?", [
  "*'Fluid your eye makes doesn't drain well, so pressure builds.'",
  "'The lens of your eye has become cloudy over time.' || Clouding of the lens is a cataract",
  "'The central part of your retina is breaking down.' || Deterioration of the macula is macular degeneration",
  "'The membrane over your eye is infected or inflamed.' || That is conjunctivitis"],
  "Glaucoma is a group of conditions with elevated IOP (also called ocular hypertension) caused by a problem with drainage of the fluid the eye produces. Vision loss is irreversible, so early detection matters.")

q("glaucare", "A client asks whether she will wear an eye patch after her laser iridotomy. Which response by the nurse is accurate?", [
  "*'An eye patch may or may not be used afterward.'",
  "'You'll always wear a patch for a full week.' || A patch may or may not be used",
  "'Patches are never used after any eye procedure.' || A patch may be used, and cataract care checks patch placement",
  "'You'll wear a patch while lying flat for a day.' || The client is not kept flat; HOB is 30-40 degrees"],
  "After laser iridotomy, use the same precautions as cataract surgery: HOB 30-40 degrees, off the operative side, analgesics as needed, and avoid bending, coughing or lifting over 5 lb. An eye patch may or may not be used.")

q("glaucare", "A client with open-angle glaucoma has a lingering cough from a cold. Why does the nurse address the cough?", [
  "*Coughing can raise eye pressure, so it should be avoided",
  "Coughing can spread glaucoma to family members || Glaucoma is a drainage problem, not an infection",
  "Coughing makes the eye drops wash out faster || The concern is raised IOP, not the drops washing out",
  "Coughing is the main cause of photophobia || Sunglasses are taught for photophobia"],
  "Open-angle glaucoma teaching: take IOP-lowering drops as prescribed, wear sunglasses to prevent photophobia, avoid bending and coughing, and report redness, drainage, floaters or flashes of light.")

q("glaumed", "A client with glaucoma is prescribed brinzolamide eye drops and asks how they help. Which response by the nurse is accurate?", [
  "*'They reduce how much aqueous humor your eye makes.'",
  "'They are a beta blocker used only for ocular hypertension.' || That describes timolol",
  "'They create a small opening in your iris to drain fluid.' || That is a laser iridotomy",
  "'They block a growth factor inside the back of the eye.' || That is the intravitreal injection for wet macular degeneration"],
  "Brinzolamide reduces formation of aqueous humor (the clear liquid in the front of the eye) and is indicated for open-angle and angle-closure glaucoma. Timolol is an ophthalmic beta blocker given 1 drop twice daily.")

q("drops", "The nurse is instilling an eye drop for a client. Where should the drop be placed?", [
  "*In the pocket made by pulling down the lower lid",
  "Onto the eye while the client looks down at the floor || The client tilts the head back and looks up",
  "Under the upper lid after lifting it with a finger || The pocket is made with the lower lid",
  "On the closed eyelid so it seeps in slowly || The drop goes into the lower-lid pocket, not on a closed lid"],
  "Eye-drop steps: hand hygiene, remove contact lenses, tilt the head back and look up, pull down the lower lid to form a pocket, don't touch the tip, and recap.")

q("drops", "Which nursing action keeps an eye-drop bottle from becoming contaminated?", [
  "*Keeping the tip off the eye and recapping after use",
  "Resting the tip on the lower lid to steady the drop || Touching the eye or lid with the tip contaminates it",
  "Leaving the cap off so the tip can air-dry || The bottle is recapped after each use",
  "Wiping the tip across the lashes after each drop || The tip should not touch the eye area"],
  "Don't touch the eye with the bottle tip or contaminate the dropper, and recap the bottle after each use.")

q("md", "A 79-year-old with macular degeneration says she can no longer read her mail. Which suggestion by the nurse fits the lecture?", [
  "*'A handheld electronic magnifier or e-reader may help.'",
  "'Wear an eye patch over the weaker eye while reading.' || Eye patching isn't part of macular degeneration teaching",
  "'Surgery can restore your central vision for reading.' || Macular degeneration isn't curable",
  "'Use timolol drops before you start reading.' || Timolol is a glaucoma drop"],
  "Macular degeneration teaching includes visual aids such as handheld electronic magnifiers or e-readers, daily Amsler grid checks, and smoking cessation. It isn't curable.")

q("md", "The nurse is teaching a client with risk factors for macular degeneration. Which risk factor can the client change?", [
  "*Smoking or exposure to secondhand smoke",
  "A family history of macular degeneration || Genetics/family history can't be changed",
  "Increasing age || Age can't be changed",
  "White ethnicity || Ethnicity can't be changed"],
  "Macular degeneration risks include increasing age, genetics/family history, white ethnicity, cardiovascular disease and smoking or secondhand smoke. Teaching includes smoking cessation.")

q("mdtypes", "Which process occurs in DRY macular degeneration?", [
  "*Drusen increase in size and number (atrophy)",
  "Abnormal vessels leak fluid and blood, then scar || This is wet macular degeneration",
  "The lens slowly clouds and causes glare || This is a cataract",
  "Fluid drains poorly and eye pressure builds || This is glaucoma"],
  "Dry macular degeneration is the most common type: drusen increase in size and number (atrophy). It has no treatment or cure, so the goal is visual aids and monitoring. Wet MD involves leaking vessels.")

q("conj", "The nurse reviews three clients with conjunctivitis. Which pairing of type and finding is correct?", [
  "*Viral: serous, watery drainage",
  "Bacterial: watery drainage with intense itching || Bacterial is purulent and may crust",
  "Allergic: purulent drainage that crusts || Allergic is defined by itching",
  "Viral: thick purulent drainage with crusting || Viral drainage is serous or watery"],
  "Bacterial conjunctivitis is purulent and may crust, viral is serous or watery, and allergic is defined by itching with drainage that ranges from watery to thick.")

q("conj", "A 6-year-old has red eyes with purulent discharge and crusting on the lashes. Which medication does the nurse anticipate?", [
  "*Moxifloxacin antibiotic eye drops",
  "Mydriatic drops to dilate the pupil || Mydriatics are given before cataract surgery",
  "An intravitreal growth-factor inhibitor || That is for wet macular degeneration",
  "An ocular lubricant alone || A lubricant doesn't treat bacterial infection"],
  "Purulent, crusting discharge suggests bacterial conjunctivitis. The slides list moxifloxacin antibiotic drops, 1 drop 3 times a day for 7 days. An ocular lubricant eases dryness but doesn't treat bacterial infection.")

q("conjteach", "A college student with conjunctivitis shares a dorm room. Which statement shows understanding of the teaching?", [
  "*'I'll use only my own towels and washcloths.'",
  "'I'll keep wearing my contacts so my eyes stay covered.' || Stop contact lenses until it clears",
  "'I'll keep using my mascara since it's mine.' || Throw away eye makeup, especially mascara",
  "'My roommate can try my drops if her eyes get red.' || Eye drops and towels are not shared"],
  "Conjunctivitis teaching: throw away eye makeup (especially mascara), don't share washcloths or towels, stop contact lenses until it clears, use meticulous hand hygiene, and don't touch the eye with the dropper.")

q("promo", "A 70-year-old who mows his lawn and gardens asks how to protect his eyes. Which response by the nurse fits the lecture?", [
  "*'Wear eye protection while you garden and mow.'",
  "'Rub your eyes to clear out dust after yard work.' || Rubbing the eyes is not recommended",
  "'Eye protection is only needed for contact sports.' || Protection is also for work, gardening and lawn care",
  "'Vaping instead of smoking will protect your eyes.' || Both smoking and vaping should be avoided"],
  "Health promotion includes eye protection for sports, work, gardening and lawn care; avoiding smoking and vaping; managing chronic disease; and asking about family history of glaucoma and macular degeneration.")
