# Mental Health in Tech Industry Analysis Project

## Overview

This project explores mental health in the tech industry, using a large survey dataset to highlight important trends, challenges, and connections. The main goal is to better understand what affects mental health and what drives tech professionals to seek treatment. By combining descriptive statistics, chi-squared tests, logistic regression, and clear visualizations, the analysis offers practical insights that could help create a healthier work environment in the tech world.


## README Structure and Purpose

This README serves as a comprehensive documentation of the Mental Health in Tech Industry Analysis Project. Its purpose is to provide a clear and detailed understanding of the project's objectives, methodologies, findings, and the underlying code structure. It is organized into the following key sections:

*   **Overview**: An introduction to the project, its goals, and the context of the analysis.
*   **Repository Structure**: An outline of the project's directory and file organization.
*   **Prerequisites & Data Preparation**: Instructions for setting up the project environment and preparing the dataset.
*   **Usage**: Guidelines on how to run the project's main pipeline and utilize individual Python functions and modules.
*   **Detailed Function Descriptions**: In-depth explanations of the core functions and code, highlighting design choices and the rationale behind them.
*   **Results and Insights**: A summary of the analysis findings, including interpretations of statistical results and visualizations.
*   **Reproducing Results**: Steps to replicate the project's outcomes.
*   **Troubleshooting**: Common issues and their solutions.
*   **Project Evolution**: A narrative of how the project was developed from start to finish.
*   **Contributions**: A detailed breakdown of each team member's contributions to the project.

This structure is designed to facilitate easy navigation and provide a thorough understanding for anyone interested in the project.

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
│   ├── logistic_visualization.py
│   ├── machine_learning.py
│   └── visualization.py
└── main.py                # Entry point for full pipeline running
```

This project is structured into `loader` and `core` packages, each containing Python modules designed for specific data science tasks. 

The choice of libraries like `pandas` for data manipulation, `scikit-learn` for machine learning, and `matplotlib`/`seaborn` for visualization reflects standard practices in Python for data science, ensuring efficiency, readability, and robust analytical capabilities.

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


### Detailed Function Descriptions

Individual functions can be imported and used directly

#### loader Package

This package is responsible for all data ingestion and preprocessing steps, ensuring the raw survey data is transformed into a clean, usable format for analysis.

##### Data Loading

**`data_loader.py`**: This script handles the loading of various data formats (CSV, JSON, Excel) into pandas DataFrames. It includes robust error handling for missing directories or files and allows for flexible file selection by index or exact filename. The use of `os.path` and `glob` for file system interaction demonstrates good practice in managing data sources dynamically.

```python
from loader.data_loader import load_data

