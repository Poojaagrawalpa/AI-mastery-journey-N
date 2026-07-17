import numpy as np

# 1. Create the exact same synthetic dataset
np.random.seed(42)
X = np.random.rand(100, 2)
true_coefficients = np.array([2.5, 4.2])
true_intercept = 5.0
noise = np.random.randn(100) * 0.1
y = np.dot(X, true_coefficients) + true_intercept + noise

# 2. Custom Gradient Descent function
def train_linear_regression(X, y, learning_rate=0.1, epochs=2000):
    m, n = X.shape
    weights = np.zeros(n)  # Initialize weights to 0
    bias = 0.0             # Initialize bias to 0
    
    for epoch in range(epochs):
        y_pred = np.dot(X, weights) + bias
        
        # Calculate gradients
        dw = (2 / m) * np.dot(X.T, (y_pred - y))
        db = (2 / m) * np.sum(y_pred - y)
        
        # Update parameters
        weights -= learning_rate * dw
        bias -= learning_rate * db
        
    return weights, bias

# 3. Train the custom model
custom_coef, custom_intercept = train_linear_regression(X, y, learning_rate=0.1, epochs=2000)

print("--- Assignment 2: Custom Model (Scratch) ---")
print("Coefficients (w1, w2):", custom_coef)
print("Intercept (b):", custom_intercept)