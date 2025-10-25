import pandas as pd
import os

# Folder path for data
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

def clean_csv(file_name, new_name):
    file_path = os.path.join(DATA_DIR, file_name)
    df = pd.read_csv(file_path)
    df.columns = [c.strip().lower().replace(" ", "_").replace("-", "_") for c in df.columns]
    df = df.dropna(how="all")
    new_path = os.path.join(DATA_DIR, new_name)
    df.to_csv(new_path, index=False)
    print(f"✅ Cleaned file saved as {new_name}")
    return df

def main():
    clean_csv("crime_by_state_2020.csv", "clean_crime_by_state_2020.csv")
    clean_csv("persons_arrested_age_gender_ipc_2020.csv", "clean_persons_arrested_age_gender_ipc_2020.csv")

if __name__ == "__main__":
    main()
