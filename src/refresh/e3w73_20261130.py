T = "e3w73"; SET = "20261130"
SATA = "Select all that apply."
Q = []
def q(c, stem, opts, r): Q.append((c, stem, opts, r))

q("overview", "A nurse admits a 19-year-old client with bulimia nervosa. Which coexisting conditions should the nurse screen for? " + SATA,
  ["*Depression or anxiety",
   "*Substance use disorder",
   "*Obsessive-compulsive disorder",
   "Glaucoma || Not a listed comorbidity",
   "Kidney stones and gout || Not listed comorbidities"],
  "Common comorbidities: depression/anxiety, substance use, personality disorders and OCD; suicide risk is elevated.")

q("warn", "The parent of a 14-year-old asks what to watch for at home. Which parent statement shows understanding of eating disorder warning signs?",
  ["*'I'll watch for compulsive exercise and lying about meals.'",
   "'I'll only worry if she stops eating completely.' || Earlier signs appear first",
   "'Cutting food into tiny pieces is just a quirk.' || Ritualized eating is a warning sign",
   "'Sudden weight change doesn't matter at her age.' || Unexplained weight change is a sign"],
  "Warning signs: unexplained weight change, severe dieting, ritualized mealtime behavior, lying about intake, body-image preoccupation, compulsive exercise.")

q("an", "The nurse reviews body systems affected by anorexia nervosa. Which finding is listed as a cardiovascular effect?",
  ["*Acrocyanosis",
   "Lanugo || Fine body hair, not a cardiovascular finding",
   "Russell's sign || Knuckle calluses from vomiting",
   "Parotid swelling || A bulimia finding near the jaw"],
  "Cardiovascular findings in anorexia: bradycardia, hypotension/orthostasis, dysrhythmias, heart failure/cardiomyopathy, edema and acrocyanosis.")

q("distort", "Which statement by a client with an eating disorder is an example of catastrophizing?",
  ["*'If I gain two pounds, my whole life is ruined.'",
   "'I feel heavy today, so I must look heavy.' || Emotional reasoning",
   "'The staff keep staring at my stomach.' || Personalization",
   "'People avoid me because I'm fat.' || Overgeneralization"],
  "Catastrophizing predicts the worst outcome ('My life is over if I gain weight'). Emotional reasoning uses a feeling as proof; personalization assumes others' behavior is about oneself.")

q("bn", "A nurse teaches a group of students about bulimia nervosa. Which behaviors are PURGING methods of compensation? " + SATA,
  ["*Self-induced vomiting",
   "*Laxative misuse",
   "*Diuretic misuse",
   "*Enemas",
   "Fasting for two days || Nonpurging compensation",
   "Exercising for hours || Nonpurging compensation"],
  "Purging: vomiting, laxatives, diuretics, enemas. Nonpurging: excessive exercise, fasting.")

q("bn", "The mother of a 17-year-old diagnosed with bulimia nervosa says, 'She can't have an eating disorder; she isn't even thin.' Which response by the nurse is best?",
  ["*'In bulimia, weight is usually normal or slightly above.'",
   "'You're right; people with bulimia are very underweight.' || Weight is usually normal",
   "'Bulimia is only diagnosed when purging happens daily.' || Criterion is weekly for 3 months",
   "'Without lanugo, bulimia can't be the diagnosis.' || Lanugo is an anorexia finding"],
  "Bulimia is often missed because weight is usually normal or slightly above. Binges and compensation occur at least weekly for 3 months.")

q("bed", "A client asks how binge eating disorder differs from bulimia nervosa. Which response by the nurse is accurate?",
  ["*'Binges aren't followed by purging or excessive exercise.'",
   "'There's no loss of control during the binges.' || Loss of control is present",
   "'The binges must happen every day for a full year.' || Weekly for 3 months",
   "'People with this disorder are usually underweight.' || Often overweight or obese"],
  "BED: recurrent binges with loss of control and marked distress, but no purging or excessive exercise; often overweight or obese.")

q("compare", "A nurse reviews four client profiles. Which client most likely has anorexia nervosa, binge-eating/purging type?",
  ["*Weight 70% of expected; binges, then vomits",
   "Normal weight; binges, then vomits || Bulimia nervosa",
   "Obese; binges with no compensation || Binge eating disorder",
   "Normal weight; binges, then fasts || Bulimia nervosa"],
  "Fast test: weight, then compensation. Significantly underweight with binge/purge = anorexia binge-eating/purging type; normal weight with compensation = bulimia; binges without compensation = BED.")

q("lytes", "A client with an eating disorder misuses laxatives and diuretics daily. Which lab findings should the nurse expect? " + SATA,
  ["*Low potassium",
   "*Low bicarbonate",
   "*Metabolic acidosis",
   "Metabolic alkalosis || Expected with vomiting, not laxatives",
   "High potassium || Laxatives and diuretics lower potassium"],
  "Laxatives lose base from the bottom: metabolic acidosis (low bicarbonate). Low potassium results from vomiting, laxatives or diuretics.")

