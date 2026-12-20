import pandas as pd
import numpy as np

VALID_RANGES = {
    "age": (15, 22),
    "Medu": (0, 4),
    "Fedu": (0, 4),
    "traveltime": (1, 4),
    "studytime": (1, 4),
    "failures": (0, 4),
    "famrel": (1, 5),
    "freetime": (1, 5),
    "goout": (1, 5),
    "Dalc": (1, 5),
    "Walc": (1, 5),
    "health": (1, 5),
    "absences": (0, 100),
    "G1": (0, 20),
    "G2": (0, 20),
    "G3": (0, 20)
}


def audit(df):
    invalid_values = {}

    for col, (low, high) in VALID_RANGES.items():
        if col in df.columns:
            values = pd.to_numeric(df[col], errors="coerce")
            invalid_values[col] = int(
                ((values < low) | (values > high)).sum()
            )

    return {
        "rows": len(df),
        "columns": len(df.columns),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "invalid_values": pd.Series(invalid_values)
    }


def clean_data(df):
    df = df.copy()
    df = df.drop_duplicates()

    for col, (low, high) in VALID_RANGES.items():
        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col], errors="coerce"
            )
            df.loc[
                ~df[col].between(low, high), col
            ] = np.nan

    for col in df.columns:
        if df[col].isnull().any():
            if pd.api.types.is_numeric_dtype(df[col]):
                df[col] = df[col].fillna(
                    df[col].median()
                )
            else:
                mode_values = df[col].mode()
                if not mode_values.empty:
                    df[col] = df[col].fillna(
                        mode_values.iloc[0]
                    )

    return df