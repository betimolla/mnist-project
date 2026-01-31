MNIST Handwritten Digit Classification 🔢
This project implements a Deep Learning Neural Network to classify handwritten digits (0-9) using the famous MNIST dataset. The model is built using TensorFlow/Keras and achieves a high level of accuracy through a multi-layer architecture.

📋 Project Overview
The "Hello World" of Computer Vision, this project covers the entire machine learning pipeline:

Day 1: Data loading, normalization, and one-hot encoding.

Day 2: Designing a Sequential Neural Network.

Day 3: Model training with the Adam optimizer and validation monitoring.

Day 4: Model evaluation using Accuracy, Loss curves, and a Confusion Matrix.

Day 5: Final assessment and performance reporting.

🚀 Performance Metrics
Final Test Accuracy: 97.49%

Epochs: 10

Batch Size: 32

Optimizer: Adam

Loss Function: Categorical Crossentropy

🏗️ Model Architecture
The model is a Feedforward Neural Network (Multi-Layer Perceptron) with the following structure:

Input Layer: 784 neurons (28x28 flattened image pixels).

Hidden Layer: 128 neurons with ReLU activation.

Output Layer: 10 neurons with Softmax activation (representing digits 0-9).

🛠️ Installation & Usage
Prerequisites
Python 3.10 or 3.11 (Recommended)

TensorFlow

Matplotlib

Seaborn

Scikit-Learn

Setup
Clone the repository:

Bash
git clone https://github.com/yourusername/MNIST_Digit_Project.git
cd MNIST_Digit_Project
Install dependencies:

Bash
pip install tensorflow matplotlib seaborn scikit-learn
Run the application:

Bash
python mnist_full_project.py
📊 Visualizing Results
After running the script, the following visualizations are generated:

Accuracy/Loss Curves: Monitors the learning rate and detects overfitting.

Confusion Matrix: A heatmap showing exactly which digits the model confuses (e.g., mistaking a 4 for a 9).

📂 File Structure
mnist_full_project.py: The main production script containing the full pipeline.

day1_preprocessing.py: Script for data preparation.

day2_architecture.py: Model definition.

day3_training.py: Training logic.

day4_evaluation.py: Evaluation and graphing.

# MNIST Digit Project

Handwritten digit classification using TensorFlow/Keras with a clean, documented pipeline.

## Overview

This repository contains code to train, evaluate, and visualize a neural network on the MNIST dataset (digits 0–9). The project includes data preprocessing, model definition, training, and evaluation scripts.

## Quickstart

1. Ensure you have Python 3.8+ installed.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the main script:

```bash
python mnist_full_project.py
```

## Recommended requirements.txt

```
tensorflow
matplotlib
seaborn
scikit-learn

# optional: jupyter if you use the notebook
jupyter
```

## Files

- `mnist_full_project.py` — Full pipeline runner (preprocess, train, evaluate).
- `train.ipynb` — Notebook for interactive experiments and visualization.
- `day1_preprocessing.py` — Data loading and preprocessing utilities.
- `day2_architecture.py` — Model definitions.
- `day3_training.py` — Training loop and checkpoints.
- `day4_evaluation.py` — Evaluation metrics and plotting utilities.

## Model & Results

- Typical architecture: Flatten → Dense(128, ReLU) → Dense(10, Softmax).
- Example hyperparameters: epochs=10, batch_size=32, optimizer=Adam.
- Example final test accuracy: ~97% (varies by run and seed).

## Visualizations

The project generates:

- Training/validation accuracy & loss plots
- Confusion matrix heatmap

## Notes

- If you don't have MNIST locally, TensorFlow's datasets API will download it automatically during the first run.
- To reproduce results, set random seeds and keep environment consistent (Python & TensorFlow versions).

---

If you'd like, I can:

- add a `requirements.txt` file to the repo,
- commit these changes for you, and/or
- create a short CONTRIBUTING section.
