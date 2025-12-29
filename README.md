# Weekly Teaching Hours Tracker (Python)

A small console-based Python application that collects a teacher’s weekly class durations and generates summary statistics like total hours, average duration, min/max.

## Features
- Validated input (non-negative class count, positive durations)
- Stores all class durations in a list for later analysis
- Calculates:
  - Total weekly hours
  - Average class duration
  - Longest and shortest class

## Tech Stack
- Python 3.x (standard library only)

## Getting Started
### Requirements
- Python 3.x installed

### Run
```bash
python main.py


steps:
1) enter de theachers name.
2) put the number of classes for the week.
3) Enter each class duration in hours.

example output:
--- Summary ---
Teacher: Axel
Classes registered: 3
Total hours: 4.5
Average: 1.5
Max: 2.0
Min: 1.0


Learning Notes

This project practices:

Control flow and loops

Defensive programming and input validation

Lists and iterative aggregation (sum/min/max)

Basic software structure with a clear main entry point