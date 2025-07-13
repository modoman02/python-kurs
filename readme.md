# Mental Health in Tech Industry Analysis Project

## Overview

We could place a brief description of the project’s goal, dataset, and key analyses (descriptive statistics, chi-squared tests, logistic regression, visualizations). Or just drop this part off.

## Repository Structure

```
├── data/                  # Location of raw dataset files here (CSV, JSON, Excel, Parquet)
├── results/               # Generated outputs: visualizations and logs
├── loader/                # Data loading and cleaning modules
│   ├── data_loader.py
│   ├── data_cleaner.py
│   └── standardGender.py
├── core/                  # Analysis, machine learning, and visualization modules
│   ├── analysis.py
│   ├── machine_learning.py
│   └── result_visualizations.py
└── main.py                # Entry point for full pipeline running
```

## Prerequisites

- Python 3.8+  
- pip (Python package manager)
- Install dependencies: `pip install -r requirements.txt`

## Data Preparation

1. Create a `data/` directory in the project root (if it doesn’t already exist).
2. Add your dataset files into `data/` (supported formats: CSV, JSON, Excel).

## Usage

### Command-Line Tool (main.py)

Run the full pipeline with:

```terminal
python main.py
```

This will:

1. Load and clean data from `data/`
2. Perform descriptive analysis and chi-squared tests
3. Train a logistic regression model
4. Generate and save visualizations in `results/`
5. Log console output to `results/analysis_results.txt`

### Python Functions

Individual functions can be imported and used directly:

#### Data Loading

```python
from loader.data_loader import load_data
raw = load_data(path='./data')
```

#### Data Cleaning

```python
from loader.data_cleaner import clean_data
cleaned = clean_data(raw.copy())
```

#### Descriptive Analysis

```python
from core.analysis import perform_descriptive_analysis, perform_chi_squared_test
perform_descriptive_analysis(cleaned)
perform_chi_squared_test(cleaned, 'treatment', 'family_history')
```

#### Machine Learning

```python
from core.machine_learning import perform_logistic_regression
perform_logistic_regression(cleaned)
```

#### Visualizations

```python
from core.result_visualizations import plot_logistic_regression_coefficients
from core.visualization import plot_categorical_distribution, plot_age_distribution, ...
plot_categorical_distribution(cleaned, 'gender')
plot_age_distribution(cleaned)
```

### Python Modules

Each script can be runned individually as a module. They automatically use the dataset and outputs a use example. <dl></dl>
`python -m <scriptName>`

#### Available script modules

* `loader.data_loader`

When run as a module, it attempts to load all supported files in `./data/`, then prints one line per file in the form:

```
Loaded 'your_dataset.csv' with 1234 records.
```

If the directory doesn’t exist it creates it and raises a `FileNotFoundError` asking you to add files. 

* `loader.data_cleaner`<dl></dl>
It first prints the head of the raw DataFrame, then after cleaning shows:<dl></dl>

   * The first few rows of the cleaned DataFrame
   * DataFrame summary (`.info()`)
   * Unique values in the standardized `gender` column
   * Basic age‐distribution statistics
   * All of these appear in the console to help you verify cleaning steps.

* `loader.standardGender`
   1. Prints a preview of the DataFrame with genders standardized to "Female", "Male", and "Other".
   2. Lists all original entries grouped into each category, e.g.:

```
Elements in "Female" group:
['Woman', 'F', 'Female']

Elements in "Male" group:
['M', 'Man', 'Guy']
```

* `core.analysis`<dl></dl>
On execution, it prints:<dl></dl>

   1. Descriptive Statistics section with age (`.describe()`), normalized value‐counts for gender, treatment, work interference, and company size
   2. One or more **Chi‑squared** Test sections showing the contingency table, chi‑square statistic, p‑value, degrees of freedom, and a conclusion on significance.
   Allows quickly assess of distributions and associations

* `core.machine_learning`

   * Accuracy on the test set (e.g. *Accuracy: 0.82*)
   * A full classification report (precision/recall/F1 for each class)
   * And it saves a bar‑plot of feature coefficients to `results/logistic_regression_coefficients.png`

* `core.visualization`
Running it executes several plotting functions that each write a PNG into `results/`. No console outputs

## Reproducing Results

1. Ensure data files are in `data/`.
2. Install dependencies as above.
3. Run one of the following:
   - Full pipeline: `python main.py`
   - Step-by-step per module: `python -m folder.module`.
4. Check `results/` for:
   - `analysis_results.txt` (console log)
   - PNG files of plots

## Troubleshooting

- If `data/` is empty, the loader will create it and prompt you to add files.
- Ensure column names in your dataset match expected fields (e.g., `age`, `gender`, `treatment`). # Not sure of this one
