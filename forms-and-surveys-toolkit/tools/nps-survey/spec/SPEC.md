# nps-survey

## Goal

Collect NPS (0-10) answers, reject bad scores, compute NPS and export. Our reference flow (`code/refflow.py`, stdlib sqlite) proves the records, allowed moves, numbers and export; the same rules carry over to the self-hosted app.

## Steps

1. One question: 'How likely are you to recommend us?' 0-10, plus an optional comment.
2. NPS = % promoters (9-10) - % detractors (0-6).
3. Export CSV for the monthly report.

## Edge cases

- Show n with NPS; under 30 answers the number swings a lot.

## Don'ts

- Don't link answers to phone numbers in the export.

## Check

`lp pack check forms-and-surveys/nps-survey` runs outcome/checks.yaml.
