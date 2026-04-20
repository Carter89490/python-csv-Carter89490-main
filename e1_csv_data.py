import csv
from datetime import datetime

# Part 1: Reading and Writing CSV Files using csv module

# Task 1: Reading Data from a CSV File
def read_data(file_path):
    data = []
    try:
        with open(file_path, 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                data.append(row)
        return data
    except FileNotFoundError:
        print("File not found.")
        return None
    except csv.Error as e:
        print(f"CSV error: {e}")
        return None

# Task 2: Writing Data to a CSV File
def write_data(data, file_path, headers):
    try:
        with open(file_path, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(headers)
            writer.writerows(data)
        print(f"Data successfully written to {file_path}")
    except csv.Error as e:
        print(f"CSV error: {e}")

# Task 3: Data Cleaning and Transformation
def clean_and_transform_data(file_path):
    cleaned_data = []
    try:
        with open(file_path, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                row['Product']  = row['Product'].strip()
                row['Customer'] = row['Customer'].strip()
                row['Sales']    = float(row['Sales'].strip())
                row['Date']     = str(datetime.strptime(row['Date'].strip(), '%Y-%m-%d'))
                cleaned_data.append(dict(row))
        return cleaned_data
    except FileNotFoundError:
        print("File not found.")
        return None
    except csv.Error as e:
        print(f"CSV error: {e}")
        return None

# Task 4: Data Aggregation and Analysis
def data_aggregation_and_analysis(data):
    sales_values  = [float(row['Sales']) for row in data]
    total_sales   = sum(sales_values)
    average_sales = total_sales / len(data) if data else 0
    max_sale      = max(data, key=lambda row: float(row['Sales']), default=None)
    min_sale      = min(data, key=lambda row: float(row['Sales']), default=None)
    return total_sales, average_sales, max_sale, min_sale

# Task 5: Data Filtering
def filter_and_select_data(file_path, category, min_quantity):
    filtered_data = []
    try:
        with open(file_path, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row['Category'] == category and int(row['Quantity']) < min_quantity:
                    filtered_data.append(dict(row))
        return filtered_data
    except FileNotFoundError:
        print("File not found.")
        return None
    except csv.Error as e:
        print(f"CSV error: {e}")
        return None