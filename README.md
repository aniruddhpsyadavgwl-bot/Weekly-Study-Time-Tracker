# Weekly Study Time Tracker

## Project Overview
Weekly Study Time Tracker is a menu-driven Python application that helps a student record and analyse study time over one week.

## Features
1. Add a study session (day, subject, minutes).
2. View all saved sessions.
3. Show weekly, subject-wise and day-wise summaries.
4. Generate charts using Matplotlib.
5. Exit the application.

## Requirements
- Python 3.8 or later
- Matplotlib

## How to Run
1. Open the project folder in VS Code or a terminal.
2. Install the required library:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the program:

   ```bash
   python main.py
   ```

The project includes 11 sample sessions in `study_sessions.csv`. New sessions are saved in that CSV file and remain available the next time the program runs.

## Menu
- 1: Add a Study Session
- 2: View Saved Sessions
- 3: Show Weekly Summary
- 4: Display Charts
- 5: Exit

## Generated Charts
When option 4 is selected, the program saves:
- `subject_study_chart.png`
- `daily_study_chart.png`

## Input Rules
- Day must be a number from 1 to 7 (1 = Monday).
- Subject name cannot be empty.
- Minutes studied must be a positive whole number.
