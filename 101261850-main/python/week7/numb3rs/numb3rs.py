import re
import sys

pattern = re.compile(r"^(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])"
                     r"\.(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])"
                     r"\.(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])"
                     r"\.(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])$")



def validate(ip: str) -> bool:
    return bool(pattern.match(ip))

def main():
    if len(sys.argv) == 2:
        ip = sys.argv[1]
    else:
        ip = input("IPv4 Address: ")
    print(validate(ip))


if __name__ == "__main__":
    main()
