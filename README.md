# Titanic Survival Data Cleaning

This project is about preparing the Titanic dataset for analysis. The main aim was to work through common data-cleaning steps using Python and Pandas, and then save the cleaned data along with a simple age-distribution chart.

## Dataset

The project uses the Titanic training dataset from the Kaggle Titanic competition.

Place the downloaded `train.csv` file inside the `dataset` folder before running the script.

## What the project does

The script in `src/preprocessing.py` carries out these steps:

- Loads the training data with Pandas.
- Displays the dataset information and a statistical summary using `.info()` and `.describe()`.
- Checks for missing values and duplicate rows.
- Removes duplicate rows.
- Fills missing values in `Age` and `Fare` with their median values.
- Fills missing values in `Embarked` with its most frequent value.
- Drops the `Cabin` column because many of its entries are missing.
- Converts `Sex` into numeric values using `LabelEncoder`.
- Converts `Embarked` into separate columns using `OneHotEncoder`.
- Saves the cleaned dataset as a CSV file.
- Creates a histogram to show the age distribution of passengers.

## Tools and libraries

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn

## Project structure

```text
titanic-survival-data-cleaning/
├── dataset/
│   └── train.csv
├── src/
│   └── preprocessing.py
├── output/
│   └── cleaned_titanic.csv
├── visualizations/
│   └── age_distribution.png
├── requirements.txt
└── README.md
```

## How to run

1. Clone or download this repository.
2. Make sure `dataset/train.csv` is present.
3. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the preprocessing script from the project root:

   ```bash
   python src/preprocessing.py
   ```

After it runs, the cleaned CSV will be saved in the `output` folder and the age-distribution chart will be saved in the `visualizations` folder.

## Output files

- `output/cleaned_titanic.csv` – the cleaned and encoded training data.
- `visualizations/age_distribution.png` – a histogram showing the age distribution.

This is a small data-cleaning project, so the focus is on understanding the dataset, handling missing values, encoding categorical columns, and preparing the data for further analysis.
