# Planta watering reminder

Installed automation: `automation.planta_recordar_riego` (ID
`planta_watering_alert`). The source is `planta-watering-alert.json`.

Planta is an AOYAN AY-303Z soil sensor. Home Assistant exposes its soil reading
as `sensor.living_room_planta_humidity` despite the generic humidity name.

The reminder uses an initial threshold below 25%, which is a starting point
for this pot, not a calibrated species-specific measurement. Compare the
reading with the soil before adjusting it. RHS guidance is to water dracaenas
only when the top 5 cm feels dry:
https://www.rhs.org.uk/plants/dracaena/how-to-grow-dracaena
Device reference: https://www.zigbee2mqtt.io/devices/AY-303Z.html

- Trigger after 30 minutes below 25%, with a daily 09:00 check if still below
  25%. The daily check also catches missed crossings after restarts.
- Send only between 09:00 and 21:00 in Home Assistant's configured timezone,
  at most once per calendar day. Unknown/unavailable readings do not qualify.
- Notify `mobile_app_sm_s931b` and `mobile_app_s25_ultra`, matching the existing
  washing-machine alert destinations. Each phone is attempted independently.
- The Spanish message asks the user to check the top 5 cm before watering,
  and let excess water drain. A stable notification tag replaces prior reminders.
- Home Assistant restarts/reloads reset the 30-minute trigger timer; the next
  daily check still evaluates the current moisture reading.

To restore, submit the JSON to Home Assistant's authenticated
`/api/config/automation/config/planta_watering_alert` endpoint, or use its
contents in the automation editor. The endpoint saves the automation and
reloads it asynchronously. Verify its entity is on after saving.
Credentials are not stored in this repository.

Verified after installation: saved configuration matches this source, automation
is enabled, and the daily-limit template renders successfully. Sensor read 50%
at installation; no watering notification was forced or sent as a test.
