# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
# import joblib
# import pandas as pd
# import os

# # 1. Input Schema
# class PatientData(BaseModel):
#     age: float
#     sex: float
#     cp: float
#     trestbps: float
#     chol: float
#     fbs: float
#     restecg: float
#     thalch: float
#     exang: float
#     oldpeak: float
#     slope: float
#     ca: float
#     thal: float

# app = FastAPI(title="Heart Disease Prediction API")

# # 2. Global Model Setup
# model_path = "model.joblib"
# model = None

# def load_model():
#     global model
#     try:
#         if os.path.exists(model_path):
#             model = joblib.load(model_path)
#             print(f"Model loaded successfully from {model_path}")
#         else:
#             print("Model file not found. Please run train.py.")
#             model = None
#     except Exception as e:
#         print(f"Error loading model: {e}")
#         model = None

# # Load on startup
# load_model()

# @app.get("/health")
# def health():
#     return {"status": "ok"}

# @app.get("/")
# def home():
#     return {"message": "Heart Disease Classification API is Running"}

# @app.post("/predict")
# def predict(patient: PatientData):
#     global model
    
#     # Reload attempt if missing
#     if model is None:
#         load_model()
#         if model is None:
#             raise HTTPException(status_code=500, detail="Model not loaded. Please train the model.")
    
#     # Convert input to DataFrame
#     input_data = pd.DataFrame([patient.dict()])
    
#     # FORCE INTEGERS (Sync with training data types)
#     cat_cols = ['sex', 'cp', 'fbs', 'restecg', 'exang', 'slope', 'ca', 'thal']
#     for col in cat_cols:
#         input_data[col] = input_data[col].astype(int)

#     try:
#         prediction = model.predict(input_data)
#         # XGBoost returns 0/1. 
#         result = "Heart Disease Detected" if prediction[0] == 1 else "Healthy"
#         return {"prediction": int(prediction[0]), "label": result}
#     except Exception as e:
#         print(f"Prediction Error: {e}")
#         raise HTTPException(status_code=500, detail=str(e))


from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI()
# This assumes you ran the notebook and saved the model
model = joblib.load("model.joblib")

class Patient(BaseModel):
    age: int; sex: str; cp: str; trestbps: float; chol: float
    fbs: str; restecg: str; thalch: float; exang: str
    oldpeak: float; slope: str; ca: float; thal: str

@app.post("/predict")
def predict(data: Patient):
    df = pd.DataFrame([data.dict()])
    pred = model.predict(df)[0]
    return {"prediction": int(pred), "label": "Disease" if pred == 1 else "Healthy"}

@app.get("/")
def health(): return {"status": "alive"}