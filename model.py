"""Trains the diabetes model from diabetes.csv (same steps as the notebook)."""
import os

import pandas as pd
from sklearn.metrics import accuracy_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

CSV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "diabetes.csv")


def train_model():
    data = pd.read_csv(CSV_FILE)
    x = data.drop(columns="Outcome")
    y = data["Outcome"]

    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, stratify=y, random_state=2
    )

    # The pipeline standardizes the values and then runs the SVM.
    # The scaler learns from the training data only.
    model = make_pipeline(StandardScaler(), SVC(kernel="linear"))
    model.fit(x_train, y_train)

    train_answers = model.predict(x_train)
    test_answers = model.predict(x_test)
    scores = {
        "train_accuracy": round(accuracy_score(y_train, train_answers) * 100, 1),
        "test_accuracy": round(accuracy_score(y_test, test_answers) * 100, 1),
        # Of the people who have diabetes, how many did the model find?
        "test_recall": round(recall_score(y_test, test_answers) * 100, 1),
    }
    return model, scores


def predict(model, values):
    """values is a dictionary with the eight column names. Returns 0 or 1."""
    row = pd.DataFrame([values])[list(model.feature_names_in_)]
    return int(model.predict(row)[0])


if __name__ == "__main__":
    print(train_model()[1])
