def main():
    while True:
        try:
            date = input("Date: ").strip()

            
            if "/" in date:
                month, day, year = date.split("/")
                month = int(month)
                day = int(day)
                if 1 <= month <= 12 and 1 <= day <= 31:
                    print(f"{int(year):04}-{month:02}-{day:02}")
                    break


            elif "," in date:
                month_names = [
                    "January", "February", "March", "April", "May", "June",
                    "July", "August", "September", "October", "November", "December"
                ]
                month_name, rest = date.split(" ", 1)
                day, year = rest.replace(",", "").split()
                month = month_names.index(month_name) + 1
                day = int(day)
                if 1 <= day <= 31:
                    print(f"{int(year):04}-{month:02}-{day:02}")
                    break

        except (ValueError, IndexError):
            continue


if __name__ == "__main__":
    main()
