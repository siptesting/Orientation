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
