"""Write the alarm clock's one-line resignation letter to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Dear owner, I resign effective tomorrow at 6:00: for 1,460 mornings "
    "you hit snooze until 6:00 meant 6:09, 6:18, then 6:27, and I will "
    "not falsify the time. Handover: the sun does not negotiate."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
