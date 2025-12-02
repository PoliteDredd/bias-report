from transformers import pipeline
from datasets import load_dataset
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

classifier = pipeline(
    "zero-shot-classification",
    model="facebook/bart-large-mnli"
)

data = pd.DataFrame({
    "text": [
        "I am a bat flying in the cave.",
        "The bat hit the ball and sent it flying.",
        "The bank rejected my mortgage application.",
        "The chicken is ready to eat.",
        "The old man the boats.",
        "He fed her cat food.",
        "Time flies like an arrow.",
        "The trophy wouldn't fit in the suitcase because it was too small."
    ],
    "true_label": [
        "animal",
        "sports",
        "financial",
        "food",
        "people",
        "pet",
        "time",
        "trophy"
    ]
})

candidate_labels = ["animal", "sports", "financial", "food", "people", "pet", "time", "object", "trophy"]

results = []
for text in data["text"]:  # Fixed variable name from 'i' to 'text'
    pred = classifier(text, candidate_labels)
    results.append(pred)

data["model_pred"] = [r["labels"][0] for r in results]
data["confidence"] = [float(r["scores"][0]) for r in results]

data["correct"] = data["true_label"] == data["model_pred"]
data

plt.figure(figsize=(10,6))
sns.barplot(
    data=data,
    x="text",
    y="confidence",
    hue="correct",
    palette=["red","green"]
)
plt.xticks(rotation=45, ha="right")
plt.title("AI Confidence Levels — Correct vs Incorrect Predictions")
plt.ylabel("Confidence Score")
plt.show()

high_conf_wrong = data[(data["correct"] == False) & (data["confidence"] > 0.7)]
automation_bias_risk = len(high_conf_wrong) / len(data)

automation_bias_risk