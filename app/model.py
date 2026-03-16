import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

# Sample dataset
data = pd.DataFrame({
    "genre": ["Action","Comedy","Drama","Action","Comedy","Drama","Action","Comedy"],
    "duration": [120,90,110,130,85,100,140,95],
    "budget": [5000000,1000000,2000000,6000000,800000,2500000,7000000,900000],
    "rating": [8,6,7,9,5,6,8,4]
})

# Features & target
X = pd.get_dummies(data[["genre","duration","budget"]])
y = (data["rating"] >= 7).astype(int)  # 1 = High, 0 = Low

# Train model
model = RandomForestClassifier()
model.fit(X, y)

# Make sure model folder exists
os.makedirs("../model", exist_ok=True)  # outside app folder, matches Docker structure

# Save model
joblib.dump(model, "../model/movie_model.pkl")
print("Model saved to model/movie_model.pkl")