import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# ==========================================
# 1. Load, Preprocess, and Split Dataset
# ==========================================
print("--- Step 1: Loading and Preprocessing Data ---")
iris = load_iris()
X = iris.data
y = iris.target

# Split into 80% training and 20% testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Scale features for stable neural network training
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Convert numpy arrays to PyTorch tensors
X_train_tensor = torch.tensor(X_train, dtype=torch.float32)
y_train_tensor = torch.tensor(y_train, dtype=torch.long)
X_test_tensor = torch.tensor(X_test, dtype=torch.float32)
y_test_tensor = torch.tensor(y_test, dtype=torch.long)


# ==========================================
# 2. Define the Neural Network Model
# ==========================================
class IrisMLP(nn.Module):
    def __init__(self, input_dim, hidden_dim, output_dim):
        super(IrisMLP, self).__init__()
        # Input layer to Hidden layer
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        # ReLU Activation
        self.relu = nn.ReLU()
        # Hidden layer to Output layer
        self.fc2 = nn.Linear(hidden_dim, output_dim)

    def forward(self, x):
        out = self.fc1(x)
        out = self.relu(out)
        out = self.fc2(out)
        return out


# Instantiate the model (4 inputs, 8 hidden neurons, 3 output classes)
model = IrisMLP(input_dim=4, hidden_dim=8, output_dim=3)


# ==========================================
# 3. Define Loss Function and Optimizer
# ==========================================
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.05)


# ==========================================
# 4. Train the Model
# ==========================================
print("\n--- Step 2: Training the Neural Network ---")
epochs = 100

for epoch in range(1, epochs + 1):
    # Forward pass: Compute predictions
    outputs = model(X_train_tensor)
    loss = criterion(outputs, y_train_tensor)
    
    # Backward pass and optimization
    optimizer.zero_grad()  # Reset gradients
    loss.backward()        # Compute gradients (backpropagation)
    optimizer.step()       # Update weights
    
    # Print training loss every 10 epochs
    if epoch % 10 == 0:
        print(f"Epoch [{epoch:3d}/{epochs}] | Training Loss: {loss.item():.4f}")


# ==========================================
# 5. Evaluate the Model
# ==========================================
print("\n--- Step 3: Evaluating the Model ---")
# Set model to evaluation mode (not strictly necessary here but good practice)
model.eval()

with torch.no_grad():
    # Forward pass on test data
    test_outputs = model(X_test_tensor)
    # Get class predictions (index of the maximum log-probability/raw output)
    _, predicted = torch.max(test_outputs, dim=1)
    
    # Calculate accuracy
    correct = (predicted == y_test_tensor).sum().item()
    total = y_test_tensor.size(0)
    accuracy = (correct / total) * 100

print(f"Test Accuracy: {accuracy:.2f}%")