import sys
import pyfiglet

def main():
    args = sys.argv

    if len(args) == 1:
        # No arguments, use random font
        text = input("Input: ")
        figlet = pyfiglet.Figlet()
        print(figlet.renderText(text))

    elif len(args) == 3 and args[1] in ("-f", "--font"):
        font_name = args[2]
        if font_name not in pyfiglet.FigletFont.getFonts():
            sys.exit("Invalid font name.")
        text = input("Input: ")
        figlet = pyfiglet.Figlet(font=font_name)
        print(figlet.renderText(text))

    else:
        sys.exit("Usage: figlet.py [-f fontname]")

if __name__ == "__main__":
    main()
