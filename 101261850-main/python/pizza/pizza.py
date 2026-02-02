import sys
import os
import csv
from tabulate import tabulate


def main():
    # 1. Check for exactly one command-line argument
    if len(sys.argv) != 2:
        sys.exit("Usage: python pizza.py data.csv")

    filename = sys.argv[1]

    # 2. Validate file extension
    if not filename.endswith(".csv"):
        sys.exit("File must be a .csv")

    # 3. Check if file exists
    if not os.path.isfile(filename):
        sys.exit("File does not exist")

    # 4. Read CSV file
    try:
        with open(filename, newline="") as csvfile:
            reader = csv.reader(csvfile)
            header = next(reader)
            rows = list(reader)
    except Exception as e:
        sys.exit(f"Error reading CSV file: {e}")

    # 5. Print formatted table using tabulate
    print(tabulate(rows, headers=header, tablefmt="grid"))


if __name__ == "__main__":
    main()
