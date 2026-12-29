# SSA-LAB: security checks in CI

A Software Security lab that runs security tests against a small Flask login service using GitHub Actions.

> **Warning:** some of this code is insecure on purpose. Run it only on your own machine.

| File | Purpose |
| --- | --- |
| `auth-service.py` | Flask login service used in the exercise. It still returns sensitive fields, which the privacy test is written to catch |
| `.github/workflows/faulty_code.py` | Deliberately vulnerable version: SQL injection, hardcoded secret, exposed environment variables and debug mode |
| `tests/auth-autest.py` | Tests for SQL injection, leaked error details and data minimisation |
| `.github/workflows/auth-pipe.yaml` | Pipeline that sets up a test database, starts the service and runs the tests |

All user data in the pipeline is made up.
