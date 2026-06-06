import pandas as pd

BASIC_FEATURES = [
    'Sex_M', 'Age', 'Weight', 'Height',
    'Neck', 'Chest', 'Abdomen', 'Hip',
    'Thigh', 'Knee', 'Ankle', 'Biceps', 'Forearm', 'Wrist'
]


def add_engineered_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df['BMI']  = df['Weight'] / (df['Height'] ** 2)
    df['WHR']  = df['Abdomen'] / df['Hip']
    df['WHtR'] = df['Abdomen'] / (df['Height'] * 100)  # Height m -> cm
    df['NHR']  = df['Neck']    / df['Hip']
    df['CHR']  = df['Chest']   / df['Hip']
    return df


def sanity_check_engineered(df: pd.DataFrame):
    print(f"BMI range:  [{df['BMI'].min():.1f}, {df['BMI'].max():.1f}]  (expected [15, 50])")
    print(f"WHR range:  [{df['WHR'].min():.2f}, {df['WHR'].max():.2f}]  (expected [0.6, 1.2])")
    print(f"WHtR range: [{df['WHtR'].min():.3f}, {df['WHtR'].max():.3f}]")
