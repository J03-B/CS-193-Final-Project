import csv  # Import the CSV library to handle CSV file operations
from datetime import datetime  # Import the date and time library to get current date and time

fileName = "data.csv"  # Set the data file name
headers = ["date", "time", "action", "notes", "duration", "total_hours"]  # Set column names

# Create the CSV file and add column headers
with open(fileName, "w", newline="") as file:
    writer = csv.writer(file)  # Create a CSV writer
    writer.writerow(headers)  # Write headers 

print("file created")  # Print confirmation 

# Function to verify clock-in and clock-out actions
def verify(action):
    with open(fileName, "r", newline="") as file:
        rows = list(csv.reader(file))  # Read all rows

    if len(rows) == 1:  # Check if only headers exist
        lastAction = "OUT"
    else:
        lastAction = rows[-1][2]  # Get the most recent action

    if action == lastAction:
        print("Error: Already clocked", action.lower())
        return False

    return True

# Function to clock in
def clock_in():
    if not verify("IN"):
        return

    now = datetime.now()  # Get current date and time (2026-11-28 09:30:15.123456)
    date = now.strftime("%Y-%m-%d")  # Format date as year-month-day (2026-11-28)
    time = now.strftime("%H:%M:%S")  # Format time without microseconds (09:30:15)

    with open(fileName, "a", newline="") as file:  # Append mode adds rows without deleting existing ones
        writer = csv.writer(file)  # Create a CSV writer
        writer.writerow([date, time, "IN", "", "", ""])  # Write row (2026-11-28,09:30:15,IN,,,)

    print("Clocked in at", time)  # Display confirmation

# Function to clock out
def clock_out():
    if not verify("OUT"):
        return
    
    now = datetime.now()  # Get current date and time (2026-11-28 17:30:15.123456)
    date = now.strftime("%Y-%m-%d")  # Format date as year-month-day (2026-11-28)
    time = now.strftime("%H:%M:%S")  # Format time without microseconds (17:30:15)

    with open(fileName, "a", newline="") as file:  # Append mode adds rows without deleting existing ones
        writer = csv.writer(file)  # Create a CSV writer
        writer.writerow([date, time, "OUT", "", "", ""])  # Write row (2026-11-28,17:30:15,OUT,,,)

    print("Clocked out at", time)  # Display confirmation

# Function to calculate hours worked
def calculate():
    start = None  # No clock-in time stored yet
    dailyHours = {}  # Store hours by date ({"2026-11-28": 8.0})

    with open(fileName, "r", newline="") as file:
        rows = list(csv.reader(file))  # List of rows (rows[0] = headers, rows[1] = first clock-in)

    for row in rows[1:-1]:  # Skip headers and loop through remaining rows
        timestamp = row[0] + " " + row[1]  # Combine date and time ("2026-11-28 09:30:15")
        timestamp = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")  # Convert string into datetime so we can subtract times

        if row[2] == "IN":
            start = timestamp  # Store clock-in time (2026-11-28 09:30:15)

        elif row[2] == "OUT" and start is not None:
            duration = timestamp - start  # Calculate time worked (8:00:00)
            hours = duration.total_seconds() / 3600  # Convert seconds to hours (28800 / 3600 = 8.0)
            date = start.strftime("%Y-%m-%d")  # Get work date ("2026-11-28")
            dailyHours[date] = dailyHours.get(date, 0) + hours  # Add hours to existing daily total (0 + 8.0)
            row[4] = round(hours, 2)  # Save session duration (8.0)
            row[5] = round(dailyHours[date], 2)  # Save daily total (8.0)
            start = None  # Reset clock-in time for the next session

    with open(fileName, "w", newline="") as file:
        writer = csv.writer(file)  # Create a CSV writer
        writer.writerows(rows)  # Save all updated rows

    return dailyHours  # Return calculated hours ({"2026-11-28": 8.0})


# Function to display summary
def summary():
    dailyHours = calculate()  # Get calculated hours ({"2026-11-28": 8.0})

    print("\nDate            Hours Worked")
    print("----------------------------")

    for date in dailyHours:  # Loop through each work date
        print(f"{date:<16}{dailyHours[date]:.2f}")  # Align date and display hours to 2 decimal places

    print("----------------------------")
    print(f"Total hours:    {sum(dailyHours.values()):.2f}")  # Display total hours

# Main program
clock_in()  # Call the function to test clock in function
clock_in()  # Call the function again to test verify function prevents double clock in
clock_out()  # Call the function to test clock out function
summary()  # Call the function to display summary