import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Load dataset
data = pd.read_csv("data/dataset/gestures.csv", header=None)

# First column = label
y = data.iloc[:, 0]

# Remaining columns = features
X = data.iloc[:, 1:]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Accuracy
accuracy = model.score(X_test, y_test)
print("Model Accuracy:", accuracy)

# Save model
with open("models/gesture_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved in models/gesture_model.pkl")