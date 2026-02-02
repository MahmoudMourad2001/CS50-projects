# numb3rs.py

import sys

def validate(ip: str) -> bool:
    
    # must be a string
    if not isinstance(ip, str):
        return False

    # no leading/trailing whitespace allowed
    if ip.strip() != ip:
        return False

    parts = ip.split(".")
    if len(parts) != 4:
        return False

    for part in parts:
        # each part must be 1..3 characters long
        if len(part) == 0 or len(part) > 3:
            return False
        # must contain only digits
        if not part.isdigit():
            return False
        # numeric range
        try:
            value = int(part)
        except ValueError:
            return False
        if value < 0 or value > 255:
            return False

    return True


def main():
    # If called with an argument, use it; otherwise prompt the user
    if len(sys.argv) == 2:
        ip = sys.argv[1]
    else:
        ip = input("IPv4 Address: ")

    print(validate(ip))


if __name__ == "__main__":
    main()
