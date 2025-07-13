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

# Load the first supported file in ./data
raw = load_data(path='./data', selector=0) # == load_data()

# Or load by exact filename
raw = load_data(path='./data', selector='survey.csv')

```

#### Data Cleaning

```python
from loader.data_cleaner import clean_data
df = clean_data(raw.copy())
```

#### Descriptive Analysis

```python
from core.analysis import perform_descriptive_analysis, perform_chi_squared_test
perform_descriptive_analysis(df)
perform_chi_squared_test(df, 'treatment', 'family_history')
```

#### Machine Learning

```python
from core.machine_learning import perform_logistic_regression
perform_logistic_regression(df)
```

#### Visualizations

```python
from core.result_visualizations import plot_logistic_regression_coefficients
from core.visualization import (
    plot_categorical_distribution,
    plot_relative_distribution,
    plot_age_distribution
)

# Simple countplot:
plot_categorical_distribution(df, 'gender')
# Countplot by hue:
plot_categorical_distribution(df, 'work_interfere', hue='treatment')

# Relative ("yes"‐rate) barplot:
plot_relative_distribution(df, 'family_history', 'treatment')

# Age histogram by gender:
plot_age_distribution(df)
```
**Plot Arguments**

* <code>plot_categorical_ditribution(): (</code><dl>
   * `df: DataFrame,` Standardized/Cleaned Data Frame
   * `var: str,` Column name to plot.
   * `hue: str | None = None,` Column name to split bars into other sub-groups (default: "var" → No subgrouping)
   * `title: str | None = None,` Plot title (default: "Distribution of {var}").
   * `xlabel: str | None = None,` x-axis label (default: the variable name).
   * `ylabel: str = "Count",` y-axis label (default: "Count").
   * `filename: str | None = None,` Saving file name (default: "{var}_distribution.png").
   * `palette: str = "viridis"` Color palette (default: "viridis").
   </dl><code>) -> None<code>

* <code>plot_relative_distribution(): (</code><dl>
   * `df: DataFrame,` Standardized/Cleaned Data Frame
   * `bool_grouping: str,` Name of the column to group by (Independant Variable: x).
   * `out_var: str,` Name of the binary outcome column (Dependant Variable: y).
   * `title: str | None = None,` Plot title (default: "Percentage of {Dep_var} by {Ind_var}").
   * `xlabel: str | None = None,` x-axis label (default: bool_grouping).
   * `ylabel: str | None = None,` y-axis label (default: out_var).
   * `filename: str | None = None,` Saving file name (default: "{out_var}\_vs_{bool_grouping}_distribution.png").
   * `palette: str = "magma"` Color palette (default: "magma").
   </dl><code>) -> None<code>

### Python Modules

Each script can be runned individually as a module. They automatically use the dataset and outputs a use example. <dl></dl>
`python -m folder.module`

#### Available script modules

* `loader.data_loader`

When run as a module, it lists all supported files in `./data/`, then prints:

```terminal
Loaded <filename> with <n> records.
Available files (<count>): ['a.csv', 'b.json', …]
```

If the directory doesn’t exist it creates it and raises a `FileNotFoundError` asking you to add files. 

* `loader.data_cleaner`<dl></dl>
It first prints the head of the raw DataFrame, then after cleaning shows:<dl></dl>

   * The first few rows of the df DataFrame
   * DataFrame summary (`.info()`)
   * Unique values in the standardized `gender` column
   * Basic age‐distribution statistics
   * All of these appear in the console to help you verify cleaning steps.

* `loader.standardGender`
   1. Prints a preview of the DataFrame with genders standardized to "Female", "Male", and "Other".
   2. Lists all original entries grouped into each category, e.g.:

```terminal
Elements in "Female" group:
['Woman', 'F', 'Female']

Elements in "Male" group:
['M', 'Man', 'Guy']
```

* `core.analysis`<dl></dl>
On execution, it prints:<dl></dl>

   1. **Descriptive Statistics** section with age (`.describe()`), normalized value‐counts for gender, treatment, work interference, and company size
   2. One or more **Chi‑squared** Test sections showing the contingency table, chi‑square statistic, p‑value, degrees of freedom, and a conclusion on significance. Allows quickly assess of distributions and associations

* `core.machine_learning`

   * Accuracy on the test set (e.g. *Accuracy: 0.82*)
   * A full classification report (precision/recall/F1 for each class)
   * And it saves a bar‑plot of feature coefficients to `results/logistic_regression_coefficients.png`

* `core.visualization`

Running it executes several plotting functions that each write a PNG into `results/`. No console outputs

### TL;DR Functions

#### Data Loading

```python
from loader.data_loader import load_data

# Load the first supported file in ./data
raw = load_data(path='./data', selector=0) # == load_data()

# Or load by exact filename
raw = load_data(path='./data', selector='survey.csv')

```

#### Data Cleaning

```python
from loader.data_cleaner import clean_data
df = clean_data(raw.copy())
```

#### Descriptive Analysis

```python
from core.analysis import perform_descriptive_analysis, perform_chi_squared_test
perform_descriptive_analysis(df)
perform_chi_squared_test(df, 'treatment', 'family_history')
```

#### Machine Learning

```python
from core.machine_learning import perform_logistic_regression
perform_logistic_regression(df)
```

#### Visualizations

```python
from core.result_visualizations import plot_logistic_regression_coefficients
from core.visualization import (
    plot_categorical_distribution,
    plot_relative_distribution,
    plot_age_distribution
)

# Simple countplot:
plot_categorical_distribution(df, 'gender')

# Relative ("yes"‐rate) barplot:
plot_relative_distribution(df, 'family_history', 'treatment')

# Age histogram by gender:
plot_age_distribution(df)
```

## Reproducing Results

1. Ensure data files are in `data/`.
2. Install dependencies with `pip install -r requirements.txt`.
3. Run one of the following:
   - Full pipeline: `python main.py`
   - Step-by-step per module: `python -m folder.module`.
4. Check `results/` for:
   - `analysis_results.txt` (console log)
   - PNG files of plots

## Troubleshooting

- If `data/` is empty, the loader will create it and prompt you to add files.

\# Not sure what else to add here, we can remove it
