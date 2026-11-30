# Python Work Hours Tracker
A Python program that records work hours and automatically calculates the total hours worked.

## The Problem
This project is a Python-based time-tracking program designed to make recording work hours easier and more accurate. As a remote employee, I currently have to manually reconstruct my workday to log my hours. This program will simplify that process by allowing me to clock in and out while automatically recording my work sessions.

## MVP Scope
The first version of the program includes:
- **Clock In:** Record the current date and time when starting work.
- **Clock Out:** Record the current date and time when finishing work.
- **CSV Storage:** Save work sessions to a local CSV file.
- **Time Calculation:** Calculate the total duration of each work session and add it to a summary.
- **Verification:** Prevent users from clocking in or out multiple times incorrectly.

## How It Works
The program displays a menu that allows the user to clock in, clock out, view a summary, or exit. Each action is recorded in data.csv when the user successfully clocks in or out. The program calculates the duration of each completed work session and the total hours worked each day.

[View System Diagram (PDF)](System%20Diagram.pdf)

## Future Plans
After completing the MVP, I plan to add:
- **Stream Deck Integration:** Use a single button on my Elgato Stream Deck to clock in and out.
- **Google Calendar Integration:** Automatically track meetings as part of my work hours.
- **HR Platform Integration:** Eventually connect the program to my employer's HR platform to simplify submitting work hours, subject to authorization and security requirements.
- **Google Sheets Integration:** Synchronize recorded hours with a cloud spreadsheet for easier viewing and reporting.

## Tech Stack
- **Language:** Python
- **Libraries:** datetime, csv, pathlib
- **Data Storage:** Local CSV file
- **Development Environment:** Visual Studio Code
- **Version Control:** Git and GitHub
- **External APIs:** None required for the MVP

## Setup
1. Install Python 3 and Git if they are not already installed.
2. Clone the repository:
   ```bash
   git clone https://github.com/J03-B/CS-193-Final-Project.git
   ```
3. Open the project folder:
   ```bash
   cd CS-193-Final-Project
   ```
4. Run the program:
   ```bash
   python main.py
   ```
   Use `python3 main.py` if the `python` command does not work.

No additional Python libraries need to be installed. The program will create data.csv if it does not already exist.

### Example
Below is an example of clocking in at 9 AM and clocking out at 5 PM. The menu is displayed again after each action.

```text
--- Time Tracker ---
1. Clock in
2. Clock out
3. View summary
4. Exit
Choose an option: 1
Clocked in at 09:00:00

Choose an option: 2
Clocked out at 17:00:00

Choose an option: 3

Date            Hours Worked
----------------------------
2026-11-29      8.00
----------------------------
Total hours:    8.00
```

## Roadmap
- [x] Create the GitHub repository with the main Python file and CSV data file.
- [x] Create a clock-in function that records the current date and time.
- [x] Create a clock-out function that records the ending date and time.
- [x] Create a function that calculates total hours worked and updates a summary.
- [x] Create a verification function to prevent duplicate clock-ins or clock-outs.
- [x] Test the program, fix bugs, and finalize documentation.

## Demo

[Watch the Video Walkthrough (Google Drive)](https://drive.google.com/drive/folders/1lq3U1-tnHuKfnQi44BsAzV3bMpc5Xvb-)

The Google Drive folder is accessible to anyone with the link.
