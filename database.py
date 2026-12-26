"""Saves the predictions in a small SQLite database."""
import os
import sqlite3
from contextlib import closing
from datetime import datetime

DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "diabetes.db")


def connect():
    connection = sqlite3.connect(DB_FILE)
    connection.row_factory = sqlite3.Row  # lets us read columns by name
    return connection


def create_table():
    with closing(connect()) as db, db:
        db.execute(
            """CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                Pregnancies INTEGER, Glucose REAL, BloodPressure REAL,
                SkinThickness REAL, Insulin REAL, BMI REAL,
                DiabetesPedigreeFunction REAL, Age INTEGER,
                result INTEGER NOT NULL,
                created_at TEXT NOT NULL
            )"""
        )


def save_prediction(name, values, result):
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M")
    with closing(connect()) as db, db:
        db.execute(
            """INSERT INTO predictions
               (name, Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin,
                BMI, DiabetesPedigreeFunction, Age, result, created_at)
               VALUES (:name, :Pregnancies, :Glucose, :BloodPressure, :SkinThickness,
                :Insulin, :BMI, :DiabetesPedigreeFunction, :Age, :result, :created_at)""",
            {**values, "name": name, "result": result, "created_at": created_at},
        )


def get_predictions():
    with closing(connect()) as db:
        return db.execute("SELECT * FROM predictions ORDER BY id DESC").fetchall()


def delete_prediction(prediction_id):
    with closing(connect()) as db, db:
        db.execute("DELETE FROM predictions WHERE id = ?", (prediction_id,))
