import pandas as pd

# Part 2: Reading and Writing CSV Files using pandas module

# Task 1: Reading Data from a CSV File using pandas
def read_data(file_path):
    try:
        df = pd.read_csv(file_path)
        return df
    except FileNotFoundError:
        print("File not found.")
        return None
    except pd.errors.ParserError as e:
        print(f"Parser error: {e}")
        return None

# Task 2: Writing Data to a CSV File
def write_data(data, file_path, headers):
    try:
        df = data[headers]
        df.to_csv(file_path, index=False)
        print(f"Data successfully written to {file_path}")
    except pd.errors.EmptyDataError as e:
        print(f"Empty data error: {e}")

# Task 3: Data Cleaning and Transformation
def clean_and_transform_data(file_path):
    try:
        df = pd.read_csv(file_path)
        df['Product']  = df['Product'].str.strip()
        df['Customer'] = df['Customer'].str.strip()
        df['Sales']    = df['Sales'].astype(str).str.strip().astype(float)
        df['Date']     = pd.to_datetime(df['Date'].astype(str).str.strip())
        df = df[['Date', 'Product', 'Customer', 'Sales']]
        return df
    except FileNotFoundError:
        print("File not found.")
        return None
    except pd.errors.ParserError as e:
        print(f"Parser error: {e}")
        return None

# Task 4: Data Aggregation and Analysis using pandas
def data_aggregation_and_analysis(data):  # data is a dataframe already
    total_sales   = data['Sales'].sum()
    average_sales = data['Sales'].mean()
    max_sale      = data.loc[data['Sales'].idxmax()]
    min_sale      = data.loc[data['Sales'].idxmin()]
    return total_sales, average_sales, max_sale, min_sale

# Task 5: Data Filtering
def filter_and_select_data(file_path, category, min_quantity):
    try:
        df = pd.read_csv(file_path)
        filtered_data = df[
            (df['Category'] == category) &
            (df['Quantity'] < min_quantity)
        ].reset_index(drop=True)
        return filtered_data
    except FileNotFoundError:
        print("File not found.")
        return None
    except pd.errors.ParserError as e:
        print(f"Parser error: {e}")
        return None