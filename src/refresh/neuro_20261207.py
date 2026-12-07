T = "neuro"; SET = "20261207"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("nt", "A nursing student is comparing GABA and glutamate before a seizure lecture. Which statement by the student shows understanding?",
 ["'Both GABA and glutamate make neurons fire.' || GABA is inhibitory; only glutamate is excitatory.",
  "'Glutamate calms neurons, and GABA makes them fire.' || This reverses the two roles.",
  "*'GABA is the brake pedal, and glutamate is the gas pedal.'",
  "'Serotonin is an excitatory partner of glutamate.' || Serotonin is inhibitory."],
 "GABA is the brain's brake pedal and glutamate is the main gas pedal. Too much glutamate and too little GABA can lead to seizures.")

q("act", "A client with Alzheimer's disease asks how donepezil differs from the pramipexole his brother takes for Parkinson's disease. Which explanation by the nurse is accurate?",
 ["*'Donepezil blocks an enzyme; pramipexole mimics dopamine.'",
  "'Both drugs block receptors, so both are antagonists.' || Pramipexole is an agonist and donepezil is an enzyme inhibitor.",
  "'Donepezil mimics acetylcholine directly at its receptors.' || Donepezil blocks acetylcholinesterase.",
  "'Pramipexole blocks the enzyme MAO-B.' || Selegiline blocks MAO-B; pramipexole is an agonist."],
 "Agonists mimic and antagonists block. Pramipexole binds dopamine receptors and acts like dopamine; donepezil blocks the enzyme acetylcholinesterase.")

q("baclofen", "A 60-year-old retired mail carrier with MS is starting oral baclofen for spasms. Which teaching by the nurse is appropriate?",
 ["'Take each dose on an empty stomach.' || Baclofen is given with food.",
  "'Limit fluids so you don't have trouble urinating.' || Fluids and fiber are increased.",
  "*'Avoid alcohol and driving while you feel drowsy.'",
  "'Expect your muscles to feel stronger the first week.' || Weakness is a side effect early in therapy."],
 "Muscle relaxants: start low, go slow and expect drowsiness; avoid driving and alcohol. Baclofen can cause weakness early in therapy and is given with food with extra fluids and fiber.")

q("dantrolene", "A 29-year-old landscaper takes oral dantrolene for muscle spasms. Which finding suggests the liver damage this drug can cause?",
 ["Swollen, overgrown gums || Gum overgrowth is a phenytoin side effect.",
  "*Yellowing of the skin or eyes",
  "Aches and fever after each injection || These are flu-like effects of interferon beta.",
  "Trouble falling asleep at night || Trouble sleeping is a CNS stimulant side effect."],
 "Dantrolene can damage the liver, so liver function tests are monitored and yellow skin or eyes is reported. Clients also report muscle weakness, diarrhea and abdominal pain.")

q("szpatho", "A nurse explains that lidocaine and several seizure drugs share one action. Which action do they have in common?",
 ["Raising dopamine in the brain || Neither works by raising dopamine.",
  "Stopping calcium release in the muscle || That is how dantrolene works.",
  "*Blocking sodium from entering the nerve cell",
  "Increasing glutamate signaling || More glutamate makes seizures more likely."],
 "Sodium rushing into the cell starts the signal; blocking sodium entry stops it. Seizure drugs lower glutamate, raise GABA or block sodium, and lidocaine numbs by blocking sodium.")

q("phenytoin", "A nurse reviews phenytoin levels for four clients on a neurology unit. Which level is within the therapeutic range?",
 ["7 mcg/mL || This is below the 10-20 mcg/mL range and raises seizure risk.",
  "28 mcg/mL || This is above the range; notify the provider.",
  "35 mcg/mL || Levels over 30 can be toxic.",
  "*15 mcg/mL"],
 "The phenytoin therapeutic range is 10-20 mcg/mL, a narrow range; over 30 can be toxic. Low or high levels are reported to the provider.")

q("phenytoin", "A 24-year-old barista who has taken phenytoin for 2 months calls about a new rash. Which response by the nurse is best?",
 ["'Stop the phenytoin today on your own.' || Phenytoin is never stopped suddenly without provider direction.",
  "'A rash is expected and can be ignored.' || Any rash is reported because of Stevens-Johnson risk.",
  "*'Report the rash to your provider now; don't stop the drug on your own.'",
  "'Take an extra dose to settle the reaction.' || Extra doses do not treat a rash and can raise the level."],
 "Clients on phenytoin report any rash because of Stevens-Johnson risk, and stop the drug only with provider direction. Stopping suddenly can cause seizures.")

