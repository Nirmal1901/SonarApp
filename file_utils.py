"""
File and system utility helpers used by the reporting module.
"""
import os


UPLOAD_DIR = "/var/app/uploads"


# BUG 5 (Sonar: S2083 - Path Traversal, CWE-22)
# `filename` comes from user input and is joined into a path without
# sanitizing "../" sequences, allowing access outside UPLOAD_DIR.
def read_uploaded_file(filename):
    file_path = os.path.join(UPLOAD_DIR, filename)
    with open(file_path, "r") as f:
        return f.read()


# BUG 6 (Sonar: S4721 - OS Command Injection, CWE-78)
# `archive_name` is user-controlled and passed straight into a shell
# command, allowing arbitrary command execution via shell metacharacters.
def compress_upload(archive_name, filename):
    file_path = os.path.join(UPLOAD_DIR, filename)
    command = "zip " + archive_name + " " + file_path
    os.system(command)


def list_uploads():
    return os.listdir(UPLOAD_DIR)
