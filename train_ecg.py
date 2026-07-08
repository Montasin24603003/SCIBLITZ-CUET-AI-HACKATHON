import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras import layers, models
import os

# ===========================
# Dataset Path
# ===========================

DATASET_PATH = "../dataset_ecg"

IMG_SIZE = (224, 224)
BATCH_SIZE = 16

# ===========================
# Image Generator
# ===========================

train_datagen = ImageDataGenerator(
    rescale=1.0 / 255,
    validation_split=0.20,
    rotation_range=20,
    zoom_range=0.20,
    width_shift_range=0.10,
    height_shift_range=0.10,
    horizontal_flip=True
)

train_generator = train_datagen.flow_from_directory(
    DATASET_PATH,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="training",
    shuffle=True
)

validation_generator = train_datagen.flow_from_directory(
    DATASET_PATH,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="validation",
    shuffle=False
)

print("\nDetected Classes:")
print(train_generator.class_indices)

# ===========================
# CNN Model
# ===========================

model = models.Sequential([

    layers.Input(shape=(224,224,3)),

    layers.Conv2D(32,(3,3),activation="relu"),
    layers.MaxPooling2D(),

    layers.Conv2D(64,(3,3),activation="relu"),
    layers.MaxPooling2D(),

    layers.Conv2D(128,(3,3),activation="relu"),
    layers.MaxPooling2D(),

    layers.Flatten(),

    layers.Dense(256,activation="relu"),
    layers.Dropout(0.5),

    layers.Dense(train_generator.num_classes,activation="softmax")

])

model.compile(

    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]

)

# ===========================
# Train
# ===========================

history = model.fit(

    train_generator,
    validation_data=validation_generator,
    epochs=15

)

# ===========================
# Save Model
# ===========================

os.makedirs("../models", exist_ok=True)

model.save("../models/ecg_model.keras")

print("\n====================================")
print("ECG MODEL TRAINED SUCCESSFULLY")
print("Saved -> models/ecg_model.keras")
print("====================================")