q("carbamaz", "A 27-year-old graduate student of Asian descent is about to start carbamazepine. Which step does the nurse expect before the first dose?",
 ["*Testing for the HLA-B*1502 gene",
  "Checking a serum ammonia level || Ammonia is monitored with valproic acid.",
  "Scheduling dental visits for gum overgrowth || Gum overgrowth is a phenytoin concern.",
  "Drawing a phenytoin drug level || A phenytoin level does not apply to carbamazepine."],
 "Clients of Asian descent may be tested for HLA-B*1502 before carbamazepine because the gene raises the risk of severe skin reactions.")

q("carbamaz", "A client taking carbamazepine has a WBC count that has dropped well below normal. Which action by the nurse is the priority?",
 ["Give the dose with grapefruit juice || Grapefruit juice raises the drug level and is avoided.",
  "Give the dose and recheck the CBC next month || Low counts mean the dose is held.",
  "*Hold the dose and notify the provider",
  "Double the next dose || Raising the dose would worsen bone marrow suppression."],
 "Carbamazepine can cause bone marrow suppression, so the CBC and WBC are monitored and the drug is held for low counts.")

q("valproic", "A 52-year-old client on valproic acid has easy bruising and frequent nosebleeds. Which lab result best explains these findings?",
 ["Low sodium || Low sodium is linked to oxcarbazepine.",
  "*Low platelet count",
  "High phenytoin level || A phenytoin level is not relevant to valproic acid.",
  "Low WBC count || Low WBCs raise infection risk, not bleeding."],
 "Valproic acid can cause low platelets, so platelets are monitored and easy bruising is reported, along with liver function tests and ammonia.")

q("valproic", "A 32-year-old client takes valproic acid and hopes to become pregnant next year. Which client statement shows understanding?",
 ["'I'll just stop it on my own once I'm pregnant.' || Stopping on her own is not correct; she talks with the provider.",
  "'The risk only matters late in pregnancy.' || The risk is not limited to late pregnancy; she talks with the provider first.",
  "'Folic acid isn't needed with this drug.' || Folic acid is given.",
  "*'It can cause neural tube defects, so I'll talk with my provider first.'"],
 "Valproic acid can cause neural tube defects and is contraindicated in pregnancy. The client talks to the provider, and folic acid is given.")

q("oxcarb", "A client's chart lists an allergy to carbamazepine, and oxcarbazepine is newly ordered. What should the nurse do?",
 ["Give it, since oxcarbazepine is safe with this allergy || The lecture states it is not safe with a carbamazepine allergy.",
  "*Report the allergy to the provider before giving it",
  "Check an ammonia level, then give it || Ammonia is a valproic acid concern.",
  "Give it with a diuretic to protect the sodium level || Diuretics increase the risk of low sodium."],
 "Oxcarbazepine is not safe with a carbamazepine allergy. It can cause low sodium, especially with diuretics, so sodium and WBC are monitored.")

q("local", "After a laceration repair with lidocaine, a client becomes restless and dizzy and develops tremors. Which development should the nurse watch for next?",
 ["Swollen, overgrown gums || Gum overgrowth is a phenytoin side effect.",
  "*Respiratory depression",
  "A rise in serum ammonia || High ammonia is linked to valproic acid.",
  "Dark urine and sweat || This harmless effect is from levodopa/carbidopa."],
 "Restlessness, dizziness, tremors, confusion, tingling and seizures suggest lidocaine toxicity. This stimulation can be followed by respiratory depression.")

q("general", "Methohexital is being given for fast induction before a short procedure. Which nursing action has priority?",
 ["Give it IM if the IV is lost || Methohexital is given IV only.",
  "Add midazolam to deepen the sedation || This is not part of safe methohexital use.",
  "Stop monitoring once the client is asleep || Breathing is monitored before, during and after.",
  "*Monitor breathing before, during and after the dose"],
 "Methohexital is a short-acting IV-only barbiturate that can stop breathing (apnea). Monitor breathing before, during and after, and prevent it from leaking out of the vein.")

