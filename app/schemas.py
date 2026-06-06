from pydantic import BaseModel, Field

class PbfPredictRequest(BaseModel):
    sex_m: int = Field(..., ge=0, le=1, description="1=nam, 0=nu")
    age: float = Field(..., gt=0)
    weight: float = Field(..., gt=0)    # kg
    height: float = Field(..., gt=0)    # cm
    neck: float = Field(..., gt=0)      # cm
    chest: float = Field(..., gt=0)     # cm (= Vong nguc / BUST)
    abdomen: float = Field(..., gt=0)   # cm (do ngang ron)
    hip: float = Field(..., gt=0)       # cm
    thigh: float = Field(..., gt=0)     # cm

class PbfPredictResponse(BaseModel):
    pbf: float
    model_version: str