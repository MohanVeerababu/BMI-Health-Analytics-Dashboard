import pandas as pd
from src.bmi_calculator import calculate_bmi, get_bmi_category


def load_data(file_path):
    df = pd.read_csv(file_path)

    df["BMI"] = df.apply(
        lambda row: calculate_bmi(
            row["Weight_kg"],
            row["Height_cm"]
        ),
        axis=1
    )

    df["Category"] = df["BMI"].apply(
        get_bmi_category
    )

    return df