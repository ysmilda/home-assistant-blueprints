# Live Activities and Live Updates

Read this before changing a blueprint that sends `live_update: true`: an iOS Live Activity or an Android Live Update. The general notification rules in [AGENTS.md](../AGENTS.md) apply too.

Items marked † come from the Companion App docs or source, or from Apple's documentation, and have not been confirmed on a device. Remove the mark once you have seen the behavior on a phone.

## One tag per run

- Each print or cycle gets its own tag, a hash prefix plus the start timestamp, so it starts a new activity instead of reviving the previous one.
- Store the tag in an `input_text` helper chosen by the user. It survives a Home Assistant restart, and a non-empty helper means a run is being tracked.
- Resuming from paused or offline reuses the stored tag. Empty the helper when the run ends.
- Use `mode: queued`. With `restart`, an early progress update can cancel the run that is still storing the new tag.
- After changing the tag format, a run in progress keeps using its stored tag until the helper is cleared.

## Ending a run

The outcome (finished, stopped, canceled, error) updates the same notification and stays until the user dismisses it. The two platforms need opposite payloads †:

| Platform | Final update | Why |
| --- | --- | --- |
| iOS | Keep `live_update: true` | Without it, a separate notification appears next to the activity |
| Android | Leave out `live_update` | With it, the notification stays pinned and can't be swiped away |

- Detect iOS with `device_attr(device, 'manufacturer') == 'Apple'`.
- Don't follow the final update with `clear_notification`: it removes the result on both platforms.
- Offline is not an outcome. Turn the notification grey and keep tracking, so the run can continue when the device returns.
- The "finished" and "idle" states can come from different sensors in either order. Wait briefly for the finish signal before reporting a run as stopped.

## Updates

- **Sound:** start, progress and pause updates set `silent: true` and `alert_once: true`. Outcomes and errors leave both out so that they alert.
- **Throttling:** send progress only when it crosses a multiple of the progress step input (default 10%), plus every phase or status change. Sending every percent means about 100 pushes per run for each phone, and pushes have a daily limit.
- **Countdown:** the phone counts down by itself between updates. Send `chronometer: true`, `when` as the remaining seconds and `when_relative: true`. Send `chronometer: false` when paused, offline or finished, or when the finish time is unknown.
- **Order on iOS †:** activities sort by `relevance_score`, then oldest first. Use 0.8 while running and 0.2 for the outcome, so a new run appears above old results.

## iOS time limits †

iOS ends a Live Activity after about 8 hours and removes it from the Lock Screen up to 4 hours later. A blueprint can't extend this, so mention it in the blueprint's description.
