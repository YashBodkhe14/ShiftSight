"""Preprocessing, scaling and prediction for the ShiftSight absenteeism model."""

import pickle

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.preprocessing import StandardScaler

# The 28 absence codes, grouped into four broad reasons. Code 0 means no reason given.
REASON_GROUPS = {
    "Reason_1": (1, 14),   # diseases
    "Reason_2": (15, 17),  # pregnancy, childbirth and congenital conditions
    "Reason_3": (18, 21),  # symptoms, injuries and external causes
    "Reason_4": (22, 28),  # appointments and other light reasons
}

# Left out of the model because their weights were close to zero.
DROPPED_FEATURES = ["Day of the Week", "Daily Work Load Average", "Distance to Work"]

# Yes/no columns, which are not standardised.
BINARY_FEATURES = [*REASON_GROUPS, "Education"]

TARGET = "Absenteeism Time in Hours"


def preprocess(raw):
    """Turn raw absence records into numeric features, one row per absence."""
    reason = raw["Reason for Absence"]
    # The dates are day first. Without a format, pandas can swap the day and month.
    dates = pd.to_datetime(raw["Date"], format="%d/%m/%Y")

    df = pd.DataFrame(index=raw.index)
    for name, (first, last) in REASON_GROUPS.items():
        df[name] = reason.between(first, last).astype(int)
    df["Month Value"] = dates.dt.month
    df["Day of the Week"] = dates.dt.dayofweek  # Monday is 0
    for column in ["Transportation Expense", "Distance to Work", "Age",
                   "Daily Work Load Average", "Body Mass Index"]:
        df[column] = raw[column]
    # 0 = high school, 1 = any higher education
    df["Education"] = raw["Education"].map({1: 0, 2: 1, 3: 1, 4: 1})
    df["Children"] = raw["Children"]
    df["Pet"] = raw["Pets"]
    if TARGET in raw:
        df[TARGET] = raw[TARGET]
    return df


class CustomScaler(BaseEstimator, TransformerMixin):
    """Standardise only the chosen columns and leave the others as they are."""

    def __init__(self, columns):
        self.columns = columns

    def fit(self, X, y=None):
        self.scaler_ = StandardScaler().fit(X[self.columns])
        return self

    def transform(self, X):
        X = X.astype(float)
        X[self.columns] = self.scaler_.transform(X[self.columns])
        return X


class AbsenteeismModel:
    """Load the saved model and scaler, and score new absence records."""

    def __init__(self, model_file, scaler_file):
        with open(model_file, "rb") as file:
            self.reg = pickle.load(file)
        with open(scaler_file, "rb") as file:
            self.scaler = pickle.load(file)

    def predict(self, data_file):
        """Return the model's features plus a Probability and a Prediction column."""
        features = preprocess(pd.read_csv(data_file)).drop(columns=DROPPED_FEATURES)
        probability = self.reg.predict_proba(self.scaler.transform(features))[:, 1]
        return features.assign(
            Probability=probability,
            Prediction=np.where(probability > 0.5, 1, 0),
        )
