import csv  # Import the CSV library to handle CSV file operations
from datetime import datetime  # Import the date and time library to get current date and time

fileName = "data.csv"  # Set the data file name
headers = ["date", "time", "action", "notes", "duration", "total_hours"]  # Set column names

# Create the CSV file and add column headers
with open(fileName, "w", newline="") as file:
    writer = csv.writer(file)  # Create a CSV writer
    writer.writerow(headers)  # Write headers 

print("file created")  # Print confirmation 

# Function to clock in
def clock_in():
    now = datetime.now()  # Get current date and time (2026-11-28 09:30:15.123456)
    date = now.strftime("%Y-%m-%d")  # Format date as year-month-day (2026-11-28)
    time = now.strftime("%H:%M:%S")  # Format time without microseconds (09:30:15)

    with open(fileName, "a", newline="") as file:  # Append mode adds rows without deleting existing ones
        writer = csv.writer(file)  # Create a CSV writer
        writer.writerow([date, time, "IN", "", "", ""])  # Write row (2026-11-28,09:30:15,IN,,,)

    print("Clocked in at", time)  # Display confirmation

# Function to clock out
def clock_out():
    now = datetime.now()  # Get current date and time (2026-11-28 17:30:15.123456)
    date = now.strftime("%Y-%m-%d")  # Format date as year-month-day (2026-11-28)
    time = now.strftime("%H:%M:%S")  # Format time without microseconds (17:30:15)

    with open(fileName, "a", newline="") as file:  # Append mode adds rows without deleting existing ones
        writer = csv.writer(file)  # Create a CSV writer
        writer.writerow([date, time, "OUT", "", "", ""])  # Write row (2026-11-28,17:30:15,OUT,,,)

    print("Clocked out at", time)  # Display confirmation

# Main program
clock_in()  # Call the function to test clock in function
clock_out()  # Call the function to test clock out function