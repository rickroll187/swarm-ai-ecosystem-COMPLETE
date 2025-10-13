"""Generate synthetic training data."""
import numpy as np
from sklearn.model_selection import train_test_split

def generate_synthetic_data(n_samples: int = 1000, random_seed: int = 42):
    np.random.seed(random_seed)
    X = np.random.rand(n_samples, 10)
    y = (X[:, 0] * X[:, 2] > 0.5).astype(int)
    return train_test_split(X, y, test_size=0.2, random_state=random_seed)

if __name__ == "__main__":
    X_train, X_test, y_train, y_test = generate_synthetic_data()
    print(f"Generated {len(X_train)} training, {len(X_test)} test samples")
