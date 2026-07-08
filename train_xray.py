import tensorflow as tf
import matplotlib.pyplot as plt

from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import GlobalAveragePooling2D
from tensorflow.keras.layers import Dense
from tensorflow.keras.layers import Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.callbacks import EarlyStopping
from tensorflow.keras.callbacks import ModelCheckpoint

# ===========================
# Dataset Path
# ===========================

TRAIN_DIR = "dataset_xray/train"
TEST_DIR = "dataset_xray/test"

IMG_SIZE = (224,224)

BATCH_SIZE = 32

# ===========================
# Data Generator
# ===========================

train_datagen = ImageDataGenerator(

    rescale=1./255,

    rotation_range=20,

    zoom_range=0.2,

    horizontal_flip=True

)

test_datagen = ImageDataGenerator(

    rescale=1./255

)

train_generator = train_datagen.flow_from_directory(

    TRAIN_DIR,

    target_size=IMG_SIZE,

    batch_size=BATCH_SIZE,

    class_mode="binary"

)

test_generator = test_datagen.flow_from_directory(

    TEST_DIR,

    target_size=IMG_SIZE,

    batch_size=BATCH_SIZE,

    class_mode="binary"

)

# ===========================
# Base Model
# ===========================

base_model = MobileNetV2(

    weights="imagenet",

    include_top=False,

    input_shape=(224,224,3)

)

base_model.trainable = False

# ===========================
# Custom Layers
# ===========================

x = base_model.output

x = GlobalAveragePooling2D()(x)

x = Dropout(0.4)(x)

output = Dense(

    1,

    activation="sigmoid"

)(x)

model = Model(

    inputs=base_model.input,

    outputs=output

)

# ===========================
# Compile
# ===========================

model.compile(

    optimizer="adam",

    loss="binary_crossentropy",

    metrics=["accuracy"]

)

# ===========================
# Callbacks
# ===========================

callbacks=[

    EarlyStopping(

        patience=5,

        restore_best_weights=True

    ),

    ModelCheckpoint(

        "ai/xray_model.keras",

        save_best_only=True

    )

]

# ===========================
# Train
# ===========================

history = model.fit(

    train_generator,

    validation_data=test_generator,

    epochs=15,

    callbacks=callbacks

)

# ===========================
# Save
# ===========================

model.save("ai/xray_model.keras")

print("X-ray Model Saved!")

# ===========================
# Accuracy Graph
# ===========================

plt.plot(history.history["accuracy"])

plt.plot(history.history["val_accuracy"])

plt.title("X-ray Accuracy")

plt.legend(["Train","Validation"])

plt.show()

# ===========================
# Loss Graph
# ===========================

plt.plot(history.history["loss"])

plt.plot(history.history["val_loss"])

plt.title("X-ray Loss")

plt.legend(["Train","Validation"])

plt.show()