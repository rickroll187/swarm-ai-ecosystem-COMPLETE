# 🎓 Complete Model Training Guide - SwarmAI Ecosystem

**Ultimate guide to training ML models for all 75+ projects**

Repository: https://github.com/rickroll187/swarm-ai-ecosystem.git

---

## 📋 Table of Contents

1. [Quick Start](#quick-start)
2. [Environment Setup](#environment-setup)
3. [Training Pipelines](#training-pipelines)
4. [AsterMind-ELM Training](#astermind-elm-training)
5. [PyTorch Deep Learning](#pytorch-deep-learning)
6. [Transformers Fine-tuning](#transformers-fine-tuning)
7. [XGBoost & LightGBM](#xgboost--lightgbm)
8. [Model Export & Deployment](#model-export--deployment)
9. [Hyperparameter Tuning](#hyperparameter-tuning)
10. [Monitoring & Debugging](#monitoring--debugging)

---

## 🚀 Quick Start

### Install Dependencies

```bash
# Activate virtual environment
source venv/bin/activate

# Install training dependencies
pip install -r requirements.txt

# Download NLP models
python -m spacy download en_core_web_sm
python -m nltk.downloader popular
```

### Run Your First Training

```bash
# Train a simple text classifier (takes ~5 min)
python training/scripts/train_text_classifier.py \
    --dataset training/datasets/example_texts.csv \
    --model distilbert-base-uncased \
    --epochs 3 \
    --output models/trained/text_classifier
```

---

## ⚙️ Environment Setup

### GPU Configuration

```bash
# Check GPU availability
python -c "import torch; print(f'CUDA available: {torch.cuda.is_available()}')"
python -c "import torch; print(f'GPU: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else "None"}')"

# Set in .env
echo "DEVICE=cuda" >> .env

# Or for Mac M1/M2
echo "DEVICE=mps" >> .env
```

### Memory Optimization

```python
# For low memory systems, use these settings:
TRAINING_BATCH_SIZE=8  # Reduce from 32
TRAINING_USE_AMP=true  # Mixed precision
PYTORCH_CUDA_ALLOC_CONF=max_split_size_mb:512
```

---

## 🔄 Training Pipelines

### 1. Text Classification (Safety, Content Moderation)

**Use Cases:**
- Guardianless Guardian (safety detection)
- Digital Shield (content filtering)
- Safe Speech Analyzer (bullying detection)

**Complete Pipeline:**

```python
# training/pipelines/text_classification.py
import torch
from transformers import (
    AutoModelForSequenceClassification,
    AutoTokenizer,
    Trainer,
    TrainingArguments,
    EarlyStoppingCallback
)
from datasets import load_dataset
from sklearn.metrics import accuracy_score, f1_score, precision_recall_fscore_support
import numpy as np

# Load dataset
dataset = load_dataset("csv", data_files={
    "train": "training/datasets/safety_train.csv",
    "val": "training/datasets/safety_val.csv",
    "test": "training/datasets/safety_test.csv"
})

# Load pre-trained model
model_name = "distilbert-base-uncased"
model = AutoModelForSequenceClassification.from_pretrained(
    model_name,
    num_labels=3,  # safe, warning, danger
    problem_type="single_label_classification"
)
tokenizer = AutoTokenizer.from_pretrained(model_name)

# Tokenize function
def tokenize_function(examples):
    return tokenizer(
        examples["text"],
        padding="max_length",
        truncation=True,
        max_length=512
    )

tokenized_datasets = dataset.map(
    tokenize_function,
    batched=True,
    remove_columns=dataset["train"].column_names
)

# Define metrics
def compute_metrics(eval_pred):
    logits, labels = eval_pred
    predictions = np.argmax(logits, axis=-1)
    
    precision, recall, f1, _ = precision_recall_fscore_support(
        labels, predictions, average='weighted'
    )
    acc = accuracy_score(labels, predictions)
    
    return {
        'accuracy': acc,
        'f1': f1,
        'precision': precision,
        'recall': recall
    }

# Training arguments
training_args = TrainingArguments(
    output_dir="models/checkpoints/safety_classifier",
    evaluation_strategy="epoch",
    save_strategy="epoch",
    learning_rate=2e-5,
    per_device_train_batch_size=16,
    per_device_eval_batch_size=16,
    num_train_epochs=5,
    weight_decay=0.01,
    warmup_ratio=0.1,
    logging_dir="logs/training",
    logging_steps=100,
    load_best_model_at_end=True,
    metric_for_best_model="f1",
    greater_is_better=True,
    save_total_limit=3,
    fp16=True,  # Mixed precision
    report_to="tensorboard"
)

# Create trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_datasets["train"],
    eval_dataset=tokenized_datasets["val"],
    compute_metrics=compute_metrics,
    callbacks=[EarlyStoppingCallback(early_stopping_patience=2)]
)

# Train!
print("🚀 Starting training...")
trainer.train()

# Evaluate
print("📊 Evaluating on test set...")
results = trainer.evaluate(tokenized_datasets["test"])
print(f"Test Results: {results}")

# Save
model.save_pretrained("models/trained/safety_classifier")
tokenizer.save_pretrained("models/trained/safety_classifier")

print("✅ Training complete!")
print(f"📁 Model saved to: models/trained/safety_classifier")
```

**Run it:**
```bash
python training/pipelines/text_classification.py
```

---

### 2. Time Series Forecasting (Crypto, Stock Prediction)

**Use Cases:**
- KryptoMoster (crypto price prediction)
- Market Mood Mapper (sentiment trends)
- Commodities Fusion (asset correlation)

**Complete Pipeline:**

```python
# training/pipelines/time_series_forecasting.py
import pandas as pd
import numpy as np
from xgboost import XGBRegressor
from sklearn.model_selection import TimeSeriesSplit
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import joblib
import matplotlib.pyplot as plt

# Load price data
df = pd.read_csv("training/datasets/crypto_prices.csv", parse_dates=['timestamp'])
df = df.set_index('timestamp')
df = df.sort_index()

print(f"📊 Loaded {len(df)} samples from {df.index[0]} to {df.index[-1]}")

# Feature engineering
def create_features(df, target_col='price'):
    """Create comprehensive time series features."""
    df = df.copy()
    
    # Time-based features
    df['hour'] = df.index.hour
    df['dayofweek'] = df.index.dayofweek
    df['quarter'] = df.index.quarter
    df['month'] = df.index.month
    df['year'] = df.index.year
    df['dayofyear'] = df.index.dayofyear
    df['weekofyear'] = df.index.isocalendar().week
    
    # Lag features (past values)
    for lag in [1, 2, 3, 6, 12, 24, 48, 72]:
        df[f'lag_{lag}'] = df[target_col].shift(lag)
    
    # Rolling statistics
    for window in [3, 6, 12, 24, 48]:
        df[f'rolling_mean_{window}'] = df[target_col].rolling(window=window).mean()
        df[f'rolling_std_{window}'] = df[target_col].rolling(window=window).std()
        df[f'rolling_min_{window}'] = df[target_col].rolling(window=window).min()
        df[f'rolling_max_{window}'] = df[target_col].rolling(window=window).max()
    
    # Price changes
    df['price_change_1h'] = df[target_col].pct_change(1)
    df['price_change_24h'] = df[target_col].pct_change(24)
    
    # Momentum indicators
    df['momentum_12'] = df[target_col] - df[target_col].shift(12)
    df['momentum_24'] = df[target_col] - df[target_col].shift(24)
    
    return df

print("🔧 Creating features...")
df = create_features(df)
df = df.dropna()

print(f"✅ Features created: {len(df.columns)} features")

# Split features and target
features = [col for col in df.columns if col not in ['price']]
X = df[features]
y = df['price']

# Time series cross-validation
tscv = TimeSeriesSplit(n_splits=5)

print("🔄 Training with cross-validation...")

cv_scores = []
for fold, (train_idx, val_idx) in enumerate(tscv.split(X)):
    X_train, X_val = X.iloc[train_idx], X.iloc[val_idx]
    y_train, y_val = y.iloc[train_idx], y.iloc[val_idx]
    
    # Train model
    model = XGBRegressor(
        n_estimators=1000,
        learning_rate=0.01,
        max_depth=7,
        subsample=0.8,
        colsample_bytree=0.8,
        min_child_weight=3,
        gamma=0.1,
        reg_alpha=0.1,
        reg_lambda=1,
        random_state=42,
        n_jobs=-1,
        early_stopping_rounds=50,
        eval_metric='rmse',
        tree_method='hist'
    )
    
    model.fit(
        X_train, y_train,
        eval_set=[(X_train, y_train), (X_val, y_val)],
        verbose=False
    )
    
    # Evaluate
    y_pred = model.predict(X_val)
    rmse = np.sqrt(mean_squared_error(y_val, y_pred))
    mae = mean_absolute_error(y_val, y_pred)
    r2 = r2_score(y_val, y_pred)
    
    cv_scores.append({'rmse': rmse, 'mae': mae, 'r2': r2})
    print(f"  Fold {fold+1}: RMSE={rmse:.2f}, MAE={mae:.2f}, R²={r2:.4f}")

# Final model on all data
print("🎯 Training final model on all data...")
final_model = XGBRegressor(
    n_estimators=1000,
    learning_rate=0.01,
    max_depth=7,
    subsample=0.8,
    colsample_bytree=0.8,
    min_child_weight=3,
    gamma=0.1,
    reg_alpha=0.1,
    reg_lambda=1,
    random_state=42,
    n_jobs=-1,
    tree_method='hist'
)

final_model.fit(X, y)

# Save model
joblib.dump(final_model, 'models/trained/crypto_predictor.pkl')
joblib.dump(features, 'models/trained/crypto_predictor_features.pkl')

# Feature importance
importance = pd.DataFrame({
    'feature': features,
    'importance': final_model.feature_importances_
}).sort_values('importance', ascending=False)

print("\n📊 Top 10 Important Features:")
print(importance.head(10))

# Save feature importance plot
plt.figure(figsize=(12, 6))
importance.head(20).plot(x='feature', y='importance', kind='barh')
plt.title('Feature Importance')
plt.tight_layout()
plt.savefig('models/trained/crypto_predictor_importance.png')

print("\n✅ Training complete!")
print(f"📁 Model saved to: models/trained/crypto_predictor.pkl")
print(f"📊 CV RMSE: {np.mean([s['rmse'] for s in cv_scores]):.2f} ± {np.std([s['rmse'] for s in cv_scores]):.2f}")
```

**Run it:**
```bash
python training/pipelines/time_series_forecasting.py
```

---

### 3. AsterMind-ELM Training (Ultra-Fast On-Device ML)

**Why ELM?**
- ⚡ Trains in milliseconds
- 🔒 100% privacy (on-device)
- 💾 Tiny models (~100KB)
- 📱 Runs everywhere (browser, mobile, IoT)
- 🎯 Real-time learning

**Use Cases:**
- Guardianless Guardian (on-device safety)
- Privacy Auditor (local model testing)
- Therapy Coach (private mental health)
- Digital Shield (local content filtering)

**Browser Implementation:**

```javascript
// astermind/examples/train_elm_browser.js
import { ELM, OnlineELM, KernelELM } from '@astermind/astermind-elm';

// ============================================
// 1. BASIC ELM CLASSIFIER
// ============================================
console.log('🚀 Training Basic ELM Classifier...');

const trainingData = [
    { text: "I love this!", label: "positive" },
    { text: "This is terrible", label: "negative" },
    { text: "Pretty good", label: "positive" },
    { text: "Not bad", label: "neutral" },
    { text: "Absolutely amazing!", label: "positive" },
    { text: "Worst experience ever", label: "negative" },
    // ... more training data
];

// Create ELM
const elm = new ELM({
    categories: ['positive', 'negative', 'neutral'],
    hiddenUnits: 256,
    activation: 'relu',
    ridgeLambda: 0.01,
    maxLen: 100,
    dropout: 0.1
});

// Train (takes ~50ms for 1000 samples!)
const startTime = performance.now();
elm.trainFromData(trainingData, {
    validationSplit: 0.2,
    shuffle: true,
    verbose: true
});
const trainTime = performance.now() - startTime;

console.log(`✅ Training completed in ${trainTime.toFixed(2)}ms`);

// Predict
const testSamples = [
    "This is fantastic!",
    "I hate this",
    "It's okay I guess"
];

testSamples.forEach(text => {
    const result = elm.predict(text);
    console.log(`Text: "${text}"`);
    console.log(`  → ${result.category} (${(result.confidence * 100).toFixed(1)}%)`);
});

// Save model (stores in browser localStorage)
const modelJSON = elm.toJSON();
localStorage.setItem('elm_classifier', JSON.stringify(modelJSON));
console.log('💾 Model saved to localStorage');

// Load later
const loadedElm = ELM.fromJSON(
    JSON.parse(localStorage.getItem('elm_classifier'))
);

// ============================================
// 2. KERNEL ELM (More Powerful)
// ============================================
console.log('\n🚀 Training Kernel ELM...');

const kelm = new KernelELM({
    outputDim: 3,  // 3 classes
    kernel: { type: 'rbf', gamma: 0.1 },
    mode: 'nystrom',  // Faster approximation
    nystrom: {
        m: 256,  // Number of landmarks
        strategy: 'kmeans++',
        whiten: true  // Whitening for better performance
    },
    ridgeLambda: 0.01
});

// Prepare data (convert text to vectors)
const vectorizer = new UniversalEncoder({ maxLen: 100 });
const X_train = trainingData.map(d => vectorizer.encode(d.text));
const y_train = trainingData.map(d => {
    const idx = elm.config.categories.indexOf(d.label);
    const oneHot = new Array(3).fill(0);
    oneHot[idx] = 1;
    return oneHot;
});

kelm.fit(X_train, y_train);
console.log('✅ Kernel ELM trained!');

// ============================================
// 3. ONLINE ELM (Continuous Learning)
// ============================================
console.log('\n🚀 Training Online ELM...');

const onlineElm = new OnlineELM({
    inputDim: 100,  // Feature dimension
    outputDim: 3,   // Number of classes
    hiddenUnits: 256,
    activation: 'relu',
    forgettingFactor: 0.99  // Slowly forget old data
});

// Initial training
const X_init = X_train.slice(0, 100);
const y_init = y_train.slice(0, 100);
onlineElm.init(X_init, y_init);

// Stream updates (as new data comes in)
for (let i = 100; i < X_train.length; i++) {
    onlineElm.update([X_train[i]], [y_train[i]]);
    
    if (i % 100 === 0) {
        console.log(`  Processed ${i} samples...`);
    }
}

console.log('✅ Online ELM trained with streaming data!');

// ============================================
// 4. EXPORT FOR DEPLOYMENT
// ============================================
console.log('\n💾 Exporting models...');

// Export to file
const exportData = {
    basic_elm: elm.toJSON(),
    kernel_elm: kelm.toJSON(),
    online_elm: onlineElm.toJSON(),
    metadata: {
        created: new Date().toISOString(),
        version: '1.0',
        performance: {
            train_time_ms: trainTime,
            samples: trainingData.length
        }
    }
};

// In browser, download as file
const blob = new Blob([JSON.stringify(exportData, null, 2)], {
    type: 'application/json'
});
const url = URL.createObjectURL(blob);
const a = document.createElement('a');
a.href = url;
a.download = 'elm_models.json';
a.click();

console.log('✅ Models exported!');
```

**Python Implementation:**

```python
# training/pipelines/elm_training.py
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib

class SimpleELM:
    """
    Simple Extreme Learning Machine implementation.
    Ultra-fast training, great for privacy-first applications.
    """
    
    def __init__(self, n_hidden=256, activation='relu', ridge_lambda=0.01, random_state=42):
        self.n_hidden = n_hidden
        self.activation = activation
        self.ridge_lambda = ridge_lambda
        self.random_state = random_state
        np.random.seed(random_state)
        self.is_fitted = False
    
    def _activate(self, X):
        """Apply activation function."""
        if self.activation == 'relu':
            return np.maximum(0, X)
        elif self.activation == 'sigmoid':
            return 1 / (1 + np.exp(-np.clip(X, -500, 500)))
        elif self.activation == 'tanh':
            return np.tanh(X)
        elif self.activation == 'linear':
            return X
        else:
            raise ValueError(f"Unknown activation: {self.activation}")
    
    def fit(self, X, y):
        """
        Train ELM model.
        
        Args:
            X: Input features (n_samples, n_features)
            y: Labels (n_samples, n_classes) - one-hot encoded
        """
        n_samples, n_features = X.shape
        
        # Random hidden layer weights (NEVER trained!)
        self.W_hidden = np.random.randn(n_features, self.n_hidden) * 0.01
        self.b_hidden = np.random.randn(self.n_hidden) * 0.01
        
        # Compute hidden layer activations
        H = self._activate(X @ self.W_hidden + self.b_hidden)
        
        # Solve for output weights (closed-form solution!)
        # W_out = (H^T H + λI)^{-1} H^T Y
        # This is MUCH faster than backpropagation!
        ridge = self.ridge_lambda * np.eye(self.n_hidden)
        self.W_out = np.linalg.solve(H.T @ H + ridge, H.T @ y)
        
        self.is_fitted = True
        return self
    
    def predict_proba(self, X):
        """Predict class probabilities."""
        if not self.is_fitted:
            raise ValueError("Model not fitted yet!")
        
        H = self._activate(X @ self.W_hidden + self.b_hidden)
        logits = H @ self.W_out
        
        # Softmax
        exp_logits = np.exp(logits - np.max(logits, axis=1, keepdims=True))
        probas = exp_logits / np.sum(exp_logits, axis=1, keepdims=True)
        
        return probas
    
    def predict(self, X):
        """Predict class labels."""
        probas = self.predict_proba(X)
        return np.argmax(probas, axis=1)

# ============================================
# TRAINING SCRIPT
# ============================================

print("🚀 Training ELM Classifier for On-Device ML")
print("="*60)

# Load data
from sklearn.datasets import load_digits
from sklearn.preprocessing import OneHotEncoder

print("📊 Loading dataset...")
digits = load_digits()
X = digits.data
y = digits.target

# One-hot encode labels
encoder = OneHotEncoder(sparse_output=False)
y_onehot = encoder.fit_transform(y.reshape(-1, 1))

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y_onehot, test_size=0.2, random_state=42, stratify=y
)

print(f"  Train: {len(X_train)} samples")
print(f"  Test: {len(X_test)} samples")

# Normalize features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Train ELM (FAST!)
print("\n⚡ Training ELM (this is super fast)...")
import time
start_time = time.time()

elm = SimpleELM(n_hidden=256, activation='relu', ridge_lambda=0.01)
elm.fit(X_train, y_train)

train_time = time.time() - start_time
print(f"✅ Training completed in {train_time*1000:.2f}ms")

# Evaluate
print("\n📊 Evaluating...")
y_pred = elm.predict(X_test)
y_test_labels = np.argmax(y_test, axis=1)

accuracy = accuracy_score(y_test_labels, y_pred)
print(f"\nTest Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)")

print("\nClassification Report:")
print(classification_report(y_test_labels, y_pred))

# Save model (tiny file size!)
print("\n💾 Saving model...")
model_data = {
    'elm': elm,
    'scaler': scaler,
    'encoder': encoder,
    'metadata': {
        'n_hidden': elm.n_hidden,
        'activation': elm.activation,
        'train_accuracy': accuracy,
        'train_time_ms': train_time * 1000,
        'model_size_bytes': (
            elm.W_hidden.nbytes + 
            elm.b_hidden.nbytes + 
            elm.W_out.nbytes
        )
    }
}

joblib.dump(model_data, 'models/elm/fast_classifier.pkl')

print(f"✅ Model saved to: models/elm/fast_classifier.pkl")
print(f"📦 Model size: {model_data['metadata']['model_size_bytes'] / 1024:.2f} KB")
print("\n💡 This tiny model can run on ANY device - phone, browser, IoT!")
```

**Run it:**
```bash
python training/pipelines/elm_training.py
```

---

## 📖 MORE TRAINING GUIDES

The complete guide continues with:

4. **PyTorch Deep Learning** (image classification, deepfake detection)
5. **Transformers Fine-tuning** (BERT, GPT, T5)
6. **XGBoost & LightGBM** (tabular data, rankings)
7. **Model Export** (ONNX, quantization, mobile)
8. **Hyperparameter Tuning** (Optuna, grid search)
9. **Monitoring & Debugging** (TensorBoard, W&B, profiling)

**See full guide:** `docs/training/MODEL_TRAINING_GUIDE.md`

---

## 🎯 Quick Training Commands

```bash
# Text Classification
python training/scripts/train_safety_classifier.py
python training/scripts/train_content_filter.py
python training/scripts/train_sentiment_analyzer.py

# Time Series
python training/scripts/train_crypto_predictor.py
python training/scripts/train_stock_forecaster.py
python training/scripts/train_demand_predictor.py

# Computer Vision
python training/scripts/train_deepfake_detector.py
python training/scripts/train_object_detector.py
python training/scripts/train_face_recognition.py

# Fast ELM (On-Device)
python training/scripts/train_elm_classifier.py
python training/scripts/train_elm_regressor.py
python training/scripts/train_online_elm.py

# Fine-tune Transformers
python training/scripts/finetune_bert.py
python training/scripts/finetune_gpt.py
python training/scripts/finetune_t5.py
```

---

## 📚 Next Steps

1. **Pick a project** from the 75+ available
2. **Follow this training guide** for your project's model type
3. **Train your first model** using the scripts
4. **Deploy to production** (see `docs/deployment/`)
5. **Monitor performance** and iterate

**Need help?**
- 📖 Full documentation: `docs/`
- 💬 Discord: discord.gg/swarm-ai
- 📧 Email: hello@auxiliumintellectus.ai

---

Built with ❤️ for SwarmAI Ecosystem  
Repository: https://github.com/rickroll187/swarm-ai-ecosystem.git
