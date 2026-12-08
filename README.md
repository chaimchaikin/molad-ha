# Molad Sensor
[![hacs_badge](https://img.shields.io/badge/HACS-Default-41BDF5.svg?style=for-the-badge)](https://github.com/hacs/integration)


Molad Sensor for [HACS](https://github.com/hacs/integration)

## Installation
### Download
Use [HACS](https://github.com/hacs/integration) or download the molad directory from inside the apps directory here to your local apps directory

### Integration Setup
- Browse to your Home Assistant instance.
- In the sidebar click on Configuration.
- From the configuration menu select: Integrations.
- In the bottom right, click on the Add Integration button.
- From the list, search and select "Molad".
- Follow the instruction on screen to complete the set up.
- After completing, the Molad sensors will be immediately available for use.

## Usage
The timezone and location are fetched from your Home Assistant configuration.
This app adds three sensors and a binary sensor exposing Molad and Kiddush Levana details for the upcoming Jewish Month:

1. `sensor.molad` with the upcoming Molad as the value and more detailed properties as attributes:

| Attribute      | Description | Example |
| ----------- | ----------- | --- |
| day | Day of the week of the next Molad occurence | Sunday |
| hours | Hour of the next Molad occurence | 3 |
| minutes | Minutes of the next Molad occurence | 36 |
| am_or_pm | AM/PM of the next Molad occurence | pm |
| chalakim | Chalakim of the next Molad occurence | 15 |
| friendly | Human readable text of the next Molad occurence | Sunday, 3:36 pm and 15 chalakim |
| timestamp | Full ISO 8601 timestamp of the next Molad occurrence | 2024-04-08T23:36:26.837333+03:00 |
| rosh_chodesh | Days of the week of next Rosh Chodesh | Monday & Tuesday |
| rosh_chodesh_days | List of days of the week of next Rosh Chodesh | Monday, Tuesday |
| rosh_chodesh_dates | List of dates of next Rosh Chodesh | 2024-12-31, 2025-01-01 |
| is_shabbos_mevorchim |  `true` if today is Shabbos Mevorchim, `false` if not | false |
| is_upcoming_shabbos_mevorchim |  `true` if the upcoming Shabbos is Shabbos Mevorchim, `false` if not | false |
| month_name | Month name of next Rosh Chodesh | Tammuz |

2. `sensor.is_shabbos_mevorchim` - `true` if today is Shabbos Mevorchim, `false` if not

3. `sensor.is_upcoming_shabbos_mevorchim` - `true` if the upcoming Shabbos is Shabbos Mevorchim, `false` if not (known limitation: this sensor works purely on secular days of the week and will count the upcoming Shabbos from Sunday and not Motzei Shabbos)

4. `binary_sensor.can_say_kiddush_levana` - `on` when the current time is between the earliest (Molad + 72 hours) and latest (Molad + 14 days, 18 hours, 22 minutes) Kiddush Levana times, `off` otherwise, with attributes for the active or next upcoming cycle:

| Attribute | Description | Example |
| ----------- | ----------- | --- |
| earliest | ISO 8601 timestamp of the earliest Kiddush Levana time (Molad + 72 hours) | 2024-04-11T23:36:26.837333+03:00 |
| latest | ISO 8601 timestamp of the latest Kiddush Levana time (Molad + 14 days, 18 hours, 22 minutes) | 2024-04-23T17:58:28.504000+03:00 |
| month_name | Hebrew month name of the active or upcoming Kiddush Levana cycle | Nissan |