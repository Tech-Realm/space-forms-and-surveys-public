# Evidence: nps-survey

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check nps-survey`.

## Checks

```yaml
checks:
  - {"name": "reference-flow", "run": "python3 code/refflow.py scenario code/schema.json outcome/fixtures/scenario.json --out outcome/out", "expect_stdout": "FLOW OK"}
  - {"name": "export-readable", "run": "python3 -c \"import glob,os;fs=glob.glob('outcome/out/*.csv')+glob.glob('outcome/out/*.json');assert fs and all(os.path.getsize(f)>20 for f in fs);print('EXPORTS',len(fs))\"", "expect_regex": "EXPORTS [1-9]"}
rubric:
  - "The outcome works for a real user: Collect NPS (0-10) answers, reject bad scores, compute NPS and export"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:29:54 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T10:12:39 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T17:57:38 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T17:57:39 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T17:57:39 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:09:13 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.25 |
| 2026-12-04T18:09:13 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.62 |
| 2026-12-04T18:09:14 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.14 |

## Inputs (fixtures)

- `outcome/fixtures/scenario.json`

