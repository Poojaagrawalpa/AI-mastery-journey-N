import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    confusion_matrix, 
    classification_report, 
    roc_curve, 
    auc, 
    ConfusionMatrixDisplay
)

# =====================================================================
# 1. Load Dataset & Train-Test Split
# =====================================================================
print("--- Step 1: Loading Dataset & Splitting ---")
data = load_breast_cancer()
X = data.data
y = data.target  # Note: 0 = 'malignant', 1 = 'benign'
target_names = data.target_names  # ['malignant', 'benign']

# Split into 80% train and 20% test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f"Training set size: {X_train.shape[0]} samples")
print(f"Testing set size: {X_test.shape[0]} samples\n")


# =====================================================================
# 2. Feature Scaling (Preventing Data Leakage)
# =====================================================================
print("--- Step 2: Feature Scaling ---")
scaler = StandardScaler()
# Fit ONLY on training data, then transform both train and test sets
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
print("Features successfully normalized to mean=0 and variance=1.\n")


# =====================================================================
# 3. Model Training
# =====================================================================
print("--- Step 3: Training Logistic Regression Model ---")
model = LogisticRegression(random_state=42)
model.fit(X_train_scaled, y_train)
print("Model training complete.\n")


# =====================================================================
# 4. Model Evaluation & Deliverables
# =====================================================================
print("--- Step 4: Model Evaluation ---")

# Generate predictions
y_pred = model.predict(X_test_scaled)
# Predict probabilities for the positive class (benign is 1, malignant is 0)
# To get probabilities for 'malignant' (0) we calculate: 1 - prob_class_1
y_prob = model.predict_proba(X_test_scaled)[:, 1]

# --- Deliverable 1: Classification Report ---
# Class 0 is 'malignant', Class 1 is 'benign'
print("Classification Report:")
print(classification_report(y_test, y_pred, target_names=target_names))


# --- Deliverable 2: Plotting & Visualizing (Confusion Matrix & ROC Curve) ---
# Create a figure with two subplots side-by-side
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Plot A: Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=target_names)
disp.plot(ax=axes[0], cmap='Blues', values_format='d')
axes[0].set_title("Confusion Matrix")
axes[0].grid(False)

# Plot B: ROC Curve and AUC
# We calculate ROC based on predicting class 1 (benign)
fpr, tpr, thresholds = roc_curve(y_test, y_prob)
roc_auc = auc(fpr, tpr)

axes[1].plot(fpr, tpr, color='darkorange', lw=2, label=f'ROC Curve (AUC = {roc_auc:.4f})')
axes[1].plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
axes[1].set_xlim([0.0, 1.0])
axes[1].set_ylim([0.0, 1.05])
axes[1].set_xlabel('False Positive Rate')
axes[1].set_ylabel('True Positive Rate')
axes[1].set_title('Receiver Operating Characteristic (ROC) Curve')
axes[1].legend(loc="lower right")

# Save the plots to your folder
plt.tight_layout()
output_image = "breast_cancer_evaluation.png"
plt.savefig(output_image)
plt.close()

print(f"Success! Evaluation visualization saved to your directory as '{output_image}'.")