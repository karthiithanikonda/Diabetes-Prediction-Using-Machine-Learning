"""Diabetes Prediction web app. Run with: python app.py"""
from flask import Flask, redirect, render_template, request, url_for

import database
from model import predict, train_model

app = Flask(__name__)
database.create_table()
model, scores = train_model()  # takes about a second

# column name, label, smallest value, largest value, step, help text
FIELDS = [
    ("Pregnancies", "Pregnancies", 0, 17, 1, "Number of pregnancies"),
    ("Glucose", "Glucose (mg/dL)", 40, 200, 1, "2 hours into a glucose tolerance test"),
    ("BloodPressure", "Blood pressure (mm Hg)", 20, 130, 1, "The lower (diastolic) number"),
    ("SkinThickness", "Skin thickness (mm)", 0, 100, 1, "Back of the upper arm. 0 if unknown"),
    ("Insulin", "Insulin (mu U/ml)", 0, 850, 1, "2-hour value. 0 if unknown"),
    ("BMI", "BMI", 15, 70, 0.1, "Weight in kg / (height in m)²"),
    ("DiabetesPedigreeFunction", "Diabetes pedigree function", 0.05, 2.5, 0.001,
     "Family history score. Most people in the data: 0.2 to 0.6"),
    ("Age", "Age", 21, 90, 1, "The data only has women aged 21 or older"),
]


def read_form(form):
    """Checks the form. Returns the name, the values and a list of errors."""
    errors = []
    values = {}
    name = form.get("name", "").strip()
    if not name or len(name) > 50:
        errors.append("Enter a name of up to 50 characters.")

    for column, label, low, high, step, _ in FIELDS:
        try:
            number = float(form.get(column, ""))
        except ValueError:
            errors.append(f"{label}: enter a number.")
            continue
        if not low <= number <= high:
            errors.append(f"{label}: enter a value from {low} to {high}.")
        elif step == 1 and number != int(number):
            errors.append(f"{label}: enter a whole number.")
        else:
            values[column] = int(number) if step == 1 else number
    return name, values, errors


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "GET":
        return render_template("index.html", fields=FIELDS, form={}, errors=[])

    name, values, errors = read_form(request.form)
    if errors:
        page = render_template("index.html", fields=FIELDS, form=request.form, errors=errors)
        return page, 400

    result = predict(model, values)
    database.save_prediction(name, values, result)
    return render_template("result.html", name=name, values=values,
                           fields=FIELDS, result=result, scores=scores)


@app.route("/history")
def history():
    return render_template("history.html", predictions=database.get_predictions())


@app.route("/delete/<int:prediction_id>", methods=["POST"])
def delete(prediction_id):
    database.delete_prediction(prediction_id)
    return redirect(url_for("history"))


@app.route("/about")
def about():
    return render_template("about.html", scores=scores)


if __name__ == "__main__":
    app.run(port=8050)
