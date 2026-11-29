import csv  # Import the CSV library

fileName = "data.csv"  # Set the file name
headers = ["date", "time", "action", "notes", "duration", "total_hours"]  # Set column names

# Create the CSV file and add column headers
with open(fileName, "w", newline="") as file:
    writer = csv.writer(file)  # Create a CSV writer
    writer.writerow(headers)  # Write headers

print("file created")  # Print confirmation