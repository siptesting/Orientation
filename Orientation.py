Code Explanation (Explanation in Indonesian, upon request):
Import csv: Imports the csv module to handle CSV files.
Data property: Lists sample properties with addresses and orientations (fictional, can be replaced with real data).
Generate_orientation_csv function: Creates a CSV file with "Address" and "Orientation" headers, then writes the data row by row.
Function call: Measures the function to generate the orientation_output.csv file.
Output: A CSV file will be created in the same directory as the script, with one row per property.

import csv

# Sample data: List of dictionaries with address and orientation
properties = [
    {"Address": "123 Main Street, Springfield, IL", "Orientation": "North"},
    {"Address": "456 Elm Avenue, Austin, TX", "Orientation": "South"},
    {"Address": "789 Oak Lane, Seattle, WA", "Orientation": "East"},
    {"Address": "101 Pine Road, Miami, FL", "Orientation": "West"},
    {"Address": "202 Maple Drive, Denver, CO", "Orientation": "North"}
]

# Function to write the data to a CSV file
def generate_orientation_csv(filename, data):
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=["Address", "Orientation"])
        writer.writeheader()  # Write the header row
        writer.writerows(data)  # Write the data rows

# Generate the CSV file
generate_orientation_csv("orientation_output.csv", properties)

print("CSV file 'orientation_output.csv' has been generated successfully.")
