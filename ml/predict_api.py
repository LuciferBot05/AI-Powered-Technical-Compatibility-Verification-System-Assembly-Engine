
import pandas as pd
import joblib
import logging

from pathlib import Path
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="PC Compatibility ML API")

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "compatibility_model_improved.joblib"

model = None

EXPECTED_FEATURES = [
    "cpu_socket",
    "mb_socket",
    "ram_type",
    "mb_ram_type",
    "chipset_match",
    "power_deficit",
    "gpu_fits",
    "form_factor_fits"
]


@app.on_event("startup")
def load_model():
    global model

    if not MODEL_PATH.exists():
        logger.error(f"Model file not found: {MODEL_PATH}")
        return

    try:
        model = joblib.load(MODEL_PATH)
        logger.info("Random Forest model loaded successfully")

        if hasattr(model, "feature_names_in_"):
            actual = list(model.feature_names_in_)

            if set(actual) != set(EXPECTED_FEATURES):
                logger.error(
                    f"Feature mismatch. Expected: {EXPECTED_FEATURES}, "
                    f"Got: {actual}"
                )

    except Exception:
        logger.exception("Failed to load ML model")
        model = None


class ComponentFeatures(BaseModel):
    cpu_socket: str
    mb_socket: str
    ram_type: str
    mb_ram_type: str

    chipset_match: int = Field(ge=0, le=1)
    power_deficit: int = Field(ge=0, le=1)
    gpu_fits: int = Field(ge=0, le=1)
    form_factor_fits: int = Field(ge=0, le=1)


@app.get("/")
def home():
    return {
        "message": "PC Compatibility ML API is running",
        "model": "Random Forest",
        "model_loaded": model is not None
    }


@app.get("/health")
def health():
    return {
        "status": "ok" if model is not None else "model_unavailable",
        "model_loaded": model is not None
    }


@app.post("/predict")
def predict(features: ComponentFeatures):

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Random Forest model is not loaded"
        )

    try:
        input_dict = features.model_dump()

        input_data = pd.DataFrame([input_dict])

        if hasattr(model, "feature_names_in_"):
            input_data = input_data[list(model.feature_names_in_)]

        prediction = model.predict(input_data)[0]

        logger.info(f"Prediction: {prediction}")

        # IMPORTANT:
        # Confirm the training label mapping before relying on this.
        if str(prediction) == "1":
            result = "COMPATIBLE"
        elif str(prediction) == "0":
            result = "INCOMPATIBLE"
        else:
            raise ValueError(
                f"Unknown prediction label: {prediction}"
            )

        return {
            "model": "Random Forest",
            "prediction": result
        }

    except Exception as error:
        logger.exception("Prediction failed")

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
