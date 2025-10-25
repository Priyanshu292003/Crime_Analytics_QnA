import pandas as pd
import os
import re

# --- Paths ---
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
crime_file = os.path.join(DATA_DIR, "clean_crime_by_state_2020.csv")
arrest_file = os.path.join(DATA_DIR, "persons_arrested_age_gender_ipc_2020.csv")

# --- Load CSVs ---
crime_df = pd.read_csv(crime_file)
crime_df.columns = crime_df.columns.str.strip().str.replace('\ufeff', '')  # remove BOM/hidden chars

arrest_df = pd.read_csv(arrest_file)
arrest_df.columns = arrest_df.columns.str.strip().str.replace('\ufeff', '')

# --- Detect State/UT column dynamically ---
state_col_crime = [col for col in crime_df.columns if 'state' in col.lower() or 'ut' in col.lower()]
if not state_col_crime:
    raise KeyError("No column containing 'state' found in crime dataset.")
state_col_crime = state_col_crime[0]

# For arrests dataset, extract state from City column
city_col_arrest = [col for col in arrest_df.columns if 'city' in col.lower()]
if not city_col_arrest:
    raise KeyError("No column containing 'city' found in arrest dataset.")
city_col_arrest = city_col_arrest[0]

# --- STATE MAP ---
STATE_MAP = {
    "andhra pradesh": "Andhra Pradesh",
    "arunachal pradesh": "Arunachal Pradesh",
    "assam": "Assam",
    "bihar": "Bihar",
    "chhattisgarh": "Chhattisgarh",
    "goa": "Goa",
    "gujarat": "Gujarat",
    "haryana": "Haryana",
    "himachal pradesh": "Himachal Pradesh",
    "jammu and kashmir": "Jammu and Kashmir",
    "jharkhand": "Jharkhand",
    "karnataka": "Karnataka",
    "kerala": "Kerala",
    "madhya pradesh": "Madhya Pradesh",
    "maharashtra": "Maharashtra",
    "manipur": "Manipur",
    "meghalaya": "Meghalaya",
    "mizoram": "Mizoram",
    "nagaland": "Nagaland",
    "odisha": "Odisha",
    "punjab": "Punjab",
    "rajasthan": "Rajasthan",
    "sikkim": "Sikkim",
    "tamil nadu": "Tamil Nadu",
    "telangana": "Telangana",
    "tripura": "Tripura",
    "uttar pradesh": "Uttar Pradesh",
    "uttarakhand": "Uttarakhand",
    "west bengal": "West Bengal",
    "andaman and nicobar islands": "Andaman and Nicobar Islands",
    "chandigarh": "Chandigarh",
    "dadra and nagar haveli and daman and diu": "Dadra and Nagar Haveli and Daman and Diu",
    "delhi": "Delhi",
    "ladakh": "Ladakh",
    "lakshadweep": "Lakshadweep",
    "puducherry": "Puducherry"
}

# --- Helper Functions ---
def normalize_text(s):
    if pd.isna(s):
        return ""
    s = str(s).strip().lower()
    s = re.sub(r'\s+', ' ', s)
    return s

def normalize_state(s):
    s = normalize_text(s)
    return STATE_MAP.get(s, s.title())

def extract_state(city_col):
    """Extract state name from City (Col. 2) format like 'Ahmedabad (Gujarat)'"""
    if "(" in city_col:
        return city_col.split("(")[1].replace(")", "").strip()
    elif "City" in city_col:
        return city_col.replace("City", "").strip()
    else:
        return city_col.strip()

# --- Crime Functions ---
def total_crimes(state):
    df = crime_df[~crime_df[state_col_crime].str.contains("Total", case=False)]
    state_data = df[df[state_col_crime].apply(normalize_state) == normalize_state(state)]
    if state_data.empty:
        return 0, pd.DataFrame()
    numeric_cols = state_data.select_dtypes(include='number').columns
    total = state_data[numeric_cols].sum().sum()
    return int(total), state_data

def top_crime_types(state, top_n=5):
    df = crime_df[~crime_df[state_col_crime].str.contains("Total", case=False)]
    state_data = df[df[state_col_crime].apply(normalize_state) == normalize_state(state)]
    if state_data.empty:
        return pd.DataFrame(columns=['Crime Type', 'Count'])
    # Use 2020 column as example
    return pd.DataFrame({'Crime Type': state_data[state_col_crime], 'Count': state_data['2020']})

# --- Arrest Function ---
def arrests_by_gender(state):
    df = arrest_df[~arrest_df[city_col_arrest].str.contains("Total", case=False)]
    df['state_ut'] = df[city_col_arrest].apply(extract_state)
    state_data = df[df['state_ut'].apply(normalize_state) == normalize_state(state)]
    if state_data.empty:
        return pd.DataFrame(columns=['Gender', 'Count'])

    male_cols = [col for col in df.columns if "Male" in col]
    female_cols = [col for col in df.columns if "Female" in col]

    male_total = state_data[male_cols].sum().sum()
    female_total = state_data[female_cols].sum().sum()

    return pd.DataFrame({'Gender': ['Male', 'Female'], 'Count': [male_total, female_total]})
