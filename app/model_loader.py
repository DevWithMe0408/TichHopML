import joblib
from pathlib import Path

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "pbf_model_v4.pkl"

_bundle = joblib.load(MODEL_PATH)
PIPELINE = _bundle["pipeline"]
METADATA = _bundle["metadata"]
FEATURE_NAMES = METADATA["feature_names"]          # thu tu cot model mong doi
RAW_INPUT_COLUMNS = METADATA["raw_input_columns"]  # 9 cot raw
MODEL_VERSION = METADATA.get("version", "unknown")