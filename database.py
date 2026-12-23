
import sqlite3

# Connect to SQLite database
def create_connection():
    connection = sqlite3.connect("database/predictions.db")
    return connection


# Create prediction history table
def create_table():
    connection = create_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS prediction_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            study_hours REAL,
            attendance REAL,
            previous_score REAL,
            sleep_hours REAL,
            predicted_score REAL,
            performance TEXT,
            prediction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


# Save prediction details
def save_prediction(hours, attendance, previous, sleep, score, performance):

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO prediction_history
        (study_hours, attendance, previous_score,
         sleep_hours, predicted_score, performance)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (hours, attendance, previous, sleep, score, performance))

    connection.commit()
    connection.close()


# Retrieve prediction history
def get_predictions():

    connection = create_connection()

    data = connection.execute("""
        SELECT * FROM prediction_history
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return data
