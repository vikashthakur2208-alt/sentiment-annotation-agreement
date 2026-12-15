# Analysis Notes

## 1. What is the kappa, and how does it compare to the interpretation table?

Cohen's kappa is 0.84 on the 25 double-labeled items (88.0% percent agreement, 3
disagreements), from `results/summary.md`. On the interpretation table in the project
plan, a kappa above 0.80 is "Strong", so 0.84 sits just inside that band. That result
should be read with its limitations in mind: the reviews were written for this project
and the second pass was an independent relabel by the same author rather than a second
person, so 0.84 is likely higher than the same guideline would produce between two
independent human annotators on real-world reviews.

## 2. Which pair of labels was confused most often?

No single pair repeats. Each of the 3 disagreements is a different pair: POSITIVE vs
MIXED (id 45), POSITIVE vs NEUTRAL (id 49), and MIXED vs NEGATIVE (id 61). Looking at
the confusion matrix, the POSITIVE row is the only one that splits (5 POSITIVE /
1 MIXED / 1 NEUTRAL from Annotator B), so 2 of the 3 disagreements involve where mild
or qualified approval stops being POSITIVE. NEGATIVE and NEUTRAL were never confused
with anything in this round.

## 3. Three disagreements, adjudicated

### Id 45 — "The color is not what I wanted, but now that I have used it for a month, I actually like it."

- Annotator A: POSITIVE. Annotator B: MIXED.
- I judge Annotator A correct. The writer's current conclusion is positive, and v1.0
  Rule 7 says a tie is decided by the label closest to the final sentence. The initial
  dislike of the color is presented as resolved after a month of use, so there is no
  ongoing criticism to support MIXED. Annotator B's MIXED reading is still defensible,
  because both a dislike and a liking are stated explicitly.

### Id 49 — "It does the job, nothing more and nothing less. Exactly as promised."

- Annotator A: POSITIVE. Annotator B: NEUTRAL.
- I judge Annotator A correct. "Exactly as promised" is a satisfaction signal:
  expectations were met and the writer reports no disappointment, which is mild
  approval in the same way as the guideline's "Works fine for what it is" example.
  Annotator B's NEUTRAL reading is defensible because "nothing more and nothing less"
  sounds purely factual at first reading.

### Id 61 — "The jacket looks great and feels warm, but I returned it because the zipper snagged every single time."

- Annotator A: MIXED. Annotator B: NEGATIVE.
- I judge Annotator A correct under the v1.0 MIXED definition. The writer clearly
  praises two product attributes (looks and warmth) and clearly criticizes a defect
  (the zipper), and gives no overall negative summary, so both sides carry real weight.
  Annotator B's NEGATIVE reading is defensible because returning the item is a strong
  overall outcome signal. This is the disagreement that most clearly showed a gap in
  v1.0: nothing said how a return should weigh against stated attribute praise.

Full details are in `results/disagreements.csv`.

## 4. Did you change the guideline after Round 1? What changed, and did it reduce disagreements?

Yes. After comparing Round 2 against Round 1, I revised the guideline from v1.0 to
v1.1 (`guidelines/labeling_guideline_v1.1.md`), adding Rule 8 (mild adequacy is
POSITIVE when expectations are signalled as met), Rule 9 (judge the current stance
when an initial dislike has resolved), and Rule 10 (a returned item with specific
attribute praise is MIXED unless the return is the overall verdict or the praise is
only about non-product aspects). Each new rule addresses the specific pattern behind
one disagreement (ids 49, 45, and 61 respectively). I did not run a third labeling
round under v1.1, so I am not claiming a measured reduction in disagreements: the
reported kappa of 0.84 is the original v1.0 Round 1 vs Round 2 result, and v1.1 is a
documented revision for a future round.

## 5. Which label was hardest to define, and why?

POSITIVE was hardest, at its mild end. The definition works for clear praise, but mild
approval ("does the job, exactly as promised", "works fine for what it is") sits close
to NEUTRAL factual description, and qualified approval ("I'd buy it again, though the
color faded") sits close to MIXED. The difficulty is not spotting praise, it is
deciding how much weight a minor flaw or a flat tone carries. NEGATIVE, NEUTRAL, and
clear MIXED cases produced no disagreements in this round, which suggests the other
three definitions behaved consistently on this dataset. The MIXED boundary is the
second hardest area, because "both points carry real weight" (Rule 2) is a judgment
call whenever one defect is serious enough to cause a return.
