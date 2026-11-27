# Predbat_addon CHANGELOG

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
