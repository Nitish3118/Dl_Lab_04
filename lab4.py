from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import SimpleRNN, LSTM, GRU, Dense
import numpy as np
import time

# Dummy dataset (sequence data)
X = np.random.rand(100, 10, 1)
y = np.random.rand(100, 1)

def build_model(model_type):
    model = Sequential()

    if model_type == "RNN":
        model.add(SimpleRNN(32, input_shape=(10,1)))

    elif model_type == "LSTM":
        model.add(LSTM(32, input_shape=(10,1)))

    elif model_type == "GRU":
        model.add(GRU(32, input_shape=(10,1)))

    model.add(Dense(1))
    model.compile(optimizer='adam', loss='mse')
    return model

# Training and comparison
for model_type in ["RNN", "LSTM", "GRU"]:
    print(f"\nTraining {model_type} Model...")

    model = build_model(model_type)

    start = time.time()
    history = model.fit(X, y, epochs=5, verbose=1)
    end = time.time()

    print(f"{model_type} Training Time: {end - start:.2f} seconds")