"""
Compute agreement between two annotators on the sentiment task.
Usage: python analysis/agreement.py
Run from the repository root.
"""

import os

import pandas as pd
from sklearn.metrics import cohen_kappa_score, confusion_matrix

LABELS = ["POSITIVE", "NEGATIVE", "MIXED", "NEUTRAL"]

os.makedirs("results", exist_ok=True)

# Load data
items = pd.read_csv("data/sample_items.csv")
a = pd.read_csv("data/annotations_annotator_a.csv")
b = pd.read_csv("data/annotations_annotator_b.csv")

# Keep only items labeled by both annotators
merged = b.merge(a, on="id", suffixes=("_b", "_a"))
merged = merged.merge(items, on="id")

print(f"Items compared: {len(merged)}")

# Agreement metrics
kappa = cohen_kappa_score(merged["label_a"], merged["label_b"])
percent = (merged["label_a"] == merged["label_b"]).mean() * 100

print(f"Cohen's kappa: {kappa:.2f}")
print(f"Percent agreement: {percent:.1f}%")

# Confusion matrix
cm = confusion_matrix(merged["label_a"], merged["label_b"], labels=LABELS)
cm_df = pd.DataFrame(cm, index=[f"A:{l}" for l in LABELS], columns=[f"B:{l}" for l in LABELS])
print("\nConfusion matrix:")
print(cm_df)

# Label distribution
print("\nLabel distribution (Annotator A, all items):")
print(a["label"].value_counts())

# Disagreements
disagree = merged[merged["label_a"] != merged["label_b"]].copy()
disagree.to_csv("results/disagreements.csv", index=False)
print(f"\nDisagreements: {len(disagree)} (saved to results/disagreements.csv)")

# Save summary
with open("results/summary.md", "w") as f:
    f.write("# Agreement Summary\n\n")
    f.write(f"- Items compared: {len(merged)}\n")
    f.write(f"- Cohen's kappa: {kappa:.2f}\n")
    f.write(f"- Percent agreement: {percent:.1f}%\n")
    f.write(f"- Disagreements: {len(disagree)}\n")
