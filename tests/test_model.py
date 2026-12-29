import pandas as pd
from src.preprocess import preprocess_data


def test_preprocessing_returns_non_empty_data():
    X_train, X_test, y_train, y_test = preprocess_data()
    assert len(X_train) > 0
    assert len(X_test) > 0
    assert len(y_train) > 0
    assert len(y_test) > 0


def test_feature_columns_are_correct():
    X_train, X_test, y_train, y_test = preprocess_data()
    assert list(X_train.columns) == ["area", "bedrooms", "age"]


def test_target_values_are_positive():
    _, _, y_train, y_test = preprocess_data()
    assert (y_train > 0).all()
    assert (y_test > 0).all()
