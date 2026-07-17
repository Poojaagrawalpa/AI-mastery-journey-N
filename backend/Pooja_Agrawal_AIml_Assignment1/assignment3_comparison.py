import numpy as np
from sklearn.linear_model import LinearRegression

# 1. Create the exact same synthetic dataset
np.random.seed(42)
X = np.random.rand(100, 2)
true_coefficients = np.array([2.5, 4.2])
true_intercept = 5.0
noise = np.random.randn(100) * 0.1
y = np.dot(X, true_coefficients) + true_intercept + noise

# 2. Get Scikit-Learn parameters
sk_model = LinearRegression()
sk_model.fit(X, y)
sk_coef = sk_model.coef_
sk_intercept = sk_model.intercept_

# 3. Get Custom Scratch parameters
def train_linear_regression(X, y, learning_rate=0.1, epochs=2000):
    m, n = X.shape
    weights = np.zeros(n)
    bias = 0.0
    for epoch in range(epochs):
        y_pred = np.dot(X, weights) + bias
        dw = (2 / m) * np.dot(X.T, (y_pred - y))
        db = (2 / m) * np.sum(y_pred - y)
        weights -= learning_rate * dw
        bias -= learning_rate * db
    return weights, bias

custom_coef, custom_intercept = train_linear_regression(X, y, learning_rate=0.1, epochs=2000)

# 4. Compare and print results
print("--- Assignment 3: Comparison ---")
print(f"{'Parameter':<15} | {'Scikit-Learn':<15} | {'Custom (Scratch)':<15}")
print("-" * 52)
print(f"{'Weight 1 (w1)':<15} | {sk_coef[0]:<15.6f} | {custom_coef[0]:<15.6f}")
print(f"{'Weight 2 (w2)':<15} | {sk_coef[1]:<15.6f} | {custom_coef[1]:<15.6f}")
print(f"{'Intercept (b)':<15} | {sk_intercept:<15.6f} | {custom_intercept:<15.6f}")
print("-" * 52)

# Absolute differences
print("Difference in w1:", abs(sk_coef[0] - custom_coef[0]))
print("Difference in w2:", abs(sk_coef[1] - custom_coef[1]))
print("Difference in b :", abs(sk_intercept - custom_intercept))