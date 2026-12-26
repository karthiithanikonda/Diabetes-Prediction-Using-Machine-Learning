"""25 test cases for the app. Run with: python -m unittest -v"""
import os
import tempfile
import unittest

import app as web
import database
from model import predict

# The first record in diabetes.csv. This person has diabetes.
PERSON = {"name": "Test", "Pregnancies": "6", "Glucose": "148", "BloodPressure": "72",
          "SkinThickness": "35", "Insulin": "0", "BMI": "33.6",
          "DiabetesPedigreeFunction": "0.627", "Age": "50"}

# The second record in diabetes.csv. This person does not have diabetes.
HEALTHY = {"name": "Healthy", "Pregnancies": "1", "Glucose": "85", "BloodPressure": "66",
           "SkinThickness": "29", "Insulin": "0", "BMI": "26.6",
           "DiabetesPedigreeFunction": "0.351", "Age": "31"}


class AppTest(unittest.TestCase):
    def setUp(self):
        # Use an empty database so the real one is not touched.
        self.folder = tempfile.TemporaryDirectory()
        self.old_file = database.DB_FILE
        database.DB_FILE = os.path.join(self.folder.name, "test.db")
        database.create_table()
        self.client = web.app.test_client()

    def tearDown(self):
        database.DB_FILE = self.old_file
        self.folder.cleanup()

    def send(self, **changes):
        """Sends the form for PERSON with some values changed."""
        return self.client.post("/", data={**PERSON, **changes})

    def check_refused(self, message, **changes):
        """The page must show the message and nothing may be saved."""
        page = self.send(**changes)
        self.assertEqual(page.status_code, 400)
        self.assertIn(message, page.text)
        self.assertEqual(len(database.get_predictions()), 0)

    # Pages
    def test_01_form_page_shows_all_fields(self):
        page = self.client.get("/")
        self.assertEqual(page.status_code, 200)
        for column in PERSON:
            self.assertIn(f'name="{column}"', page.text)

    def test_02_empty_history_page(self):
        self.assertIn("No predictions yet", self.client.get("/history").text)

    def test_03_about_page_shows_accuracy(self):
        self.assertIn(f"{web.scores['test_accuracy']}%", self.client.get("/about").text)

    def test_04_unknown_page_gives_404(self):
        self.assertEqual(self.client.get("/nothing-here").status_code, 404)

    # Model
    def test_05_accuracy_is_above_always_saying_no(self):
        self.assertGreater(web.scores["test_accuracy"], 65)

    def test_06_same_answer_as_the_notebook_example(self):
        values = {"Pregnancies": 4, "Glucose": 110, "BloodPressure": 92, "SkinThickness": 0,
                  "Insulin": 0, "BMI": 37.6, "DiabetesPedigreeFunction": 0.191, "Age": 30}
        self.assertEqual(predict(web.model, values), 0)

    # Predictions
    def test_07_diabetes_is_predicted(self):
        self.assertIn("The model predicts: diabetes", self.send().text)

    def test_08_no_diabetes_is_predicted(self):
        page = self.client.post("/", data=HEALTHY)
        self.assertIn("The model predicts: no diabetes", page.text)

    def test_09_result_page_warns_to_ask_a_doctor(self):
        self.assertIn("Only a doctor can tell", self.send().text)

    # Form checks
    def test_10_empty_form_is_refused(self):
        page = self.client.post("/", data={})
        self.assertEqual(page.status_code, 400)
        self.assertEqual(page.text.count("enter a number"), 8)

    def test_11_name_with_only_spaces_is_refused(self):
        self.check_refused("Enter a name", name="   ")

    def test_12_name_over_50_letters_is_refused(self):
        self.check_refused("Enter a name", name="a" * 51)

    def test_13_text_instead_of_number_is_refused(self):
        self.check_refused("Glucose (mg/dL): enter a number", Glucose="abc")

    def test_14_nan_and_infinity_are_refused(self):
        self.check_refused("BMI: enter a value from", BMI="nan")
        self.check_refused("BMI: enter a value from", BMI="inf")

    def test_15_negative_number_is_refused(self):
        self.check_refused("Pregnancies: enter a value from", Pregnancies="-1")

    def test_16_too_large_number_is_refused(self):
        self.check_refused("Glucose (mg/dL): enter a value from", Glucose="201")

    def test_17_age_under_21_is_refused(self):
        self.check_refused("Age: enter a value from", Age="20")

    def test_18_half_a_year_is_refused(self):
        self.check_refused("Age: enter a whole number", Age="30.5")

    def test_19_smallest_and_largest_values_are_accepted(self):
        smallest = {column: str(low) for column, _, low, _, _, _ in web.FIELDS}
        largest = {column: str(high) for column, _, _, high, _, _ in web.FIELDS}
        self.assertEqual(self.send(**smallest).status_code, 200)
        self.assertEqual(self.send(**largest).status_code, 200)

    def test_20_typed_values_stay_after_an_error(self):
        self.assertIn('value="33.6"', self.send(Age="5").text)

    # Database and history
    def test_21_all_values_are_saved(self):
        self.send()
        saved = database.get_predictions()[0]
        self.assertEqual(saved["name"], "Test")
        self.assertEqual(saved["result"], 1)
        for column, *_ in web.FIELDS:
            self.assertEqual(saved[column], float(PERSON[column]))

    def test_22_newest_prediction_is_first(self):
        self.send(name="First")
        self.send(name="Second")
        page = self.client.get("/history").text
        self.assertLess(page.index("Second"), page.index("First"))

    def test_23_delete_removes_only_one(self):
        self.send(name="Keep")
        self.send(name="Remove")
        self.client.post(f"/delete/{database.get_predictions()[0]['id']}")
        self.assertEqual([p["name"] for p in database.get_predictions()], ["Keep"])

    # Safety
    def test_24_html_in_the_name_is_not_run(self):
        self.send(name="<script>alert(1)</script>")
        page = self.client.get("/history").text
        self.assertNotIn("<script>", page)
        self.assertIn("&lt;script&gt;", page)

    def test_25_sql_in_the_name_is_only_text(self):
        name = "x'); DROP TABLE predictions;--"
        self.send(name=name)
        self.assertEqual(database.get_predictions()[0]["name"], name)


if __name__ == "__main__":
    unittest.main()
