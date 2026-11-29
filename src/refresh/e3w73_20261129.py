T = "e3w73"; SET = "20261129"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("overview", "A school nurse reviews the history of a 15-year-old competitive gymnast. Which factors raise her risk for an eating disorder? " + SATA,
  ["*Perfectionism and obsessional traits",
   "*A family history of eating disorders",
   "*Low self-esteem after past weight teasing",
   "*A history of trauma",
   "Relaxed, supportive family meals || This is not a listed risk factor"],
  "Risks: genetic/family history, perfectionism, OCD, low self-esteem, trauma, media pressure, appearance-focused sports, weight teasing, family over-involvement.")

q("warn", "A parent describes recent changes in a teenage son. Which behavior should the nurse recognize as an early warning sign of an eating disorder?",
  ["*Ritualized meals, such as cutting food into tiny pieces",
   "Trying a wider variety of foods lately || Not a warning sign",
   "Eating dinner with the family most nights || Not a warning sign",
   "Having dessert at a birthday party || Not a warning sign"],
  "Warning signs: unexplained weight change, severe dieting, ritualized mealtime behavior, lying about intake, body-image preoccupation, compulsive exercise.")

q("an", "A nurse is assessing a client with anorexia nervosa. Which finding requires the nurse's IMMEDIATE attention?",
  ["*Heart rate 40/min with a new irregular rhythm",
   "Fine lanugo hair on the arms and back || Expected; not urgent",
   "Brittle nails with some hair loss || Expected skin finding; not urgent",
   "Dry, yellowed skin on the hands || Expected skin finding; not urgent"],
  "Cardiovascular instability (bradycardia, hypotension, dysrhythmias) comes before less-urgent findings such as lanugo and dry skin.")

q("distort", "In group, a client says, 'Two people laughed when I walked in, so they were laughing at my body.' Which distortion does the nurse identify?",
  ["*Personalization",
   "Emotional reasoning || Uses a feeling as proof",
   "All-or-nothing thinking || One small act equals total failure",
   "Catastrophizing || Predicts the worst possible outcome"],
  "Personalization assumes others' behavior is about oneself.")

q("bn", "A 24-year-old client of average weight has a sore throat and swelling near the jaw. Which additional findings should the nurse assess for? " + SATA,
  ["*Calluses on the back of the knuckles",
   "*Erosion of dental enamel",
   "*A low serum potassium",
   "*Metabolic alkalosis on blood gases",
   "Lanugo with amenorrhea || These point to anorexia"],
  "Bulimia: Russell's sign, parotid swelling, dental erosion, sore throat, esophageal tears, hypokalemia, metabolic alkalosis; weight usually normal or slightly above.")

q("bn", "A nursing student makes several statements about bulimia nervosa. Which statement is accurate?",
  ["*'Compensation can be fasting or exercise, not only vomiting.'",
   "'Clients with bulimia are usually severely underweight.' || Weight is usually normal or slightly above",
   "'Binges must happen daily for at least one month.' || At least once weekly for 3 months",
   "'Vomiting blood after purging is expected and not urgent.' || Possible esophageal tear; urgent"],
  "Purging: vomiting, laxatives, diuretics, enemas. Nonpurging: exercise, fasting. Criterion: at least weekly for 3 months.")

q("bed", "A client with binge eating disorder is seen for a checkup. Which finding should the nurse link to this disorder?",
  ["*A new diagnosis of sleep apnea",
   "Calluses on the back of the knuckles || Russell's sign is a bulimia finding",
   "Fine lanugo hair on the body || Lanugo is an anorexia finding",
   "Bradycardia with hypothermia || These are anorexia findings"],
  "BED complications: type 2 diabetes, hypertension, hyperlipidemia, heart disease, gallbladder disease, sleep apnea, arthritis.")

q("compare", "Which pairing of eating disorder and FDA-approved medication is correct?",
  ["*Binge eating disorder and lisdexamfetamine",
   "Anorexia nervosa and fluoxetine || Anorexia has no FDA-approved drug",
   "Bulimia nervosa and lisdexamfetamine || Bulimia is treated with fluoxetine",
   "Binge eating disorder and fluoxetine || Fluoxetine is the bulimia drug"],
  "Anorexia: none. Bulimia: fluoxetine. BED: lisdexamfetamine.")

q("lytes", "One client misuses laxatives daily and another induces vomiting daily. Which comparison of expected acid-base findings is correct?",
  ["*Laxatives: metabolic acidosis; vomiting: metabolic alkalosis",
   "Laxatives: metabolic alkalosis; vomiting: metabolic acidosis || The pattern is reversed",
   "Both clients will have metabolic acidosis || Vomiting loses acid, causing alkalosis",
   "Both clients will have respiratory alkalosis || These are metabolic changes"],
  "Vomiting loses acid from the top: metabolic alkalosis. Laxatives lose base from the bottom: metabolic acidosis.")

