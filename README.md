# Weekly Study Time Tracker

A menu-driven Python console app to track study time over one week.

## Features
- Add a study session (day 1-7, subject, minutes)
- View saved sessions (loaded from `study_log.csv`)
- Summary: total, average, longest session (NumPy) and totals by subject / day (Pandas)
- Charts (Matplotlib): bar chart by subject, line chart by day
- Error handling with `try/except` and clear messages

## Setup
```bash
pip install -r requirements.txt
```

## Run
```bash
python study_tracker.py
```
Menu: `1` Add, `2` View, `3` Summary, `4` Charts, `5` Exit.
Charts are shown in a window and saved as `chart_by_subject.png` and `chart_by_day.png`.

## Data format (`study_log.csv`)
`day,subject,minutes` - e.g. `1,Python,45` = 45 min of Python on Monday.
The included sample has 10 sessions, 3 subjects, 6 different days.

## Test results
See `test_results.txt`:
1. Valid entry -> saved to CSV
2. Invalid minutes (`abc`, `-10`) -> clear error, nothing saved
3. Missing CSV -> friendly "file not found" message, no crash

## Observations (based on the charts)
1. Python has the most study time (240 min), clearly ahead of Maths (155) and Physics (150), so study time is not spread evenly across subjects.
2. Study time peaks on Friday (145 min) and dips on Thursday (35 min), with no study on Sunday, so the weekly pattern is uneven.
