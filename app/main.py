from fastapi import FastAPI
from app.schemas import PbfPredictRequest, PbfPredictResponse
from app.features import build_feature_row
from app.model_loader import PIPELINE, FEATURE_NAMES, MODEL_VERSION

app = FastAPI(title="PBF ML Service")

@app.get("/health")
def health():
    return {"status": "ok", "model_version": MODEL_VERSION}

@app.post("/v1/predict/pbf", response_model=PbfPredictResponse)
def predict_pbf(req: PbfPredictRequest):
    raw = {
        "Sex_M": req.sex_m, "Age": req.age, "Weight": req.weight, "Height": req.height,
        "Neck": req.neck, "Chest": req.chest, "Abdomen": req.abdomen,
        "Hip": req.hip, "Thigh": req.thigh,
    }
    X = build_feature_row(raw, FEATURE_NAMES)
    pbf = float(PIPELINE.predict(X)[0])
    return PbfPredictResponse(pbf=round(pbf, 2), model_version=MODEL_VERSION)