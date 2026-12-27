
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import LabelEncoder, OneHotEncoder

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT_DIR / "dataset" / "train.csv"
OUTPUT_DIR = ROOT_DIR / "output"
VISUALIZATION_DIR = ROOT_DIR / "visualizations"

OUTPUT_DIR.mkdir(exist_ok=True)
VISUALIZATION_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_PATH)

print("\nDataset Preview")
print(df.head())

print("\nDataset Information")
df.info()

print("\nStatistical Summary")
print(df.describe(include="all"))

print("\nMissing Values Before Cleaning")
print(df.isnull().sum())

print("\nDuplicate Rows")
print(df.duplicated().sum())

df.drop_duplicates(inplace=True)

df["Age"] = df["Age"].fillna(df["Age"].median())
df["Fare"] = df["Fare"].fillna(df["Fare"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

df.drop(columns=["Cabin"], inplace=True)

label_encoder = LabelEncoder()
df["Sex"] = label_encoder.fit_transform(df["Sex"])

try:
    one_hot_encoder = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
except TypeError:
    one_hot_encoder = OneHotEncoder(sparse=False, handle_unknown="ignore")

embarked_encoded = one_hot_encoder.fit_transform(df[["Embarked"]])

encoded_columns = one_hot_encoder.get_feature_names_out(["Embarked"])

embarked_df = pd.DataFrame(
    embarked_encoded,
    columns=encoded_columns,
    index=df.index
)

df.drop(columns=["Embarked"], inplace=True)
df = pd.concat([df, embarked_df], axis=1)

print("\nMissing Values After Cleaning")
print(df.isnull().sum())

print("\nCleaned Dataset Preview")
print(df.head())

output_path = OUTPUT_DIR / "cleaned_titanic.csv"
df.to_csv(output_path, index=False)

plt.figure(figsize=(9, 5))
sns.histplot(df["Age"], bins=30, kde=True)
plt.title("Age Distribution of Titanic Passengers")
plt.xlabel("Age")
plt.ylabel("Number of Passengers")
plt.tight_layout()

plot_path = VISUALIZATION_DIR / "age_distribution.png"
plt.savefig(plot_path)
plt.close()

print("\nPreprocessing Completed Successfully")
print(f"Cleaned dataset saved at: {output_path}")
print(f"Age distribution saved at: {plot_path}")

