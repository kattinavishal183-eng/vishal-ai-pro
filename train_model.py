import pandas as pd
from sklearn.linear_model import LogisticRegression
import joblib

# Load Dataset
data = pd.read_csv("dataset.csv")

# Features
X = data[["hours", "attendance", "previous_marks"]]

# Target
y = data["result"]

# Train Model
model = LogisticRegression()
model.fit(X, y)

# Save Model
joblib.dump(model, "model.pkl")

print("✅ AI Model Trained Successfully!")