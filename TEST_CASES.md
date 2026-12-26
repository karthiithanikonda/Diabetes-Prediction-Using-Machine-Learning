# Test cases

All 25 test cases passed on 26 December 2026 (Python 3.13). The code is in `test_app.py`.

Run them with `python -m unittest -v`. They use an empty test database, so your saved predictions are not touched.

| No. | What is tested | Expected result | Result |
| --- | --- | --- | --- |
| 1 | Open the form page | The name and all eight fields are shown | Pass |
| 2 | Open the history with no data | "No predictions yet" is shown | Pass |
| 3 | Open the about page | The test accuracy is shown | Pass |
| 4 | Open a page that does not exist | Error 404 | Pass |
| 5 | Accuracy of the model | Better than 65% (always answering "no diabetes") | Pass |
| 6 | The example from the notebook | Same answer as the notebook: no diabetes | Pass |
| 7 | A record with diabetes | "diabetes" is predicted | Pass |
| 8 | A record without diabetes | "no diabetes" is predicted | Pass |
| 9 | The result page | It says that only a doctor can tell | Pass |
| 10 | Send an empty form | Refused, with a message for all eight numbers | Pass |
| 11 | Name with only spaces | Refused | Pass |
| 12 | Name with 51 letters | Refused | Pass |
| 13 | Glucose "abc" | Refused | Pass |
| 14 | BMI "nan" and "inf" | Refused | Pass |
| 15 | Pregnancies -1 | Refused | Pass |
| 16 | Glucose 201 (the limit is 200) | Refused | Pass |
| 17 | Age 20 (the limit is 21) | Refused | Pass |
| 18 | Age 30.5 | Refused | Pass |
| 19 | The smallest and largest allowed values | Accepted | Pass |
| 20 | One wrong value in the form | The other typed values stay in the form | Pass |
| 21 | Make a prediction | All values are saved in the database | Pass |
| 22 | Make two predictions | The newest is first in the history | Pass |
| 23 | Delete one of two predictions | Only that one is deleted | Pass |
| 24 | HTML code as a name | Shown as text and not run | Pass |
| 25 | SQL code as a name | Saved as text, and the table is not harmed | Pass |