# Load the first supported file in ./data
raw = load_data(path=\'./data\', selector=0) # == load_data()

# Or load by exact filename
raw = load_data(path=\'./data\', selector=\'survey.csv\')

```

##### Data Cleaning

**`data_cleaner.py`**: This script performs crucial data cleaning operations. Key decisions include:
*   **Column Renaming**: Standardizing column names to lowercase and replacing spaces with underscores (`df.columns.str.lower().str.replace(" ", "_")`) for easier access and consistency.
*   **Age Handling**: Converting 'Age' to numeric, filtering out unreasonable values (below 18 or above 100), and imputing missing values with the median. While median imputation has statistical implications which raised discussion and scientific curiosity, it's in our opnion a common approach for handling missing numerical data in a straightforward manner.
*   **Gender Standardization**: Utilizing the `standardGender.py` module to normalize diverse gender entries into 'Female', 'Male', and 'Other'. This is a critical step for categorical data, ensuring consistency and reducing dimensionality for analysis.
*   **Missing Value Imputation**: Filling missing `work_interfere` values with 'Don\'t know' to maintain data integrity for categorical analysis.
*   **Boolean Conversion**: Mapping 'Yes'/'No' columns to True/False booleans for `self_employed` and `remote_work`, which is beneficial for machine learning models.
*   **Column Dropping**: Removing the 'comments' column, as it's typically unstructured text not directly used in quantitative analysis.

```python
from loader.data_cleaner import clean_data
df = clean_data(raw.copy())
```

##### Gender Standardization

**`standardGender.py`**: This specialized script focuses on standardizing the 'gender' column using regular expressions. The use of `re.IGNORECASE | re.VERBOSE` in regex compilation allows for flexible and readable pattern matching, accommodating various user inputs for gender. The `gender_grouping` function systematically categorizes entries into 'Female', 'Male', and 'Other', demonstrating a thoughtful approach to handling sensitive and diverse categorical data.

```python
from loader.data_loader import load_data

raw_df = load_data()
raw_df.columns = raw_df.columns.str.lower()

st_df = standardize_gender(raw_df.copy())
```

#### core Package

This package contains the analytical and visualization components of the project, building upon the cleaned data to extract insights and build predictive models.

##### Descriptive Analysis

**`analysis.py`**: This script performs descriptive statistical analysis and chi-squared tests. The `perform_descriptive_analysis` function provides a quick overview of key demographic and survey responses using `value_counts(normalize=True)` for proportions and `.describe()` for numerical summaries. The `perform_chi_squared_test` function is crucial for assessing associations between categorical variables, providing the chi-squared statistic, p-value, and degrees of freedom. The clear conclusion based on the p-value (< 0.05 for significance) reflects a sound understanding of statistical inference.

```python
from core.analysis import perform_descriptive_analysis, perform_chi_squared_test
perform_descriptive_analysis(df)
perform_chi_squared_test(df, \'treatment\', \'family_history\')
```

#### Descriptive Statistic Visualizations

**`visualization.py`**: This module contains functions for generating various descriptive visualizations using `matplotlib` and `seaborn`. The functions are designed to be flexible with parameters for titles, labels, filenames, and color palettes, promoting reusability and customization. The use of `os.makedirs("results", exist_ok=True)` ensures that output directories exist before saving plots, preventing errors. The `plot_categorical_distribution` and `plot_relative_distribution` functions are particularly useful for understanding the distribution of categorical variables and the

Relationship between a boolean outcome and different groups, respectively. The `plot_age_distribution` provides insights into the age demographics of the survey respondents.

```python
from core.visualization import (
    plot_categorical_distribution,
    plot_relative_distribution,
    plot_age_distribution
)

# Simple countplot:
plot_categorical_distribution(df, \'gender\')
# Countplot by hue:
plot_categorical_distribution(df, \'work_interfere\', hue=\'treatment\')

# Relative (\"yes\"‐rate) barplot:
plot_relative_distribution(df, \'family_history\', \'treatment\')

# Age histogram by gender:
plot_age_distribution(df)
```
**Plot Arguments**

* <code>plot_categorical_distribution(): (</code><dl>
   * `df: DataFrame,` Standardized/Cleaned Data Frame
   * `var: str,` Column name to plot.
   * `hue: str | None = None,` Column name to split bars into other sub-groups (default: \"var\" → No subgrouping)
   * `title: str | None = None,` Plot title (default: \"Distribution of {var}\").
   * `xlabel: str | None = None,` x-axis label (default: the variable name).
   * `ylabel: str = \"Count\",` y-axis label (default: \"Count\").
   * `filename: str | None = None,` Saving file name (default: \"{var}_distribution.png\").
   * `palette: str = \"viridis\"` Color palette (default: \"viridis\").
   </dl><code>) -> None<code>

* <code>plot_relative_distribution(): (</code><dl>
   * `df: DataFrame,` Standardized/Cleaned Data Frame
   * `bool_grouping: str,` Name of the column to group by (Independent Variable: x).
   * `out_var: str,` Name of the binary outcome column (Dependant Variable: y).
   * `title: str | None = None,` Plot title (default: \"Percentage of {Dep_var} by {Ind_var}\").
   * `xlabel: str | None = None,` x-axis label (default: bool_grouping).
   * `ylabel: str | None = None,` y-axis label (default: out_var).
   * `filename: str | None = None,` Saving file name (default: \"{out_var}\\_vs_{bool_grouping}_distribution.png\").
   * `palette: str = \"magma\"` Color palette (default: \"magma\").
   </dl><code>) -> None<code>

#### Machine Learning

**`machine_learning.py`**: This script implements a logistic regression model to predict mental health treatment-seeking behavior. Key aspects include:
*   **Feature Selection**: A comprehensive list of features is used, covering demographic, employment, and health-related aspects of the survey.
*   **Data Preparation for ML**: Handling `NaN` values in the target variable, converting boolean columns to integers, and using `pd.get_dummies(drop_first=True)` for one-hot encoding of categorical features. `drop_first=True` prevents multicollinearity, a good practice in regression.
*   **Model Training**: Utilizing `train_test_split` for proper model evaluation and `LogisticRegression` from `sklearn.linear_model`. The `max_iter` and `solver` parameters are explicitly set for robustness and convergence.
*   **Evaluation Metrics**: Reporting `accuracy_score` and a detailed `classification_report` (precision, recall, F1-score) provides a comprehensive view of model performance, which is essential for understanding the model's strengths and weaknesses for different classes.
*   **Coefficient Visualization**: Integration with `logistic_visualization.py` to plot coefficients, offering interpretability of the model's predictions.

**`logistic_visualization.py`**: This script is dedicated to visualizing the coefficients of the logistic regression model. The `plot_logistic_regression_coefficients` function uses `seaborn.barplot` to clearly display the impact of each feature on the likelihood of seeking treatment. The use of `plt.tight_layout()` and `plt.savefig()` ensures plots are well-formatted and saved for reporting.

```python
from core.machine_learning import perform_logistic_regression
perform_logistic_regression(df)
```

### Python Modules

Each script can be run individually as a module. They automatically use the dataset and outputs a use example.

`python -m package.module`

#### Available script modules

* `loader.data_loader`

When run as a module, it lists all supported files in `./data/`, then prints:

```terminal
Loaded <filename> with <n> records.
Available files (<count>): [\'a.csv\', \'b.json\', …]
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
   1. Prints a preview of the DataFrame with genders standardized to \"Female\", \"Male\", and \"Other\".
   2. Lists all original entries grouped into each category, e.g.:

```terminal
Elements in \"Female\" group:
[\'Woman\', \'F\', \'Female\']

Elements in \"Male\" group:
[\'M\', \'Man\', \'Guy\']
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
raw = load_data(path=\'./data\', selector=0) # == load_data()

# Or load by exact filename
raw = load_data(path=\'./data\', selector=\'survey.csv\')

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
perform_chi_squared_test(df, \'treatment\', \'family_history\')
```

#### Descriptive Analysis Visualizations

```python
from core.visualization import *

# Simple countplot:
plot_categorical_distribution(df, \'gender\')

# Relative (\"yes\"‐rate) barplot:
plot_relative_distribution(df, \'family_history\', \'treatment\')

# Age histogram by gender:
plot_age_distribution(df)
```

#### Machine Learning

```python
from core.machine_learning import perform_logistic_regression
perform_logistic_regression(df)
```



## Results and Insights

This project provides a comprehensive analysis of mental health in the tech industry, revealing several key insights through descriptive statistics, chi-squared tests, logistic regression, and various visualizations.

### Descriptive Statistics

The initial descriptive analysis provided a foundational understanding of the dataset:

*   **Age Distribution**: The majority of respondents fall within the 25-40 age range, indicating a relatively young workforce in the tech industry. The median age of 31 suggests that mental health initiatives should target this demographic.
*   **Gender Distribution**: The dataset is heavily skewed towards male respondents (approximately 79%), with females making up about 20% and a small percentage identifying as 'Other'. This highlights a potential gender imbalance in the survey population and more likely the tech industry itself, which could influence the generalizability of findings related to gender.
*   **Treatment Seeking Behavior**: The data shows an almost even split between individuals who have sought mental health treatment (50.5%) and those who haven't (49.5%). This suggests a significant awareness or need for mental health support within the tech sector and potentially raises questions about the representativeness of the sample.
*   **Work Interference**: A substantial portion of respondents (37%) reported that mental health conditions 'Sometimes' interfere with their work, while 'Don\'t know' (21%) and 'Never' (17%) were also significant categories. This indicates that mental health issues are a tangible concern impacting productivity and well-being.
*   **Company Size**: The distribution of company sizes is relatively even across categories, with a slight concentration in the 6-25 and 26-100 employee ranges, and 'More than 1000' employees. This diversity allows for insights into how company size might correlate with mental health support and experiences.

### Chi-squared Test Results

Chi-squared tests were performed to assess the association between key categorical variables and treatment-seeking behavior:

*   **Treatment vs. Family History**: A highly significant association (p < 0.001) was found between seeking mental health treatment and having a family history of mental illness. This suggests that individuals with a family history are significantly more likely to seek treatment, underscoring the genetic or environmental predispositions.
    *   *Insight*: Family history is a strong predictor of treatment-seeking behavior. Companies and support systems could leverage this insight by providing targeted resources or early intervention programs for employees with known family predispositions.

*   **Treatment vs. Gender**: A significant association (p < 0.001) was observed between treatment-seeking behavior and gender. The contingency table showed that a higher proportion of female respondents sought treatment compared to male respondents. This aligns with broader societal trends where women are often more likely to seek mental health support.
    *   *Insight*: Gender plays a role in treatment-seeking. Tailored outreach and support programs that consider gender-specific barriers or preferences could improve overall engagement.

*   **Work Interference vs. Treatment**: A very strong significant association (p < 0.001) was found between work interference due to mental health and seeking treatment. Individuals who reported that mental health 'Often' or 'Sometimes' interferes with their work were significantly more likely to seek treatment.
    *   *Insight*: The impact of mental health on work performance is a strong motivator for seeking help. This highlights the importance of creating supportive work environments where employees feel comfortable addressing mental health challenges without fear of professional repercussions.

### Logistic Regression Analysis

_Note: The logistic regression model predicts the likelihood of an individual seeking mental health treatment._

The logistic regression model achieved an **accuracy of 0.71** on the test set. The classification report provides a more detailed breakdown:

| Class | Precision | Recall | F1-Score | Support |
| :---- | :-------- | :----- | :------- | :------ |
| No    | 0.67      | 0.75   | 0.71     | 176     |
| Yes   | 0.76      | 0.68   | 0.72     | 200     |

*   **Precision for 'Yes' (Treatment Sought)**: 0.76, meaning that when the model predicts an individual will seek treatment, it is correct 76% of the time.
*   **Recall for 'No' (No Treatment Sought)**: 0.75, meaning the model correctly identifies 75% of individuals who do not seek treatment.
*   **F1-Score**: The F1-scores for both classes are balanced (0.71 and 0.72), indicating a good balance between precision and recall.

These metrics suggest that the model has a reasonable predictive capability, particularly in identifying individuals who will seek treatment. The coefficients of the logistic regression model (visualized in `results/logistic_regression_coefficients.png`) indicate the direction and strength of each feature's influence on the likelihood of seeking treatment. For example, positive coefficients suggest an increased likelihood, while negative coefficients suggest a decreased likelihood.

### Visualizations

The generated visualizations provide intuitive representations of the data and reinforce the statistical findings:

*   **`age_distribution.png`**: This histogram shows the age distribution of respondents, segmented by gender. It visually confirms the concentration of younger professionals and the gender imbalance in the dataset.
*   **`gender_distribution.png`**: A count plot illustrating the distribution of gender in the dataset, clearly showing the dominance of male respondents.
*   **`work_interfere_distribution.png`**: This plot displays how frequently mental health conditions interfere with work, providing a visual summary of the 'Sometimes', 'Don\'t know', 'Never', 'Rarely', and 'Often' categories.
*   **`work_interfere_distribution_by_treatment.png`**: This visualization breaks down work interference by treatment-seeking behavior, visually confirming the strong association found in the chi-squared test. It clearly shows that those who report more work interference are more likely to seek treatment.
*   **`treatment_vs_family_history_distribution.png`**: A relative bar plot showing the percentage of individuals seeking treatment based on their family history of mental illness. This visually emphasizes the significant impact of family history.
*   **`treatment_vs_work_interfere_distribution.png`**: Another relative bar plot demonstrating the relationship between work interference and treatment-seeking, reinforcing the statistical findings.
*   **`logistic_regression_coefficients.png`**: This bar plot visually represents the coefficients of the logistic regression model, making it easy to understand which features positively or negatively influence the likelihood of seeking mental health treatment.

<div style="display: flex; justify-content: center; align-items: center; gap: 40px;">
  <figure><img src="https://i.imgur.com/a/6LqwIQu.png" width="700"></figure>
</div>

_All visualizations are saved in the `results/` directory._

## Reproducing Results

1.  Ensure data files are in `data/`.
2.  Install dependencies with `pip install -r requirements.txt`.
3.  Run one of the following:
    *   Full pipeline: `python main.py`
    *   Step-by-step per module: `python -m package.module`.
4.  Check `results/` for:
    *   `analysis_results.txt` (console log)
    *   PNG files of plots

## Troubleshooting

-   If `data/` is empty, the loader will create it and prompt you to add files.

## Project Evolution

This project evolved through three distinct and sequential phases, with each member's contribution building on the last.

For a more detailed breakdown of each member's specific tasks and the scripts they developed, please see the **Contributions** section below.

The project was initiated by **Moritz**, who laid the groundwork. He established the project's direction, built the foundational architecture, and implemented the initial scripts for data loading and cleaning, setting the stage for all subsequent analysis.

Following this, **Andrés** took the lead on advancing and refining the codebase. He elevated the project's quality by implementing best practices, optimizing performance, and generalizing key functions, ensuring the project was technically robust and scalable.

The final phase was driven by **Nicolas**, who translated the analytical findings into a full suite of visualizations. His work was crucial for communicating the complex relationships within the data in an intuitive and accessible way.

Throughout this process, the team collaborated closely to interpret the results, draw meaningful insights, and finalize this README. 

## Contributions

This project is a collaborative effort, with distinct contributions from each team member:

*   **Moritz**:
    *   **Core Functions and Main Logic**: Development of the foundational `main.py` script, orchestrating the  data science pipeline from loading and cleaning to analysis, machine learning, and visualization. This includes defining the overall flow and integration of various modules.
    *   **Folder Structure**: Establishment of the clear and organized repository structure (`data/`, `results/`, `loader/`, `core/`), ensuring modularity and maintainability of the codebase.
    *   **Initial Data Loading and Cleaning**: Implementation of the initial versions of `data_loader.py` and `data_cleaner.py`, setting up the basic mechanisms for data ingestion and preliminary cleaning steps.

*   **Andrés**:
    *   **Advancements and Refinements**: Significant contributions to enhancing the existing functions and introducing new functionalities across the project. This includes optimizing data processing, improving statistical analysis methods, and refining machine learning model parameters.
    *   **Code Cleanup and Best Practices**: Extensive work on refactoring code for readability, adherence to PEP 8 guidelines, and overall code quality. This involved simplifying complex logic, adding comprehensive comments, and ensuring consistency across all scripts.
    *   **Generalized Functions**: Development of more generalized and reusable functions within the `loader` and `core` modules, making the codebase more flexible and adaptable to future datasets or analytical tasks. This includes improvements to the `standardGender.py` for robust gender standardization and enhancements to `analysis.py` for broader applicability of statistical tests.

*   **Nicolas**:
    *   **All Visualizations**: Responsible for the design, implementation, and refinement of all data visualizations within the project. This includes the `visualization.py` module and `logistic_visualization.py`, which generated the following plots saved in the `results/` directory:
        *   `gender_distribution.png`
        *   `work_interfere_distribution.png`
        *   `work_interfere_distribution_by_treatment.png`
        *   `treatment_vs_family_history_distribution.png`
        *   `treatment_vs_work_interfere_distribution.png`
        *   `logistic_regression_coefficients.png`
    *   **Interpretive Visual Storytelling**: Ensuring that all plots are not only aesthetically pleasing but also effectively communicate the insights derived from the data, with appropriate titles, labels, and color palettes. This includes the visual interpretation of statistical findings and model results.

## Contact

Should you have any questions regarding the project, its implementation, or the findings, please do not hesitate to reach out to us. We would be happy to provide further clarification.

Thank you for your Interest in this Project.
