
# Task 1: Data Cleaning & Preprocessing
# Dataset: Titanic Dataset
# Name: Gollamandala Yesudas

import pandas as pd

df = pd.read_csv("titanic.csv")

print(df.isnull().sum())

df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

df.drop("Cabin", axis=1, inplace=True)

df.drop_duplicates(inplace=True)

df["Survived"] = df["Survived"].astype(int)

rename_dict = {
    "PassengerId": "Passenger_ID",
    "Pclass": "Passenger_Class",
    "Sex": "Gender"
}
df.rename(columns=rename_dict, inplace=True)

df.to_csv("cleaned_titanic_dataset.csv", index=False)

print("Clean dataset ready for analysis")