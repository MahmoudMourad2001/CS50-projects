import sys
import csv
import os


def main():
     # check argv
     if len(sys.argv) == 1:
         sys.exit("Too few command-line arguments")

     elif len(sys.argv) > 4:
         sys.exit("Too many command-line arguments")

     input_file = sys.argv[1]
     output_file = sys.argv[2]

      #check the file extension
     if not input_file.endswith(".csv"):
        sys.exit("File must be a .csv")

      # check file exists
     if not os.path.isfile(input_file):
         sys.exit("Could not read invalid_file.csv")


     try:
         with open(input_file ,newline="") as csvfile:
             reader = csv.DictReader(csvfile)

             with open(output_file, "w", newline="") as outfile:
                   writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
                   writer.writeheader()
                   for row in reader:
                       first, last = row["name"].strip().split(",") if "," in row["name"] else row["name"].split()
                       if "," in row["name"]:
                            first, last = first.strip(), last.strip()
                            first, last = last, first
                       else:
                            first, last = first, last

                       writer.writerow({
                          "first": first,
                           "last": last,
                           "house": row["house"]})
     except Exception as e:
        sys.exit(f"Error reading CSV file: {e}")

if __name__ == "__main__":
    main()





