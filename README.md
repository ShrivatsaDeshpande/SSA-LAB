# SSA-LAB: security checks in CI

[![Governance QA Automation](https://github.com/ShrivatsaDeshpande/SSA-LAB/actions/workflows/auth-pipe.yaml/badge.svg)](https://github.com/ShrivatsaDeshpande/SSA-LAB/actions/workflows/auth-pipe.yaml)

A Software Security lab that runs security tests against a small Flask login service using GitHub Actions.

The pipeline runs the same tests twice. The secure service has to pass them, and the deliberately faulty one has to fail them, which shows that the tests catch real problems.

| Test | What it checks |
| --- | --- |
| SQL injection | A crafted username can't bypass the login |
| Error leakage | Database errors and queries never reach the user |
| Data minimisation | A successful login never returns the password or SSN |

| File | Purpose |
| --- | --- |
| `auth-service.py` | Secure login service with parameterised queries |
| `examples/faulty_code.py` | Vulnerable on purpose: SQL injection, hardcoded secret, exposed environment variables and debug mode |
| `tests/auth-autest.py` | The security tests |
| `.github/workflows/auth-pipe.yaml` | The pipeline |

> **Warning:** `faulty_code.py` is insecure on purpose. Run it only on your own machine.

All user data in the pipeline is made up.
