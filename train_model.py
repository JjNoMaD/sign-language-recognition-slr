import os
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D
from tensorflow.keras.layers import Flatten, Dense, Dropout
from tensorflow.keras.utils import to_categorical

PROCESSED_DIR = "processed"

X = []
y = []

print("📦 Loading processed data...")

for word in os.listdir(PROCESSED_DIR):

    word_path = os.path.join(PROCESSED_DIR, word)

    if not os.path.isdir(word_path):
        continue

    for file in os.listdir(word_path):

        if not file.endswith(".npy"):
            continue

        path = os.path.join(word_path, file)

        data = np.load(path)

        # use only first skeleton frame
        frame = data[0]

        X.append(frame)
        y.append(word)

X = np.array(X)
y = np.array(y)

print("✅ Total samples:", len(X))

# normalize
X = X / 255.0

# add channel dimension
X = X.reshape(-1, 256, 256, 1)

# encode labels
encoder = LabelEncoder()
y_encoded = encoder.fit_transform(y)

# save class names
np.save("models/class_names.npy", encoder.classes_)

# one-hot encoding
y_cat = to_categorical(y_encoded)

# split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_cat,
    test_size=0.2,
    random_state=42
)

print("🧠 Building CNN model...")

model = Sequential([

    Conv2D(32, (3,3), activation='relu', input_shape=(256,256,1)),
    MaxPooling2D(2,2),

    Conv2D(64, (3,3), activation='relu'),
    MaxPooling2D(2,2),

    Flatten(),

    Dense(128, activation='relu'),
    Dropout(0.5),

    Dense(len(encoder.classes_), activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

print("🚀 Training model...")

model.fit(
    X_train,
    y_train,
    validation_data=(X_test, y_test),
    epochs=10,
    batch_size=8
)

os.makedirs("models", exist_ok=True)

model.save("models/slr_model.h5")

print("🎉 Model saved!")