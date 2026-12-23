
import pandas as pd
import pickle
import os

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Load cleaned dataset
data = pd.read_csv("dataset/cleaned_student_data.csv")

# Select input features
X = data[
    ["Hours_Studied", "Attendance", "Previous_Scores", "Sleep_Hours"]
]

# Select target column
y = data["Exam_Score"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Predict test data
predictions = model.predict(X_test)

# Evaluate model
print("Model Training Completed!")
print("Mean Absolute Error:", mean_absolute_error(y_test, predictions))
print("R2 Score:", r2_score(y_test, predictions))

# Save model
os.makedirs("model", exist_ok=True)

with open("model/student_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model saved successfully!")
