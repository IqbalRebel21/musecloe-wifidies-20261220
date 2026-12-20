import os

LINE = (
    "When the Wi-Fi dies, we'll circle the router like a campfire, "
    "reenact our favorite memes from memory, appoint Dad as search engine "
    "at one snack per answer, and crown whoever sacrifices their hotspot "
    "king until bedtime."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
