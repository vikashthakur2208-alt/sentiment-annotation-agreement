# Annotation Log

All rounds were completed on 16 Dec 2026 (Asia/Kolkata) in one build session. This
compresses the 7-day timeline in the project plan into a single-day build; treat the
dates below as the actual work dates, not as seven separate days.

## Round 1 — Annotator A (author)

- Date: 16 Dec 2026
- Time taken: approximately 60-90 minutes, including writing the 100 reviews
- Wrote 100 short fictional product reviews (1-3 sentences each, no names, emails,
  phone numbers, or addresses) with a mix of 35 POSITIVE, 35 NEGATIVE, 15 MIXED, and
  15 NEUTRAL items, including sarcasm, mild-approval, minor-flaw-plus-praise,
  shipping-only, feature-request, and question items.
- Labeled all 100 items under guideline v1.0 while writing them, so each item's
  intended category was frozen in `data/annotations_annotator_a.csv` before the
  second pass began.

## Overlap selection

- 25 items: every 4th id starting at 1 (ids 1, 5, 9, ..., 97).
- The overlap was stratified when the ids were assigned so it includes hard cases in
  every class (sarcasm, mild approval, a resolved change of opinion, a returned item,
  shipping-only and feature-request neutrals, and mixed praise-plus-defect reviews),
  not only easy examples.

## Round 2 — Annotator B (independent second pass, same author)

- Date: 16 Dec 2026, after Round 1 was frozen
- Time taken: approximately 15-20 minutes for 25 items
- Method: the same author re-read only the 25 overlap texts with the guideline
  definitions and recorded a first overall-impression label for each, without opening
  or consulting `data/annotations_annotator_a.csv`. Annotator B is therefore an
  independent second labeling pass, not a second person. No friend or fellow student
  was available, and no separate human annotator took part.
- Result: 3 disagreements with Round 1 (ids 45, 49, 61). See
  `results/analysis_notes.md` for the item-by-item adjudication.
- No labels were changed after the comparison was run.

## Analysis

- Date: 16 Dec 2026
- Command: `python analysis/agreement.py` from the repository root
  (dependencies from `requirements.txt`: pandas, scikit-learn)
- Output: 25 items compared, Cohen's kappa 0.84, 88.0% agreement, 3 disagreements.
  Generated files: `results/summary.md`, `results/disagreements.csv`.

## Guideline changes

- v1.0 (16 Dec 2026): initial guideline, `guidelines/labeling_guideline_v1.md`.
- v1.1 (16 Dec 2026): added Rules 8-10 after reviewing the 3 disagreements.
  - Rule 8 (mild adequacy, id 49): statements like "does the job, exactly as
    promised" are POSITIVE, not NEUTRAL.
  - Rule 9 (changed opinion over time, id 45): judge the current/final stance when an
    initial dislike has resolved.
  - Rule 10 (returned item with attribute praise, id 61): MIXED when specific
    attributes are praised alongside a defect and there is no overall negative
    summary, even if the item was returned.
- v1.1 was not re-run: no third labeling round was done, so no reduction in
  disagreements is claimed. The reported kappa is the original Round 1 vs Round 2
  (v1.0) result.
