import unittest
from business_day_range import summarize

class DateRangeTests(unittest.TestCase):
    def test_one_week(self):
        r=summarize("2026-06-01","2026-06-07")
        self.assertEqual((r["calendar_days"],r["weekdays_before_holidays"],r["weekend_days"]),(7,5,2))
    def test_single_weekday_inclusive(self): self.assertEqual(summarize("2026-06-01","2026-06-01")["business_days"],1)
    def test_single_weekend(self): self.assertEqual(summarize("2026-06-06","2026-06-06")["business_days"],0)
    def test_holiday_removes_weekday(self):
        r=summarize("2026-06-01","2026-06-05",["2026-06-03"]); self.assertEqual(r["business_days"],4)
    def test_weekend_holiday_not_subtracted(self):
        r=summarize("2026-06-06","2026-06-07",["2026-06-06"]); self.assertEqual((r["provided_weekday_holidays"],r["business_days"]),(0,0))
    def test_duplicate_holidays_count_once(self): self.assertEqual(summarize("2026-06-01","2026-06-05",["2026-06-03","2026-06-03"])["business_days"],4)
    def test_end_before_start(self):
        with self.assertRaisesRegex(ValueError,"not be before"): summarize("2026-06-02","2026-06-01")
    def test_bad_date(self):
        with self.assertRaisesRegex(ValueError,"invalid ISO date"): summarize("2026/06/01","2026-06-02")
    def test_bad_holiday_date(self):
        with self.assertRaises(ValueError): summarize("2026-06-01","2026-06-02",["nope"])
    def test_year_boundary(self): self.assertEqual(summarize("2025-12-31","2026-01-01")["calendar_days"],2)

if __name__=="__main__": unittest.main()
