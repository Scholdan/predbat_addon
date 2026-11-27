# BatPred Dev Home Assistant App
BatPred Dev Home Assistant App

This app can be used with Home Assistant to run the Scholdan BatPred dev fork without AppDaemon.

BatPred Dev downloads the combined **A+B+C testing build** from
[`Scholdan/batpred:ha/additional-loads-all`](https://github.com/Scholdan/batpred/tree/ha/additional-loads-all)
on every add-on startup. This keeps named fixed loads, flexible scheduling and the draft metered-load filtering together while their PRs are reviewed separately.

The fork's `main` branch now contains only the fixed-load foundation. To refresh
the combined build, update/restart **BatPred Dev** rather than selecting an
upstream release in Predbat's own update dropdown. Existing `apps.yaml` and
`secrets.yaml` files are preserved.

The code here can also be used to run Predbat outside Home Assistant (but still talking to Home Assistant)

See the documentation https://github.com/Scholdan/predbat_addon/blob/main/batpred-dev/DOCS.md

![image](https://github.com/springfall2008/predbat_addon/assets/48591903/9151bcae-897c-49cf-b1b4-ee29501bd208)

If you want to buy me a beer then please use Paypal - [tdlj@tdlj.net](mailto:tdlj@tdlj.net)
![image](https://github.com/springfall2008/batpred/assets/48591903/b3a533ef-0862-4e0b-b272-30e254f58467)
