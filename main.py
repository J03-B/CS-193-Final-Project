import csv  # Import the CSV library to handle CSV files
from datetime import datetime  # Import datetime to record dates and times
from pathlib import Path  # Import Path to check if the CSV file exists

fileName = "data.csv"  # Set the name of the data file
headers = ["date", "time", "action", "duration", "total_hours"]  # Set column names


# Function to create the CSV file if it does not already exist
def initialize_file():
    # Prevent previous work sessions from being deleted when restarting
    if not Path(fileName).exists() or Path(fileName).stat().st_size == 0:
        with open(fileName, "w", newline="") as file:  # Open a new CSV file
            writer = csv.writer(file)  # Create a CSV writer
            writer.writerow(headers)  # Write the column headers


# Function to verify that a clock-in or clock-out action is valid
def verify(action):
    with open(fileName, "r", newline="") as file:  # Open the CSV file in read mode
        rows = list(csv.reader(file))  # Read all rows into a list

    if len(rows) == 1:  # Check if the file only contains headers
        lastAction = "OUT"  # Assume the user is clocked out initially
    else:  # Run if previous entries exist
        lastAction = rows[-1][2]  # Get the most recent action

    if action == lastAction:  # Prevent two identical actions in a row
        print("Error: Already clocked", action.lower())  # Display error message
        return False  # Indicate that the action is invalid

    return True  # Indicate that the action is valid


# Function to record an action in the CSV file used in clock_in() and clock_out()
def record_action(action):
    now = datetime.now()  # Get the current date and time
    date = now.strftime("%Y-%m-%d")  # Format the date (2026-11-28)
    time = now.strftime("%H:%M:%S")  # Format the time (09:30:15)

    with open(fileName, "a", newline="") as file:  # Append without deleting existing records
        writer = csv.writer(file)  # Create a CSV writer
        writer.writerow([date, time, action, "", ""])  # Record the action with empty calculation fields

    return time  # Return the time for the confirmation message


# Function to clock in and begin a new work session
def clock_in():
    if not verify("IN"):  # Check if the user is already clocked in
        return  # Stop the function if the action is invalid

    time = record_action("IN")  # Record the beginning of the work session
    print("Clocked in at", time)  # Display clock-in confirmation


# Function to clock out, end the work session, and calculate hours
def clock_out():
    if not verify("OUT"):  # Check if the user is already clocked out
        return  # Stop the function if the action is invalid

    time = record_action("OUT")  # Record the end of the work session
    calculate()  # Immediately calculate and save the completed work hours
    print("Clocked out at", time)  # Display clock-out confirmation


# Function to calculate session durations and total hours worked each day
def calculate():
    start = None  # No clock-in time has been found yet
    dailyHours = {}  # Store total hours for each date ({"2026-11-28": 8.0})

    with open(fileName, "r", newline="") as file:  # Open the CSV file in read mode
        rows = list(csv.reader(file))  # Read all rows into a list

    for row in rows[1:]:  # Skip the headers but include every recorded action
        timestamp = row[0] + " " + row[1]  # Combine the recorded date and time
        timestamp = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")  # Convert the string into a datetime object

        if row[2] == "IN":  # Check if the action is a clock-in
            start = timestamp  # Store the start time for the current session

        elif row[2] == "OUT" and start is not None:  # Check for a matching clock-out
            duration = timestamp - start  # Subtract the start time from the end time
            hours = duration.total_seconds() / 3600  # Convert seconds into decimal hours
            date = start.strftime("%Y-%m-%d")  # Assign overnight sessions to their starting date
            dailyHours[date] = dailyHours.get(date, 0) + hours  # Add session hours to the daily total
            row[3] = round(hours, 2)  # Save the session duration to two decimal places
            row[4] = round(dailyHours[date], 2)  # Save the running daily total
            start = None  # Reset the start time to prevent counting the same session twice

    with open(fileName, "w", newline="") as file:  # Open the file to save updated calculations
        writer = csv.writer(file)  # Create a CSV writer
        writer.writerows(rows)  # Rewrite all existing records with updated hours

    return dailyHours  # Return the dictionary containing daily work hours


# Function to display daily hours and total hours worked
def summary():
    dailyHours = calculate()  # Calculate the most recent work hours

    print("\nDate            Hours Worked")  # Display the summary column headings
    print("----------------------------")  # Separate the headings from the records

    for date in dailyHours:  # Loop through every recorded work date
        print(f"{date:<16}{dailyHours[date]:.2f}")  # Align the date and display hours to two decimal places

    print("----------------------------")  # Separate daily records from the total
    print(f"Total hours:    {sum(dailyHours.values()):.2f}")  # Add and display all recorded work hours


# Main program loop to handle user interaction
try:
    initialize_file()  # Ensure the CSV file exists

    while True:  # Keep the program running until the user exits
        print("\n--- Time Tracker ---")  # Display the program title
        print("1. Clock in")  # Display clock-in option
        print("2. Clock out")  # Display clock-out option
        print("3. View summary")  # Display summary option
        print("4. Exit")  # Display exit option

        choice = input("Choose an option: ").strip()  # Get user input

        if choice == "1":  # User selects clock in
            clock_in()  # Record clock-in

        elif choice == "2":  # User selects clock out
            clock_out()  # Record clock-out and calculate hours

        elif choice == "3":  # User selects summary
            summary()  # Display hours worked

        elif choice == "4":  # User selects exit
            print("Goodbye!")  # Display exit message
            break  # End the program loop

        else:  # Handle invalid input
            print("Invalid option. Enter a number from 1 to 4.")

except Exception as e:  # Catch unexpected errors
    print("Error:", e)  # Display the error
    print("Please try again.")  # Ask the user to restart