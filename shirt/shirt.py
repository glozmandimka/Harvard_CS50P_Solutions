from sys import exit, argv
from PIL import Image, ImageOps


def main():
    if valid_launch():
        photo = Image.open(argv[1])
        shirt = Image.open("shirt.png")
        size = shirt.size
        photo = ImageOps.fit(photo, size)
        photo.paste(shirt, shirt)
        photo.save(f'{argv[2]}')


def valid_launch():
    if len(argv) < 3:
        exit("Too few command-line arguments")
    elif len(argv) > 3:
        exit("Too many command-line arguments")
    extension1 = get_extension(argv[1])
    extension2 = get_extension(argv[2])
    if not extension1:
        exit("Invalid input")
    if not extension2:
        exit("Invalid output")
    if extension1 != extension2:
        exit("Input and output have different extensions")
    try:
        Image.open(argv[1])
    except FileNotFoundError:
        exit("Invalid input")
    return True


def get_extension(s: str) -> int:
    """
        0 - invalid
        1 - ".jpg"
        2 - ".jpeg"
        3 - ".png"
    """
    if s.endswith(".jpg"):
        return 1
    elif s.endswith(".jpeg"):
        return 2
    elif s.endswith(".png"):
        return 3
    else:
        return 0


if __name__ == "__main__":
    main()
