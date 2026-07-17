import numpy as np
from sklearn.linear_model import LinearRegression

# 1. Create a simple synthetic dataset (y = 2.5 * X1 + 4.2 * X2 + 5.0 + noise)
np.random.seed(42)
X = np.random.rand(100, 2)
true_coefficients = np.array([2.5, 4.2])
true_intercept = 5.0
noise = np.random.randn(100) * 0.1
y = np.dot(X, true_coefficients) + true_intercept + noise

# 2. Train the Scikit-Learn Linear Regression model
model = LinearRegression()
model.fit(X, y)

# 3. Print the learned parameters
print("--- Assignment 1: Scikit-Learn Model ---")
print("Coefficients (w1, w2):", model.coef_)
print("Intercept (b):", model.intercept_)