import os
import csv
import sys
from tabulate import tabulate


def main():
    # check the argv
    if len(sys.argv) != 2:
        sys.exit("Usage: python pi.py data.csv")
    file_name = sys.argv[1]
     #validation file
    if not file_name.endswith(".csv"):
        sys.exit("File must be a .csv")
    #check if the file exist
    if not os.path.isfile(file_name):
        sys.exit("File does not exist")

    try:
        with open(file_name, newline="") as csvfile :
            reader= csv.reader(csvfile)
            header= next(reader)
            rows = list(reader)
    except Exception as e:
        sys.exit(f"Error reading CSV file: {e}")

    print(tabulate(rows, headers=header, tablefmt="grid"))

if __name__ == "__main__":
    main()
