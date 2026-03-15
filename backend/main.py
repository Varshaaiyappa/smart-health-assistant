from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
import numpy as np
import os
from fastapi.middleware.cors import CORSMiddleware

# =========================
# APP
# =========================
app = FastAPI(title="Disease Prediction & Drug Recommendation API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# MENTAL SYMPTOMS
# =========================
MENTAL_SYMPTOMS = {
    "anxiety",
    "panic attacks",
    "restlessness",
    "irritability",
    "fear",
    "excessive worry",
    "depression",
    "insomnia"
}

# =========================
# PATHS
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_DIR = os.path.join(BASE_DIR, "model")
DATA_DIR = os.path.join(BASE_DIR, "data")

RF_MODEL_PATH  = os.path.join(MODEL_DIR, "disease_prediction_model.pkl")
NB_MODEL_PATH  = os.path.join(MODEL_DIR, "naive_bayes_model.pkl")
SVM_MODEL_PATH = os.path.join(MODEL_DIR, "svm_model.pkl")
NN_MODEL_PATH  = os.path.join(MODEL_DIR, "nn_model.pkl")
XGB_MODEL_PATH = os.path.join(MODEL_DIR, "xgb_model.pkl")

FEATURES_PATH  = os.path.join(MODEL_DIR, "feature_names.pkl")
DRUG_DATA_PATH = os.path.join(DATA_DIR, "disease_drug_dataset.csv")

# =========================
# FILE CHECK
# =========================
for path in [
    RF_MODEL_PATH,
    NB_MODEL_PATH,
    SVM_MODEL_PATH,
    NN_MODEL_PATH,
    XGB_MODEL_PATH,
    FEATURES_PATH,
    DRUG_DATA_PATH
]:
    if not os.path.exists(path):
        raise FileNotFoundError(f"❌ Missing file: {path}")

# =========================
# LOAD MODELS
# =========================
SYMPTOMS  = joblib.load(FEATURES_PATH)

model     = joblib.load(RF_MODEL_PATH)   # Random Forest (same name as training)
nb_model  = joblib.load(NB_MODEL_PATH)   # Naive Bayes
svm_model = joblib.load(SVM_MODEL_PATH)  # SVM
nn_model  = joblib.load(NN_MODEL_PATH)   # Neural Network
xgb_model = joblib.load(XGB_MODEL_PATH)  # XGBoost

drug_df = pd.read_csv(DRUG_DATA_PATH)

print("✅ All models loaded successfully")
print("✅ Total symptoms:", len(SYMPTOMS))
print("✅ Drug records:", len(drug_df))

# =========================
# NORMALIZATION
# =========================
def normalize(text: str) -> str:
    return str(text).lower().strip().replace("_", " ").replace("-", " ")

drug_df["condition_norm"] = drug_df["condition"].apply(normalize)

# =========================
# INPUT SCHEMA
# =========================
class SymptomInput(BaseModel):
    symptoms: list[str]

# =========================
# SYMPTOM ENCODING
# =========================
def encode_symptoms(user_symptoms: list[str]) -> np.ndarray:
    user_symptoms = set(normalize(s) for s in user_symptoms)
    encoded = [
        1 if normalize(sym) in user_symptoms else 0
        for sym in SYMPTOMS
    ]
    return np.array(encoded, dtype=np.int8).reshape(1, -1)

# =========================
# HYBRID PREDICTION
# (RF + NB + SVM + NN + XGB)
# =========================
def hybrid_predict_top5(X):
    rf_probs  = model.predict_proba(X)[0]
    nb_probs  = nb_model.predict_proba(X)[0]
    svm_probs = svm_model.predict_proba(X)[0]
    nn_probs  = nn_model.predict_proba(X)[0]
    xgb_probs = xgb_model.predict_proba(X)[0]

    avg_probs = (
        rf_probs +
        nb_probs +
        svm_probs +
        nn_probs +
        xgb_probs
    ) / 5

    classes = model.classes_

    top_idx = np.argsort(avg_probs)[-5:][::-1]

    return [
        {
            "disease": classes[i],
            "probability": round(avg_probs[i] * 100, 2)
        }
        for i in top_idx
    ]

# =========================
# ROUTES
# =========================
@app.get("/")
def home():
    return {"message": "SRP Disease Prediction API running 🚀"}

@app.post("/predict")
def predict_disease(data: SymptomInput):

    if not data.symptoms or len(data.symptoms) < 3:
        return {
            "predicted_disease": "Uncertain",
            "confidence": 0,
            "recommendation": "Select at least 3 symptoms",
            "drugs": [],
            "prediction_insights": []
        }

    X = encode_symptoms(data.symptoms)
    user_symptoms = set(normalize(s) for s in data.symptoms)

    hybrid_results = hybrid_predict_top5(X)

    # -------------------------
    # Final disease selection
    # -------------------------
    chosen = None
    for r in hybrid_results:
        if r["disease"].lower() == "anxiety":
            if user_symptoms & MENTAL_SYMPTOMS:
                chosen = r
                break
        else:
            chosen = r
            break

    if not chosen:
        chosen = hybrid_results[0]

    chosen_disease = chosen["disease"]
    confidence = chosen["probability"]
    disease_norm = normalize(chosen_disease)

    # -------------------------
    # Drug lookup
    # -------------------------
    matched = drug_df[
        drug_df["condition_norm"].str.contains(disease_norm, na=False)
    ]

    drugs = matched["drugName"].dropna().unique().tolist()

    # -------------------------
    # Fallback logic
    # -------------------------
    NON_DRUG_DISEASES = {
        "marijuana abuse",
        "alcohol abuse",
        "substance abuse",
        "drug addiction",
        "behavioral disorder"
    }

    if not drugs:
        if disease_norm in NON_DRUG_DISEASES:
            return {
                "predicted_disease": chosen_disease,
                "confidence": confidence,
                "recommendation": "Lifestyle & Therapy Recommended",
                "drugs": [
                    "Cognitive Behavioral Therapy",
                    "Counseling",
                    "Psychiatric Evaluation"
                ],
                "prediction_insights": hybrid_results
            }

        return {
            "predicted_disease": chosen_disease,
            "confidence": confidence,
            "recommendation": "Consult a doctor",
            "drugs": [],
            "prediction_insights": hybrid_results
        }

    return {
        "predicted_disease": chosen_disease,
        "confidence": confidence,
        "recommendation": "Drugs found",
        "drugs": drugs[:5],
        "prediction_insights": hybrid_results
    }