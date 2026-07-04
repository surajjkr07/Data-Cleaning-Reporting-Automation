# Data Cleaning & Reporting Automation

## Project Overview

This project automates data cleaning and reporting using Python. It generates a sample dataset, cleans missing values and duplicate records, creates a cleaned dataset, generates a report, and visualizes the cleaned data.

## Features

- Generate sample customer dataset
- Detect and remove duplicate records
- Handle missing values automatically
- Generate cleaned dataset
- Create automated text report
- Visualize customer distribution by city

## Technologies Used

- Python
- Pandas
- Matplotlib
- NumPy

## Project Structure

```
Data-Cleaning-Reporting-Automation/
│
├── Dataset/
│   ├── raw_data.csv
│   └── cleaned_data.csv
│
├── Reports/
│   └── report.txt
│
├── Images/
│   └── city_distribution.png
│
├── generate_dataset.py
├── data_cleaning.py
├── requirements.txt
└── README.md
```

## How to Run

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Generate the dataset:

```bash
python generate_dataset.py
```

3. Run the cleaning automation:

```bash
python data_cleaning.py
```

## Output

- Cleaned dataset (`cleaned_data.csv`)
- Data cleaning report (`report.txt`)
- Customer distribution chart (`city_distribution.png`)

## Author

Ankit Kumar 
