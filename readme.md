# Mental Health in Tech Industry Analysis

This project analyzes mental health survey data from the tech industry using descriptive statistics, chi-squared tests, and a logistic regression baseline. The repository contains the data loading and cleaning steps, the analysis pipeline, and the generated figures used to summarize the results.

## Repository Structure

```text
data/       raw dataset files
results/    generated plots and analysis logs
loader/     data loading and cleaning modules
core/       analysis, visualization, and machine learning modules
main.py     entry point for the full pipeline
```

## Setup

- Python 3.8+
- Install dependencies with `pip install -r requirements.txt`

Create a `data/` directory in the project root and place the survey dataset there before running the pipeline.

## Run

```bash
python main.py
```

The pipeline will:

1. load and clean the dataset
2. run descriptive summaries and chi-squared tests
3. fit a logistic regression model for treatment-seeking behavior
4. generate figures and write outputs to `results/`

## Main Components

- `loader/data_loader.py`: loads supported survey files from `data/`
- `loader/data_cleaner.py`: standardizes columns, handles missing values, and normalizes selected categorical fields
- `loader/standardGender.py`: groups raw gender entries into a smaller set of categories
- `core/analysis.py`: descriptive summaries and chi-squared tests
- `core/machine_learning.py`: logistic regression workflow
- `core/visualization.py` and `core/logistic_visualization.py`: saved plots for distributions and model coefficients

## Outputs

Generated outputs are written to `results/`, including:

- `analysis_results.txt`
- distribution plots for key variables
- relationship plots for selected categorical comparisons
- `logistic_regression_coefficients.png`

## Reproducing Results

1. Add the dataset to `data/`.
2. Install dependencies with `pip install -r requirements.txt`.
3. Run `python main.py`.
4. Review the generated outputs in `results/`.
