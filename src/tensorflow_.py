import numpy as np
import tensorflow as tf


# --- tensors ---
x = tf.constant([[1.0, 2.0], [3.0, 4.0]])
y = tf.ones((2, 3))
z = tf.random.normal((4, 4), seed=0)


# --- numpy round-trip ---
a = np.array([1, 2, 3], dtype=np.float32)
t = tf.convert_to_tensor(a)
back = t.numpy()


# --- keras Sequential ---
model = tf.keras.Sequential(
    [
        tf.keras.layers.Input(shape=(28, 28, 1)),
        tf.keras.layers.Conv2D(32, 3, activation="relu"),
        tf.keras.layers.GlobalAveragePooling2D(),
        tf.keras.layers.Dense(10, activation="softmax"),
    ]
)
model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])


# --- load / save weights ---
# model.load_weights("weights.ckpt")
# model.save_weights("weights.ckpt")


# --- @tf.function ---
@tf.function
def add_one(t: tf.Tensor) -> tf.Tensor:
    return t + 1.0
