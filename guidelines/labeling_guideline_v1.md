# Sentiment Labeling Guideline v1.0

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

## Edge Cases

| Case | Label | Reason |
|---|---|---|
| "Didn't expect much, and it still disappointed me." | NEGATIVE | Clear disappointment |
| "I'd buy it again, though the color faded." | POSITIVE | Recommendation outweighs a minor flaw |
| "Works fine for what it is." | POSITIVE | Mild approval |
| "Shipping took three weeks." (no product opinion) | NEUTRAL | Complaint is about shipping, not the product, unless the writer blames the product |
| "Good thing I bought the warranty." | NEGATIVE | Implies a problem occurred |

## Version History
- v1.0: Initial guideline (this document)
