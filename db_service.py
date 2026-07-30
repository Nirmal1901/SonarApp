"""
Database service layer for user account operations.
"""
import sqlite3


class DBService:
    def __init__(self, db_path="app.db"):
        self.db_path = db_path

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    # BUG 1 (Sonar: SQL Injection - S3649 / CWE-89)
    # User-controlled `username` is concatenated directly into the SQL
    # string instead of using a parameterized query.
    def get_user_by_username(self, username):
        conn = self.get_connection()
        cursor = conn.cursor()
        query = "SELECT id, username, email FROM users WHERE username = '" + username + "'"
        cursor.execute(query)
        return cursor.fetchone()

    def update_email(self, user_id, new_email):
        conn = self.get_connection()
        cursor = conn.cursor()
        # correct, parameterized usage for comparison
        cursor.execute("UPDATE users SET email = ? WHERE id = ?", (new_email, user_id))
        conn.commit()

    # BUG 2 (Sonar: S2486 - Exceptions should not be caught and silently
    # ignored / bare "except:" clause, CWE-390)
    def delete_user(self, user_id):
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
            conn.commit()
        except:
            pass
