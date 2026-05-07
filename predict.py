import os
import numpy as np
from tensorflow.keras.models import load_model

MODEL_PATH = "models/slr_model.h5"
CLASS_PATH = "models/class_names.npy"

model = load_model(MODEL_PATH)
class_names = np.load(CLASS_PATH, allow_pickle=True)

sample_path = None

for word in os.listdir("processed"):
    word_path = os.path.join("processed", word)
    if os.path.isdir(word_path):
        files = [f for f in os.listdir(word_path) if f.endswith(".npy")]
        if files:
            sample_path = os.path.join(word_path, files[0])
            true_word = word
            break

if sample_path is None:
    print("No sample found.")
    exit()

data = np.load(sample_path)

# use first frame like training
x = data[0]
x = x / 255.0
x = x.reshape(1, 256, 256, 1)

pred = model.predict(x, verbose=0)
pred_idx = np.argmax(pred)
pred_word = class_names[pred_idx]

print("Sample file:", sample_path)
print("True label:", true_word)
print("Predicted:", pred_word)