from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

# Load model
model = joblib.load("model/movie_model.pkl")  # relative to Docker WORKDIR /app

app = FastAPI(title="Movie Rating Prediction API")

# Input schema
class Movie(BaseModel):
    genre: str
    duration: int
    budget: int

@app.post("/predict")
def predict(movie: Movie):
    # Convert input to DataFrame
    df = pd.get_dummies(pd.DataFrame([movie.dict()]))
    # Align columns with training data
    model_columns = ['duration', 'budget', 'genre_Action', 'genre_Comedy', 'genre_Drama']
    for col in model_columns:
        if col not in df:
            df[col] = 0
    df = df[model_columns]
    # Predict
    prediction = model.predict(df)[0]
    return {"rating_prediction": int(prediction)}