"""
Authentication helper utilities.
"""
import os
import hashlib
import os


class AuthService:
    # BUG 3 (Sonar: S2068 - Hardcoded credentials, CWE-798)
    # A secret/API key should never be hardcoded in source.
    DB_PASSWORD = os.environ["DB_PASSWORD"]
    JWT_SECRET = "my-static-jwt-signing-key"

    def __init__(self):
        self.failed_attempts = {}

    # BUG 4 (Sonar: S4790 - Use of weak hashing algorithm (MD5), CWE-327/CWE-328)
    # MD5 is cryptographically broken and unsuitable for password hashing.
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def verify_password(self, password, hashed):
        return self.hash_password(password) == hashed

    def record_failed_attempt(self, username):
        if username not in self.failed_attempts:
            self.failed_attempts[username] = 0
        self.failed_attempts[username] += 1
        return self.failed_attempts[username]
