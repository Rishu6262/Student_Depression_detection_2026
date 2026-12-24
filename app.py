"""
Student Depression Detection API
--------------------------------
FastAPI + Pydantic inference API for the RandomForest model.

IMPORTANT:
The notebook trains the RandomForest on StandardScaler-transformed features,
but only exports the RandomForest model. The fitted scaler and LabelEncoder
mappings are NOT exported. Therefore this API accepts the 12 PREPROCESSED
(feature-encoded and standardized) values in the exact training-column order.

Do not send raw age/CGPA/category values to this endpoint.
For production use, update the training notebook to save the scaler and
category mappings together with the model.
"""

from pathlib import Path
import pickle
from typing import Annotated

import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field, model_validator


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "modeldeploy.pkl"

# Exact feature order from the notebook: df.drop("Depression", axis=1)
FEATURE_NAMES = [
    "Gender",
    "Age",
    "Family_background",
    "Relationship_status",
    "Marital_status",
    "Living_style",
    "Current_semester",
    "CGPA",
    "friend_circle",
    "Health_condition",
    "Cost_without_study",
    "Home_division",
]

# Load the trained model once when the API starts.
try:
    with MODEL_PATH.open("rb") as model_file:
        model = pickle.load(model_file)
except FileNotFoundError as exc:
    raise RuntimeError(
        f"Model file not found: {MODEL_PATH}. "
        "Place modeldeploy.pkl beside app.py."
    ) from exc
except Exception as exc:
    raise RuntimeError(f"Could not load model: {exc}") from exc

if getattr(model, "n_features_in_", None) != len(FEATURE_NAMES):
    raise RuntimeError(
        "Model feature count does not match the API schema. "
        f"Expected {len(FEATURE_NAMES)}, got "
        f"{getattr(model, 'n_features_in_', 'unknown')}."
    )


app = FastAPI(
    title="Student Depression Detection API",
    description=(
        "Prediction API for the RandomForest model from the supplied "
        "Student_Depression_detection.ipynb notebook."
    ),
    version="1.0.0",
)


class PredictionRequest(BaseModel):
    """12 preprocessed numeric features in the notebook's training order."""

    model_config = ConfigDict(extra="forbid")

    gender: float = Field(..., description="Standardized Gender feature")
    age: float = Field(..., description="Standardized Age feature")
    family_background: float = Field(..., description="Standardized Family_background feature")
    relationship_status: float = Field(..., description="Standardized Relationship_status feature")
    marital_status: float = Field(..., description="Standardized Marital_status feature")
    living_style: float = Field(..., description="Standardized Living_style feature")
    current_semester: float = Field(..., description="Standardized Current_semester feature")
    cgpa: float = Field(..., description="Standardized CGPA feature")
    friend_circle: float = Field(..., description="Standardized friend_circle feature")
    health_condition: float = Field(..., description="Standardized Health_condition feature")
    cost_without_study: float = Field(..., description="Standardized Cost_without_study feature")
    home_division: float = Field(..., description="Standardized Home_division feature")

    @model_validator(mode="after")
    def validate_finite_values(self):
        for field_name, value in self:
            if not np.isfinite(value):
                raise ValueError(f"{field_name} must be a finite number.")
        return self

    def to_model_input(self) -> np.ndarray:
        """Return values in exactly the same order used during model training."""
        return np.array(
            [[
                self.gender,
                self.age,
                self.family_background,
                self.relationship_status,
                self.marital_status,
                self.living_style,
                self.current_semester,
                self.cgpa,
                self.friend_circle,
                self.health_condition,
                self.cost_without_study,
                self.home_division,
            ]],
            dtype=float,
        )


class PredictionResponse(BaseModel):
    prediction: int = Field(..., description="Model class: 0 or 1")
    result: str
    probability: float | None = Field(
        default=None,
        description="Probability of class 1, if supported by the model.",
    )
    disclaimer: str


@app.get("/", tags=["Health"])
def root():
    return {
        "message": "Student Depression Detection API is running.",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "model_loaded": True,
        "expected_features": len(FEATURE_NAMES),
    }


@app.post("/predict", response_model=PredictionResponse, tags=["Prediction"])
def predict_depression(payload: PredictionRequest):
    """
    Predict class 0/1.

    This is an ML model output, NOT a clinical diagnosis or mental-health
    assessment. A qualified professional should assess any concerns.
    """
    try:
        model_input = payload.to_model_input()
        prediction = int(model.predict(model_input)[0])

        probability = None
        if hasattr(model, "predict_proba"):
            probabilities = model.predict_proba(model_input)[0]
            class_positions = list(model.classes_)
            if 1 in class_positions:
                probability = float(probabilities[class_positions.index(1)])

        return PredictionResponse(
            prediction=prediction,
            result="Depression class predicted (1)" if prediction == 1
            else "No depression class predicted (0)",
            probability=probability,
            disclaimer=(
                "This prediction is for educational/research use only. "
                "It is not a diagnosis. Please consult a qualified mental "
                "health professional for support or assessment."
            ),
        )
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(exc)}",
        ) from exc
