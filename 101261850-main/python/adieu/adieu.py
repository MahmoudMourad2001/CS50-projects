def main():
    import sys

    names = []

    print("Enter names (press Ctrl+D when done):")

    try:
        while True:
            name = input()
            names.append(name)
    except EOFError:
        print()  # Newline after Ctrl+D

    farewell = format_names(names)
    print(f"Adieu, adieu, to {farewell}")


def format_names(names):
    if len(names) == 1:
        return names[0]
    elif len(names) == 2:
        return f"{names[0]} and {names[1]}"
    else:
        return ", ".join(names[:-1]) + f", and {names[-1]}"


if __name__ == "__main__":
    main()