q("lytes", "A client with anorexia nervosa drinks large amounts of water before weigh-ins and becomes confused. Which imbalance should the nurse suspect?",
  ["*Low sodium",
   "High sodium || Water loading lowers sodium",
   "High potassium || Purging lowers potassium",
   "High calcium || Not linked to water loading"],
  "Low sodium from dehydration or water loading causes confusion and seizures.")

q("hosp", "An adolescent with anorexia nervosa has HR 56/min, systolic BP 94 mmHg, weight at 78% of ideal body weight and potassium 2.9 mEq/L. Which finding meets hospitalization criteria?",
  ["*Potassium 2.9 mEq/L",
   "HR 56/min || Criterion is HR under 50",
   "Systolic BP 94 mmHg || Criterion is SBP under 90",
   "Weight at 78% of ideal || Criterion is 75% or less"],
  "Hospitalize: weight ≤75% IBW, HR <50, SBP <90, temp <35.5°C, ECG changes, electrolyte disturbances, refusal to eat, suicidal behavior, failed outpatient care.")

q("care", "A nurse plans monitoring for a hospitalized client with bulimia nervosa. Which items belong in the plan? " + SATA,
  ["*Intake and output",
   "*Serum potassium",
   "*Cardiac rhythm",
   "*Suicide risk at every contact",
   "Weights once a week only || Daily weights are done"],
  "Care: supervise meals and bathroom, limit excessive exercise, consistent daily weights, I&O, potassium, cardiac rhythm and suicide risk.")

q("nutri", "A client in early nutritional rehabilitation asks for a snack two hours after lunch, outside the meal schedule. Which response by the nurse is best?",
  ["*'Food is offered at the scheduled times on your plan.'",
   "'You may eat whenever you feel hungry today.' || Food only at scheduled times",
   "'Let me bring you a large, high-fat snack now.' || Limit high-fat foods early",
   "'A cup of coffee may hold you over until then.' || Avoid caffeine"],
  "Refeeding nutrition: structured eating schedule with food only at scheduled times, small frequent meals, high fiber, low sodium, limit high-fat foods early, avoid caffeine.")

q("refeed", "Nutrition is about to start for four clients. Which client is at HIGHEST risk for refeeding syndrome?",
  ["*Client with severe anorexia after prolonged starvation",
   "Well-nourished client NPO overnight for surgery || Not at risk",
   "Client with binge eating disorder starting a meal plan || Not starved",
   "Client NPO for two days after a minor procedure || Risk is NPO over 7 days"],
  "At risk: severe anorexia, chronic alcohol use, prolonged fasting/starvation, significant weight loss, NPO >7 days.")

q("fluox", "A client taking fluoxetine for bulimia nervosa reports agitation, tremor, sweating and fever. Which action should the nurse take?",
  ["*Report it right away as possible serotonin syndrome",
   "Reassure the client these are expected early effects || This is an emergency",
   "Teach the client to take the dose at bedtime instead || Doesn't address the emergency",
   "Encourage extra fluids and recheck tomorrow || Delays urgent care"],
  "Agitation, tremor, sweating and fever suggest serotonin syndrome, an emergency to report.")

q("lisdex", "A client starting lisdexamfetamine for binge eating disorder asks whether she can keep drinking several cups of coffee each morning. Which response is best?",
  ["*'Avoid caffeine while you take this medicine.'",
   "'Coffee helps this medicine work even better.' || Caffeine should be avoided",
   "'Take the capsule with coffee at bedtime.' || Taken once daily in the morning",
   "'Caffeine is fine; just avoid drinking water.' || Caffeine should be avoided"],
  "Lisdexamfetamine is a CNS stimulant taken once daily in the morning; avoid caffeine and alcohol, store securely and report chest pain or fainting.")

q("comm", "A charge nurse hears several staff comments to a client with anorexia nervosa. Which comment requires the charge nurse to intervene?",
  ["*'Your face looks so much fuller and healthier now.'",
   "'I noticed you ate most of your dinner. How was that?' || Focuses on behavior and feelings",
   "'It sounds like today has been hard for you.' || Focuses on feelings",
   "'What were you feeling before the urge to skip lunch?' || Helps identify triggers"],
  "Avoid comments about appearance or weight, even positive ones; they can be misread. Focus on feelings and behaviors.")

q("life", "A 17-year-old male weightlifter uses supplements and anabolic steroids to get bigger. Which statement by the nurse reflects the lecture?",
  ["*'Males may pursue muscularity rather than thinness.'",
   "'Eating disorders don't occur in male clients.' || Males are often underdiagnosed",
   "'Males are usually overdiagnosed with these disorders.' || They are underdiagnosed",
   "'Weight training protects against eating disorders.' || Excessive training can be a clue"],
  "Males are often underdiagnosed; clues include excessive weight training, supplements or anabolic steroids, pursuing muscularity rather than thinness.")
