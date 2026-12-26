"""Simple tests. Run with: python -m unittest"""
import os
import tempfile
import unittest

import app as web
import database

PERSON = {"name": "Test", "Pregnancies": "6", "Glucose": "148", "BloodPressure": "72",
          "SkinThickness": "35", "Insulin": "0", "BMI": "33.6",
          "DiabetesPedigreeFunction": "0.627", "Age": "50"}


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

    def test_pages_open(self):
        for page in ("/", "/history", "/about"):
            self.assertEqual(self.client.get(page).status_code, 200)

    def test_diabetes_is_predicted_and_saved(self):
        page = self.client.post("/", data=PERSON)
        self.assertIn(b"The model predicts: diabetes", page.data)
        self.assertEqual(database.get_predictions()[0]["name"], "Test")

    def test_no_diabetes(self):
        page = self.client.post("/", data={**PERSON, "Glucose": "85", "BMI": "26.6", "Age": "31"})
        self.assertIn(b"The model predicts: no diabetes", page.data)

    def test_wrong_values_are_not_saved(self):
        for wrong in ({"Glucose": "abc"}, {"Glucose": "nan"}, {"Age": "5"}, {"Age": "30.5"}, {"name": " "}):
            page = self.client.post("/", data={**PERSON, **wrong})
            self.assertEqual(page.status_code, 400)
        self.assertEqual(len(database.get_predictions()), 0)

    def test_delete(self):
        self.client.post("/", data=PERSON)
        self.client.post(f"/delete/{database.get_predictions()[0]['id']}")
        self.assertEqual(len(database.get_predictions()), 0)


if __name__ == "__main__":
    unittest.main()
