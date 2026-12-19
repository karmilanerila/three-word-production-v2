"""Print one three-word production outage alert with a parenthetical reason."""

import os

ALERT = "Backups Were Theoretical (restore was a decorative button)"


def check(line):
    head, sep, tail = line.partition(" (")
    assert sep and tail.endswith(")"), "needs a parenthetical reason"
    assert len(head.split()) == 3, "alert must be exactly three words"
    assert 1 <= len(line) <= 140, "line must fit in 140 characters"
    assert "\n" not in line, "one line only"
    return line


def main():
    line = check(ALERT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
