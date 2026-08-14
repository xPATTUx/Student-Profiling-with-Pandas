Student Data Analysis with Pandas

Overview

Student Data Analysis with Pandas is a beginner-friendly Python data analysis project that demonstrates how Pandas can be used to load, inspect, and understand a CSV dataset.

The project performs basic dataset exploration, including checking the dataset structure, features, data types, descriptive statistics, and missing values.

  Objectives

* Load a CSV dataset into a Pandas DataFrame.
* Inspect the first and last few records.
* Display random samples from the dataset.
* Check the number of rows and columns.
* Explore column names and the DataFrame index.
* Identify the data types of each feature.
* Generate a detailed dataset summary using `info()`.
* Generate descriptive statistics using `describe()`.
* Identify missing values in the dataset.
* Calculate missing-value percentages.
* Explore unique values in categorical columns.
* Make basic observations about the dataset.

Dataset

The project uses a student dataset containing **25 records and 7 features**.

| Feature                 | Description                                 |
| ----------------------- | ------------------------------------------- |
| `Student_ID`            | Unique identification number of the student |
| `Name`                  | Name of the student                         |
| `Age`                   | Age of the student                          |
| `Course`                | Course enrolled by the student              |
| `Marks`                 | Academic marks obtained                     |
| `Attendance_Percentage` | Student's attendance percentage             |
| `City`                  | City of the student                         |

Technologies Used

* Python 3
* Pandas
* Jupyter Notebook
* Google Colab
* Visual Studio Code

Analysis Performed

The notebook demonstrates several important Pandas operations:

Dataset Inspection

```python
df.head()
df.tail()
df.sample()
```

These functions are used to view the beginning, end, and random records of the dataset.

Dataset Structure

```python
df.shape
df.columns
df.index
df.dtypes
```

These operations help understand the size, features, index, and data types of the dataset.

Dataset Information

```python
df.info()
```

Provides information about the DataFrame, including the number of entries, columns, non-null values, and data types.

Descriptive Statistics

```python
df.describe()
```

Generates statistical information such as:

* Count
* Mean
* Standard deviation
* Minimum
* Maximum
* Quartiles

Missing Value Analysis

```python
df.isnull().sum()
```

This is used to identify the number of missing values present in each column.

The notebook also calculates the percentage of missing values to better understand the quality of the dataset.

Project Structure

```text
Student Data Analysis with Pandas/
│
├── Day7_Student_Dataset.csv
├── Student Data Analysis with Pandas.ipynb
└── README.md
```

How to Run

### 1. Install Python

Make sure Python 3 is installed on your system.

### 2. Install Pandas

Open the terminal in VS Code and run:

```bash
pip install pandas
```

### 3. Open the Project

Open the project folder in **Visual Studio Code**.

### 4. Open the Notebook

Open:

```text
Student Data Analysis with Pandas.ipynb
```

using the Jupyter Notebook extension in VS Code.

### 5. Run the Notebook

Select the appropriate Python kernel and click **Run All**, or execute the cells individually.

Make sure the CSV file is located in the same folder as the notebook.

##  Key Observations

The analysis provides an overview of:

* The total number of records and features.
* Available student-related attributes.
* Numerical and categorical data types.
* Statistical characteristics of numerical columns.
* Unique values in categorical features.
* Missing values present in the dataset.

These observations provide a foundation for further data cleaning, visualization, and machine learning tasks.

##  Conclusion

This project demonstrates the fundamental steps involved in **exploratory data analysis using Pandas**. By examining the structure, data types, statistics, and missing values of a dataset, we can better understand the data and identify potential issues before performing more advanced analysis.

##  Author

**Pratyush Sharma**

B.Tech – Computer Science & Engineering
Artificial Intelligence & Machine Learning
