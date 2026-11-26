# Lab Assignment 6: Data Preprocessing with Pandas

**Course:** School of Computer Engineering and Technology  
**Assignment No:** 6  

## Problem Statement

Write a Python program to perform data preprocessing on a `.csv`/`.xls` file.

## Aim

Write a Python program to perform data preprocessing on any `.csv`/`.xls` file.

## Objectives

1. To understand the importance of data cleaning and preprocessing in data analysis.
2. To handle missing values using Pandas functions such as `dropna()` and `fillna()`.
3. To identify and remove duplicate or irrelevant records using `duplicated()` and `drop()` functions.
4. To apply data selection and filtering techniques using the `loc[]` function for effective dataset manipulation.

## Theory

1. **What is a DataFrame in Pandas?**
   * **DataFrame Definition:** A Pandas DataFrame is a 2-dimensional, size-mutable, and potentially heterogeneous tabular data structure with labeled axes (rows and columns). It is similar to a spreadsheet or SQL table and is the primary data structure used in Pandas for data manipulation and analysis.

2. **Why is data cleaning important before analysis?**
   * **Importance of Data Cleaning:** Raw datasets often contain missing values, duplicate entries, formatting errors, or outliers. Cleaning ensures data accuracy, consistency, and reliability, preventing skewed statistical results, faulty insights, and errors in downstream machine learning models.

## Platform

* **OS:** Windows / Ubuntu
* **Editor:** Python Editor (Jupyter Notebook, IDLE, or any IDE)

## Algorithm / Pseudo Code

1. **Start** the program.
2. **Import** the `pandas` library (`import pandas as pd`).
3. **Load** the dataset from a `.csv` or `.xls` file using `pd.read_csv()` or `pd.read_excel()`.
4. **Inspect** the dataset using `head()`, `info()`, and `describe()` to check structure, data types, and missing values.
5. **Handle missing values** by either removing null rows with `dropna()` or imputing values (mean, median, mode, or a constant) using `fillna()`.
6. **Remove duplicate and irrelevant data** by identifying duplicates with `duplicated()` and removing them using `drop_duplicates()`, and dropping unnecessary columns/rows with `drop()`.
7. **Filter and select** specific rows and columns using the `loc[]` indexer based on labels or conditions.
8. **Display** the cleaned and preprocessed DataFrame.
9. **Stop** the program.

## Input

A DataFrame loaded from a `.csv`/`.xls` file containing sample data (e.g., student names, marks, and cities) with missing values and duplicate records.

## Output

A cleaned, deduplicated, and filtered DataFrame demonstrating dataset exploration and preprocessing using key Pandas functions.

## Conclusion

Studied the basic functions of Pandas for data exploration, cleaning, and handling missing and duplicate data using `dropna()`, `fillna()`, `duplicated()`, `drop()`, and `loc[]`.

## FAQs

1. **Explain the use of `head()`, `info()`, and `describe()` functions in Pandas.**
   * `head(n)`: Returns the first `n` rows of the DataFrame (defaults to 5), useful for quickly previewing the data.
   * `info()`: Prints a concise summary of the DataFrame, including the index dtype, column names, non-null value counts, and memory usage.
   * `describe()`: Generates descriptive statistics (count, mean, standard deviation, min, quartiles, and max) for numerical columns.

2. **What is the purpose of `drop_duplicates()` in data preprocessing?**
   * `drop_duplicates()` identifies and removes duplicate rows from a DataFrame so that repeated records do not bias calculations, aggregations, or model training.

3. **How are mean, median, and mode used for handling missing data in Pandas?**
   * **Mean (`df['col'].mean()`):** Replaces missing values with the column average; best suited for continuous numerical data without significant outliers.
   * **Median (`df['col'].median()`):** Replaces missing values with the middle value; preferred for skewed numerical data because it is unaffected by outliers.
   * **Mode (`df['col'].mode()[0]`):** Replaces missing values with the most frequent value; primarily used for categorical or discrete data.
