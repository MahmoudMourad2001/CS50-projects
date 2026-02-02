import re
import sys


# count um in sentance
def count(s: str) -> int:
    return len(re.findall(r"\bum\b",s, re.IGNORECASE))


...


def main():
    if len(sys.argv) == 2:
        um = sys.argv[1]
    else:
        um = input("Text: ")
    print(count(um))



if __name__ == "__main__":
    main()
