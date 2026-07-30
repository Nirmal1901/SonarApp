# SonarQube Test Project

6 Python files with intentionally injected bugs/vulnerabilities for testing
SonarQube (or similar SAST) detection rules. 12 issues total (a bit more than
6-7 so you have headroom if some rules don't fire in your ruleset).

| # | File | Issue | Sonar rule (approx) |
|---|------|-------|----------------------|
| 1 | db_service.py | SQL Injection (string concat) | S3649 |
| 2 | db_service.py | Bare `except: pass` swallows errors | S2486 |
| 3 | auth_service.py | Hardcoded credentials/secret | S2068 |
| 4 | auth_service.py | Weak hash algorithm (MD5) for passwords | S4790 |
| 5 | file_utils.py | Path traversal | S2083 |
| 6 | file_utils.py | OS command injection via `os.system` | S4721 |
| 7 | api_client.py | TLS certificate verification disabled | S4830 |
| 8 | api_client.py | Insecure deserialization (`pickle.loads`) | S5042 |
| 9 | utils.py | Mutable default argument | S5644 |
| 10 | utils.py | `eval()` on dynamic input | S1523 |
| 11 | report_generator.py | XXE via `ElementTree.fromstring` | S2755 |
| 12 | report_generator.py | Unused local variable | S1481 |

Run a scan with, e.g.:
```
sonar-scanner -Dsonar.projectKey=sonar-test -Dsonar.sources=. -Dsonar.host.url=<your-server>
```
