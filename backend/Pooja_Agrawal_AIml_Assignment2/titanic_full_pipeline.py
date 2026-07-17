
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import LabelEncoder, StandardScaler

# Import ML models for comparison
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression

# =====================================================================
# 1. Data Loading & Selection
# =====================================================================
print("--- Step 1: Loading Data and Selection ---")
url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"
df = pd.read_csv(url)

# Select only specified columns
columns_to_keep = ['survived', 'pclass', 'sex', 'age', 'fare', 'embarked']
df = df[columns_to_keep]

print("Missing values per feature before imputation:")
print(df.isnull().sum())
print("-" * 50)


# =====================================================================
# 2. Handling Missing Values
# =====================================================================
print("--- Step 2: Imputing Missing Values ---")
# Impute age with mean
df['age'] = df['age'].fillna(df['age'].mean())

# Impute embarked with mode (most frequent value)
df['embarked'] = df['embarked'].fillna(df['embarked'].mode()[0])

print("Missing values after imputation:")
print(df.isnull().sum())
print("-" * 50)


# =====================================================================
# 3. Categorical Encoding
# =====================================================================
print("--- Step 3: Categorical Encoding ---")
# Label encode 'sex' to binary numbers (0 or 1)
le = LabelEncoder()
df['sex'] = le.fit_transform(df['sex'])

# One-hot encode 'embarked' into binary vectors
df = pd.get_dummies(df, columns=['embarked'], dtype=int)

print("Data preview after encoding:")
print(df.head())
print("-" * 50)


# =====================================================================
# 4. Feature Scaling
# =====================================================================
print("--- Step 4: Feature Scaling ---")
# Scale age and fare to mean of 0 and variance of 1
scaler = StandardScaler()
df[['age', 'fare']] = scaler.fit_transform(df[['age', 'fare']])

print("Data preview after scaling:")
print(df.head())
print("-" * 50)


# =====================================================================
# 5. Train-Test Split
# =====================================================================
print("--- Step 5: Train-Test Split ---")
X = df.drop(columns=['survived'])
y = df['survived']

# 80% train, 20% test with reproducible random state
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"Training features shape: {X_train.shape}")
print(f"Testing features shape: {X_test.shape}")
print("-" * 50)


# =====================================================================
# Model Pipeline & Comparison with Cross-Validation
# =====================================================================
print("--- Model Pipeline & 5-Fold Cross-Validation ---")

# Define models to compare
models = {
    "Random Forest": RandomForestClassifier(random_state=42),
    "Gradient Boosting": GradientBoostingClassifier(random_state=42),
    "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42)
}

# Evaluate and compare models
for name, model in models.items():
    scores = cross_val_score(model, X_train, y_train, cv=5, scoring='accuracy')
    print(f"{name:20} | CV Mean Accuracy: {scores.mean():.4f} (+/- {scores.std():.4f})")