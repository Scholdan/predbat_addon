# BatPred Dev Home Assistant App
BatPred Dev Home Assistant App

This app can be used with Home Assistant to run the Scholdan BatPred dev fork without AppDaemon.

BatPred Dev **1.7.1-dev.9** downloads a pinned, tested revision of
[`Scholdan/batpred:ha/additional-loads-joint-heat-rebased`](https://github.com/Scholdan/batpred/tree/ha/additional-loads-joint-heat-rebased).
It layers flexible additional-load scheduling and the opt-in joint
heating/battery planning preview onto current upstream Predbat. Metered appliance
exclusions use upstream's broader `load_exclude_energy` implementation.
The preview retains Climate Scheduler heat/off support.
The preview is disabled by default and does not execute its recommendations.
This build also labels air-source and ground-source systems generically as
**Heat pump** in the power flow and Overview.

The fork's `main` branch contains only the fixed-load foundation. Update
**BatPred Dev** to install a new tested revision; restarting the same dev app
version reloads the same pinned code. Do not select an upstream release in
Predbat's own update dropdown to install this preview. Existing `apps.yaml` and
`secrets.yaml` files are preserved. See [the trial instructions](batpred-dev/DOCS.md#joint-heating-preview-trial).

The code here can also be used to run Predbat outside Home Assistant (but still talking to Home Assistant)

See the documentation https://github.com/Scholdan/predbat_addon/blob/main/batpred-dev/DOCS.md

![image](https://github.com/springfall2008/predbat_addon/assets/48591903/9151bcae-897c-49cf-b1b4-ee29501bd208)

If you want to buy me a beer then please use Paypal - [tdlj@tdlj.net](mailto:tdlj@tdlj.net)
![image](https://github.com/springfall2008/batpred/assets/48591903/b3a533ef-0862-4e0b-b272-30e254f58467)
