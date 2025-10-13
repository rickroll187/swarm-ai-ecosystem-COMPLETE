# Training Quick Start Guide

## 1. Text Classification

Train a BERT-based classifier:

```bash
python training/scripts/train_text_classifier.py
```

**What it does:**
- Loads sample safety data
- Trains DistilBERT model
- Evaluates accuracy
- Saves to `models/trained/text_classifier/`

**Time:** ~5 minutes on CPU, ~1 minute on GPU

---

## 2. ELM Training (Fast!)

Train ultra-fast on-device model:

```bash
python training/scripts/train_elm_classifier.py
```

**What it does:**
- Trains in milliseconds
- Creates tiny model (~100KB)
- Perfect for on-device use
- Saves to `models/elm/fast_classifier.pkl`

**Time:** ~50ms!

---

## 3. Custom Training

Create your own training script:

```python
from transformers import AutoModelForSequenceClassification, Trainer

model = AutoModelForSequenceClassification.from_pretrained(
    "distilbert-base-uncased",
    num_labels=3
)

trainer = Trainer(model=model, ...)
trainer.train()
```

---

## Next Steps

1. ✅ Run the training scripts above
2. ✅ Check `models/` folder for saved models
3. ✅ Use models in your projects
4. ✅ Deploy to production

**Need help?** Check full guide in `MODEL_TRAINING_GUIDE.md`
