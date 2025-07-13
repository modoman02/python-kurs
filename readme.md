## Prerequisites

- Python 3.8+  
- pip (Python package manager)

## Data Preparation
Create a `data/` directory in the project root (if it doesn’t already exist).

Add your dataset files into `data/` (supported formats: CSV, JSON, Excel).

## Usage

### Command-Line Tool (main.py)
Run the full pipeline with: python main.py

This will:
1. Load and clean data from data/
2. Perform descriptive analysis and chi-squared tests
3. Train a logistic regression model
4. Generate and save visualizations in results/

Log console output to results/analysis_results.txt

## Python Modules

Individual functions can be imported and used directly:

### Data Loading
`from loader.data_loader import load_data`
`raw = load_data(path='./data')`
