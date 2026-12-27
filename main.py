"""Write the coffee cup's 3 PM text to /output/entry.txt."""

import os

TEXT = "Your empty mug here. It's 3 PM. Pour a refill or I'm keeping your last two brain cells hostage."
OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
