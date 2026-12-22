# What I checked, and what the agent got wrong

## What the agent got wrong
The AI agent left integer floor division (`//`) in wear calculations, which wiped out early warnings for cars below 100% of their service interval, and it did not leave a reliable missing-reading guard or full test coverage across the fleet report.

## What I checked before I accepted its work
I inspected `km_wachter.py` and kept `SERVICE_INTERVAL_KM = 15000` and `WARN_AT_PERCENT = 80` intact while switching `wear_percent` to true division (`/`). I also checked `fleet_report.py` for safe `last_service_km` lookups and non-floored average wear, fixed the `km_to_miles` factor in `fleet_utils.py`, added tests in `test_fleet_report.py`, and reviewed `verify.py`.

## What the data actually said
In `fleet_history.csv`, breakdown risk tracks `km_since_service`, `avg_daily_km`, and `load_factor` rather than total `odometer_km` or `age_years`, which looked nearly identical between cars that broke down and cars that kept going.
