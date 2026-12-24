# Predbat_addon CHANGELOG

## 1.7.1-dev.9

- Rebase flexible additional-load scheduling and the joint-heating preview onto current upstream Predbat.
- Use upstream `load_exclude_energy` instead of the superseded draft metered-load filter.
- Preserve site-import car recapping and car-cancellation context for native and shadow heating plans.
- Include the generic **Heat pump** label and Overview's automatic published-PV-forecast fallback.

## 1.7.1-dev.8

- Sync the App base with upstream Predbat App 1.7.1, including `aiofiles` in the standalone image.
- Pin the combined additional-load and joint-heating preview to its newly tested source revision.
- Label air-source and ground-source systems generically as **Heat pump** in the power flow and Overview.

## 1.7.0-dev.7

- Add the joint heating/battery planning preview from upstream PR #6003 on top of the combined A+B+C source branch.
- Preserve Climate Scheduler heat/off permission, temperature-unit handling, and all existing additional-load features.
- Pin the source to a tested commit and display its revision in Predbat's running version.
- Keep the preview disabled by default; enabling it publishes recommendations without executing heating or proposed battery schedules.
- Document non-heating load accounting, duplicate-forecast protection, normal comfort reference, and how to disable the trial.

## 1.7.0-dev.6

- Download the combined `Scholdan/batpred:ha/additional-loads-all` testing branch on startup, keeping A+B+C together after the PR split.
- Handle branch names containing `/` without invalid local ZIP paths or assumptions about GitHub's extracted directory name.
- Preserve existing `apps.yaml` and `secrets.yaml` when refreshing the source.
- Stop printing the Supervisor token in startup logs.

## 1.7.0-dev.4

- Refresh BatPred Dev to pull the latest Scholdan BatPred main branch on restart, including dynamic additional load forecast fixes.

## 1.2.2

- Add Jinja2 to the addon requirements by @iainfogg in #22
- Update DOCS.md, add link to Predbat upgrade instructions by @gcoan in #19

## 1.2.0

- Change to using Ingress for web i/f
- Allows installation of Predbat addon by @ASTPlatinum in #7
- Increase number of file generations of logfile retained by @gcoan in #11
