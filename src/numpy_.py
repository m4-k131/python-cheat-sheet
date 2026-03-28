import numpy as np


data = [[0.5, 3, 2]]
array_from_data = np.array(data, dtype=np.float32)


# --- zeros / ones / like ---
zeros = np.zeros((32, 32, 3))
zeros = np.zeros_like(zeros)
ones = np.ones((32, 32, 3))
ones = np.ones_like(ones)


# --- RNG (NumPy 2 style) ---
rng = np.random.default_rng(1234)
random_floats = rng.random(ones.shape)
random_ints = rng.integers(0, 10, size=ones.shape)
sample_1d = rng.choice(np.arange(10), size=5, replace=False)


# --- reshape / stack ---
flat = np.arange(12)
reshaped = flat.reshape(3, 4)
stacked = np.stack([flat, flat], axis=0)


# --- linear algebra ---
a = np.array([[1.0, 2.0], [3.0, 4.0]])
inv = np.linalg.inv(a)
norm = np.linalg.norm(a, axis=1)
