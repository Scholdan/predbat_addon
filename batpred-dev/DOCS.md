# BatPred Dev Home Assistant App

This app can be used with Home Assistant to run the Scholdan BatPred dev fork without AppDaemon, or even outside Home Assistant.

## Development source

BatPred Dev **1.7.1-dev.9** downloads a pinned revision of
[`Scholdan/batpred:ha/additional-loads-joint-heat-rebased`](https://github.com/Scholdan/batpred/tree/ha/additional-loads-joint-heat-rebased)
at startup. It contains:

- Named fixed load forecasts from upstream Predbat.
- Flexible load scheduling.
- Upstream `load_exclude_energy`, which supersedes the earlier draft metered-load filtering.
- The opt-in joint heating/battery planning preview from upstream PR #6003.

These features have separate review PRs, but this add-on continues to run the
combined build. The fork's `main` branch contains A only.

After refreshing the app repository in Home Assistant, install **BatPred Dev
1.7.1-dev.9**. The startup download URL contains the pinned commit, and Predbat's
version includes `ha/additional-loads-joint-heat-rebased` and its short revision.
Restarting this app version uses the same revision. Your existing `apps.yaml` and
`secrets.yaml` are retained, and the preview stays off until explicitly enabled.
The tested source revision is
[`0d7845b4651c073212fb48844ff419afda9b68af`](https://github.com/Scholdan/batpred/commit/0d7845b4651c073212fb48844ff419afda9b68af).

This bootstrap source is separate from Predbat's in-app release selector. Use
the add-on update/restart path to refresh the combined build; selecting a
standard upstream release can replace the development code.
Keep Predbat's in-app automatic updates off while testing this pinned dev build.

## Joint heating preview trial

This trial compares heating schedules with fresh battery optimisations. It does
not send heating commands, change your Home Assistant heating automation, or
execute the suggested battery windows. Ordinary battery operation still uses
the native thermostat heating forecast. It is an aggregate thermal model, not
an independently validated model of every room or floor slab.

1. Update the app and confirm its pinned revision in the startup log/version.
2. Keep the existing calibrated `predheat:` parameters and sensor connections.
3. Ensure historical household demand excludes heat-pump consumption. Keep EV,
   metered-load and DHW exclusions non-overlapping; do not subtract a whole
   heat-pump meter and its DHW contribution twice.
4. Remove **only** `predheat.heat_energy$external` (or its custom-prefix equivalent)
   from `load_forecast`. If it was the only entry, use `load_forecast: []`. The
   joint adapter adds native heating internally, exactly once; it rejects this
   explicit duplicate. Keep other forecast and additional-load settings.
5. Add the opt-in settings under the existing `predheat:` block:

   ```yaml
   predheat:
     # Keep the existing sensors and thermal-model settings here.
     joint_planning: true
     joint_load_is_non_heating: true
     joint_max_evaluations: 16
     joint_max_seconds: 15
   ```

   `joint_load_is_non_heating` is an assertion about the prepared inputs, not an
   automatic meter disaggregation feature. The default comfort margins are
   0.5 degrees below and 1.5 degrees above the reference schedule, with native
   transition feasibility retained. These are preview constraints, not new
   physical thermostat targets. Keep terminal room/water reserves at their
   defaults initially; do not relax them just to obtain a cheaper result.

   If the current target schedule includes price-driven boosts, an optional
   `joint_comfort_temperature` can supply the normal aggregate comfort reference
   in Celsius, rather than treating those boosts as mandatory comfort. Choose
   that reference for the model being used; it is not a per-room comfort setting.
6. Leave `switch.predbat_predheat_enable` enabled. Allow Predbat's normal
   configuration reload to complete, then inspect `predheat.joint_plan` in
   Home Assistant or Predbat's Entities view.

Inspect `shadow_only`, `generated_at`, `baseline_comparable`, `baseline_metric`,
`metric`, `termination`, evaluation counts, and the `results` temperatures and
heating kWh. Proposed battery windows are before execution clipping, not commands.
Charts are downsampled; the internal calculation remains at five-minute steps.
`no_feasible_schedule_in_search` is an honest bounded-search result, not evidence
that comfort is impossible or a reason to raise targets. Check model calibration
and terminal reserves first. The time limit is checked between trials, so one
battery optimisation can take longer than the soft budget.

Climate Scheduler `off` intervals remain off in every trial, including during
smart-thermostat preheat. The preview therefore respects the existing Save plan;
it does not replace price phases, implement percentile rules, or control valves.
Compare predicted room/water behaviour with actual temperature and energy history
before considering a separate future execution integration.

### Disable the trial

Set `predheat.joint_planning: false` **and restore** the previous
`predheat.heat_energy$external` entry in `load_forecast` together. This restores
ordinary forecast accounting. Disabling only the flag after removing that source
would leave heating missing from the forecast. No live controls are migrated by
installing this app version.

![image](https://github.com/springfall2008/predbat_addon/assets/48591903/50580da1-5110-4711-b740-1c14cc103835)

For Predbat documention see: https://springfall2008.github.io/batpred/

If you want to buy me a beer then please use Paypal - [tdlj@tdlj.net](mailto:tdlj@tdlj.net)
![image](https://github.com/springfall2008/batpred/assets/48591903/b3a533ef-0862-4e0b-b272-30e254f58467)

## Installation as an app in Home Assistant

[![Open your Home Assistant instance and show the add app repository dialog with a specific repository URL pre-filled.](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FScholdan%2Fpredbat_addon)

* Go to settings, apps, install app, custom repositories
* Add 'https://github.com/Scholdan/predbat_addon' as a new repository

![image](https://github.com/springfall2008/predbat_addon/assets/48591903/7eb18076-888b-4ea5-844b-cfa93157b759)

* Click out of the repository list and refresh the page
* Scroll down and find BatPred Dev, click on it and click 'Install'
* Once installed you can click start; it downloads this app version's pinned combined/preview source and starts it running
* Predbat will error out as you have a Template configuration
* Navigate to the `batpred-dev` add-on config directory in Home Assistant file editor or via a Samba/SSH mount
* Edit/replace the `apps.yaml` with the correct completed one as per Predbat documentation
* Click restart on the app if need be (it might start automatically anyhow)

Please note the predbat.log will be in this addon_configs directory also.

Do not run this at the same time as the appdaemon-predbat or Predbat within AppDaemon (stop them first and remember to only have one on auto-start)

## Installation outside Home Assistant

Predbat can be run on a seperate machine also, you will need a MacOS with Python3, a Linux box (e.g. Debian) or Windows with the Linux subsystem (not yet tested but should work).

* Download the files from rootfs directory (https://github.com/Scholdan/predbat_addon/tree/main/batpred-dev/rootfs) into their own directory on your machine
* Make sure your python environment has the dependancies required installed (https://github.com/Scholdan/predbat_addon/blob/main/batpred-dev/requirements.txt)
* Launch run.csh (you might want to make this startup from boot if you want to keep Predbat running). This will download Predbat for the first time and then fail
* Edit apps.yaml (or copy your previous version from an old installs inside HA) as per the Predbat documentation
* Add `ha_url` / `ha_key` settings into apps.yaml
  * The `ha_url` must be your Home Assistant machine e.g. `http://homeassistant.local:8123`
  * The `ha_key` must be the persistant key you can generate in Home Assistant in your user/security section
* Kill and re-start run.csh and it should run as normal. If you get errors about missing Python packages then install them. 

## Running from within Docker

* Download the contents of 'https://github.com/Scholdan/predbat_addon/tree/main/batpred-dev' onto your machine
* You should see Dockerfile.standalone and rootfs directories
* Download *.py from the [pinned Predbat revision](https://github.com/Scholdan/batpred/tree/0d7845b4651c073212fb48844ff419afda9b68af/apps/predbat) and place the code into rootfs
* Download apps.yaml from that revision's config directory, place it into rootfs and edit it as per the Predbat documentation
* Add `ha_url` / `ha_key` settings into `apps.yaml`.
  * The `ha_url` must be your Home Assistant machine e.g. http://homeassistant.local:8123
  * The `ha_key` must be the persistant key you can generate in Home Assistant in your user/security section

* Build and run your docker as follows:

```
docker build . -t predbat -f ./Dockerfile.standalone
docker run docker.io/library/predbat
```

Look into the docker under /config/predbat.log for the logfiles

## Pre-build Docker Container

Credit to Nic for building this

These are all prebuilt images that will support both amd64 & arm processors (so Raspberry PI, most NAS & PCs). They can be installed as either a fully enclosed container or a container with mounted external volumes and will populate the /config directory on creation and start-up. To do this I have a run.standalone.sh start-up file which does the file copy on first boot - I do not use the run.csh or run.sh start-up files from the add-on although they are pretty much the same as I wanted to standardise on one start-up file that supported all architectures.

As mentioned the only issue I have is that with the template `apps.yaml`, the logs throw lots of errors until a modified config file is added to the volume.

### Running

Each image will run as a standalone Docker container using the following command:

```
Docker run -d –-name predbat -v /etc/localtime:/etc/localtime nipar44/predbat_addon:tag – See below for tag descriptions
```

The container logs will error until the apps.yaml template is completed, this can either be modified directly in the container or overwritten by copying an updated version to the container /config directory using ‘docker cp’.

### Tags

* Latest & versions – an unmodified build from Docker.standalone in the predbat_addon git
* alpine-latest & slim-latest – modified builds for systems needing a container with a smaller footprint,
* test – probably broken

### Basic Docker Compose

```
services:
    predbat:
      container_name: predbat
      image: nipar44/predbat_addon:latest
      restart: unless-stopped
      volumes:
        - /etc/localtime:/etc/localtime:ro
```

Note: Every time the container is upgraded & recreated the modified apps.yaml will need to copied to the container /config directory

### Alternative Compose (files outside container)

This compose will mount a volume in the container under the /config directory which is accessible from outside the docker container allowing all files to survive during a container rebuild

```
services:
    predbat:
      container_name: predbat
      image: nipar44/predbat_addon:latest
      restart: unless-stopped
      volumes:
        - ./config:/config:rw 
        - /etc/localtime:/etc/localtime:ro
```

## Upgrading from AppDaemon to Predbat app

Step-by-step instructions to upgrade from running Predbat within AppDaemon or the AppDaemon-predbat add-on to using this Predbat app are included in the [Predbat installation instructions](https://springfall2008.github.io/batpred/install/#upgrading-from-appdaemon-to-predbat-app)

## Copyright

```text
Copyright (c) Trefor Southwell 2024 - All rights reserved
This software maybe used at no cost for personal use only.
No warranty is given, either expressed or implied.
```
