import nbformat as nbf
from pathlib import Path

nb = nbf.v4.new_notebook()
cells = []

cells.append(nbf.v4.new_markdown_cell(
"""# Dataset Summary Report – Student Dataset

This notebook explores the basic structure and characteristics of the **Student Dataset** using **Python and Pandas**.

### Objectives
- Load a CSV dataset into a Pandas DataFrame
- Inspect the first, last, and random rows
- Check the shape, columns, index, and data types
- Use `info()` and `describe()` for dataset exploration
- Identify missing values
- Record basic observations about the dataset"""
))

cells.append(nbf.v4.new_code_cell(
"""# Import Pandas
import pandas as pd

# Load the CSV dataset
file_path = "Day7_Student_Dataset.csv"
df = pd.read_csv(file_path)

print("Dataset loaded successfully!")"""
))

cells.append(nbf.v4.new_markdown_cell("## 1. Inspect the First Few Rows\n\n`head()` displays the first five rows by default."))
cells.append(nbf.v4.new_code_cell("df.head()"))

cells.append(nbf.v4.new_markdown_cell("## 2. Inspect the Last Few Rows\n\n`tail()` displays the last five rows by default."))
cells.append(nbf.v4.new_code_cell("df.tail()"))

cells.append(nbf.v4.new_markdown_cell("## 3. View Random Samples\n\n`sample()` helps inspect randomly selected records from the dataset."))
cells.append(nbf.v4.new_code_cell(
"""# Display 5 random rows
df.sample(5, random_state=42)"""
))

cells.append(nbf.v4.new_markdown_cell("## 4. Check Dataset Shape\n\n`shape` returns the number of rows and columns in the form `(rows, columns)`."))
cells.append(nbf.v4.new_code_cell(
"""rows, columns = df.shape

print("Number of rows:", rows)
print("Number of columns:", columns)"""
))

cells.append(nbf.v4.new_markdown_cell("## 5. Check Column Names\n\n`columns` returns the names of all features/fields in the DataFrame."))
cells.append(nbf.v4.new_code_cell("df.columns"))

cells.append(nbf.v4.new_markdown_cell("## 6. Check the DataFrame Index\n\nThe index identifies each row in the DataFrame."))
cells.append(nbf.v4.new_code_cell("df.index"))

cells.append(nbf.v4.new_markdown_cell("## 7. Check Data Types\n\n`dtypes` shows the data type stored in each column."))
cells.append(nbf.v4.new_code_cell("df.dtypes"))

cells.append(nbf.v4.new_markdown_cell("## 8. Dataset Information with `info()`\n\n`info()` provides a concise summary including the number of entries, columns, non-null values, and data types."))
cells.append(nbf.v4.new_code_cell("df.info()"))

cells.append(nbf.v4.new_markdown_cell("## 9. Descriptive Statistics\n\n`describe()` generates summary statistics for numerical columns, including count, mean, standard deviation, minimum, maximum, and quartiles."))
cells.append(nbf.v4.new_code_cell("df.describe()"))

cells.append(nbf.v4.new_markdown_cell("## 10. Check for Missing Values\n\nThe following checks show the number of missing (`NaN`) values in each column."))
cells.append(nbf.v4.new_code_cell(
"""missing_values = df.isnull().sum()

print("Missing values in each column:")
display(missing_values)

print("\\nTotal missing values:", missing_values.sum())"""
))

cells.append(nbf.v4.new_markdown_cell("## 11. Missing Value Percentage\n\nCalculating percentages makes it easier to understand the extent of missing data in each feature."))
cells.append(nbf.v4.new_code_cell(
"""missing_percentage = (df.isnull().sum() / len(df)) * 100

missing_summary = pd.DataFrame({
    "Missing Values": df.isnull().sum(),
    "Missing Percentage": missing_percentage.round(2)
})

missing_summary"""
))

cells.append(nbf.v4.new_markdown_cell("## 12. Unique Values in Categorical Features\n\nThis section gives a quick view of the distinct values in the categorical columns."))
cells.append(nbf.v4.new_code_cell(
"""categorical_columns = df.select_dtypes(include="object").columns

for column in categorical_columns:
    print(f"\\n{column}:")
    print("Number of unique values:", df[column].nunique())
    print(df[column].unique())"""
))

cells.append(nbf.v4.new_markdown_cell("## 13. Basic Dataset Observations"))
cells.append(nbf.v4.new_code_cell(
"""# Automatically generate a few basic observations
print(f"• The dataset contains {df.shape[0]} rows and {df.shape[1]} columns.")
print(f"• The features are: {', '.join(df.columns)}.")

print("\\nData types:")
for column, dtype in df.dtypes.items():
    print(f"  - {column}: {dtype}")

missing_cols = df.isnull().sum()
missing_cols = missing_cols[missing_cols > 0]

print("\\nMissing values:")
if len(missing_cols) == 0:
    print("  - No missing values were found.")
else:
    for column, count in missing_cols.items():
        print(f"  - {column}: {count} missing value(s)")

print("\\nNumerical summary:")
print(df.describe().round(2))"""
))

cells.append(nbf.v4.new_markdown_cell(
"""## 14. Final Summary

The dataset exploration shows that the Student Dataset contains **25 student records** and **7 features**:

- `Student_ID` – unique student identifier
- `Name` – student's name
- `Age` – student's age
- `Course` – enrolled course
- `Marks` – academic marks
- `Attendance_Percentage` – attendance percentage
- `City` – student's city

The dataset contains **integer, floating-point, and object/string columns**. There are a few missing values that should be considered before performing further analysis or machine learning.

### Conclusion

Pandas provides a convenient way to quickly understand a dataset before deeper analysis. Functions such as `head()`, `tail()`, `sample()`, `shape`, `columns`, `index`, `dtypes`, `info()`, `describe()`, and `isnull()` give a strong initial overview of the data and help identify potential data-quality issues."""
))

nb["cells"] = cells
nb["metadata"] = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3.x"}
}

out = Path("/mnt/data/Day7_Dataset_Summary_Report.ipynb")
with out.open("w", encoding="utf-8") as f:
    nbf.write(nb, f)

print(f"Created: {out}")
