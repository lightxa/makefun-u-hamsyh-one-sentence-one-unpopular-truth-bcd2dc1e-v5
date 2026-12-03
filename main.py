"""Write one brutally honest, slightly unpopular truth about sleep and alarms."""

import os

ENTRY = "You set six alarms, snooze all six, and still blame the alarm for being late."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
