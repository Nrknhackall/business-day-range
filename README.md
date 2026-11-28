# Business Day Range

Count weekdays and weekend days in an inclusive ISO date range. Optionally provide a local JSON list of holiday dates to exclude weekdays. The program does not download or assume any country's holiday calendar.

`holidays.json`:

```json
["2026-06-03", "2026-06-10"]
```

```powershell
py -3.12 .\business_day_range.py 2026-06-01 2026-06-30 --holidays .\holidays.json
py -3.12 -m unittest discover -s tests -v
```

Dates are `YYYY-MM-DD`; both range endpoints are included. Holiday dates on weekends do not reduce the business-day count.
