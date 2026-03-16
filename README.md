# Movie Rating Prediction API

This is a **FastAPI + Docker** project for predicting whether a movie rating is high or low using a **Random Forest Classifier**.

## Features
- Train a small ML model on movie data
- FastAPI API to serve predictions
- Fully containerized with Docker
- Interactive API docs via Swagger UI

## Project Structure
## Workflow Diagram

```mermaid
flowchart LR
    A[Train ML Model] --> B[Save model/movie_model.pkl]
    B --> C[FastAPI app.main.py]
    C --> D[Docker Container]
    D --> E[API Docs: /docs]
    E --> F[Client / Browser / Postman]
