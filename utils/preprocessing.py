from pathlib import Path

import pandas as pd
import re
import os


def removeNaN(dataset):
    return dataset.dropna(axis=0)


def split_goals(goal_str):
    if pd.isna(goal_str):
        return []
    # Regex pour récupérer le nom et la minute
    pattern = r"([A-Za-zÀ-ÿ\s'-]+) - (\d+)'"
    matches = re.findall(pattern, goal_str)
    return matches


def preprocess_data():
    BASE_DIR = Path(__file__).resolve().parent.parent
    data_path = BASE_DIR / "data" / "afcon_2025_2026_dataset.csv"
    data = pd.read_csv(
        data_path,
        sep=",",
        engine="python",
        quotechar='"',
        on_bad_lines='skip',
    )

    return data
