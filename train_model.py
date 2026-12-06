"""Train a tiny, deliberately synthetic workload model."""
from pathlib import Path
import pickle

import numpy as np
from sklearn.linear_model import LinearRegression

MODEL_PATH = Path(__file__).resolve().parent / "model.pkl"


def train_model():
    # Each row is requests in one minute. Targets are requests next minute.
    current = np.arange(0, 1001, 50).reshape(-1, 1)
    future = current.ravel() * 1.2 + 20
    model = LinearRegression()
    model.fit(current, future)
    with MODEL_PATH.open("wb") as file:
        pickle.dump(model, file, protocol=4)
    return model


if __name__ == "__main__":
    trained = train_model()
    print(f"Model saved to {MODEL_PATH}")
    print(f"Learned rule: future = {trained.coef_[0]:.2f} * current + {trained.intercept_:.2f}")
    print("Synthetic demonstration only; not a real traffic forecasting model.")
