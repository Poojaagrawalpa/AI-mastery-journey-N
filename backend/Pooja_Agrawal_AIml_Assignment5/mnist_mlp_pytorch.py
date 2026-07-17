import torch
import torch.nn as nn
import torch.optim as optim
import torchvision
import torchvision.transforms as transforms
from torch.utils.data import DataLoader

# =====================================================================
# 1. Load Dataset, Normalize, and Convert to Tensors
# =====================================================================
print("--- Step 1: Loading and Normalizing MNIST Dataset ---")

# Normalization transform (scales pixel values to have mean 0.1307 and std 0.3081)
transform = transforms.Compose([
    transforms.ToTensor(),
    transforms.Normalize((0.1307,), (0.3081,))
])

# Download and load the training and test sets
train_dataset = torchvision.datasets.MNIST(root='./data', train=True, download=True, transform=transform)
test_dataset = torchvision.datasets.MNIST(root='./data', train=False, download=True, transform=transform)

# Create DataLoader for batching
train_loader = DataLoader(dataset=train_dataset, batch_size=64, shuffle=True)
test_loader = DataLoader(dataset=test_dataset, batch_size=1000, shuffle=False)


# =====================================================================
# 2. Define the Neural Network (MLP)
# =====================================================================
class MNIST_MLP(nn.Module):
    def __init__(self, input_dim=784, hidden_dim=128, output_dim=10):
        super(MNIST_MLP, self).__init__()
        # Input layer to Hidden layer
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        # ReLU Activation
        self.relu = nn.ReLU()
        # Hidden layer to Output layer (10 classes for digits 0-9)
        self.fc2 = nn.Linear(hidden_dim, output_dim)

    def forward(self, x):
        # Flatten each 28x28 image into a 1-D vector of size 784
        # (batch_size, 1, 28, 28) -> (batch_size, 784)
        x = x.view(x.size(0), -1)
        
        # Forward pass through layers
        out = self.fc1(x)
        out = self.relu(out)
        out = self.fc2(out)
        return out

# Instantiate the model
model = MNIST_MLP(input_dim=784, hidden_dim=128, output_dim=10)


# =====================================================================
# 3. Train the Model & Evaluate
# =====================================================================
# Loss function and Optimizer
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.005)

print("\n--- Step 2: Training the Neural Network ---")
epochs = 5

for epoch in range(1, epochs + 1):
    running_loss = 0.0
    for batch_idx, (images, labels) in enumerate(train_loader):
        # Forward pass (flattening happens inside the forward() function)
        outputs = model(images)
        loss = criterion(outputs, labels)
        
        # Backward pass and optimization step
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        
        running_loss += loss.item()
        
    average_loss = running_loss / len(train_loader)
    print(f"Epoch [{epoch}/{epochs}] | Training Loss: {average_loss:.4f}")


# Evaluate the model on the test data
print("\n--- Step 3: Evaluating the Model ---")
model.eval()  # Set model to evaluation mode

correct = 0
total = 0

with torch.no_grad():  # No need to track gradients during evaluation
    for images, labels in test_loader:
        outputs = model(images)
        # Get predictions (index of the maximum class score)
        _, predicted = torch.max(outputs.data, 1)
        
        total += labels.size(0)
        correct += (predicted == labels).sum().item()

accuracy = (correct / total) * 100
print(f"Accuracy of the network on the 10,000 test images: {accuracy:.2f}%")