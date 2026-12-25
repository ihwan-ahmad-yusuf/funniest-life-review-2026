import os


TEXT = "2026 was a gritty reboot: the AI did the work, I took the credit, and somehow there are still twelve tabs open."


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(TEXT)


if __name__ == "__main__":
    write_entry()
