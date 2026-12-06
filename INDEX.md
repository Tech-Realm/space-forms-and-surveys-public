<!-- lp:generated:start -->
# Forms & surveys (public packs): pack index

Space `forms-and-surveys-public` · category enterprise · visibility public-approved · owner waleed

## enterprise

### form-inbox 1.0.0

Take a website form submission safely (validation, honeypot, rate of fill) into a CSV or Google Sheet

Goal: Take a website form submission safely (validation, honeypot, rate of fill) into a CSV or Google Sheet.

- path: `form-inbox/`
- keys: none
- tools: python3, docker
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-csv · reliability 8/8

### nps-survey 1.0.0

Collect NPS (0-10) answers, reject bad scores, compute NPS and export

Goal: Collect NPS (0-10) answers, reject bad scores, compute NPS and export. Our reference flow (`code/refflow.py`, stdlib sqlite) proves the records, allowed moves, numbers and export; the same rules carry over to the self-hosted app.

- path: `nps-survey/`
- keys: none
- tools: python3, docker
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via stdlib-reference · reliability 8/8

### survey-results-rollup 1.0.0

Summarise survey answers: counts per option and average ratings per question, then export

Goal: Summarise survey answers: counts per option and average ratings per question, then export. Our reference flow (`code/refflow.py`, stdlib sqlite) proves the records, allowed moves, numbers and export; the same rules carry over to the self-hosted app.

- path: `survey-results-rollup/`
- keys: none
- tools: python3, docker
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via stdlib-reference · reliability 8/8
<!-- lp:generated:end -->
