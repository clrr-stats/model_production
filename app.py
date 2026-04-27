from fastapi import FastAPI
import joblib

app = FastAPI()

model = joblib.load("model.joblib")

@app.get("/")
def home():
    return {"message": "model is running"}

@app.get("/predict")
def predict(a: float, b: float, c: float, d: float):
    sample = [[a, b, c, d]]
    prediction = model.predict(sample)
    return {"prediction": int(prediction[0])}