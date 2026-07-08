import tensorflow as tf
import matplotlib.pyplot as plt
from PIL import Image
from PIL import ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES = True
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D
from tensorflow.keras.layers import MaxPooling2D
from tensorflow.keras.layers import Flatten
from tensorflow.keras.layers import Dense
from tensorflow.keras.layers import Dropout

IMAGE_SIZE = (224,224)

BATCH_SIZE = 32

EPOCHS = 15

TRAIN_DIR = "dataset_fracture/train"

VAL_DIR = "dataset_fracture/val"

TEST_DIR = "dataset_fracture/test"

train_generator = ImageDataGenerator(

    rescale=1./255,

    rotation_range=15,

    zoom_range=0.2,

    horizontal_flip=True

)

test_generator = ImageDataGenerator(

    rescale=1./255

)

train_data = train_generator.flow_from_directory(

    TRAIN_DIR,

    target_size=IMAGE_SIZE,

    batch_size=BATCH_SIZE,

    class_mode="binary"

)

val_data = test_generator.flow_from_directory(

    VAL_DIR,

    target_size=IMAGE_SIZE,

    batch_size=BATCH_SIZE,

    class_mode="binary"

)

test_data = test_generator.flow_from_directory(

    TEST_DIR,

    target_size=IMAGE_SIZE,

    batch_size=BATCH_SIZE,

    class_mode="binary"

)

model = Sequential()

model.add(

    Conv2D(

        32,

        (3,3),

        activation="relu",

        input_shape=(224,224,3)

    )

)

model.add(MaxPooling2D())

model.add(

    Conv2D(

        64,

        (3,3),

        activation="relu"

    )

)

model.add(MaxPooling2D())

model.add(

    Conv2D(

        128,

        (3,3),

        activation="relu"

    )

)

model.add(MaxPooling2D())

model.add(Flatten())

model.add(

    Dense(

        256,

        activation="relu"

    )

)

model.add(Dropout(0.5))

model.add(

    Dense(

        1,

        activation="sigmoid"

    )

)

model.compile(

    optimizer="adam",

    loss="binary_crossentropy",

    metrics=["accuracy"]

)

history = model.fit(

    train_data,

    validation_data=val_data,

    epochs=EPOCHS

)

loss,accuracy=model.evaluate(test_data)

print()

print("Test Accuracy :",accuracy)

model.save("ai/fracture_model.keras")

print()

print("Fracture Model Saved")

plt.plot(history.history["accuracy"])

plt.plot(history.history["val_accuracy"])

plt.title("Fracture Accuracy")

plt.legend(["Train","Validation"])

plt.show()