q("stim", "A 22-year-old college student taking methylphenidate for ADHD reports a pounding, racing heartbeat. What should the nurse tell the student?",
 ["'This is expected; keep taking it as usual.' || Palpitations are reported, not ignored.",
  "*'Report this to your provider.'",
  "'Take an extra dose with coffee.' || Caffeine is avoided, and extra doses worsen stimulation.",
  "'Move your dose to bedtime.' || Stimulants are taken in the morning."],
 "CNS stimulants can raise blood pressure and heart rate. Clients report palpitations or high BP, take doses in the morning and avoid caffeine.")

q("stim", "A pediatric nurse reviews four children with new methylphenidate orders. For which child should the nurse question the order?",
 ["A 10-year-old with ADHD and no other history || ADHD is a use for this drug.",
  "A 12-year-old who has narcolepsy || Narcolepsy is a use for CNS stimulants.",
  "*An 8-year-old who has motor tics",
  "A 9-year-old whose last dose is at 2 p.m. || The last dose should be by 4 p.m., so 2 p.m. is fine."],
 "Methylphenidate is unsafe with Tourette's or motor tics, glaucoma, an MAOI in the last 2 weeks, substance misuse, heart rhythm problems and in children under 6.")

q("modafinil", "A 35-year-old flight attendant taking modafinil for narcolepsy develops a new rash. Which action by the nurse is best?",
 ["*Have the client report the rash to the provider right away",
  "Reassure the client that a rash is an expected effect || A rash can be Stevens-Johnson syndrome.",
  "Tell the client to take the next dose at bedtime || For narcolepsy it is taken in the morning.",
  "Tell the client to stop using backup birth control || Backup birth control is still needed."],
 "Clients on modafinil report a rash, which can be Stevens-Johnson syndrome, along with chest pain, palpitations, headache or nervousness.")

q("pdpatho", "Parkinson's treatment is taught as 'make it, mimic it, or protect it.' Which drug fits the 'protect it' approach?",
 ["Levodopa with carbidopa || Levodopa 'makes' dopamine in the brain.",
  "Pramipexole || Pramipexole 'mimics' dopamine.",
  "*Selegiline",
  "Donepezil || Donepezil raises acetylcholine in Alzheimer's disease."],
 "Parkinson's comes from loss of dopamine neurons. Dopamine is boosted by giving levodopa, mimicking it with pramipexole or blocking its breakdown with selegiline.")

q("levodopa", "A 68-year-old client who has taken levodopa/carbidopa for several months now has jerky, uncontrolled arm movements. Which action by the nurse is correct?",
 ["Reassure the client that this is expected and harmless || That describes dark urine and sweat, not jerky movements.",
  "Suggest taking doses with a high-protein meal || Protein reduces absorption.",
  "*Report the movements to the provider",
  "Suggest a vitamin B6 supplement || Vitamin B6 is not taken with this drug."],
 "Clients on levodopa/carbidopa are taught to report jerky, uncontrolled movements. Dark urine and sweat are expected and harmless.")

q("levodopa", "Three weeks after starting levodopa/carbidopa, a client says, 'This isn't helping, so I'm going to quit.' Which response by the nurse is best?",
 ["'Take it with a steak dinner to make it work faster.' || High-protein meals reduce absorption.",
  "*'The full effect can take months; let's talk with your provider.'",
  "'Add vitamin B6 to boost the effect.' || Vitamin B6 is not taken with this drug.",
  "'Stopping is fine since it hasn't helped yet.' || Full response can take up to 6 months."],
 "Full response to levodopa/carbidopa can take up to 6 months. Avoid high-protein meals around doses and rise slowly to prevent falls.")

q("pramipexole", "A 61-year-old client with Parkinson's disease feels nauseated after each dose of pramipexole. Which teaching by the nurse is appropriate?",
 ["'Skip doses on days you feel sick.' || Pramipexole is tapered when stopped, not skipped.",
  "'Take it on an empty stomach.' || Taking it with food helps nausea.",
  "'Nausea means you should stop it today.' || It is tapered slowly over a week.",
  "*'Take it with food.'"],
 "Pramipexole can cause nausea, dizziness when standing, uncontrolled movements and muscle weakness. Take it with food if nauseated, and taper slowly over a week when stopping.")

