#!/usr/bin/env python3
"""Text Classification Training - Complete Implementation"""
import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer, Trainer, TrainingArguments
from datasets import Dataset
import numpy as np
from sklearn.metrics import accuracy_score, f1_score
from pathlib import Path

print("🚀 Training Text Classifier")
print("="*60)

# Create sample dataset
sample_data = []
for _ in range(100):
    sample_data.extend([
        {"text": "Hello friend, how are you?", "label": 0},
        {"text": "Meet me alone after school", "label": 1},
        {"text": "Send me your address now!", "label": 2},
    ])

dataset = Dataset.from_list(sample_data)
dataset = dataset.train_test_split(test_size=0.2)

print(f"Train: {len(dataset['train'])} | Test: {len(dataset['test'])}")

# Load model
model = AutoModelForSequenceClassification.from_pretrained("distilbert-base-uncased", num_labels=3)
tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased")

# Tokenize
def tokenize_function(examples):
    return tokenizer(examples["text"], padding="max_length", truncation=True, max_length=128)

tokenized_datasets = dataset.map(tokenize_function, batched=True)

# Metrics
def compute_metrics(eval_pred):
    logits, labels = eval_pred
    predictions = np.argmax(logits, axis=-1)
    return {
        'accuracy': accuracy_score(labels, predictions),
        'f1': f1_score(labels, predictions, average='weighted')
    }

# Train
training_args = TrainingArguments(
    output_dir="models/checkpoints/text_classifier",
    num_train_epochs=3,
    per_device_train_batch_size=8,
    evaluation_strategy="epoch",
    save_strategy="epoch",
    logging_steps=10,
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_datasets["train"],
    eval_dataset=tokenized_datasets["test"],
    compute_metrics=compute_metrics,
)

print("\n🏋️ Training...")
trainer.train()

print("\n📊 Evaluating...")
results = trainer.evaluate()
print(f"Results: {results}")

# Save
Path("models/trained").mkdir(parents=True, exist_ok=True)
model.save_pretrained("models/trained/text_classifier")
tokenizer.save_pretrained("models/trained/text_classifier")

print("\n✅ Training complete!")
print("📁 Model saved to: models/trained/text_classifier")
