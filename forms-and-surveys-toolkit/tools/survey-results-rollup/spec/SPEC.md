# survey-results-rollup

## Goal

Summarise survey answers: counts per option and average ratings per question, then export. Our reference flow (`code/refflow.py`, stdlib sqlite) proves the records, allowed moves, numbers and export; the same rules carry over to the self-hosted app.

## Steps

1. Load answers as one row per response x question (Formbricks CSV export reshaped).
2. Counts per option for choice questions; averages for rating questions.
3. Export for the report.

## Edge cases

- Multi-select answers: one row per selected option.

## Don'ts

- Don't report a percentage without the n.

## Check

`lp pack check forms-and-surveys/survey-results-rollup` runs outcome/checks.yaml.
