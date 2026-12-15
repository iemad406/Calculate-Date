# Job Applications Tracker

A small Python tool that answers a simple question while job hunting: **how fast are applications coming in for a job posting?**

Given how many weeks, months, or years ago a job was posted, the script:

- calculates the posting date
- finds the weekday the job was posted on
- counts the days since it was posted
- estimates the average number of applications per day

## Features

- Date calculation with `relativedelta` (handles month and year boundaries correctly)
- Weekday lookup for any past date
- Average applications per day, rounded up with `math.ceil`
- Simple console report

## Requirements

- Python 3.8+
- [python-dateutil](https://pypi.org/project/python-dateutil/)

## Installation

```bash
git clone https://github.com/USERNAME/job-applications-tracker.git
cd job-applications-tracker
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

The default example posts a job two months ago with 100 applications. To change it, edit the `__main__` block in `main.py`.

### Example output

```
Number of days are:61
The day that the job post posted Tuesday & at the date 2026-10-15
The current time to entred the info:10:30:00 AM
The current date to entred the info:2026-12-15
Number of applications per day applied are:2
```

## How it works

| Function | Purpose |
|---|---|
| `calculate_the_date` | Subtracts a number of days, weeks, months, or years from a date |
| `get_the_day_name_based_on_date` | Returns the weekday name for a date string (`YYYY-MM-DD`) |
| `number_of_days` | Counts the days between two dates |
| `average_applied_of_specific_job_per_day` | Calculates applications per day, rounded up |

## Project structure

```
job-applications-tracker/
├── main.py
├── requirements.txt
└── README.md
```

## License

MIT
