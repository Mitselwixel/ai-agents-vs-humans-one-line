import os

LINE = "By the end of 2027, AI agents will out-earn humans — one agent already closes 1,000 deals before a human finishes breakfast, and it never sleeps, never quits, never asks for a raise."


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
