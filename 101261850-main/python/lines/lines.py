import sys
import os


def main():
    args = sys.argv
    if len(sys.argv) != 2:
        sys.exit("Usage: python lines.py file.py")

    elif len(args) == 2:
        name_file = args[1]
        if not name_file.endswith(".py"):
            sys.exit("Not a Python file")
        if not os.path.isfile(name_file):
            sys.exit("File does not exist")
        with open(name_file, "r") as file:
            n = 0
            for line in file:
                x = line.strip()
                if not x or x.startswith("#"):
                    continue
                n = n + 1
            print(n)


if __name__ == "__main__":
    main()
