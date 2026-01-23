import pandas as pd
import re

def removeNaN(dataset):
   return dataset.dropna(axis=0)

def split_goals(goal_str):
            if pd.isna(goal_str):  
                return []
            # Regex pour récupérer le nom et la minute
            pattern = r"([A-Za-zÀ-ÿ\s'-]+) - (\d+)'"
            matches = re.findall(pattern, goal_str)
            return matches

def preprocess_data(path):
   return pd.read_csv(
    path,
    sep=",",
    engine="python",
    quotechar='"',
    on_bad_lines='skip',
    )
