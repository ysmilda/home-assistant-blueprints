# Home Assistant Blueprints

Reusable Home Assistant automation blueprints.

## Blueprints

| Blueprint | Description | Import |
| --- | --- | --- |
| [Brink Flair demand ventilation](blueprints/automation/brink-flair-ventilation.yaml) | Sets a Brink Flair unit to low, normal or high from CO₂ and humidity. | [![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fysmilda%2Fhome-assistant-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fbrink-flair-ventilation.yaml) |
| [Device error notification](blueprints/automation/device-error-notification.yaml) | Notifies when a device reports an error or a problem sensor turns on. | [![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fysmilda%2Fhome-assistant-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fdevice-error-notification.yaml) |
| [Door left open](blueprints/automation/door-left-open.yaml) | Notifies when a door stays open too long or is open when everyone leaves. | [![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fysmilda%2Fhome-assistant-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fdoor-left-open.yaml) |
| [LocalThings laundry live activity](blueprints/automation/localthings-laundry-live-update.yaml) | Shows a Samsung washer or dryer cycle as a Live Activity. | [![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fysmilda%2Fhome-assistant-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flocalthings-laundry-live-update.yaml) |
| [Maintenance and supplies reminder](blueprints/automation/maintenance-reminder.yaml) | Reminds when supplies run low or a filter, brush or other part is due. | [![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fysmilda%2Fhome-assistant-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fmaintenance-reminder.yaml) |
| [Motion light](blueprints/automation/motion-light.yaml) | Turns lights on with motion and off once every sensor is clear, with a maximum on-time. | [![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fysmilda%2Fhome-assistant-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fmotion-light.yaml) |
| [PrusaLink print live activity](blueprints/automation/prusalink-live-update.yaml) | Shows a PrusaLink print as a Live Activity. | [![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fysmilda%2Fhome-assistant-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fprusalink-live-update.yaml) |

## Installing

In Home Assistant, go to **Settings → Automations & Scenes → Blueprints →
Import Blueprint** and paste the GitHub URL of the blueprint file, or copy the
file into `config/blueprints/automation/<namespace>/` and reload automations.
