# Diabetes Prediction Using Machine Learning

A notebook that predicts from eight medical values whether a woman has diabetes.

> This is a learning project. It does not give a diagnosis and does not replace a doctor.

## Result

| Data | Records | Accuracy |
| --- | --- | --- |
| Training | 614 | 78.7% |
| Test | 154 | 77.3% |

For comparison, always answering "no diabetes" would be right for 65% of the records.

## Data

`diabetes.csv` has 768 records: 500 without and 268 with diabetes. The columns include pregnancies, glucose, blood pressure, BMI, diabetes pedigree function and age.

## How it works

1. Load and explore the data with pandas.
2. Standardize the values with `StandardScaler`.
3. Split into 80% training and 20% test data, with the same share of diabetes in both.
4. Train a support vector machine with a linear kernel.
5. Measure the accuracy and predict a single example.

## Run it

```
pip install jupyter numpy pandas scikit-learn
jupyter notebook Ml_Diabetes_code.ipynb
```

## Limits

The data set is small, and accuracy alone does not show how many people with diabetes are missed.

## Built with

Python, pandas, NumPy, scikit-learn, Jupyter Notebook
