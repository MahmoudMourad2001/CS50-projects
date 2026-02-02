import sys
import os
from PIL import Image, ImageOps


def main():
    if len(sys.argv) == 1:
        sys.exit("Too few command-line arguments")

    elif len(sys.argv) > 4:
        sys.exit("Too many command-line arguments")

    input_file = sys.argv[1]
    output_file = sys.argv[2]
    if not input_file.endswith(
        ".jpg" or ".jpg" or ".png" or ".JPEG" or ".PNG" or ".JPG"
    ) and output_file.endswith(
        ".jpg" or ".jpg" or ".png" or ".JPEG" or ".PNG" or ".JPG"
    ):
        sys.exit("error file extension ")
    input_ext = os.path.splitext(input_file)[1].lower()
    output_ext = os.path.splitext(output_file)[1].lower()

    if input_ext != output_ext:
        sys.exit("Input and output must have the same file extension")

    if not os.path.isfile(input_file):
        sys.exit("Could not read invalid_file")

    try:
        input_img = Image.open(input_file)
    except FileNotFoundError:
        sys.exit(f"Could not read {input_file}")

    shirt = Image.open("shirt.png")

    input_resized = ImageOps.fit(input_img, shirt.size)

    input_resized.paste(shirt, shirt)

    input_resized.save(output_file)


if __name__ == "__main__":
    main()