q("lytes", "A client with bulimia has a potassium of 2.8 mEq/L and reports muscle cramps. Which actions should the nurse take? " + SATA,
  ["*Place the client on cardiac monitoring",
   "*Notify the provider of the result",
   "*Check the pulse for irregularity",
   "Encourage a brisk walk to ease cramps || Exercise does not treat low potassium",
   "Teach a low-potassium diet || Potassium is already low"],
  "Low potassium from purging causes weakness and dysrhythmias; it is the priority electrolyte. Monitor rhythm and notify.")

q("hosp", "Four outpatients with anorexia nervosa are evaluated. Which client meets criteria for hospital admission?",
  ["*Temperature 35.1°C (95.2°F)",
   "Heart rate 58/min || Criterion is HR under 50",
   "Weight at 82% of ideal body weight || Criterion is 75% or less",
   "Systolic BP 98 mmHg || Criterion is SBP under 90"],
  "Hospitalize: weight ≤75% IBW, HR <50, SBP <90, temp <35.5°C/95.9°F, ECG changes, electrolyte disturbances, and psychiatric reasons.")

q("care", "A nurse plans care for a client newly admitted to an eating disorder unit. Which intervention belongs in the plan?",
  ["*Weigh each morning after voiding, same scale and clothing",
   "Weigh at random times to surprise the client || Weights must be consistent",
   "Allow free gym access after each meal || Excessive exercise is limited",
   "Let the client eat alone in her room || Meals are supervised"],
  "Supervise meals and bathroom, limit excessive exercise, consistent daily weights (morning after voiding, same scale and clothing).")

q("nutri", "A nurse explains cognitive behavioral therapy to a client with binge eating disorder. Which techniques should the nurse mention? " + SATA,
  ["*Reframing thoughts",
   "*Relaxation",
   "*Journaling",
   "*Desensitization",
   "Electroconvulsive treatments || Not part of CBT"],
  "CBT is emphasized for bulimia and BED: reframing, relaxation, journaling, desensitization.")

q("refeed", "On day 2 of refeeding, a client with severe anorexia develops new edema and an irregular pulse. Which lab results does the nurse anticipate?",
  ["*Low phosphorus, potassium and magnesium",
   "High potassium and magnesium || They shift into cells and drop",
   "High sodium and calcium || Not the refeeding pattern",
   "Low glucose as the only change || P, K and Mg drop"],
  "Carbohydrate → insulin → phosphorus, potassium and magnesium shift into cells; highest risk in the first 24–72 hours.")

q("fluox", "A 21-year-old client with bulimia starts fluoxetine. Which client statement shows correct understanding?",
  ["*'I'll take it each morning and report any suicidal thoughts.'",
   "'I'll stop it on my own once I feel better.' || Do not stop abruptly",
   "'I should notice the full effect within a day.' || Allow 1–4 weeks",
   "'Increased appetite is the main side effect to watch.' || Watch decreased appetite/weight loss"],
  "Fluoxetine: morning dosing, 1–4 weeks for effect, do not stop abruptly, black box for suicidality under 25, monitor decreased appetite.")

q("lisdex", "A client takes lisdexamfetamine for binge eating disorder. Which client reports should the nurse report to the provider? " + SATA,
  ["*Chest pain",
   "*Fainting",
   "*Shortness of breath",
   "*Hallucinations",
   "Taking each dose in the morning || This is correct use"],
  "Report chest pain, shortness of breath, fainting, hallucinations or tics. Take once daily in the morning.")

q("comm", "A client with bulimia says, 'I ate everything on my tray and now I feel like a failure.' Which nurse response is most therapeutic?",
  ["*'Finishing the meal brought up hard feelings. Tell me more.'",
   "'You did great, and you look healthier already.' || Avoid appearance comments",
   "'You're not a failure, so don't be silly about it.' || Arguing; dismisses feelings",
   "'Let's skip the feelings and just focus on eating.' || Focus on feelings"],
  "Avoid comments about appearance or weight, even positive ones; don't argue; focus on feelings and behaviors.")

q("life", "A pregnant client has binge eating disorder. Which complications should the nurse monitor for? " + SATA,
  ["*Gestational diabetes",
   "*Preeclampsia",
   "*Low birth weight",
   "Lower complication risk than usual || Eating disorders raise pregnancy risk",
   "Lanugo on the newborn || Not a listed pregnancy risk"],
  "Pregnancy: low birth weight and complications; BED raises gestational diabetes and preeclampsia risk.")
