# form-inbox

## Goal

Take a website form submission safely (validation, honeypot, rate of fill) into a CSV or Google Sheet.

## Steps

1. Describe the form in `code/form.json` (fields, required, email, options, max length, honeypot, minimum fill seconds).
2. Serve: `python3 code/form_inbox.py serve code/form.json out/inbox.csv`; the HTML form posts to /submit with a hidden `_started` timestamp and an empty `website` field.
3. Spam gets a normal-looking redirect and is not stored; invalid input gets 400.
4. Run `python3 code/form_inbox.py selftest code/form.json`.

## Edge cases

- Behind a proxy, rate limits per IP need the CF-Connecting-IP header.
- Google Sheets forwarding adds 1-2 s per submission.

## Don'ts

- Don't log message bodies to stdout.
- Don't expose the port directly to the internet.

## Check

`lp pack check forms-and-surveys/form-inbox` runs outcome/checks.yaml.
