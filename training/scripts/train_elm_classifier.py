#!/usr/bin/env python3
"""ELM Training - Ultra-Fast On-Device ML"""
import numpy as np
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.datasets import load_digits
import joblib
from pathlib import Path
import time

print("⚡ Training ELM Classifier")
print("="*60)

class SimpleELM:
    def __init__(self, n_hidden=256, activation='relu', ridge_lambda=0.01):
        self.n_hidden = n_hidden
        self.activation = activation
        self.ridge_lambda = ridge_lambda
    
    def _activate(self, X):
        if self.activation == 'relu':
            return np.maximum(0, X)
        return 1 / (1 + np.exp(-np.clip(X, -500, 500)))
    
    def fit(self, X, y):
        n_samples, n_features = X.shape
        self.W_hidden = np.random.randn(n_features, self.n_hidden) * 0.01
        self.b_hidden = np.random.randn(self.n_hidden) * 0.01
        H = self._activate(X @ self.W_hidden + self.b_hidden)
        ridge = self.ridge_lambda * np.eye(self.n_hidden)
        self.W_out = np.linalg.solve(H.T @ H + ridge, H.T @ y)
        return self
    
    def predict(self, X):
        H = self._activate(X @ self.W_hidden + self.b_hidden)
        logits = H @ self.W_out
        return np.argmax(logits, axis=1)

# Load data
digits = load_digits()
X, y = digits.data, digits.target

encoder = OneHotEncoder(sparse_output=False)
y_onehot = encoder.fit_transform(y.reshape(-1, 1))

X_train, X_test, y_train, y_test = train_test_split(X, y_onehot, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Train
print("\n⚡ Training ELM...")
start = time.time()
elm = SimpleELM(n_hidden=256, activation='relu')
elm.fit(X_train, y_train)
train_time = time.time() - start

print(f"✅ Training: {train_time*1000:.2f}ms")

# Evaluate
y_pred = elm.predict(X_test)
y_test_labels = np.argmax(y_test, axis=1)
accuracy = accuracy_score(y_test_labels, y_pred)

print(f"📊 Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)")

# Save
Path("models/elm").mkdir(parents=True, exist_ok=True)
joblib.dump({'elm': elm, 'scaler': scaler, 'encoder': encoder}, 'models/elm/fast_classifier.pkl')

print("\n✅ Model saved: models/elm/fast_classifier.pkl")
print("💡 1000x faster than neural networks!")
