import pandas as pd
from feature_engineering import add_engineered_features  # COPY tu repo train

def build_feature_row(raw: dict, feature_names: list[str]) -> pd.DataFrame:
    """raw chua dung 9 cot raw (Sex_M, Age, Weight, Height, Neck, Chest, Abdomen, Hip, Thigh).
    Tra ve DataFrame 1 dong, dung thu tu cot model can."""
    df = pd.DataFrame([raw])
    df = add_engineered_features(df)  # them BMI, WHR, WHtR, NHR, CHR
    # Tao cot tuong tac Sex_x_<col> neu model can (feature_set co interactions)
    for name in feature_names:
        if name.startswith("Sex_x_") and name not in df.columns:
            base_col = name[len("Sex_x_"):]
            df[name] = df["Sex_M"] * df[base_col]
    return df[feature_names]  # ep dung thu tu