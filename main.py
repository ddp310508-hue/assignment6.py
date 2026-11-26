import os
import pandas as pd


def create_sample_csv(filename="students_data.csv"):
    """
    Creates a sample CSV file with missing values, duplicates, and irrelevant columns
    so the program can run standalone if no external CSV/XLS file is provided.
    """
    sample_data = {
        "Student_ID": [101, 102, 103, 104, 102, 105, 106],
        "Name": ["Aarav", "Diya", "Rohan", "Sneha", "Diya", "Kabir", None],
        "Marks": [85.0, 92.0, None, 78.0, 92.0, 88.0, 74.0],
        "City": ["Pune", "Mumbai", None, "Delhi", "Mumbai", "Pune", "Bangalore"],
        "Temp_Remarks": ["N/A", "Check", "Pending", "OK", "Check", "OK", "N/A"],
    }
    df_sample = pd.DataFrame(sample_data)
    df_sample.to_csv(filename, index=False)
    print(f"Sample dataset created: '{filename}'\n")


def preprocess_data(file_path):
    """
    Loads a .csv or .xls/.xlsx file and performs data exploration,
    missing value handling, duplicate/irrelevant record removal, and filtering.
    """
    # 1. Load the dataset based on file extension
    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path)
    elif file_path.endswith((".xls", ".xlsx")):
        df = pd.read_excel(file_path)
    else:
        raise ValueError("Unsupported file format. Please provide a .csv, .xls, or .xlsx file.")

    print("--- 1. Original Dataset ---")
    print(df)

    # 2. Data Exploration using head(), info(), and describe()
    print("\n--- 2. Dataset Exploration ---")
    print("First 5 rows (head):")
    print(df.head())

    print("\nDataset Summary (info):")
    df.info()

    print("\nStatistical Summary (describe):")
    print(df.describe())

    # 3. Handling Missing Values using dropna() and fillna()
    print("\n--- 3. Handling Missing Values ---")
    print("Missing values per column before cleaning:")
    print(df.isnull().sum())

    # Drop rows where critical identifier ('Name') is missing
    df = df.dropna(subset=["Name"])

    # Fill missing numerical 'Marks' with the column mean
    mean_marks = df["Marks"].mean()
    df["Marks"] = df["Marks"].fillna(round(mean_marks, 2))

    # Fill missing categorical 'City' with the column mode
    mode_city = df["City"].mode()[0]
    df["City"] = df["City"].fillna(mode_city)

    print("\nDataFrame after dropna() and fillna():")
    print(df)

    # 4. Identifying & Removing Duplicates and Irrelevant Columns
    print("\n--- 4. Removing Duplicates & Irrelevant Columns ---")
    print("Duplicate rows detected:")
    print(df[df.duplicated()])

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Drop irrelevant column using drop()
    if "Temp_Remarks" in df.columns:
        df = df.drop(columns=["Temp_Remarks"])

    print("\nDataFrame after drop_duplicates() and drop():")
    print(df)

    # 5. Data Selection and Filtering using loc[]
    print("\n--- 5. Data Selection & Filtering using loc[] ---")
    # Filter students scoring >= 85 and select specific columns
    high_scorers = df.loc[df["Marks"] >= 85, ["Student_ID", "Name", "Marks", "City"]]
    print("Students with Marks >= 85:")
    print(high_scorers)

    return df


# Main program block
if __name__ == "__main__":
    print("--- Data Preprocessing with Pandas ---")

    # Accept file path from user or use default sample file
    file_name = input("Enter .csv/.xls filename (press Enter for 'students_data.csv'): ").strip()
    if not file_name:
        file_name = "students_data.csv"

    # Generate sample CSV if the default file does not exist yet
    if file_name == "students_data.csv" and not os.path.exists(file_name):
        create_sample_csv(file_name)

    try:
        cleaned_df = preprocess_data(file_name)
        print("\nSuccess: Data preprocessing completed.")
    except Exception as error:
        print(f"Error: {error}")

# Output:
# --- Data Preprocessing with Pandas ---
# Enter .csv/.xls filename (press Enter for 'students_data.csv'):
# Sample dataset created: 'students_data.csv'
#
# --- 1. Original Dataset ---
#    Student_ID   Name  Marks       City Temp_Remarks
# 0         101  Aarav   85.0       Pune          N/A
# 1         102   Diya   92.0     Mumbai        Check
# 2         103  Rohan    NaN        NaN      Pending
# 3         104  Sneha   78.0      Delhi           OK
# 4         102   Diya   92.0     Mumbai        Check
# 5         105  Kabir   88.0       Pune           OK
# 6         106   None   74.0  Bangalore          N/A
#
# --- 2. Dataset Exploration ---
# First 5 rows (head):
#    Student_ID   Name  Marks    City Temp_Remarks
# 0         101  Aarav   85.0    Pune          N/A
# 1         102   Diya   92.0  Mumbai        Check
# 2         103  Rohan    NaN     NaN      Pending
# 3         104  Sneha   78.0   Delhi           OK
# 4         102   Diya   92.0  Mumbai        Check
#
# Dataset Summary (info):
# <class 'pandas.core.frame.DataFrame'>
# RangeIndex: 7 entries, 0 to 6
# Data columns (total 5 columns):
#  #   Column        Non-Null Count  Dtype
# ---  ------        --------------  -----
#  0   Student_ID    7 non-null      int64
#  1   Name          6 non-null      object
#  2   Marks         6 non-null      float64
#  3   City          6 non-null      object
#  4   Temp_Remarks  7 non-null      object
# dtypes: float64(1), int64(1), object(3)
# memory usage: 412.0+ bytes
#
# Statistical Summary (describe):
#        Student_ID      Marks
# count    7.000000   6.000000
# mean   103.285714  84.833333
# std      1.799471   7.386925
# min    101.000000  74.000000
# 25%    102.000000  79.750000
# 50%    103.000000  86.500000
# 75%    104.500000  91.000000
# max    106.000000  92.000000
#
# --- 3. Handling Missing Values ---
# Missing values per column before cleaning:
# Student_ID      0
# Name            1
# Marks           1
# City            1
# Temp_Remarks    0
# dtype: int64
#
# DataFrame after dropna() and fillna():
#    Student_ID   Name  Marks    City Temp_Remarks
# 0         101  Aarav   85.0    Pune          N/A
# 1         102   Diya   92.0  Mumbai        Check
# 2         103  Rohan   87.0  Mumbai      Pending
# 3         104  Sneha   78.0   Delhi           OK
# 4         102   Diya   92.0  Mumbai        Check
# 5         105  Kabir   88.0    Pune           OK
#
# --- 4. Removing Duplicates & Irrelevant Columns ---
# Duplicate rows detected:
#    Student_ID  Name  Marks    City Temp_Remarks
# 4         102  Diya   92.0  Mumbai        Check
#
# DataFrame after drop_duplicates() and drop():
#    Student_ID   Name  Marks    City
# 0         101  Aarav   85.0    Pune
# 1         102   Diya   92.0  Mumbai
# 2         103  Rohan   87.0  Mumbai
# 3         104  Sneha   78.0   Delhi
# 5         105  Kabir   88.0    Pune
#
# --- 5. Data Selection & Filtering using loc[] ---
# Students with Marks >= 85:
#    Student_ID   Name  Marks    City
# 0         101  Aarav   85.0    Pune
# 1         102   Diya   92.0  Mumbai
# 2         103  Rohan   87.0  Mumbai
# 5         105  Kabir   88.0    Pune
#
# Success: Data preprocessing completed.
