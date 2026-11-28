"""Count weekdays, weekends, and supplied holidays in an inclusive date range."""
from __future__ import annotations
import argparse
from datetime import date, timedelta
import json
from pathlib import Path

def parse_date(value: str) -> date:
    try: return date.fromisoformat(value)
    except (TypeError,ValueError) as exc: raise ValueError(f"invalid ISO date: {value}") from exc

def summarize(start: str, end: str, holidays: list[str] | None = None) -> dict:
    first,last=parse_date(start),parse_date(end)
    if last<first: raise ValueError("end date must not be before start date")
    holiday_dates={parse_date(item) for item in (holidays or [])}
    weekdays=weekend=holiday_weekdays=0; current=first
    while current<=last:
        if current.weekday()<5:
            weekdays+=1
            if current in holiday_dates: holiday_weekdays+=1
        else: weekend+=1
        current+=timedelta(days=1)
    return {"start":first.isoformat(),"end":last.isoformat(),"calendar_days":(last-first).days+1,"weekdays_before_holidays":weekdays,"weekend_days":weekend,"provided_weekday_holidays":holiday_weekdays,"business_days":weekdays-holiday_weekdays}

def main():
    parser=argparse.ArgumentParser(description="Count weekdays over an inclusive date range.")
    parser.add_argument("start",help="inclusive YYYY-MM-DD"); parser.add_argument("end",help="inclusive YYYY-MM-DD")
    parser.add_argument("--holidays",type=Path,help="optional JSON list of YYYY-MM-DD strings")
    args=parser.parse_args()
    try: holidays=json.loads(args.holidays.read_text(encoding="utf-8")) if args.holidays else []; result=summarize(args.start,args.end,holidays)
    except (OSError,UnicodeError,json.JSONDecodeError,ValueError) as exc:
        print(json.dumps({"ok":False,"error":str(exc)},ensure_ascii=False)); return 2
    print(json.dumps({"ok":True,**result},indent=2)); return 0

if __name__=="__main__": raise SystemExit(main())
