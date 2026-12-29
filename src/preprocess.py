import pandas as pd
from sklearn.model_selection import train_test_split


def preprocess_data(file_path="data/house_data.csv"):
    df = pd.read_csv(file_path)

    required_columns = ["area", "bedrooms", "age", "price"]
    missing_columns = set(required_columns) - set(df.columns)
    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    df = df[required_columns].dropna()

    X = df[["area", "bedrooms", "age"]]
    y = df["price"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    return X_train, X_test, y_train, y_test
