# Evidence: survey-results-rollup

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check survey-results-rollup`.

## Checks

```yaml
checks:
  - {"name": "reference-flow", "run": "python3 code/refflow.py scenario code/schema.json outcome/fixtures/scenario.json --out outcome/out", "expect_stdout": "FLOW OK"}
  - {"name": "export-readable", "run": "python3 -c \"import glob,os;fs=glob.glob('outcome/out/*.csv')+glob.glob('outcome/out/*.json');assert fs and all(os.path.getsize(f)>20 for f in fs);print('EXPORTS',len(fs))\"", "expect_regex": "EXPORTS [1-9]"}
rubric:
  - "The outcome works for a real user: Summarise survey answers: counts per option and average ratings per question, then export"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:29:55 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T10:12:40 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T17:57:39 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T17:57:39 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T17:57:39 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:09:14 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T18:09:14 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T18:09:14 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.23 |

## Inputs (fixtures)

- `outcome/fixtures/scenario.json`

