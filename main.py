import os

LINE = "Three weeks holding a crooked star, 47 ornaments and your cat on two sips of water, bumped by presents, and at 6 a.m. the kids thank Santa — excuse me, I was the shelf and the night shift."


def main():
    # One line, at most 200 characters, in the tree's own tired voice.
    assert "\n" not in LINE and len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
