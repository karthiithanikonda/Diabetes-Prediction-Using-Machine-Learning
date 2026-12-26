# Diabetes Prediction Using Machine Learning

A small web app that predicts from eight medical values whether a woman has diabetes. It has a form, a Flask back end and a SQLite database that keeps the past predictions.

> This is a learning project. It does not give a diagnosis and does not replace a doctor.

![The form](screenshots/form.png)

![The result](screenshots/result.png)

## Result

| Data | Records | Accuracy |
| --- | --- | --- |
| Training | 614 | 78.7% |
| Test | 154 | 77.3% |

On the test data the model finds 52% of the people who have diabetes, so it misses about half of them. For comparison, always answering "no diabetes" would be right for 65% of the records.

## Data

`diabetes.csv` has 768 records: 500 without and 268 with diabetes. The columns include pregnancies, glucose, blood pressure, BMI, diabetes pedigree function and age.

## How it works

1. `model.py` loads `diabetes.csv` and splits it into 80% training and 20% test data, with the same share of diabetes in both.
2. It standardizes the values with `StandardScaler` and trains a support vector machine with a linear kernel. This happens each time the app starts and takes about a second.
3. `app.py` checks the values from the form and asks the model for a prediction.
4. `database.py` saves the prediction in `diabetes.db`. The History page shows and deletes saved predictions.

The first version of the model is in the notebook `Ml_Diabetes_code.ipynb`.

## Run it

You need Python 3.10 or newer.

On Windows, double-click `start_app.bat`. On any system:

```
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:8050

Run the 25 tests with `python -m unittest -v`. The list of test cases and results is in [TEST_CASES.md](TEST_CASES.md).

## Files

| File | What it does |
| --- | --- |
| `app.py` | Pages and form checks |
| `model.py` | Trains the model and predicts |
| `database.py` | Saves, lists and deletes predictions |
| `templates/`, `static/` | HTML pages and CSS |
| `test_app.py`, `TEST_CASES.md` | The 25 tests and their results |

## Limits

- The data set is small and only has women aged 21 or older.
- In the data, 0 for skin thickness or insulin means that the value was not measured.
- The app has no login. It is meant to run on your own computer, and the names and values stay in `diabetes.db` there.

## Built with

Python, Flask, SQLite, scikit-learn, pandas, HTML, CSS, Jupyter Notebook
