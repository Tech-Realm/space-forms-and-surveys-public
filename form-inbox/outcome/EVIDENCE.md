# Evidence: form-inbox

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check form-inbox`.

## Checks

```yaml
checks:
  - {"name": "inbox", "run": "python3 code/form_inbox.py selftest code/form.json", "expect_stdout": "FORM OK", "timeout": 60}
rubric:
  - "The outcome works for a real user: Take a website form submission safely (validation, honeypot, rate of fill) into a CSV or Google Sheet"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:29:54 | local-csv | default | darwin-a8f040c2 | PASS | 0.72 |
| 2026-12-04T10:12:34 | local-csv | default | darwin-a8f040c2 | PASS | 0.76 |
| 2026-12-04T17:57:37 | local-csv | default | darwin-a8f040c2 | PASS | 0.25 |
| 2026-12-04T17:57:38 | local-csv | default | darwin-a8f040c2 | PASS | 0.7 |
| 2026-12-04T17:57:38 | local-csv | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T18:09:13 | local-csv | default | darwin-a8f040c2 | PASS | 0.86 |
| 2026-12-04T18:09:14 | local-csv | default | darwin-a8f040c2 | PASS | 0.9 |
| 2026-12-04T18:09:15 | local-csv | default | darwin-a8f040c2 | PASS | 0.74 |

