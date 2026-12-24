# Home Assistant blueprints

Public, reusable Home Assistant blueprints. People import them straight from `main`, so everything here has to work in a home you have never seen: keep names, examples and defaults generic, with no entity IDs, device names or IP addresses from a real installation.

These are the rules we want. Where a blueprint doesn't follow one yet, fix the blueprint in a separate commit rather than copying the deviation.

Before touching a blueprint that sends `live_update: true`, read [docs/live-activities.md](docs/live-activities.md).

## Workflow

1. Edit the blueprint, then run both CI checks:

   ```bash
   uvx yamllint --strict .
   uv run --python 3.14 --with homeassistant python scripts/validate_blueprints.py
   ```

   They cover YAML style, metadata, selectors and undefined `!input` names. They do **not** check triggers, actions or templates.
2. If you have access to a Home Assistant instance, render every changed template there, including with `unknown` and `unavailable` inputs.
3. Ask before installing into a live instance: saving a blueprint reloads every automation built on it. Once approved, first compare the installed copy with the committed version so you don't overwrite other edits. Afterwards, check that the automations loaded and read a trace of a real run.
4. Report what was tested and what wasn't. "The checks pass" doesn't mean a notification arrived on a phone.
5. Work on `main`. Commit and push only when asked.

A new blueprint also needs `source_url` set to its GitHub URL on `main`, and a README row with an import button. Keep the row's description to one short sentence: GitHub shrinks the button when the text is long.

## Inputs

- Input keys are a public API: existing automations store them by name. Give every new input a `default`. Renaming or removing one, or adding a required one, needs the owner's approval and a note in the commit message.
- Use typed selectors filtered by `domain`, `device_class` or `integration`. Use `text` only for real free text. A link input is plain `text` too, because `type: url` rejects paths such as `/lovelace/printer`.
- Entity and device inputs are required, or default to `[]` when optional. Tuning inputs get a working default.
- Every entity used in a trigger needs its own input. A trigger's `entity_id` can't be templated, so it can't be derived from another input.

## Newer Home Assistant constructs

Prefer purpose-specific triggers (`motion.detected`, `door.opened`) and other native constructs over templates.

When you work on a blueprint, also modernize it if you can name a concrete gain: less templating, better handling of `unavailable`, or area and label targets. A newer spelling of the same behavior is not a gain. Do it in its own commit, and only mention opportunities you see in other blueprints.

Always declare the `homeassistant.min_version` that the syntax needs. Raising it to any released version is fine if the commit message says so.

## Triggers and state

- **Attribute updates:** a `state` trigger without `to` or `from` also fires on attribute-only changes. Add `to: ~` to get state changes only.
- **Returning from `unavailable`:** a reconnecting device must not raise a false alert.
  - `state` triggers: use `not_from` / `not_to` with `unavailable` and `unknown`.
  - `numeric_state` triggers: these fire again when the sensor returns already past the threshold. Add a condition that `trigger.from_state` is numeric.
- **Missing `from_state`:** `trigger.from_state` can be `none`. Check before reading `.state`.
- **Stale sensors:** an integration can lose its device and keep showing the last state without ever going `unavailable`. When an automation never starts, check that its sensors still update before debugging the blueprint.
- **Lost off events:** a sensor can drop off the network while on. Anything that waits for "off" needs a timeout.

## Modes

| Situation | Mode |
| --- | --- |
| New events restart a timer (motion light) | `restart` |
| Runs store state that the next run reads (live activities) | `queued` |
| Each entity is handled independently (alerts) | `parallel` |
| One control loop that waits before acting (ventilation) | `single` with `max_exceeded: silent` |

`single` drops triggers that arrive while a run is waiting, so add a `time_pattern` trigger to re-evaluate afterwards.

## Notifications

- **Choosing phones:** use a multi-select `device` selector with `integration: mobile_app`. `notify.*` entities can't carry the mobile app's extra data such as tags, so we call the `notify.mobile_app_<name>` actions.
- **Building the action name:** use `device_attr(device, 'name') | slugify`. That is the original device name; `name_by_user` gives the wrong action. Accept a single string as well as a list, since older automations stored one device.
- **Several phones:** send in a `repeat` with `continue_on_error: true`, so one failing phone doesn't stop the others.
- **Tags:** at most 64 bytes, including any suffix or timestamp. iPhone pushes with a longer tag are rejected, while Android accepts them. Never put a full entity ID in a tag; use a short prefix and a hash (`md5` needs `min_version` 2025.4.0):

  ```yaml
  notification_tag: "{{ 'error_' ~ (trigger.entity_id | md5)[:8] }}"
  ```

- **Clearing:** send `message: clear_notification` with exactly the same tag.
- **Tap link:** set both `url` (iOS) and `clickAction` (Android).
- **Failures:** Home Assistant logs only "Error sending notification". Turn on debug logging for `homeassistant.components.mobile_app` to see the push service's reason before guessing at a cause, and restore the log level afterwards.
