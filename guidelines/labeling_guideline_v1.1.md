# Sentiment Labeling Guideline v1.1

## Task
Read each product review and choose the single label that best describes the writer's overall opinion about the product.

## Labels

### POSITIVE
The writer's overall opinion is favorable. They are satisfied, recommend the product, or express praise without significant complaints.
- Example: "The battery lasts all day and the screen is gorgeous. Love it."
- Example: "Exactly what I needed. Fast shipping too."

### NEGATIVE
The writer's overall opinion is unfavorable. They are disappointed, would not recommend it, or describe a serious problem without meaningful praise.
- Example: "Stopped working after two weeks. Waste of money."
- Example: "The stitching came apart on the first wash. Very disappointed."

### MIXED
The writer clearly praises some aspects and clearly criticizes others, and neither side dominates the overall impression.
- Example: "The sound quality is excellent, but the case cracks easily and the charger is painfully slow."

### NEUTRAL
The review contains no clear opinion. It states facts, asks a question, describes what the product does without judgment, or gives instructions.
- Example: "The package includes two cables and a manual."
- Example: "Does this work with iPhone 15?"

## Decision Rules

1. Judge the overall opinion, not individual words. "Not bad" usually means mildly positive.
2. If the writer praises one aspect and criticizes another, choose MIXED only if both points carry real weight. If one point is minor ("the box was a little dented, but the product works great"), choose POSITIVE.
3. Sarcasm counts as its opposite. "Great, it broke on day one" is NEGATIVE.
4. Questions are NEUTRAL unless the question clearly carries a complaint or praise ("Why does this break every week?" is NEGATIVE).
5. Comparisons are judged by the writer's conclusion. "Better than my old one, but still too expensive" is MIXED.
6. Feature requests alone are NEUTRAL. "Wish it had a headphone jack" is NEGATIVE only if the writer frames it as a serious flaw.
7. If you cannot decide between two labels after careful reading, choose the one closest to the writer's final sentence and add the item to your notes file as "hard."
8. Mild adequacy is POSITIVE, not NEUTRAL, when the writer signals expectations were met without disappointment ("It does the job, nothing more and nothing less. Exactly as promised."). Use NEUTRAL only for purely factual statements with no satisfaction signal.
9. Changed opinion over time: judge the writer's current/final stance. If an initial dislike has clearly resolved ("not what I wanted, but after a month I actually like it"), choose POSITIVE, not MIXED, unless an ongoing criticism remains.
10. Returned item with attribute praise: if the writer praises specific product attributes and also criticizes a defect, and gives no overall negative summary, choose MIXED even if the item was returned. Choose NEGATIVE when the return is presented as the overall verdict or the praise concerns only non-product aspects (for example, polite support).

## Edge Cases

| Case | Label | Reason |
|---|---|---|
| "Didn't expect much, and it still disappointed me." | NEGATIVE | Clear disappointment |
| "I'd buy it again, though the color faded." | POSITIVE | Recommendation outweighs a minor flaw |
| "Works fine for what it is." | POSITIVE | Mild approval |
| "Shipping took three weeks." (no product opinion) | NEUTRAL | Complaint is about shipping, not the product, unless the writer blames the product |
| "Good thing I bought the warranty." | NEGATIVE | Implies a problem occurred |

## Version History
- v1.0: Initial guideline (see labeling_guideline_v1.md)
- v1.1 (16 Dec 2026): Added Rules 8-10 after the Round 1 vs Round 2 disagreement review. The three disagreements (ids 45, 49, 61) were all cases the v1.0 rules did not settle clearly: mild adequacy vs NEUTRAL, a resolved initial dislike, and a returned item with attribute praise. v1.1 was not re-annotated in this project, so the reported kappa remains the original v1.0 result.
