import tensorflow as tf
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix
import numpy as np

layers = tf.keras.layers
models = tf.keras.models
utils = tf.keras.utils
# ==========================================
# DAY 1: DATA PREPARATION
# ==========================================
print("Step 1: Loading and Preprocessing Data...")
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()

# Normalization: Scale pixels from 0-255 to 0-1
# Flattening: Reshape 28x28 images into a 784-element vector
x_train = x_train.reshape(-1, 784).astype('float32') / 255.0
x_test = x_test.reshape(-1, 784).astype('float32') / 255.0

# One-Hot Encoding: Convert labels (e.g., 5) into a list of 10 probabilities
y_train_cat = utils.to_categorical(y_train, 10)
y_test_cat = utils.to_categorical(y_test, 10)

# ==========================================
# DAY 2: DEFINE ARCHITECTURE
# ==========================================
print("Step 2: Building Neural Network Architecture...")
model = models.Sequential([
    # Input Layer: Accepts the 784 pixels
    layers.Input(shape=(784,)),
    # Hidden Layer: 128 neurons using ReLU to find complex patterns
    layers.Dense(128, activation='relu'),
    # Output Layer: 10 neurons using Softmax for probabilities (0-9)
    layers.Dense(10, activation='softmax')
])

# Compile: Setting the Optimizer (Adam) and the Loss Function
model.compile(
    optimizer='adam', 
    loss='categorical_crossentropy', 
    metrics=['accuracy']
)

# Show the "Brain" summary
model.summary()

# ==========================================
# DAY 3: TRAINING & TUNING
# ==========================================
print("\nStep 3: Starting Training (The Learning Phase)...")
# We use 10 epochs and a batch size of 32
history = model.fit(
    x_train, y_train_cat, 
    epochs=10, 
    batch_size=32, 
    validation_split=0.1,
    verbose=1
)

# ==========================================
# DAY 4: EVALUATION & VISUALIZATION
# ==========================================
print("\nStep 4: Evaluating Performance on Unseen Test Data...")
test_loss, test_acc = model.evaluate(x_test, y_test_cat, verbose=0)
print(f"\n>>> FINAL TEST ACCURACY: {test_acc*100:.2f}% <<<")

# 1. Plotting Training History (Accuracy and Loss)
plt.figure(figsize=(12, 4))

# Accuracy Plot
plt.subplot(1, 2, 1)
plt.plot(history.history['accuracy'], label='Training Accuracy', color='blue')
plt.plot(history.history['val_accuracy'], label='Validation Accuracy', color='orange')
plt.title('Model Accuracy over Epochs')
plt.xlabel('Epoch')
plt.ylabel('Accuracy')
plt.legend()

# Loss Plot
plt.subplot(1, 2, 2)
plt.plot(history.history['loss'], label='Training Loss', color='blue')
plt.plot(history.history['val_loss'], label='Validation Loss', color='orange')
plt.title('Model Loss over Epochs')
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.legend()

print("\nShowing Accuracy/Loss Graphs... (Close the window to see the Confusion Matrix)")
plt.show()

# 2. Generating the Confusion Matrix
print("Generating Confusion Matrix...")
# Predict probabilities for the test set
predictions = model.predict(x_test)
# Convert probabilities to single digit guesses (Argmax)
y_pred = np.argmax(predictions, axis=1)

# Create the Matrix
cm = confusion_matrix(y_test, y_pred)

# Visualize with Seaborn Heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.xlabel('Predicted Label (Model Guess)')
plt.ylabel('True Label (Actual Number)')
plt.title('Confusion Matrix: Where did the model get confused?')
plt.show()

# ==========================================
# DAY 5: FINAL ASSESSMENT
# ==========================================
print("\nStep 5: Project Complete!")
print("Review your graphs and heatmap to explain your results to your mentor.")