q("selegiline", "A client who takes selegiline for Parkinson's disease has meperidine ordered for pain after surgery. What should the nurse do?",
 ["Give it with food to protect the stomach || Food does not prevent this interaction.",
  "*Question the order because of a dangerous interaction",
  "Give it, since there is no interaction || Meperidine interacts dangerously with selegiline.",
  "Give it at bedtime only || Timing does not prevent the interaction."],
 "Meperidine, SSRIs, tricyclic antidepressants and St. John's wort interact dangerously with selegiline. Check with the provider before any new medicine.")

q("adpatho", "Which description of brain changes fits Alzheimer's disease rather than Parkinson's disease?",
 ["Loss of dopamine neurons leaving extra acetylcholine || This describes Parkinson's disease.",
  "White blood cells destroying CNS myelin || This describes MS.",
  "*Plaques, tangles, low acetylcholine and high glutamate",
  "Too much calcium inside skeletal muscle || This describes malignant hyperthermia."],
 "Alzheimer's disease shows amyloid plaques, tangles, brain shrinkage, low acetylcholine and high glutamate. It is progressive and ultimately fatal.")

q("donepezil", "A client who takes donepezil has a cold and wants to buy an over-the-counter antihistamine. Which response by the nurse is accurate?",
 ["*'Antihistamines can work against donepezil; check with your provider.'",
  "'The antihistamine will boost donepezil's effect.' || Anticholinergics block acetylcholine and oppose donepezil.",
  "'Antihistamines raise your risk of GI bleeding with it.' || NSAIDs add bleeding risk.",
  "'There's no interaction, so take any cold product.' || Antihistamines (anticholinergics) work against donepezil."],
 "Antihistamines are anticholinergics, which block acetylcholine and work against donepezil. NSAIDs add to its GI bleeding risk.")

q("memantine", "A caregiver asks whether memantine must be given with meals. Which response by the nurse is correct?",
 ["'Only with a high-protein meal.' || Protein timing is a levodopa concern.",
  "'Only on an empty stomach.' || Memantine has no empty-stomach rule.",
  "*'It can be taken with or without food.'",
  "'Give it with an antacid to protect the stomach.' || Antacids like sodium bicarbonate can push memantine to toxic levels."],
 "Memantine can be taken with or without food. Antacids like sodium bicarbonate raise urine pH and can push it to toxic levels.")

q("ms", "A client with MS is learning to self-inject interferon beta. Which technique helps with injection-site discomfort?",
 ["Warm compress before the shot, cool compress after || The order is reversed.",
  "Use the same site each time || Sites are rotated.",
  "*Cool compress before the shot, warm compress after",
  "Skip acetaminophen before the shot || Acetaminophen beforehand helps flu-like symptoms."],
 "Interferon beta teaching: rotate sites, use a cool compress before and a warm compress after, take acetaminophen beforehand, and report bruising, bleeding or extreme tiredness.")

q("ms", "Lab results show a low platelet count in a client receiving interferon beta for MS. Which finding should the nurse expect?",
 ["Repeated infections || Infection risk comes from low neutrophils.",
  "Extreme tiredness || Fatigue comes from anemia.",
  "Yellow skin and belly tenderness || These suggest liver damage.",
  "*Bleeding or easy bruising"],
 "Interferon beta can cause bone marrow suppression: anemia causes fatigue, low neutrophils raise infection risk and low platelets cause bleeding. Monitor the CBC.")

q("migraine", "A nurse reviews four clients with migraines. For which client should the nurse question an order for sumatriptan?",
 ["A client whose migraine started 30 minutes ago || Sumatriptan stops a migraine that has started.",
  "*A client who took another triptan this morning",
  "A client with a cluster headache that has started || Sumatriptan also treats cluster headaches.",
  "A client who took acetaminophen yesterday || Acetaminophen is not a listed interaction."],
 "Sumatriptan should not be taken within 24 hours of another triptan or within 2 weeks of an MAOI. It stops a migraine or cluster headache that has started.")

q("migraine", "A client who takes St. John's wort is prescribed sumatriptan. Which risk should the nurse teach about?",
 ["Low sodium || Low sodium is linked to oxcarbazepine.",
  "High ammonia || High ammonia is linked to valproic acid.",
  "Malignant hyperthermia || This is an inherited muscle reaction to anesthesia.",
  "*Serotonin syndrome"],
 "Taking sumatriptan with other serotonin drugs or St. John's wort can cause serotonin syndrome. Sumatriptan activates serotonin receptors to constrict vessels.")
