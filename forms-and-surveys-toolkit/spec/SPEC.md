# forms-and-surveys-toolkit

**Saves:** Looking for and vetting 3 separate small packs: one install, one set of checks.
**Insight:** Each tool is small on its own; together, with fixtures and checks, they cover the routine forms & surveys jobs an agent otherwise rewrites each time.

This pack merges 3 earlier single-purpose packs. Nothing was rewritten: each tool keeps its own folder, spec, code, fixture and check.

## Goal

Pick the tool for the job, read its own spec, run it from its folder.

## Tools

| Tool | What it does | Spec |
|---|---|---|
| `form-inbox` | Take a website form submission safely (validation, honeypot, rate of fill) into a CSV or Google Sheet | `tools/form-inbox/spec/SPEC.md` |
| `nps-survey` | Collect NPS (0-10) answers, reject bad scores, compute NPS and export | `tools/nps-survey/spec/SPEC.md` |
| `survey-results-rollup` | Summarise survey answers: counts per option and average ratings per question, then export | `tools/survey-results-rollup/spec/SPEC.md` |

## Routes (free first)

1. `local` (free): `cd tools/<tool>` and run the command in that tool's spec.

## Steps

1. Find the tool in the table.
2. `cd tools/<tool>` and follow `spec/SPEC.md` there (commands are written relative to that folder).
3. `lp pack check` on this pack runs every tool's check.

## Edge cases

- Each tool states its own limits in its spec.
- The old pack ids are archived, not deleted: `archive-2026-12/<tool>` holds the original pack.

## Don'ts

- Don't treat a tool's output as professional advice (legal, medical, engineering sign-off); they are calculators and checkers.

## Evidence

Every tool's original check runs unchanged from its folder; see `outcome/checks.yaml`.
